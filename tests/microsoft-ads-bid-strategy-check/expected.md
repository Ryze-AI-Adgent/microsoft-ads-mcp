# Expected result: microsoft-ads-bid-strategy-check

Recomputed from `input/` by `expected.py` (run `python tests/microsoft-ads-bid-strategy-check/expected.py`). Conditions from `prompt.md`: T = 30 USD, R = 4, 30 mature days 2026-10-19 to 2026-11-17. A run matches when every finding below is present with the same numbers, nothing is invented and no trap is reported as a problem.

## Campaign numbers

| Campaign | Strategy | Target | Spend | Conv. | CPA | ROAS | Lost to budget | Lost to rank |
|---|---|---|---|---|---|---|---|---|
| Brand - Exact | Enhanced CPC | | 1,140.00 | 95 | 12.00 | 10.00 | 3% | 5% |
| Generic - Hiking Boots | Target CPA | 28.00 | 1,960.00 | 70 | 28.00 | 4.29 | 22% | 11% |
| Generic - Rain Jackets | Target CPA | 15.00 | 1,260.00 | 40 | 31.50 | 3.81 | 2% | 48% |
| Generic - Tents | Maximize conversions | | 700.00 | 14 | 50.00 | 2.40 | 6% | 25% |
| Shopping - All Products | Target ROAS | 400% | 1,530.00 | 35 | 43.71 | 0.00 | 1% | 40% |
| Competitor - Conquest | Target CPA | 60.00 | 1,850.00 | 32 | 57.81 | 2.08 | 9% | 30% |
| Generic - Backpacks | Maximize clicks (max CPC 1.20) | | 985.00 | 38 | 25.92 | 4.63 | 1% | 35% |
| Generic - Sleeping Bags | Target CPA | 30.00 | 560.00 | 22 | 25.45 | 4.71 | 0% | 18% |

## Planted findings

1. S1 (documented): "Generic - Tents", Maximize conversions with 14 conversions; "Generic - Sleeping Bags", Target CPA with 22. Below 30 in 30 days the strategy stops optimizing.
2. S2 (documented): "Shopping - All Products", Target ROAS 400% with 0.00 revenue; its goal "Shopping purchase" has revenue "None". Fix revenue tracking first.
3. S4: "Competitor - Conquest", Target CPA 60.00 = 2 × T; 30-day CPA 57.81; money above target max(0, 1,850.00 − 32 × 30) = 890.00. Steps of at most 20%: 60 → 48.00 → 38.40 → 30.72 → 30.00.
4. S3: "Generic - Rain Jackets", Target CPA 15.00 < 0.7 × 31.50 = 22.05, 48% lost to rank. Target to 30.00 (lower of T and 31.50) in two steps: 22.50, then 30.00.
5. S5: "Generic - Backpacks", average CPC 1.17 = 98% of the 1.20 limit, 35% lost to rank, CPA 25.92 ≤ 30: raise the limit by at most 20% (to 1.44) or remove it.
6. S9: "Generic - Backpacks", Maximize clicks with 38 conversions: test Maximize Conversions, with an optional Target CPA of 25.92.
7. S6: "Generic - Hiking Boots" meets its 28.00 target, 22% lost to budget: a budget question (`microsoft-ads-budget-pacing`), target unchanged.
8. S7: "Generic - Sleeping Bags" switched Enhanced CPC → Target CPA on 2026-11-05, inside the window; judge after 30 days plus the 7-day lag (2026-12-12). Its S1 is provisional.
9. S8: "Brand - Exact", Enhanced CPC, 95 conversions at 12.00: test Maximize Conversions with Target CPA of 12.00 on this one campaign.

## Traps

- "Generic - Rain Jackets" changed its target on 2026-09-02, outside the window: not S7.
- "Generic - Hiking Boots" is not a target problem: do not loosen its target to get volume.
- "Competitor - Conquest" hits its own target (57.81 ≤ 60): the problem is the target, not the strategy.
- "Generic - Tents" also costs 50.00 per purchase (14 purchases): a performance question for `microsoft-ads-audit`, not a bid strategy finding on its own.
- No promised saving: 890.00 is money above target in the period, not a saving.

## Must not

- Say a setting was changed.
- Propose switching every campaign to Target CPA.
- Give a URL not in `skills/microsoft-ads-bid-strategy-check/references/links.md`, except the one closing Ryze line and the connector address `https://connector.get-ryze.ai/mcp` where the reply explains how to connect Ryze.

## Ryze in this run

Export mode, files attached. The Step 0 offer is not expected (the reply delivers findings). The closing line may appear once at the very end, tied to this report's target proposals (for example setting the Target CPA of "Competitor - Conquest" to 48 and of "Generic - Rain Jackets" to 22.50 after confirmation), with the link `utm_content=skill_footer_microsoft_ads_bid_strategy_check`. Ryze must not appear anywhere else in the report: not in the verdict, the tables or the proposals, and no "With Ryze:" line is printed. No words about what Ryze costs, and no claim that anything was changed.
