# Microsoft Ads audit

Codex ran skill 1.1.0 on December 1, 2026 using the [sample request](../tests/microsoft-ads-audit/prompt.md) and four synthetic reports. Values are in USD. [Run notes](../tests/microsoft-ads-audit/runs.md)

## Verdict

Review **3,250 of 12,110 USD** in Search spend for October 19 through November 17. Tents accounts for 1,900 USD of the total. The total includes 450 USD on a DSA campaign that is a pause candidate once you confirm purchase tracking works there. Check the lead goal separately.

Your contribution margin is 52% − 27% = **25%**. Break-even ROAS is **4.00** and break-even cost per purchase is **30 USD** (120 × 25%). The reports end seven days before export, matching your conversion lag.

## Conversion goals

| Goal | Status | What to check |
|---|---|---|
| Purchase | Recording, included | Keep the event goal as the primary purchase goal after checking the event. |
| Purchase (imported from Google) | No recent conversions, included | Exclude it from bidding if it counts the same order as Purchase. Both could count one order if the imported goal starts recording. |
| Contact page view | Recording, included | Remove it from the lead result. All 64 reported Guided Trips conversions came from page views. |
| Trip enquiry submitted | Unverified, excluded | Verify the UET event and test a real enquiry before using it as the primary lead goal. |

## Ranked campaign findings

| Campaign | Spend | Finding | Spend at stake |
|---|---:|---|---:|
| Generic - Tents | 3,000 | 40 purchases, 4,400 revenue, 1.47 ROAS. Cut or rebuild after reviewing queries and the offer. | 1,900 |
| Generic - Rain Jackets | 2,400 | 50 purchases, 6,000 revenue, 2.50 ROAS. Review delivery and queries. | 900 |
| DSA - All pages | 450 | Zero purchases versus 15 expected. Confirm goal scope and tracking before pausing. | 450 conditional |
| Generic - Camping Stoves | 60 | Zero purchases versus two expected. Review only. At two expected, zero occurs about 14% of the time in the rule-of-thumb model. | - |
| Leads - Guided Trips | 800 | Measurement check. The export shows 64 page views and no verified enquiry count. | - |

For the two ROAS flags, spend at stake is spend minus revenue divided by the break-even ROAS of 4. Hiking Boots as a whole is below break-even at 3.43 ROAS but above the audit's 2.67 flag threshold.

## Network and budget

- **Hiking Boots.** Syndicated partners spent 1,500 on 15 purchases (100.00 CPA, 1.20 ROAS). The other Search traffic spent 2,700 on 105 purchases (25.71 CPA, 4.67 ROAS). Partner CPA was 3.89 times higher. Review the publisher report before changing distribution. Keep partner spend out of the total above.
- **Brand, Tents, and Rain Jackets.** Partner purchase counts of 6, 5, and 6 are too small for a relative verdict. DSA's partner spend of 150 also needs the same tracking check as the campaign.
- **Brand - Exact.** It recorded 150 purchases at 15.00 ROAS and lost 18% impression share to budget. Once you verify its purchase goal, test a daily budget of **40 → 44 USD**. Check mature performance after 7 to 14 days.

In Microsoft Advertising, fix the goal settings first, check DSA tracking, and review Tents and Rain Jackets in Campaigns. Then check the Hiking Boots publisher report and run the Brand budget test. The exports lack daily campaign rows, publisher detail, a tag firing test, and marginal results for a budget increase.

With [Ryze](https://www.get-ryze.ai/?utm_source=github&utm_medium=skill&utm_campaign=ryze-ai-agent-microsoft-ads-mcp&utm_content=example_audit_next), I can pull the next Search audit and set Brand's budget to 44 USD after you verify the goal and confirm the change.
