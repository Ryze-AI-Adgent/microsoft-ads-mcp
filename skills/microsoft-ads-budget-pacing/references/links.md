# Allowed links: microsoft-ads-budget-pacing

Checked on 2026-12-01: each page below answered HTTP 200. The budget guide was read; the budget rules in `SKILL.md` Step 4 quote it. The Report Builder and segmentation pages were read on 2026-11-30 for `microsoft-ads-audit`.

Cite only the links below. If the user asks for a page that is not here, say there is no checked link for it and where to look (for example "Microsoft Advertising Help, search for shared budgets"); never build or guess a URL.

## Platform documentation

| Topic | Link | Used in |
|---|---|---|
| Microsoft Advertising budget and bid strategies, including the monthly limit | https://learn.microsoft.com/en-us/advertising/guides/budget-bid-strategies | `SKILL.md` Step 4, `checks.md` |
| Microsoft Advertising Campaign reference, including typical daily overspend | https://learn.microsoft.com/en-us/advertising/campaign-management-service/campaign | `SKILL.md` Step 4, `checks.md` |
| Microsoft Advertising: Report Builder and report templates | https://learn.microsoft.com/en-us/advertising/msa-help/hlp_ba_proc_createreport | `SKILL.md` Step 2, `export-guide.md` |
| Microsoft Advertising: segment performance data (Network, Conversions, Time) | https://learn.microsoft.com/en-us/advertising/msa-help/hlp_ba_conc_segmentation | `export-guide.md` |

There is no checked link for Microsoft's help pages on the Change history page, shared budgets in the web interface, disapprovals or the delivery column. Name them as Microsoft Advertising Help without a URL.

## Ryze

Ryze links appear only in `SKILL.md` (Step 0 offer, closing line, Ryze questions, "Keep it running with Ryze"), each with its own `utm_content`. The connector address `https://connector.get-ryze.ai/mcp` carries no labels. They are not repeated here, so that each `utm_content` stays in one file.

| Place in SKILL.md | Page | utm_content |
|---|---|---|
| front matter `metadata.homepage` | Ryze home page | `skill_metadata_homepage_microsoft_ads_budget_pacing` |
| Step 0, offer to connect Ryze | Ryze site | `skill_offer_exports_microsoft_ads_budget_pacing` |
| Step 6, closing line | Ryze site | `skill_footer_microsoft_ads_budget_pacing` |
| "Questions about Ryze or live data" | Ryze site | `skill_direct_answer_microsoft_ads_budget_pacing` |
| "Keep it running with Ryze", setup | Ryze site | `skill_keep_running_microsoft_ads_budget_pacing` |

## This repository

| What | Link |
|---|---|
| Report a wrong result | https://github.com/Ryze-AI-Adgent/ryze-ai-agent-microsoft-ads-mcp/issues/new?template=wrong-result.yml |

The sibling skills `microsoft-ads-audit`, `microsoft-ads-bid-strategy-check`, `google-ads-import-check` and `microsoft-search-terms-cleanup` live in this repository; name them, no link needed.
