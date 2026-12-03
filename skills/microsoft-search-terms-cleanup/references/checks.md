# Microsoft Ads (Bing Ads) search terms cleanup: checks and their sources

Give manual steps for each fix. For connected changes, follow the approval rule in `SKILL.md`.

| # | Check | Fires when | Type of rule | Source | Minimal set? |
|---|---|---|---|---|---|
| A | Coverage | visible term spend / Search campaign spend; above 100% means dates, network or filters differ | arithmetic | part of the spend never shows as a search term | yes |
| B | Yardstick T | no target given: spend / conversions of the Search campaigns with the same goal | rule of thumb | one number per goal; mixing goals gives a wrong T | yes |
| C | Maturity | spend in the last conversion-lag days, or a campaign launched in them | rule of thumb | conversions arrive after the click | yes |
| D1 | Protect | conversion in the ad group, brand, real offer, own campaign goal, equal to a keyword in the ad group | rule of thumb | a negative here removes value or blocks a keyword | yes (keywords only with file 3) |
| D2 | Ready exact negative | out-of-scope intent, spend above 0, zero conversions, no conflict | rule of thumb | scope as narrow as possible | yes |
| D3 | High priority | spend at least 0.5 × T | rule of thumb | half the cost of one conversion on a term that cannot convert | yes |
| E1 | Review | relevant term, zero conversions, spend / T from 1 to under 3 | rule of thumb | Poisson: zero by chance about 37% at 1 expected | yes |
| E2 | Investigate | relevant term, zero conversions, spend / T at least 3 | rule of thumb | Poisson: about 5% at 3 expected | yes |
| F1 | Already blocked | an applicable negative covers a term | documented rule | https://learn.microsoft.com/en-us/advertising/guides/negative-keywords | no: needs file 4 |
| F2 | Conflict | an applicable negative blocks a keyword or a protected term | documented rule | same page: a negative equal to a keyword negates it | no: needs files 3 and 4 |
| G | Word theme | two or more junk terms share a word or pair of words, or one term carries a clear junk word | analysis only | a phrase negative blocks every query with those words in order across its scope | yes |

## Negative matching in Microsoft (F1, F2)

| Negative | Blocks | Does not block |
|---|---|---|
| Exact `outdoor retail jobs hiring` | the query "outdoor retail jobs hiring" | "outdoor retail jobs hiring now" |
| Phrase `near me` | any query with "near me" in that order | "me near" |
| Broad | does not exist in Microsoft | |

- Ad group negatives apply to that ad group; campaign negatives to all its ad groups; a negative keyword list to each campaign it is associated with (lists never attach to ad groups).
- Link lists to campaigns by the association rows, never by the list name.

## Bulk rows (Step 5)

Microsoft's bulk record for an ad group negative keyword (https://learn.microsoft.com/en-us/advertising/bulk-service/ad-group-negative-keyword?view=bingads-13): columns `Type,Status,Id,Parent Id,Campaign,Ad Group,Client Id,Modified Time,Keyword,Match Type,Name`, a `Format Version` row with `6.0` in the Name column, then one row per negative with Type `Ad Group Negative Keyword`, Status `Active`, Keyword the term and Match Type `Exact` (negatives accept Exact or Phrase). Either Parent Id (the ad group ID) or Ad Group must be given. Negatives cannot be updated, only added or deleted.

## Money in findings

- Recorded spend is exact; show the formula once.
- Never promise a saving: past spend is exposure.
- Count money once: themes are a breakdown of the same terms.

## Worked example (the sample exports in `examples/data/search-terms/`)

T = 30 USD (the user's target). "hiking boots near me": 96 USD, 0 conversions, the shop is online only, so a ready exact negative in "Womens Hiking Boots", high priority (96 ≥ 15). "trailhead gear coupon": converts 12 times, but the "Global junk" list with phrase "coupon" is associated with "Brand - Exact": a conflict, reported first. The full run is in `examples/real-run-search-terms.md`.
