# Google Ads import check

Codex ran skill 1.1.0 on December 1, 2026 using the [sample request](../tests/google-ads-import-check/prompt.md) and nine synthetic reports. Values are in USD. [Run notes](../tests/google-ads-import-check/runs.md)

## Verdict

**Hold.** Review the schedule before its December 2 run at 06:00, then pause Search - Backpacks in Microsoft Advertising. It is active at 60 USD a day and all three campaigns were meant to stay paused.

| Priority | Finding | What to do |
|---|---|---|
| 1 | The schedule can reset the Climbing Shoes budget from 20 to 40. General updates are on. The campaign-status option is missing, so reactivation is a worst case. | Pause the schedule or confirm which settings can update before the next run. Changes in Google or Run now can trigger updates. |
| 2 | Climbing Shoes expanded from Colorado and Utah to the entire United States. | Restore the intended regions before launch. |
| 3 | Backpacks changed from Target ROAS 400% to Enhanced CPC. The imported purchase goal shows no recent conversions. | Verify which goal and strategy should be used. The files do not establish why the strategy changed. |
| 4 | Backpacks added syndicated search partners and now includes people who show interest in its target area. | Review network distribution and location options before enabling it. |

## Campaign mapping and exposure

Pairs use exact, unique names. All figures are configured USD per day.

| Campaign | Google ID → Microsoft ID | Status in Google → Microsoft → intended | Google → Microsoft budget | Worst case after import | Goal check |
|---|---|---|---:|---:|---|
| Search - Backpacks | 9001 → 520001 | Enabled → Active → Paused | 60 → 60 | 60 | Verify purchase tracking before restoring conversion-based bidding. |
| Search - Trekking Poles | 9002 → 520002 | Enabled → Paused → Paused | 25 → 25 | 25 | Verify the goal before changing bidding. |
| Search - Climbing Shoes | 9003 → 520003 | Enabled → Paused → Paused | 40 → 20 | 40 | Verify goal assignment and restore location limits. |

Exposure is **60 active now**, **105 if all three are enabled as configured**, and **125 if a future import restores both budgets and statuses**. Those figures are below the 150 USD pilot cap. Configured daily budgets describe exposure and can differ from billed spend. There are no shared budgets or currency differences in the sample.

## Negatives, goals, and skipped items

- **Negatives.** The broad negatives `used poles` and `hiring jobs` became phrase negatives. They no longer block the same words in reverse order, such as “poles used” and “jobs hiring.” The one-word negatives `repair` and `free` keep their scope. The `Jobs and free` list lost its association with Climbing Shoes. Check that association before launch.
- **Goals.** Purchase is recording. Purchase (imported from Google) is included but has no recent conversions. Verify the UET purchase event and keep one primary goal if both count the same purchase. The included Contact page view counts a page view. Map the real event before using it for bids. Trip enquiry submitted is unverified and excluded.
- **Skipped.** Backpacks has a skipped responsive search ad in Daypacks because the final and display URL domains differ. Climbing Shoes has a skipped sitelink because the final URL returned 404.

The owner reviews the schedule, pauses Backpacks, restores the intended locations and negative list, tests the URLs and UET purchase event, then checks the campaign settings again after each import. After activation, review spend daily and review conversions once they mature. The export omits the campaign-status toggle, a direct ID map, and confirmation that the imported purchase event fires.

With [Ryze](https://www.get-ryze.ai/?utm_source=github&utm_medium=skill&utm_campaign=ryze-ai-agent-microsoft-ads-mcp&utm_content=example_import_next), I can pause Search - Backpacks after you confirm and compare the two accounts again after the next import.
