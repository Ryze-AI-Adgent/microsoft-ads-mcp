# Microsoft Ads (Bing Ads) bid strategy check: export guide

Menu paths follow Microsoft's Report Builder guide (https://learn.microsoft.com/en-us/advertising/msa-help/hlp_ba_proc_createreport). If the user's screen differs, describe the table they need.

## How to export (send this to the user)

1. **Campaign results (file 1).** Reporting > Templates > Campaign. Set 30 complete days ending at least one conversion lag before today. Columns: Campaign name, Campaign ID, Impressions, Clicks, Spend, Avg. CPC, Conversions, Revenue, Impression share lost to budget (%), Impression share lost to rank (%). Download as XLSX, or the CSV inside the downloaded archive.
2. **Campaign settings (file 2).** Campaigns page, all campaigns, with the bid strategy columns shown (column names not checked by this skill), download: Campaign name, Campaign ID, Campaign type, Campaign status, Budget, Bid strategy type, Target CPA, Target ROAS, maximum CPC, conversion goals used.
3. **Conversion goals (file 3).** Conversion goals page, download: Goal name, Goal type, Status, Include in conversions, Scope, Revenue.
4. **Changes (file 4).** The Change history page, last 60 days, filtered to bid strategy and target changes (menu location not checked by this skill): Date, Campaign name, Attribute, Old value, New value. If the user cannot export it, ask which campaigns changed strategy or target in the last 60 days, and when.

Column names can differ slightly. Map them by meaning.

## Sanity checks

- One currency per report. Target ROAS can appear as a percent (400) or a ratio (4): say which one you read.
- Conversions and revenue in file 1 are those included in the "Conversions" column; goals excluded from it do not feed the strategy.
- A campaign in file 2 with no row in file 1 spent nothing in the window: say so, do not drop it.
