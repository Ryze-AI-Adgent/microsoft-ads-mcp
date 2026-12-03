"""Recomputes every number in expected.md from input/. Standard library only.
Run: python tests/microsoft-ads-budget-pacing/expected.py"""
import csv, os
from collections import defaultdict
from statistics import median

HERE = os.path.dirname(os.path.abspath(__file__))
def rows(name):
    with open(os.path.join(HERE, "input", name), encoding="utf-8") as f:
        return list(csv.DictReader(f))

# Conditions from prompt.md
P = 16500.0       # monthly spend target for November (user)
C = 17250.0       # hard cap the client must not exceed (user)
T = 30.0          # target cost per purchase (user)
DAYS = 30         # days in November
E = 19            # complete days in the export (Nov 1-19)
L = DAYS - E      # days left including today (Nov 20-30) = 11
BAND = 0.10       # tolerance band, default of the skill (rule of thumb)

daily = rows("daily-spend-mtd.csv")
bud = {r["Campaign name"]: r for r in rows("campaign-budgets.csv")}
hist = [r for r in rows("change-history-november.csv") if r["Attribute"] == "Budget"]

by = defaultdict(list)
for r in daily:
    by[r["Campaign name"]].append(r)

def budget_on(c, day):
    """Daily budget in force on a day of November, from today's budget and the change history."""
    b = float(bud[c]["Budget"])
    for h in hist:
        if h["Campaign name"] == c and day < int(h["Date"][-2:]):
            b = float(h["Old value"])
    return b

tot_mtd = 0.0
info = {}
print(f"{'campaign':26} {'budget':>6} {'MTD':>9} {'conv':>4} {'CPA':>6} {'RRmed7':>7} {'limit':>8} {'proj':>9} {'atbud7':>6} {'ISlb7':>5}")
for c, rs in by.items():
    rs.sort(key=lambda r: r["Date"])
    b = float(bud[c]["Budget"])
    mtd = sum(float(r["Spend"]) for r in rs)
    conv = sum(int(r["Conversions"]) for r in rs)
    cpa = mtd / conv if conv else float("inf")
    last7 = rs[-7:]
    rr = median(float(r["Spend"]) for r in last7)  # median of the last 7 complete days (rule of thumb)
    stalled = all(float(r["Spend"]) == 0 for r in rs[-2:]) and bud[c]["Campaign status"] == "Active"
    if stalled:
        rr = 0.0
    # Microsoft's documented monthly limit: daily x days in month; after a change after day 1:
    # month-to-date spend before the change + new daily x days left in the month including the change day.
    ch = [h for h in hist if h["Campaign name"] == c]
    if ch:
        d0 = int(ch[-1]["Date"][-2:])
        before = sum(float(r["Spend"]) for r in rs if int(r["Date"][-2:]) < d0)
        limit = before + b * (DAYS - d0 + 1)
        change_day = next(float(r["Spend"]) for r in rs if r["Date"] == ch[-1]["Date"])
    else:
        limit = b * DAYS
        change_day = 0
    proj = min(limit, mtd + rr * L)
    hits = (limit - mtd) / rr if rr and (limit - mtd) / rr <= L - 1 else None  # a full day or more without ads
    at_bud = sum(1 for r in last7 if float(r["Spend"]) >= 0.95 * budget_on(c, int(r["Date"][-2:])))
    islb = sum(float(r["Impression share lost to budget (%)"]) for r in last7) / 7
    over2 = [(r["Date"], float(r["Spend"]), budget_on(c, int(r["Date"][-2:]))) for r in rs
             if float(r["Spend"]) > 2 * budget_on(c, int(r["Date"][-2:]))]
    tot_mtd += mtd
    info[c] = dict(b=b, mtd=mtd, conv=conv, cpa=cpa, rr=rr, limit=limit, proj=proj, at_bud=at_bud,
                   islb=islb, stalled=stalled, over2=over2, change_day=change_day, hits=hits)
    print(f"{c:26} {b:6.0f} {mtd:9.2f} {conv:4d} {cpa:6.2f} {rr:7.2f} {limit:8.2f} {proj:9.2f} {at_bud:6d} {islb:5.1f}")

plan_to_date = P * E / DAYS
tot_proj = sum(i["proj"] for i in info.values())
projection_high = sum(min(i["limit"] + i["change_day"], i["mtd"] + i["rr"] * L) for i in info.values())
ceiling = sum(i["limit"] for i in info.values())
ceiling_high = sum(i["limit"] + i["change_day"] for i in info.values())
print(f"\nMTD {tot_mtd:.2f}; plan to date (even) {plan_to_date:.2f}; pace {tot_mtd / plan_to_date:.1%} (band +-{BAND:.0%})")
print(f"projected end {tot_proj:.2f} to {projection_high:.2f} vs target {P:.0f}")
print(f"needed per day to land the target: ({P:.0f} - {tot_mtd:.2f}) / {L} = {(P - tot_mtd) / L:.2f}; "
      f"current daily budgets sum {sum(i['b'] for i in info.values()):.0f}; current run rate sum {sum(i['rr'] for i in info.values()):.2f}")
