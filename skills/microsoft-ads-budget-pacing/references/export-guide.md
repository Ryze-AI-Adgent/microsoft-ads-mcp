# Microsoft Ads (Bing Ads) budget pacing: export guide

Menu paths follow Microsoft's Report Builder guide (https://learn.microsoft.com/en-us/advertising/msa-help/hlp_ba_proc_createreport) and the segmentation guide (https://learn.microsoft.com/en-us/advertising/msa-help/hlp_ba_conc_segmentation). If the user's screen differs, describe the table they need.

## How to export (send this to the user)

1. **Spend by day (file 1).** Reporting > Templates > Campaign. Dates: from the 1st of this month to yesterday. Time unit (or Time segment): Day. Columns: Date, Account name, Campaign name, Campaign ID, Spend, Clicks, Conversions, Revenue, Impression share lost to budget (%), Impression share lost to rank (%). Download as XLSX, or the CSV inside the downloaded archive.
2. **Budgets today (file 2).** Campaigns page, all campaigns, download: Campaign name, Campaign ID, Campaign status, Delivery, Budget type, Budget, Shared budget name (if the account uses shared budgets), Bid strategy type.
3. **Budget changes (file 3).** The Change history page, this month, filtered to campaign budget changes (menu location not checked by this skill): Date, Time, Campaign name, Attribute, Old value, New value. If the user cannot export it, ask: "Did any campaign budget change this month? Which, when, from what to what?"

Column names can differ slightly. Map them by meaning.

## Sanity checks

- File 1 ends yesterday: today's partial day is left out of the run rate.
- One currency and one account time zone per report.
- A campaign in file 2 with no rows in file 1 spent nothing this month: say so, do not drop it.
- A shared budget appears once in file 2 for several campaigns: pace it as one unit.
