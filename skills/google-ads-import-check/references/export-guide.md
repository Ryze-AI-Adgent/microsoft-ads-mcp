# Google Ads to Microsoft Ads (Bing Ads) import check: export guide

Send the user only the files the job needs. Plan: files 1, 2 and 6. Reconcile: all six.

## Google Ads (source)

1. **Campaigns.** In Google Ads, open Campaigns, set the columns below, then download the table ([Google Ads downloads](https://support.google.com/google-ads/answer/2404176)). Columns: Campaign, Campaign ID, Campaign type, Campaign status, Budget, Budget name (shared budget), Currency code, Bid strategy type, Target ROAS or Target CPA, Networks, Locations, Location options, Languages.
2. **Negatives.** Campaign and ad group negative keywords with match type, plus each negative keyword list from the Shared library with its keywords and the campaigns it is applied to.

## Microsoft Advertising (destination, after the import)

3. **Campaigns.** Campaigns table: Campaign name, Campaign ID, Campaign type, Campaign status, Budget, Shared budget, Currency code, Bid strategy type, Target ROAS or CPA, Locations, Location targeting option, Language, Ad distribution (networks).
4. **Negatives.** Campaign and ad group negative keywords with match type, and each negative keyword list with the campaigns it is associated with.
5. **Import schedule and history.** Import > Import schedule & history ([Microsoft's page](https://learn.microsoft.com/en-us/advertising/msa-help/hlp_ba_conc_importschedulehistory)): the Scheduled imports row (schedule, next run, and the options Update existing campaign budgets, Update bids, Update bid strategies, Updates to existing items, Delete items removed from Google Ads) and the last Logs row (date, summary, errors). Download the error file from the Action column. A screenshot is fine.
6. **Conversion goals.** Goal name, type, status, "Include in conversions", scope, UET tag ID.

Column names can differ slightly from these. Map them by meaning. Remove nothing: these files hold no personal data.
