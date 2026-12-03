# Microsoft Ads (Bing Ads) bid strategy check: checks and their sources

Use these checks for the report. Give manual steps for each proposal. For connected changes, follow the approval rule in `SKILL.md`.

Source for every "documented" row: Microsoft Advertising API guide "Budget and Bid Strategies", https://learn.microsoft.com/en-us/advertising/guides/budget-bid-strategies. Conversion tracking: https://help.ads.microsoft.com/apex/index/3/en-ca/56710.

| # | Check | Fires when | Type of rule | Note |
|---|---|---|---|---|
| S1 | Not enough conversions | Target CPA, Target ROAS or Maximize conversions with fewer than 30 conversions in 30 days | documented | below 30 in any 30-day period the strategy stops optimizing bids; regularly: a different strategy is recommended |
| S2 | Target ROAS without revenue | Target ROAS with zero revenue in 30 days | documented | revenue tracking and non-zero revenue over 30 days are required |
| S3 | Target far below actual | Target CPA under 0.7 × 30-day CPA (Target ROAS above 1.3 × 30-day ROAS) and at least 20% lost to rank | rule of thumb | move to the lower of T and the 30-day CPA; more than 50% away: two equal steps |
| S4 | Target looser than the business | Target CPA above T (Target ROAS below R) | rule of thumb | money above target: max(0, spend − conversions × T); steps of at most 20% toward T |
| S5 | Maximum CPC binding | average CPC at least 90% of the limit and at least 20% lost to rank | rule of thumb | raise by at most 20% only if CPA is at or under T |
| S6 | Budget-bound | conversion-based strategy with at least 10% lost to budget | Rule of thumb. Budget applies across strategies. | a budget question: `microsoft-ads-budget-pacing` |
| S7 | Changed inside the window | strategy type or target changed inside the 30 days | rule of thumb on a documented fact (30-day average targets) | judge 30 days plus the lag after the change |
| S8 | Ready for a Target CPA test | Enhanced CPC or Manual CPC, at least 30 conversions, CPA at or under T, recording goal, no change in the window | rule of thumb | test Maximize Conversions with Target CPA at the campaign's own 30-day CPA |
| S9 | Buys clicks, not sales | Maximize clicks on a conversion campaign with at least 30 conversions | rule of thumb | test Maximize Conversions, with a Target CPA only if the observed CPA fits the business target |

Conversion-based strategies also need a UET tag and a conversion goal (documented). A goal that is not recording, counts a page view or counts one sale twice is a measurement problem: `microsoft-ads-audit`, check A.

**Worked example (the sample exports in `examples/data/bid-strategy/`).** "Generic - Rain Jackets": Target CPA 15.00 USD; 30-day CPA 1,260.00 / 40 = 31.50 USD; 15.00 < 0.7 × 31.50 = 22.05 and 48% lost to rank, so S3 fires. Proposed target: the lower of T = 30 and 31.50, so 30.00 USD; that is 100% above 15.00, so two steps: 22.50 USD now, 30.00 USD at the re-check. The full run is in `examples/real-run-bid-strategy.md`.
