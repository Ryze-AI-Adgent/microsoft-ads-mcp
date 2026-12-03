# Google Ads to Microsoft Ads (Bing Ads) import: documented rules behind each check

Read on 2026-11-30 from Microsoft Advertising Help: the import workflow (https://learn.microsoft.com/en-us/advertising/msa-help/hlp_ba_proc_importcampaign), what gets imported (https://learn.microsoft.com/en-us/advertising/msa-help/hlp_ba_conc_importwhatinfo) and import schedule and history (https://learn.microsoft.com/en-us/advertising/msa-help/hlp_ba_conc_importschedulehistory). Microsoft changes these pages; if the user's screen differs, trust the screen and say so.

| # | Topic | What Microsoft documents | What the skill checks |
|---|---|---|---|
| 1 | Paths | Import > Import from Google Ads > Customize > Advanced import; results and schedules under Import > Import schedule & history | the owner used Advanced import for a pilot and can see the schedule |
| 2 | Paused ad groups | with all ad groups of a campaign selected but "Show paused ad groups" off, only active ad groups are imported | paused ad groups the owner expected are present |
| 3 | Minimum bids and budgets | bids and budgets below Microsoft's minimums are raised by default; with the opt-out, campaigns below the minimums are not imported | destination budget against source and against the cap |
| 4 | Currency | a currency mismatch is converted or left to the owner (opt out); an account's currency cannot be changed | same currency, or the conversion shown |
| 5 | Bid strategies | unsupported strategies fall back (Audience campaigns to manual CPC, other campaigns to enhanced CPC); without a Microsoft conversion goal, a strategy that needs one is switched to one that does not | Google strategy against Microsoft strategy, and the cause |
| 6 | Conversion goals | only tag-based, destination-URL goals created in Google Ads are imported (pilot feature, not in every account); imported online goals need the UET tag on the site; goals with a name already used in Microsoft are not imported | every bidding goal records; no duplicate included goals |
| 7 | Negative keywords | Microsoft does not use broad match negatives; Google broad negatives become phrase negatives; negative keyword lists are imported and merged, lists with the same name are updated | multi-word broad negatives now block less; list contents and attachments |
| 8 | Targeting | location and time targeting differ between the platforms and need a review after import | lost or widened locations, location option, languages |
| 9 | Scheduled imports | Campaign status changes can be imported when both general updates and campaign status updates are on. "Update bids", "Update bid strategies" and "Update existing campaign budgets" let the schedule overwrite those values; a scheduled run fetches only items that changed in Google since the last import, and unchanged items are re-imported only with Run now; schedules exist at account and manager account level; deleting a schedule unlinks the campaigns | next run date, which options can overwrite the owner's edits, and that the overwrite needs a change in Google or Run now (worst case) |
| 10 | Counts | the import's update count can be higher than the real number of changes; change history shows the real changes | do not read the update count as proof that a setting changed |

## Negative matching in Microsoft (for check 5)

Microsoft's negative keyword guide (https://learn.microsoft.com/en-us/advertising/guides/negative-keywords) lists two match types for negatives:

- **Exact:** blocks a query only when all its words match the negative exactly.
- **Phrase:** blocks a query that contains all the words of the negative, in the same order.

So a Google broad negative `used poles` (blocks any query with both words, in any order) becomes phrase `used poles` (blocks only queries where "used" comes before "poles"). "poles used" and "trekking poles used" are no longer blocked. Whether Microsoft also requires the words to be next to each other is not stated on that page; do not claim either way. A one-word broad negative (`repair`) blocks the same queries as phrase `repair`.

Negative keyword lists attach to campaigns, never to ad groups; campaign and ad group negatives both apply to an ad group (same guide).

## Rules of thumb in this skill

- A configured daily budget is exposure, not a billing guarantee.
- A pilot runs paused until the owner activates it, with a stated daily cap and a stop rule.
- Never project Google conversion rates onto Microsoft.
