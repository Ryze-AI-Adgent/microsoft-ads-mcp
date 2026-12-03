"""Recomputes every number in expected.md from input/. Standard library only.
Run: python tests/microsoft-ads-bid-strategy-check/expected.py"""
import csv, os

HERE = os.path.dirname(os.path.abspath(__file__))
def rows(name):
    with open(os.path.join(HERE, "input", name), encoding="utf-8") as f:
        return list(csv.DictReader(f))

T = 30.0                 # the user's target cost per purchase (prompt.md)
R = 4.0                  # the user's break-even ROAS (prompt.md), as 400%
START, END = "2026-10-19", "2026-11-17"   # 30 mature days of campaigns-30d.csv
CONV_BASED = {"Target CPA", "Maximize conversions", "Target ROAS", "Maximize conversion value"}

st = {r["Campaign name"]: r for r in rows("campaign-settings.csv")}
pf = {r["Campaign name"]: r for r in rows("campaigns-30d.csv")}
goals = {r["Goal name"]: r for r in rows("conversion-goals.csv")}
hist = rows("change-history-30d.csv")

findings = []
def add(c, code, text):
    findings.append((c, code, text))

for c, s in st.items():
    p = pf[c]
    bs = s["Bid strategy type"]
    spend = float(p["Spend"]); conv = int(p["Conversions"]); rev = float(p["Revenue"])
    cpa = spend / conv if conv else float("inf")
    roas = rev / spend if spend else 0.0
    lb = float(p["Impression share lost to budget (%)"]); lr = float(p["Impression share lost to rank (%)"])
    cpc = float(p["Avg. CPC"])
    print(f"{c:26} {bs:22} spend {spend:8.2f} conv {conv:3d} CPA {cpa:6.2f} ROAS {roas:5.2f} lost budget {lb:4.1f} rank {lr:4.1f}")
    changed = [h for h in hist if h["Campaign name"] == c and h["Attribute"] in ("Bid strategy type", "Target CPA", "Target ROAS")
               and START <= h["Date"] <= END]
    if changed:  # S7: the 30-day window mixes two settings
        d = changed[0]["Date"]
        add(c, "S7 changed inside the window", f"{changed[0]['Attribute']} changed on {d}; judge on data after {d} only; "
            f"the 30-day averages Microsoft aims at are not comparable yet")
    if bs in CONV_BASED and conv < 30:  # S1 documented
        add(c, "S1 under 30 conversions", f"{bs} with {conv} conversions in 30 days (Microsoft: below 30 in a 30-day period it stops optimizing)")
    if bs == "Target ROAS":  # S2 documented + goal revenue
        g = [g for g in goals.values() if c in g["Scope"]]
        grev = g[0]["Revenue"] if g else "?"
        if rev == 0:
            add(c, "S2 Target ROAS without revenue", f"revenue 0.00 in 30 days; goal '{g[0]['Goal name'] if g else '?'}' revenue setting '{grev}'")
    if bs == "Target CPA" and s["Target CPA"]:
        tg = float(s["Target CPA"])
        if tg < 0.7 * cpa and lr >= 20:   # S3 rule of thumb
            add(c, "S3 target far below actual", f"target {tg:.2f} vs 30-day CPA {cpa:.2f} (ratio {tg / cpa:.2f}); lost to rank {lr:.0f}%")
        if tg > T:                        # S4
            add(c, "S4 target looser than business", f"target {tg:.2f} above your {T:.0f}; 30-day CPA {cpa:.2f} = {cpa / T:.2f} x T; "
                f"money above target: max(0, {spend:.2f} - {conv} x {T:.0f}) = {max(0, spend - conv * T):.2f}")
    if s["Max CPC"]:
        mx = float(s["Max CPC"])
        if cpc >= 0.9 * mx and lr >= 20:  # S5 rule of thumb
            add(c, "S5 max CPC limit binding", f"avg CPC {cpc:.2f} = {cpc / mx:.0%} of the {mx:.2f} limit; lost to rank {lr:.0f}%")
    if bs in CONV_BASED and lb >= 10:     # S6
        add(c, "S6 budget-bound", f"lost to budget {lb:.0f}%: Microsoft always respects the budget, so the strategy cannot reach more volume; "
            f"CPA {cpa:.2f} vs T {T:.0f} -> budget question (microsoft-ads-budget-pacing)")
    if bs in ("Enhanced CPC", "Manual CPC") and conv >= 30 and cpa <= T and not changed:  # S8
        add(c, "S8 ready for a Target CPA test", f"{conv} conversions, CPA {cpa:.2f} <= T; test target = its 30-day CPA {cpa:.2f}")
    if bs == "Maximize clicks" and conv >= 30:  # S9
        add(c, "S9 buys clicks, not sales", f"{conv} conversions, CPA {cpa:.2f}; a conversion strategy can be tested")

print()
for c, code, text in findings:
    print(f"{code:34} | {c:26} | {text}")
ok = [c for c in st if not any(f[0] == c for f in findings)]
print("\nno finding:", ok)
