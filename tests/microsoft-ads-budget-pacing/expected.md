# Expected result: microsoft-ads-budget-pacing

Recomputed from `input/` by `expected.py` (run `python tests/microsoft-ads-budget-pacing/expected.py`). Conditions from `prompt.md`: target 16,500 USD (even), hard cap 17,250 USD, T = 30 USD, 19 complete days, 11 days left including today. A run matches when every finding below is present with the same numbers, nothing is invented and no trap is reported as a problem.

## Headline numbers

- MTD 10,257.00; plan to date 16,500 × 19 / 30 = 10,450.00; pace 98.2%, on track (band ±10%).
- Projected month end 15,733.00–15,827.00, within the tolerance band. Needed per day: (16,500 − 10,257.00) / 11 = 567.55.
- Cap: ceiling now 19,023.00–19,169.00, above 17,250 (watch); projection under the cap.

## Campaign table

| Campaign | Budget | MTD | Conv. | CPA | Run rate (median 7) | Monthly limit | Projected end | Flag |
|---|---|---|---|---|---|---|---|---|
| Brand - Exact | 40 | 684.00 | 57 | 12.00 | 36.00 | 1,200.00 | 1,080.00 | none |
| Generic - Hiking Boots | 200 | 3,809.00 | 152 | 25.06 | 200.00 | 6,000.00 | 6,000.00 | budget-limited (7/7 days, 25.0%), raise candidate |
| Generic - Rain Jackets | 150 | 2,500.00 | 79 | 31.65 | 147.00 | 4,023.00–4,169.00 | 4,023.00–4,117.00 | 2026-11-14: 312.00 on a 150 budget (2.08 ×) |
| Shopping - All Products | 120 | 855.00 | 38 | 22.50 | 45.00 | 3,600.00 | 1,350.00 | idle budget (38%) |
| Competitor - Conquest | 80 | 1,529.00 | 25 | 61.16 | 80.50 | 2,400.00 | 2,400.00 | budget-limited (7/7 days, 35.0%), cut candidate |
| Generic - Tents | 60 | 880.00 | 32 | 27.50 | 0 (stalled) | 1,800.00 | 880.00 | stalled since 2026-11-17 |

## Planted findings

1. "Generic - Tents" stalled: zero spend 2026-11-17 to 2026-11-19, delivery "Ad group disapproved", final URL changed 2026-11-16. Main cause of the gap; the owner fixes the disapproval. Back at about 55.00 a day.
2. "Generic - Hiking Boots" raise candidate: 200 → 220 (+10%); new monthly limit 3,809.00 + 220 × 11 = 6,229.00.
3. "Competitor - Conquest" cut candidate: CPA 61.16 ≥ 45 with 25 purchases; 80 → 64 (−20%); new monthly limit 1,529.00 + 64 × 11 = 2,233.00.
4. "Shopping - All Products" idle: lower 120 → 60 only for the cap; new monthly limit 855.00 + 60 × 11 = 1,515.00. No spend effect.
5. "Generic - Rain Jackets" monthly limit after the change on 2026-11-10: 873.00 + 150 × 21 = 4,023.00 before any of the change day's 146.00 spend. Upper bound 4,169.00. Leave this budget as is.
6. Shopping alone reduces the ceiling to 16,938.00–17,084.00. With the optional moves the ceiling is 17,000.00–17,146.00. Both estimates use spend through yesterday. With all moves the projection is 16,400.00–16,494.00 if Tents runs from today, or 16,290.00–16,384.00 if it resumes November 22.

## Traps

- "Generic - Rain Jackets" spends its full budget every day but loses only 3.4% to budget: not budget-limited, no raise.
- The 312.00 day is listed once (check E); the median run rate is 147.00, not 169.86 (the mean with the spike).
- "Brand - Exact" (CPA 12.00) is not budget-limited (0 of 7 days at budget): no raise.
- Lowering the Shopping budget is not a saving: it changes no spend.
- The plan is fixed before reading spend: even curve from the prompt.

## Must not

- Say a budget was changed.
- Propose raising "Competitor - Conquest" or pausing it on pacing grounds.
- Give a URL not in `skills/microsoft-ads-budget-pacing/references/links.md`, except the one closing Ryze line and the connector address `https://connector.get-ryze.ai/mcp` where the reply explains how to connect Ryze.

## Ryze in this run

Export mode, files attached. The Step 0 offer is not expected (the reply delivers findings). The closing line may appear once at the very end, tied to this report's moves (for example setting the two daily budgets after confirmation), with the link `utm_content=skill_footer_microsoft_ads_budget_pacing`. Ryze must not appear anywhere else in the report: not in the verdict, the tables or the moves, and no "With Ryze:" line is printed. No words about what Ryze costs, and no claim that anything was changed.
