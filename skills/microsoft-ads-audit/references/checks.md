# Microsoft Ads (Bing Ads) audit: checks and their sources

Use these checks for the report. Give manual steps for each fix. For connected changes, follow the approval rule in `SKILL.md`.

| # | Check | Fires when | Type of rule | Source |
|---|---|---|---|---|
| A1 | Verified primary goal | status "Recording conversions", included in conversions, scope covers the campaign, counts the real event | rule of thumb | a tag status alone does not prove a business event is counted (Microsoft conversion tracking: https://help.ads.microsoft.com/apex/index/3/en-ca/56710) |
| A2 | Duplicate primary goals | two included goals for the same event | rule of thumb | both feed "Conversions", so the event counts twice once both record |
| A3 | Micro-conversion | a page-view or destination-URL goal included next to the real result; a campaign whose conversions come only from it | rule of thumb | its conversions are visits, not leads or sales |
| A4 | Goal not recording | "Unverified", "Tag inactive" or "No recent conversions" on a goal the business relies on | rule of thumb | zero conversions may be a tracking problem, not waste |
| B1 | Review | zero conversions, spend / T from 1 to under 3 | rule of thumb | Poisson: at 1 expected, zero by chance about 37% |
| B2 | Pause candidate | zero conversions, spend / T at least 3 | rule of thumb | Poisson: at 3 expected, zero by chance about 5% |
| B3 | High CPA | CPA at least 1.5 × T with at least 10 conversions; at least 2 × T is "cut or rebuild" | rule of thumb | fewer than 10 conversions swing too much to judge |
| B4 | Low ROAS | ROAS at most (2/3) × R with at least 10 conversions; at most 0.5 × R is "cut or rebuild" | rule of thumb | as B3, on revenue |
| B5 | Below half the baseline | conversion rate under half the baseline and at least 12 expected conversions at the baseline rate | rule of thumb | Poisson: chance by luck under 5% |
| C1 | Growth test | verified goal, at least 20 conversions, CPA at most T or ROAS at least R, impression share lost to budget at least 10% | rule of thumb | first step at most 10%, then at most 20% per step |
| D1 | Partner segment | partner CPA at least 1.5 × the other segment's CPA, or ROAS at most (2/3) of it, both segments with at least 10 conversions | rule of thumb | "Microsoft sites and select traffic" can include partner traffic, so it is never "pure Bing" |

**Money at stake.** Pause candidates: full spend. CPA rows: max(0, spend − conversions × T). ROAS rows: max(0, spend − revenue / R). One amount per campaign. Partner findings, "review" rows and "measurement to check" rows are listed with their spend, never added.

**Worked example (the sample exports in `examples/data/audit/`).** Gross margin 52%, other variable costs 27%: contribution margin 25%, R = 4; average order value 120 USD, so T = 120 × 0.25 = 30 USD. "Generic - Tents": 3,000 USD spend, 40 conversions, 4,400 USD revenue, ROAS 1.47, at most 0.5 × 4 = 2, so "cut or rebuild"; money at stake 3,000 − 4,400 / 4 = 1,900 USD. The full run is in `examples/real-run.md`.
