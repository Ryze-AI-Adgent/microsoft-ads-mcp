from decimal import InvalidOperation
from argparse import ArgumentParser
import csv
from decimal import Decimal
from pathlib import Path


def read_rows(path, required):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        if not reader.fieldnames or len(set(reader.fieldnames)) != len(reader.fieldnames):
            raise ValueError(f"{path.name}: missing columns or duplicate headers")
        missing = sorted(set(required) - set(reader.fieldnames))
        if missing:
            raise ValueError(f"{path.name}: missing columns: {', '.join(missing)}")
        rows = list(reader)
        if not rows:
            raise ValueError(f"{path.name}: no data rows")
        if any(None in row or None in row.values() for row in rows):
            raise ValueError(f"{path.name}: rows must have the same columns as the header")
        return rows


def amount(value):
    number = Decimal(value)
    if not number.is_finite() or number < 0:
        raise ValueError("amounts must be finite and nonnegative")
    return number


SETTINGS = (
    ("Campaign type", "Campaign type", "Campaign type"),
    ("Bid strategy", "Bid strategy type", "Bid strategy type"),
    ("Target ROAS", "Target ROAS", "Target ROAS"),
    ("Locations", "Locations", "Locations"),
    ("Location intent", "Location options", "Location targeting option"),
    ("Language", "Languages", "Language"),
)


def campaigns(path, name, columns):
    rows = read_rows(path, (name, "Budget", "Currency code", "Campaign status", *columns))
    result = {}
    for row in rows:
        key = row[name].strip()
        if not key or key in result:
            raise ValueError(f"{path.name}: campaign names must be nonblank and unique")
        result[key] = row
    return result


def compare(google, microsoft):
    source = campaigns(google, "Campaign", [a for _, a, _ in SETTINGS])
    target = campaigns(microsoft, "Campaign name", [b for _, _, b in SETTINGS] + ["Ad distribution"])
    report = ["Campaign | Setting | Review"]
    for name in sorted(source.keys() | target.keys()):
        if name not in source or name not in target:
            missing_side = "Google" if name not in source else "Microsoft"
            report.append(f"{name} | Mapping | No exact match in {missing_side} export")
            continue
        before, after = source[name], target[name]
        currency = before["Currency code"].strip()
        source_budget, target_budget = before["Budget"].strip(), after["Budget"].strip()
        if not currency or currency != after["Currency code"].strip() or not (source_budget and target_budget):
            report.append(f"{name} | Budget | Unknown comparison; check budget type and currency")
        else:
            amount_before, amount_after = amount(source_budget), amount(target_budget)
            if amount_before != amount_after:
                delta = amount_after - amount_before
                report.append(
                    f"{name} | Budget | {amount_before:.2f} {currency} -> "
                    f"{amount_after:.2f} {currency} ({delta:+.2f} {currency})"
                )
        status = after["Campaign status"].strip() or "unknown"
        report.append(f"{name} | Delivery status | Verify Microsoft {status} against rollout plan")
        for label, field_source, field_target in SETTINGS:
            old, new = before[field_source].strip(), after[field_target].strip()
            if old != new or (label != "Target ROAS" and not old):
                report.append(f"{name} | {label} | {old or 'unknown'} -> {new or 'unknown'}")
        distribution = after["Ad distribution"].strip() or "unknown"
        report.append(f"{name} | Ad distribution | Verify {distribution}")
    report.append("Also inspect UET goals, shared budgets, negative lists, import errors, and schedule.")
    return report


if __name__ == "__main__":
    parser = ArgumentParser(description="Compare Google and Microsoft campaign exports after an import.")
    parser.add_argument("google", type=Path)
    parser.add_argument("microsoft", type=Path)
    args = parser.parse_args()
    try:
        print("\n".join(compare(args.google, args.microsoft)))
    except (OSError, ValueError, InvalidOperation, csv.Error) as error:
        parser.exit(2, f"{error}\n")
