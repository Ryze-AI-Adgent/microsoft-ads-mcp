# Microsoft Ads bid strategy check

Codex ran skill 1.1.0 on December 1, 2026 using the [sample request](../tests/microsoft-ads-bid-strategy-check/prompt.md) and four synthetic reports. Values are in USD. [Run notes](../tests/microsoft-ads-bid-strategy-check/runs.md)

## Verdict

Fix revenue tracking for **Shopping - All Products** first. **Generic - Tents** fell below the 30-conversion requirement. **Generic - Sleeping Bags** also fell below it in the combined report, but its mid-window strategy change makes the result provisional. Two CPA targets need review. Conquest spent **890 USD above the amount needed at your 30 USD target** for its 32 purchases.

The window is October 19 through November 17, ending seven days before export. The business targets are **30 USD CPA** and **400% break-even ROAS**.

| Campaign | Strategy | Target | Max CPC | Spend | Purchases | CPA | ROAS | Lost to budget / rank |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Shopping - All Products | Target ROAS | 400% | - | 1,530 | 35 | 43.71 | 0.00 | 1% / 40% |
| Generic - Tents | Maximize Conversions | - | - | 700 | 14 | 50.00 | 2.40 | 6% / 25% |
| Generic - Sleeping Bags | Target CPA | 30 | - | 560 | 22 | 25.45 | 4.71 | 0% / 18% |
| Competitor - Conquest | Target CPA | 60 | - | 1,850 | 32 | 57.81 | 2.08 | 9% / 30% |
| Generic - Rain Jackets | Target CPA | 15 | - | 1,260 | 40 | 31.50 | 3.81 | 2% / 48% |
| Generic - Backpacks | Maximize Clicks | - | 1.20 | 985 | 38 | 25.92 | 4.63 | 1% / 35% |
| Generic - Hiking Boots | Target CPA | 28 | - | 1,960 | 70 | 28.00 | 4.29 | 22% / 11% |
| Brand - Exact | Enhanced CPC | - | - | 1,140 | 95 | 12.00 | 10.00 | 3% / 5% |

## Findings and proposals

- **Shopping, S2.** Its goal records conversions but has revenue set to None. Check the UET revenue value and currency before changing the target.
- **Tents, S1.** Maximize Conversions had 14 purchases, below Microsoft's 30-in-30-days threshold. Check tracking and consider combining groups with the same goal or using a strategy that needs less conversion data.
- **Sleeping Bags, S7 and provisional S1.** The switch from Enhanced CPC to Target CPA happened November 5. The 22 purchases cover both settings. Wait until December 12 to review 30 complete post-change days with the seven-day lag.
- **Conquest, S4.** It is below its own 60 USD target but above the business target. The gap is 1,850 − 32 × 30 = 890 USD. Test **60 → 48** first. If volume and CPA support the next steps, move to 38.40, 30.72, then 30.00.
- **Rain Jackets, S3.** Its 15 USD target is below 70% of its 31.50 CPA (22.05), with 48% lost to rank. The target may be limiting bids. Test **15 → 22.50**, then 30 if the first step supports it. The September 2 change sits outside this window.
- **Backpacks, S5 and S9.** Average CPC of 1.17 is about 98% of its 1.20 maximum, and lost impression share to rank is 35%. At 25.92 CPA, test a 1.44 ceiling or a switch to Maximize Conversions, one change at a time. If you test the conversion strategy with a target, start at 25.92.
- **Hiking Boots, S6.** It hits its 28 CPA target and loses 22% of impression share to budget. Review budget pacing before changing the target.
- **Brand, S8.** It recorded 95 purchases at 12 CPA using a recording account goal. Test Maximize Conversions with a 12 USD Target CPA on this campaign alone.

Use Campaign settings for bid changes and Conversion goals for revenue tracking. Compare 30 complete days after each change once conversions mature. The exports lack auction detail, post-change splits for Sleeping Bags, and a live UET firing test.

With [Ryze](https://www.get-ryze.ai/?utm_source=github&utm_medium=skill&utm_campaign=ryze-ai-agent-microsoft-ads-mcp&utm_content=example_bidding_next), I can check the available target fields and update Conquest from 60 to 48 USD after you confirm and the connector can preserve its current strategy.
