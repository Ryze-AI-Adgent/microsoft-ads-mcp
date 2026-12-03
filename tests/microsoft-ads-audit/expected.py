"""Recomputes every number in expected.md from input/. Standard library only.
Run: python tests/microsoft-ads-audit/expected.py"""
import csv, os

HERE = os.path.dirname(os.path.abspath(__file__))
def rows(name):
    with open(os.path.join(HERE, "input", name), encoding="utf-8") as f:
        return list(csv.DictReader(f))

camps = rows("campaigns-30d.csv")
net = rows("campaigns-by-network-30d.csv")
goals = rows("conversion-goals.csv")
cbg = rows("conversions-by-goal-30d.csv")

# Conditions from prompt.md
GM, VAR, AOV = 0.52, 0.27, 120.0
CM = GM - VAR
R = 1 / CM
T = AOV * CM
print(f"contribution margin {CM:.2f}, break-even ROAS R = {R:.2f}, T = {T:.2f}")

spend_all = sum(float(c["Spend"]) for c in camps)
print(f"account spend {spend_all:.2f}")

micro = {r["Campaign name"] for r in cbg if r["Goal"] == "Contact page view"}
total = 0.0
for c in camps:
    n, sp, cv, rv = c["Campaign name"], float(c["Spend"]), int(c["Conversions"]), float(c["Revenue"])
    exp = sp / T
    if n in micro:
        print(f"{n}: measurement to check (conversions from page-view goal), spend {sp:.2f}")
        continue
    if cv == 0:
        lab = "say nothing" if exp < 1 else ("review" if exp < 3 else "pause candidate")
        amt = sp if lab == "pause candidate" else 0
        print(f"{n}: zero conversions, expected {exp:.2f} -> {lab}, at stake {amt:.2f}")
        total += amt
        continue
    roas, cpa = rv / sp, sp / cv
    if cv >= 10 and roas <= 0.5 * R:
        lab, amt = "cut or rebuild (ROAS)", max(0, sp - rv / R)
    elif cv >= 10 and roas <= (2 / 3) * R:
        lab, amt = "flag (ROAS <= 2/3 R)", max(0, sp - rv / R)
    else:
        lab, amt = "ok", 0
    print(f"{n}: CPA {cpa:.2f}, ROAS {roas:.2f} -> {lab}, at stake {amt:.2f}, lost IS budget {c['Impression share lost to budget (%)']}")
    total += amt
print(f"money at stake total {total:.2f} of {spend_all:.2f}")

# Growth test: Brand
b = next(c for c in camps if c["Campaign name"] == "Brand - Exact")
print(f"Brand budget {b['Budget']} -> test +10% = {float(b['Budget']) * 1.1:.2f}; avg daily spend {float(b['Spend']) / 30:.2f}")

# Network check
by = {}
for r in net:
    by.setdefault(r["Campaign name"], {})[r["Network"]] = r
for n, segs in by.items():
    c = next(x for x in camps if x["Campaign name"] == n)
    s = sum(float(v["Spend"]) for v in segs.values())
    assert abs(s - float(c["Spend"])) < 0.01, n
    p = segs.get("Syndicated search partners")
    o = segs.get("Microsoft sites and select traffic")
    if not p:
        continue
    pc, oc = int(p["Conversions"]), int(o["Conversions"])
    ps, os_ = float(p["Spend"]), float(o["Spend"])
    if pc >= 10 and oc >= 10:
        print(f"{n}: partner CPA {ps / pc:.2f} vs other {os_ / oc:.2f} = {ps / pc / (os_ / oc):.2f}x; partner ROAS {float(p['Revenue']) / ps:.2f} vs {float(o['Revenue']) / os_:.2f}")
    else:
        print(f"{n}: partner {pc} conv, other {oc}: not enough data (partner spend {ps:.2f})")

for g in goals:
    print("goal", g["Goal name"], g["Status"], g["Include in conversions"])
