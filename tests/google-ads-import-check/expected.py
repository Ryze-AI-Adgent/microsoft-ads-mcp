"""Recomputes the comparisons and budget figures in expected.md from input/. Standard library only.
Run: python tests/google-ads-import-check/expected.py"""
import csv, os

HERE = os.path.dirname(os.path.abspath(__file__))
def rows(name):
    with open(os.path.join(HERE, "input", name), encoding="utf-8") as f:
        return list(csv.DictReader(f))

CAP = 150.0  # owner's pilot cap per day (prompt.md)
g = {r["Campaign"]: r for r in rows("google-campaigns.csv")}
m = {r["Campaign name"]: r for r in rows("microsoft-campaigns-after-import.csv")}
sched = next(r for r in rows("import-schedule-history.csv") if r["Record"] == "Scheduled import")
upd_budget = sched["Update existing campaign budgets"] == "On"
status_setting = sched.get("Update campaign status", "").strip()
status_possible = sched["Updates to existing items"] == "On" and status_setting != "Off"

now_active = after_enable = after_next = 0.0
for n, gr in g.items():
    mr = m.get(n)
    if not mr:
        print(n, "UNRESOLVED: no Microsoft campaign"); continue
    gb, mb = float(gr["Budget"]), float(mr["Budget"])
    nb = gb if upd_budget else mb
    nxt_status = "Active" if status_possible and gr["Campaign status"] == "Enabled" else mr["Campaign status"]
    print(f"{n}: Google {gr['Campaign ID']} -> Microsoft {mr['Campaign ID']}; status {gr['Campaign status']} -> {mr['Campaign status']} -> worst case {nxt_status}")
    print(f"  budget {gb:.2f} -> now {mb:.2f} -> after next run {nb:.2f}")
    print(f"  bid strategy {gr['Bid strategy type']} {gr['Target ROAS']} -> {mr['Bid strategy type']}")
    print(f"  networks {gr['Networks']} -> {mr['Ad distribution']}")
    print(f"  locations {gr['Locations']} -> {mr['Locations']}; option {gr['Location options']} -> {mr['Location targeting option']}")
    if mr["Campaign status"] == "Active":
        now_active += mb
    after_enable += mb
    if nxt_status == "Active":
        after_next += nb
print(f"exposure: active now {now_active:.2f}; if all staged were enabled {after_enable:.2f}; worst case after an import (needs a change in Google or Run now) {after_next:.2f}; cap {CAP:.2f}")
print("next run", sched["Next run"], "| budgets", sched["Update existing campaign budgets"], "| bids", sched["Update bids"],
      "| bid strategies", sched["Update bid strategies"], "| campaign status option", status_setting or "unknown")

gl = {(r["Negative keyword list"], r["Campaign"]) for r in rows("google-negative-list-campaigns.csv")}
ml = {(r["Negative keyword list"], r["Campaign"]) for r in rows("microsoft-negative-list-campaigns.csv")}
print("list associations missing in Microsoft:", sorted(gl - ml))
for r in rows("google-negatives.csv"):
    if r["Match type"] == "Broad match":
        kw = r["Negative keyword"]
        print(f"broad negative '{kw}' ({r['Level']} {r['Campaign'] or r['Negative keyword list']}) -> phrase; "
              + ("same scope (one word)" if len(kw.split()) == 1 else "narrower: word order now required"))
for r in rows("import-errors.csv"):
    print("not imported:", r["Entity"], "|", r["Campaign"], "|", r["Ad group"], "|", r["Error"])
for r in rows("microsoft-conversion-goals.csv"):
    print("goal:", r["Goal name"], "|", r["Status"], "| included", r["Include in conversions"])
