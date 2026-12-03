# Microsoft Ads (Bing Ads) audit: export guide

How to give the user the export instructions, and which columns each file needs. Menu paths follow Microsoft's Report Builder guide (https://learn.microsoft.com/en-us/advertising/msa-help/hlp_ba_proc_createreport) and segmentation guide (https://learn.microsoft.com/en-us/advertising/msa-help/hlp_ba_conc_segmentation). If the user's screen differs, describe the table they need.

## How to export (send this to the user)

1. In Microsoft Advertising, open **Reporting > Home** and select **Create report**, or pick a ready-made report under **Reporting > Templates** (for example the Campaign report).
2. Add the breakdowns and metrics below with **+** next to Breakdown or Metrics.
3. Set the date range (top right): 30 complete days ending at least one conversion lag before today, in the account time zone.
4. Save the report so the next export is one click, then download it as XLSX, or as CSV from the downloaded archive.
5. Network and goal splits: on the Campaigns page use **Segment > Network** or **Segment > Conversions**, then download the segmented table.

Reports leave out campaigns, ad groups and keywords with zero impressions (Microsoft's documented behaviour, Report Builder guide), so ask for the settings of paused or zero-impression campaigns separately if they matter.

Column names in the file can differ slightly from the names on screen. Map them by meaning.

## Columns

| Column | File |
|---|---|
| Account name, Campaign name, Campaign ID | 1, 2, 4 |
| Campaign type, Campaign status, Currency code | 1 |
| Budget (daily), Bid strategy type | 1 |
| Impressions, Clicks, Spend | 1, 2 |
| Conversions, Revenue | 1, 2, 4 |
| All conversions | 1 |
| Impression share lost to budget (%) | 1 |
| Network | 2 |
| Goal | 4 |

File 3 is the **Conversion goals** table in Microsoft Advertising (menu name not checked): goal name, goal ID, goal type, status, "Include in conversions", scope, UET tag ID, count (all or unique), conversion window, revenue setting. A screenshot is fine.

## Sanity checks before the analysis

- All files cover the same dates and one currency.
- Network rows of a campaign add up to its campaign total. If not, keep that campaign out of check D and say why.
- "Conversions" counts only goals included in conversions; "All conversions" counts every goal. A large gap means goals left out of conversions record events.
- Never add conversions from different goals as if they were the same result.
