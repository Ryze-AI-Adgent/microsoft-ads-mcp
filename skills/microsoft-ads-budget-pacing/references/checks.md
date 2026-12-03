# Microsoft Ads (Bing Ads) budget pacing: checks and their sources

Use these checks for the report. Give manual steps for each move. For connected changes, follow the approval rule in `SKILL.md`.

| # | Check | Fires when | Type of rule | Source |
|---|---|---|---|---|
| A1 | Account pace | MTD / plan to date outside ±10% (or the user's band) | rule of thumb | band default from the budget-pacing-monitor idea (aaron-he-zhu, Apache-2.0, see `NOTICE`) |
| B1 | Projection | MTD + median spend of the last 7 complete days × days left, capped at the monthly limit | rule of thumb | the median keeps one spike from driving it |
| C1 | Budget-limited | at least 95% of that day's budget on at least 5 of the last 7 complete days and on average at least 10% impression share lost to budget | rule of thumb | spending the budget without losing share to it means more budget buys nothing |
| C2 | Raise candidate | C1 and cost per conversion at most T (or ROAS at least R) | rule of thumb | first step at most +10%, then at most +20% per step |
| C3 | Cut candidate | C1 and cost per conversion at least 1.5 × T (or ROAS at most (2/3) × R) with at least 10 conversions | rule of thumb | one step of −20%; fewer than 10 conversions swing too much to judge |
| D1 | Idle budget | median spend of the last 7 complete days under 50% of the daily budget | rule of thumb | lower only for a hard cap, to about run rate + 30% |
| D2 | Stalled | zero spend on the last 2 or more complete days of an Active campaign | rule of thumb | read the delivery column and change history for the cause |
| E1 | Monthly limit | daily budget × days in the month; after a change after the 1st: MTD + new daily budget × days left including that day | Microsoft's documented rule | Budget and Bid Strategies guide: https://learn.microsoft.com/en-us/advertising/guides/budget-bid-strategies |
| E2 | Spend above 2 × budget | one day's spend above twice that day's budget | Documented guidance | See the Campaign reference for typical overspend. |
| F1 | Hard cap ceiling | Sum of documented monthly limits above the cap | Documented limits | Use each limit once. Use the high end of a bounded estimate for a mid-month change. |

**Shared budgets.** The guide documents shared budgets but not their monthly limit. Pace a shared budget as one unit and mark its ceiling unverified if you cannot obtain it.

**Example.** Rain Jackets moved from 100 USD to 150 USD on November 10. Before November 10 it spent 873.00 USD. The monthly limit is 873.00 plus any spend before the edit that day, plus 150 × 21. The full day's spend was 146.00 USD. The limit is therefore between 4,023.00 and 4,169.00 USD. See `examples/real-run-budget-pacing.md`.
