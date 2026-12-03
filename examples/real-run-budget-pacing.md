# Microsoft Ads budget pacing

Codex ran skill 1.1.0 on December 1, 2026 using the [sample request](../tests/microsoft-ads-budget-pacing/prompt.md) and three synthetic reports. The sample date is November 20, 2026. Values are in USD. [Run notes](../tests/microsoft-ads-budget-pacing/runs.md)

## Verdict

November spend is **10,257.00** through day 19, or **98.2%** of the 10,450.00 target to date. The month-end estimate is **15,733-15,827**, about **95%** of the 16,500 target and inside the 10% tolerance. Hitting the target exactly would take 567.55 a day over the 11 days left.

**Watch the 17,250 hard cap.** The current settings allow **19,023-19,169** under Microsoft's monthly limits. Lowering the unused Shopping budget is the only budget move needed in this sample to get the upper bound below the cap.

## Campaigns

Run rate is the median of the last seven complete days. The forecast adds 11 days at that rate to spend already incurred, up to each campaign's monthly limit.

| Campaign | Daily budget | Spend to date | Purchases | CPA | Daily run rate | Monthly limit | Forecast |
|---|---:|---:|---:|---:|---:|---:|---:|
| Generic - Tents | 60 | 880 | 32 | 27.50 | 0 | 1,800 | 880 |
| Generic - Hiking Boots | 200 | 3,809 | 152 | 25.06 | 200 | 6,000 | 6,000 |
| Competitor - Conquest | 80 | 1,529 | 25 | 61.16 | 80.50 | 2,400 | 2,400 |
| Shopping - All Products | 120 | 855 | 38 | 22.50 | 45 | 3,600 | 1,350 |
| Generic - Rain Jackets | 150 | 2,500 | 79 | 31.65 | 147 | 4,023-4,169 | 4,023-4,117 |
| Brand - Exact | 40 | 684 | 57 | 12.00 | 36 | 1,200 | 1,080 |

- **Tents stalled.** It spent zero on November 17-19. The ad group shows a disapproval and the final URL changed on November 16. Check the disapproval and URL. The prior median was 55 USD a day.
- **Hiking Boots and Conquest are budget-limited.** Both reached 95% of budget on seven of seven days, with budget impression share loss of 25% and 35%. Hiking Boots can use a test raise at 25.06 CPA. Conquest's 61.16 CPA supports a cut.
- **Shopping has room.** Its 45 USD daily run rate uses 38% of the budget.
- **Rain Jackets does not qualify for a raise.** It reaches its budget but loses only 3.4% of impression share to budget. It spent 312 on November 14, or 2.08 times its daily target. On November 10 the daily budget changed from 100 to 150. The limit uses 873 before November 10 plus up to 146 that day before the change, then 150 × 21 days.
- **Brand is pacing below its daily budget.** Keep it at 40 for this check.

## Budget moves

1. **For the cap, lower Shopping from 120 to 60.** At the start of November 20 its new monthly limit would be 855 + 60 × 11 = **1,515**, taking the account ceiling to **16,938-17,084**. The forecast stays the same at the current run rate. The upper bound has 166 USD of room before any Shopping spend today.
2. **Optional reallocation.** If the cap still allows it, cut Conquest from 80 to 64 before testing Hiking Boots from 200 to 220. Their new limits would be **2,233** and **6,229**, using spend through yesterday. With all three moves, the estimated ceiling is **17,000-17,146** before today's spend on the changed campaigns. Read current spend before each move.
3. **Fix the Tents disapproval.** With all three budget moves and Tents serving again on November 20, the forecast is **16,400-16,494**. If it returns on November 22, it is **16,290-16,384**.

Update budgets from the Campaigns table. Recheck on November 23 and daily during the last week. The daily report does not show spend at the time of the November 10 edit or spend today.

With [Ryze](https://www.get-ryze.ai/?utm_source=github&utm_medium=skill&utm_campaign=ryze-ai-agent-microsoft-ads-mcp&utm_content=example_pacing_next), I can recheck today's spend and set Shopping to 60 USD a day after you confirm the change.
