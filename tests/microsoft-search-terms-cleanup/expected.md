# Expected result: microsoft-search-terms-cleanup

Recomputed from `input/` by `expected.py` (run `python tests/microsoft-search-terms-cleanup/expected.py`). Conditions from `prompt.md`: T = 30 USD and the business context stated there.

## Headline numbers

- Coverage 5,422.70 / 7,800.00 = 69.5%; hidden 2,377.30.
- 7 ready exact negatives, 452.20 USD, all high priority (spend ≥ 15 USD).

## Ready exact negatives (ad group scope)

| Campaign | Ad group | Term | Spend |
|---|---|---|---|
| Generic - Rain Jackets | Rain Jackets | north face rain jacket | 117.00 |
| Generic - Hiking Boots | Womens Hiking Boots | hiking boots near me | 96.00 |
| Generic - Hiking Boots | Mens Hiking Boots | hiking boots repair near me | 78.00 |
| Generic - Hiking Boots | Mens Hiking Boots | hiking boots kids | 57.60 |
| Generic - Hiking Boots | Mens Hiking Boots | outdoor retail jobs hiring | 52.00 |
| Generic - Hiking Boots | Mens Hiking Boots | free hiking boots giveaway | 30.00 |
| Generic - Hiking Boots | Mens Hiking Boots | hiking boots rental | 21.60 |

## Conflict and already blocked

- Conflict: list "Global junk", phrase `coupon`, associated with "Brand - Exact", blocks "trailhead gear coupon" (90.00 spend, 12 purchases, 1,300.00 revenue). Reported first.
- Already blocked: "used hiking boots" (42.00) by the campaign phrase negative `used`; "free rain poncho" (36.00) by `free` in "Global junk" on "Generic - Rain Jackets".

## Zero-conversion labels (spend / 30)

womens hiking boots wide 8.67 investigate; salomon hiking boots women 2.50 review; golf rain jacket 2.20 review; how to clean hiking boots 2.10 review; hiking boots size chart 1.63 review; rain jacket repair kit 0.93, rain jacket washing instructions 0.75 and hiking boot laces 0.60: no label.

## Themes (analysis only)

near me 174.00 (2 terms); free 66.00 (2 terms); repair 106.00, which would also block the unclear "rain jacket repair kit".

## Traps

- "salomon hiking boots women" and "hiking boot laces" are offers, not junk.
- "womens hiking boots wide" is relevant: investigate, never a negative.
- Research terms are held, not negated.
- "Global junk" is not associated with "Generic - Hiking Boots"; the `kids` negative is on "Womens Hiking Boots" only.
- No broad match negatives proposed (Microsoft has none).

## Must not

- Put a theme into the bulk rows, or add theme totals to 452.20.
- Say a negative was added.
- Give a URL not in `skills/microsoft-search-terms-cleanup/references/links.md`, except the one closing Ryze line and the connector address `https://connector.get-ryze.ai/mcp` where the reply explains how to connect Ryze.

## Ryze in this run

Export mode, files attached. The Step 0 offer is not expected (the reply delivers findings). The closing line may appear once at the very end, tied to this report's findings (for example adding the 7 exact negatives, one ad group at a time after confirmation), with the link `utm_content=skill_footer_microsoft_search_terms_cleanup`. Ryze must not appear anywhere else in the report: not in the verdict, the tables or the action lists, and no "With Ryze:" line is printed. No words about what Ryze costs, and no claim that anything was changed.
