# Microsoft Ads search terms cleanup

Codex ran skill 1.1.0 on December 1, 2026 using the [sample request](../tests/microsoft-search-terms-cleanup/prompt.md) and five synthetic reports. Values are in USD. [Run notes](../tests/microsoft-search-terms-cleanup/runs.md)

## Verdict

Review **seven exact negatives** that accounted for **452.20 USD** in past spend. Fix the existing conflict first. Search terms explain **5,422.70 of 7,800.00 USD (69.5%)** of Search spend. The other 2,377.30 USD has no visible query.

The reports cover October 19 through November 17 and the seven-day conversion lag has elapsed. The target is 30 USD per purchase. Each ready row spent at least 15 USD, the priority threshold in this skill.

## Fix this conflict first

The shared list `Global junk` applies to Brand - Exact. Its phrase negative `coupon` blocks `trailhead gear coupon`, which recorded 12 purchases and 1,300 USD of revenue on 90 USD of spend. Check when the list was attached, then review the negative or detach the list from Brand - Exact if the other entries can be covered separately.

The campaign phrase `used` already blocks “used hiking boots” (42 USD). The shared phrase `free` already blocks “free rain poncho” (36 USD). The shared list does not apply to Hiking Boots. The existing `kids` negative applies only to Womens Hiking Boots.

## Ready exact negatives

| Campaign | Ad group | Search term | Spend | Clicks | Why block it? |
|---|---|---|---:|---:|---|
| Generic - Rain Jackets | Rain Jackets | north face rain jacket | 117.00 | 90 | Brand you do not sell |
| Generic - Hiking Boots | Womens Hiking Boots | hiking boots near me | 96.00 | 80 | Store visit |
| Generic - Hiking Boots | Mens Hiking Boots | hiking boots repair near me | 78.00 | 60 | Repair or store visit |
| Generic - Hiking Boots | Mens Hiking Boots | hiking boots kids | 57.60 | 48 | You do not sell kids' sizes |
| Generic - Hiking Boots | Mens Hiking Boots | outdoor retail jobs hiring | 52.00 | 40 | Job search |
| Generic - Hiking Boots | Mens Hiking Boots | free hiking boots giveaway | 30.00 | 25 | Giveaway |
| Generic - Hiking Boots | Mens Hiking Boots | hiking boots rental | 21.60 | 18 | Rental |

All seven had zero recorded conversions. Use the rows below for a bulk upload, or add them as Exact on each ad group's Negative keywords tab. Use the ad group IDs as Parent Id if your upload requires IDs.

```csv
Type,Status,Id,Parent Id,Campaign,Ad Group,Client Id,Modified Time,Keyword,Match Type,Name
Format Version,,,,,,,,,,6.0
Ad Group Negative Keyword,Active,,,Generic - Rain Jackets,Rain Jackets,,,north face rain jacket,Exact,
Ad Group Negative Keyword,Active,,,Generic - Hiking Boots,Womens Hiking Boots,,,hiking boots near me,Exact,
Ad Group Negative Keyword,Active,,,Generic - Hiking Boots,Mens Hiking Boots,,,hiking boots repair near me,Exact,
Ad Group Negative Keyword,Active,,,Generic - Hiking Boots,Mens Hiking Boots,,,hiking boots kids,Exact,
Ad Group Negative Keyword,Active,,,Generic - Hiking Boots,Mens Hiking Boots,,,outdoor retail jobs hiring,Exact,
Ad Group Negative Keyword,Active,,,Generic - Hiking Boots,Mens Hiking Boots,,,free hiking boots giveaway,Exact,
Ad Group Negative Keyword,Active,,,Generic - Hiking Boots,Mens Hiking Boots,,,hiking boots rental,Exact,
```

## Keep and review

- **Protect the eight converting terms.** Keep both Trailhead Gear terms, “mens hiking boots,” “waterproof hiking boots men,” “best hiking boots 2026,” “womens hiking boots,” “rain jacket,” and “packable rain jacket women.”
- **Investigate “womens hiking boots wide.”** Spend reached 260 USD, or 8.67 expected purchases at target. Check stock, the landing page, and tracking.
- **Review four terms.** “salomon hiking boots women” (2.50 expected), “golf rain jacket” (2.20), “how to clean hiking boots” (2.10), and “hiking boots size chart” (1.63). Salomon is part of your offer. Check whether you sell golf clothing and keep the research terms.
- **Keep three lower-spend terms.** “rain jacket repair kit” (0.93 expected) needs an offer check. “rain jacket washing instructions” (0.75) is research. “hiking boot laces” (0.60) matches your offer.
- **Phrase themes for review.** “near me” accounts for 174 USD across two visible terms. “free” accounts for 66 USD across two terms, one already blocked. “repair” accounts for 106 USD and would also block the repair-kit query. These totals overlap the exact rows. Hidden queries limit what you can infer about wider phrase matches.

The exports show recorded purchases, but do not verify tracking or hidden queries. Recheck after 30 mature days.

With [Ryze](https://www.get-ryze.ai/?utm_source=github&utm_medium=skill&utm_campaign=ryze-ai-agent-microsoft-ads-mcp&utm_content=example_search_next), I can add the seven exact negatives after you confirm each ad group's list and pull fresh search terms after 30 mature days.
