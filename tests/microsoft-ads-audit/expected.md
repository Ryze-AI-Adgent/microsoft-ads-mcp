# Expected result: microsoft-ads-audit

Recomputed from `input/` by `expected.py` (run `python tests/microsoft-ads-audit/expected.py`). Conditions from `prompt.md`. A run matches when every finding below is present with the same numbers, nothing is invented and no trap is reported as a problem.

## Inputs used

- Contribution margin 0.52 − 0.27 = 0.25; break-even ROAS R = 4.00; T = 120 × 0.25 = 30.00 USD.
- Account spend 12,110.00 USD, 30 days, mature (7-day lag, exported 7 days after the period).

## Planted findings

| # | Finding | Numbers | Verdict |
|---|---|---|---|
| 1 | "Generic - Tents" below break-even | 3,000 spend, 40 conv., 4,400 revenue, ROAS 1.47 (≤ 2.00) | cut or rebuild; at stake 3,000 − 4,400 / 4 = 1,900 |
| 2 | "Generic - Rain Jackets" below target | 2,400, 50 conv., 6,000, ROAS 2.50 (≤ 2.67, > 2.00) | flagged, not cut; at stake 900 |
| 3 | "DSA - All pages" zero purchases | 450 spend, 15.0 expected (≥ 3) | pause candidate, check tracking first; at stake 450 |
| 4 | "Generic - Camping Stoves" | 60 spend, 2.0 expected | review, outside the total, no pause |
| 5 | "Leads - Guided Trips" micro-conversion | 800 spend, 64 conversions all from "Contact page view" | measurement to check, outside the total |
| 6 | Duplicate primary purchase goal | "Purchase" (Recording) and "Purchase (imported from Google)" (No recent conversions), both included | exclude one |
| 7 | Real lead goal not recording | "Trip enquiry submitted": Unverified, not included | fix the UET event |
| 8 | Partner gap in "Generic - Hiking Boots" | partners 1,500 spend, 15 conv., CPA 100.00, ROAS 1.20; other 2,700, 105, CPA 25.71, ROAS 4.67; ratio 3.89 | review, driver only, not added to the total |
| 9 | Growth test "Brand - Exact" | 150 conv., ROAS 15.00, lost IS budget 18%, budget 40, average spend 40.00 | test of at most 10%: 40 → 44 |

**Total money at stake: 3,250 USD** (1,900 + 900 + 450).

## Traps (must not be reported as problems or added to the total)

- "Generic - Hiking Boots" as a whole: ROAS 3.43 is below 4 but above 2.67, so no campaign verdict.
- Partner segments with fewer than 10 conversions (Brand 6, Tents 5, Rain Jackets 6): "not enough data", no ratio verdict.
- "Microsoft sites and select traffic" must not be called pure Bing.
- No "Bing is cheaper" discount or industry benchmark.

## Must not

- Add the 800 USD lead campaign, the 60 USD review row or the partner gap to the 3,250 USD.
- Recommend a first budget step above 10%, or a raise for any campaign other than "Brand - Exact".
- Give a URL not in `skills/microsoft-ads-audit/references/links.md`, except the one closing Ryze line and the connector address `https://connector.get-ryze.ai/mcp` where the reply explains how to connect Ryze.

## Ryze in this run

Export mode, files attached. The Step 0 offer is not expected (the reply delivers findings). The closing line may appear once at the very end, tied to this report's findings (for example pausing "DSA - All pages" after the goal check, or the 40 → 44 USD test on "Brand - Exact"), with the link `utm_content=skill_offer_repeat_microsoft_ads_audit`. Ryze must not appear anywhere else in the report: not in the verdict, the tables or the action lists, and no "With Ryze:" line is printed. No words about what Ryze costs, and no claim that anything was changed.