print(f"cap {C:.0f}: current monthly ceiling {ceiling:.2f} to {ceiling_high:.2f}")

print("\nFlags:")
for c, i in info.items():
    lim = i["at_bud"] >= 5 and i["islb"] >= 10
    if i["stalled"]:
        print(f"  STALLED {c}: 0 spend on the last {sum(1 for r in by[c][-7:] if float(r['Spend']) == 0)} days, delivery '{bud[c]['Delivery']}'")
    if lim:
        verdict = "raise candidate" if i["cpa"] <= T else ("do not raise; cut candidate" if i["cpa"] >= 1.5 * T and i["conv"] >= 10 else "hold")
        print(f"  BUDGET-LIMITED {c}: at budget {i['at_bud']}/7 days, IS lost to budget {i['islb']:.1f}%, CPA {i['cpa']:.2f} -> {verdict}")
    if i["rr"] and i["rr"] < 0.5 * i["b"]:
        print(f"  IDLE BUDGET {c}: run rate {i['rr']:.2f} vs budget {i['b']:.0f} ({i['rr'] / i['b']:.0%})")
    if i["hits"] is not None:
        print(f"  MONTHLY LIMIT {c}: {i['limit'] - i['mtd']:.2f} left of {i['limit']:.2f} = {i['hits']:.1f} days at {i['rr']:.2f}/day (of {L} left) -> pauses near month end")
    for d, s, bb in i["over2"]:
        print(f"  OVER 2x {c}: {d} spent {s:.2f} on a {bb:.0f} budget ({s / bb:.2f}x)")

# Moves (rule of thumb steps: raise at most 10% as a first test; cut a poor campaign by 20%)
new = {c: i["b"] for c, i in info.items()}
new["Generic - Hiking Boots"] = round(info["Generic - Hiking Boots"]["b"] * 1.10)
new["Competitor - Conquest"] = round(info["Competitor - Conquest"]["b"] * 0.80)
new["Shopping - All Products"] = 60
changed = [c for c in new if new[c] != info[c]["b"]]
shopping = info["Shopping - All Products"]
shopping_limit = shopping["mtd"] + new["Shopping - All Products"] * L
shopping_reduction = shopping["limit"] - shopping_limit
print(f"\nShopping cut only: new limit {shopping_limit:.2f}; account ceiling "
      f"{ceiling - shopping_reduction:.2f} to {ceiling_high - shopping_reduction:.2f}")
print("Optional scenario with all moves:", {c: (info[c]["b"], new[c]) for c in changed})
# Spend effect over the days left (only where the campaign spends at its budget)
tents_back = median(float(r["Spend"]) for r in by["Generic - Tents"][-10:-3])  # median of the 7 days before it stopped
print(f"Tents back at about {tents_back:.2f}/day once the disapproval is fixed")
for days_back in (L, L - 2):
    proj2 = 0.0
    adjustment = 0.0
    for c, i in info.items():
        if c in changed:
            lim2 = i["mtd"] + new[c] * L          # documented: a budget saved today resets the monthly limit
            rr2 = new[c] if i["at_bud"] >= 5 else i["rr"]
            proj2 += min(lim2, i["mtd"] + rr2 * L)
        elif i["stalled"]:
            proj2 += min(i["limit"], i["mtd"] + tents_back * days_back)
        else:
            proj2 += i["proj"]
            adjustment += min(i["limit"] + i["change_day"], i["mtd"] + i["rr"] * L) - i["proj"]
    print(f"  projected end with moves, Tents back for {days_back} days: "
          f"{proj2:.2f} to {proj2 + adjustment:.2f}")
# Ceiling after moves: a budget saved today resets that campaign's monthly limit to MTD + new budget x days left (documented);
# campaigns not edited keep their current limit.
ceil2 = 0.0
ceil2_adjustment = 0.0
for c, i in info.items():
    if c in changed:
        lim2 = i["mtd"] + new[c] * L
        ceil2 += lim2
        print(f"  {c}: new monthly limit {i['mtd']:.2f} + {new[c]} x {L} = {lim2:.2f}")
    else:
        ceil2 += i["limit"]
        ceil2_adjustment += i["change_day"]
print(f"ceiling after all moves {ceil2:.2f} to {ceil2 + ceil2_adjustment:.2f} before today's spend vs cap {C:.0f}")
