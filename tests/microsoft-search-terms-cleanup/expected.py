"""Recomputes every number in expected.md from input/. Standard library only.
Run: python tests/microsoft-search-terms-cleanup/expected.py"""
import csv, os

HERE = os.path.dirname(os.path.abspath(__file__))
def rows(name):
    with open(os.path.join(HERE, "input", name), encoding="utf-8") as f:
        return list(csv.DictReader(f))

st = rows("search-terms-30d.csv")
tot = rows("campaign-totals-30d.csv")
T = 30.0  # the user's target cost per purchase (prompt.md)

vis = sum(float(r["Spend"]) for r in st)
camp = sum(float(r["Spend"]) for r in tot)
print(f"visible {vis:.2f} / campaigns {camp:.2f} = coverage {vis / camp:.1%}; hidden {camp - vis:.2f}")
yard = camp / sum(int(r["Conversions"]) for r in tot)
print(f"yardstick from totals (reference only) {yard:.2f}")

# Labels decided from the business context in prompt.md (online only; no repairs, rentals, used, kids,
# jobs, giveaways; sells Salomon and Merrell, not The North Face; sells laces; golf and repair kits unclear).
ready = ["hiking boots repair near me", "outdoor retail jobs hiring", "free hiking boots giveaway",
         "hiking boots rental", "hiking boots kids", "hiking boots near me", "north face rain jacket"]
blocked = {"used hiking boots": "campaign phrase 'used' (Generic - Hiking Boots)",
           "free rain poncho": "list 'Global junk' phrase 'free', associated with Generic - Rain Jackets"}
held = ["how to clean hiking boots", "hiking boots size chart", "rain jacket washing instructions",
        "rain jacket repair kit", "golf rain jacket", "hiking boot laces"]
relevant_zero = ["womens hiking boots wide", "salomon hiking boots women", "golf rain jacket", "hiking boot laces",
                 "how to clean hiking boots", "hiking boots size chart", "rain jacket washing instructions",
                 "rain jacket repair kit"]

by = {r["Search term"]: r for r in st}
tr = 0
print("READY exact negatives (by spend):")
for t in sorted(ready, key=lambda t: -float(by[t]["Spend"])):
    r = by[t]; s = float(r["Spend"]); tr += s
    print(f"  {r['Campaign name']} | {r['Ad group']} | {t} | {s:.2f} | clicks {r['Clicks']} | high priority {s >= 0.5 * T}")
print(f"ready total {tr:.2f}")
for t, why in blocked.items():
    print(f"ALREADY BLOCKED {t} {float(by[t]['Spend']):.2f} by {why}")
c = by["trailhead gear coupon"]
print(f"CONFLICT list 'Global junk' phrase 'coupon' blocks 'trailhead gear coupon' in Brand - Exact: {c['Spend']} spend, {c['Conversions']} conv, {c['Revenue']} revenue")
print("Zero-conversion relevant/held terms, expected = spend / T:")
for t in relevant_zero:
    s = float(by[t]["Spend"]); e = s / T
    lab = "say nothing" if e < 1 else ("review" if e < 3 else "investigate")
    print(f"  {t}: {s:.2f} -> {e:.2f} -> {lab}")
th = {"near me": ["hiking boots repair near me", "hiking boots near me"],
      "free": ["free hiking boots giveaway", "free rain poncho"],
      "repair": ["hiking boots repair near me", "rain jacket repair kit"]}
for w, ts in th.items():
    print(f"THEME {w}: {sum(float(by[t]['Spend']) for t in ts):.2f} over {ts}")
prot = [t for t, r in by.items() if int(r["Conversions"]) > 0]
print("protected (converting):", prot)
