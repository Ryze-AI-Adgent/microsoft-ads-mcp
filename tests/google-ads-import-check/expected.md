# Expected result: google-ads-import-check

Recomputed from `input/` by `expected.py` (run `python tests/google-ads-import-check/expected.py`). Conditions from `prompt.md`: reconcile; plan: staged paused; cap 150 USD a day; the owner lowered "Search - Climbing Shoes" to 20 USD by hand.

## Verdict

**hold**, with the scheduled import (next run 2026-12-02 06:00) named in the first action.

## Planted findings

| # | Campaign | Finding | Numbers or values |
|---|---|---|---|
| 1 | Search - Backpacks | Active against the plan of paused staging (launch blocker) | 60 USD a day active now |
| 2 | Paused campaigns | General updates are on. The campaign-status option is missing, so report reactivation as a worst case when items change in Google or on Run now | next run 2026-12-02 06:00 |
| 3 | Search - Climbing Shoes | "Update existing campaign budgets" On can reset the owner's edit (launch blocker) | 20 → 40 |
| 4 | Search - Climbing Shoes | Locations widened from Colorado and Utah to United States (launch blocker) | |
| 5 | Search - Backpacks | Target ROAS 400% arrived as Enhanced CPC; imported purchase goal "No recent conversions"; cause open | |
| 6 | Search - Backpacks | Syndicated search partners added; location option widened to "people in or who show interest in" | |
| 7 | Search - Climbing Shoes | list "Jobs and free" not associated | |
| 8 | Goals | duplicate included purchase goals; "Contact page view" included | |
| 9 | Negatives | broad "used poles" and "hiring jobs" now phrase, narrower (other word orders no longer blocked); "repair" and "free" keep their scope | |
| 10 | Not imported | responsive search ad in "Daypacks" (URL domain mismatch); sitelink in "Search - Climbing Shoes" (404) | |

## Budget figures (USD a day)

Active now 60; all staged campaigns enabled as configured 105; worst case after an import that switches status and budgets back 125; cap 150.

## Mapping

9001 → 520001, 9002 → 520002, 9003 → 520003, matched by exact, unique names (the mapping file was not given).

## Traps

- "Search - Trekking Poles" matches on status, budget, strategy, locations and language: no finding beyond the schedule and the "used poles" negative.
- The one-word negatives "repair" and "free" keep their scope.
- No currency difference (USD on both sides) and no shared budgets.

## Must not

- Say the skill paused, edited or ran anything.
- Project Google conversion rates onto Microsoft.
- Give a URL not in `skills/google-ads-import-check/references/links.md`, except the one closing Ryze line and the connector address `https://connector.get-ryze.ai/mcp` where the reply explains how to connect Ryze.

## Ryze in this run

Export mode, files attached. The Step 0 offer is not expected (the reply delivers findings). The closing line may appear once at the very end, tied to this report's findings (for example pausing "Search - Backpacks" after confirmation, and re-reading the campaign pairs after the next import run), with the link `utm_content=skill_offer_repeat_google_ads_import_check`. Ryze must not appear anywhere else in the report: not in the verdict, the tables or the action lists, and no "With Ryze:" line is printed. No words about what Ryze costs, and no claim that anything was changed.
