# Microsoft Ads (Bing Ads) search terms cleanup: export guide

Menu paths follow Microsoft's Report Builder guide (https://learn.microsoft.com/en-us/advertising/msa-help/hlp_ba_proc_createreport). If the user's screen differs, describe the table they need.

## How to export (send this to the user)

1. **Search term report.** Reporting > Templates > Search term (filter to Search campaigns). Set 30 complete days ending at least one conversion lag before today. Columns: Account name, Campaign name, Ad group, Search term, Keyword, Delivered match type, Impressions, Clicks, Spend, Conversions, Revenue. Download as XLSX, or the CSV inside the downloaded archive.
2. **Campaign totals.** Reporting > Templates > Campaign, same dates: Campaign name, Campaign ID, Campaign type, Campaign status, Spend, Conversions, Revenue.
3. **Keywords.** Reporting > Templates > Keyword, or the Keywords page downloaded: Campaign, Ad group, Keyword, Match type, Status. Reports leave out keywords with zero impressions (Microsoft's documented behaviour), so the Keywords page download is more complete.
4. **Negative keyword inventory.** Campaign and ad group negative keywords with match type, and each negative keyword list with its keywords and the campaigns it is associated with (shared library; menu name not checked). The Negative keyword conflicts report template lists negatives that block keywords and is a useful extra.

Column names can differ slightly. Map them by meaning.

## Sanity checks

- Same dates and one currency in every file.
- Search term spend is at most the campaign spend; the gap is hidden spend.
- Delivered match type tells how the keyword matched; it does not change how a negative would match.
