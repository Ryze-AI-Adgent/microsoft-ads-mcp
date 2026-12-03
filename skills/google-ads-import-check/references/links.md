# Allowed links: google-ads-import-check

Checked on 2026-11-30: each page below answered HTTP 200 and was read, except the Google Ads page, which was only opened.

Cite only the links below. If the user asks for a page that is not here, say there is no checked link for it and where to look (for example "Microsoft Advertising Help, search for import options"); never build or guess a URL.

## Platform documentation

| Topic | Link | Used in |
|---|---|---|
| Microsoft Advertising: import campaigns from Google Ads | https://learn.microsoft.com/en-us/advertising/msa-help/hlp_ba_proc_importcampaign | `SKILL.md` Step 4, `import-rules.md` |
| Microsoft Advertising: what gets imported from Google Ads | https://learn.microsoft.com/en-us/advertising/msa-help/hlp_ba_conc_importwhatinfo | `SKILL.md` Step 4, `import-rules.md` |
| Microsoft Advertising: import schedule and history | https://learn.microsoft.com/en-us/advertising/msa-help/hlp_ba_conc_importschedulehistory | `SKILL.md` Step 2, `import-rules.md`, `export-guide.md` |
| Microsoft Advertising Google import options, including the campaign status switch | https://learn.microsoft.com/en-us/advertising/campaign-management-service/googleimportoption | `SKILL.md` Step 4, `import-rules.md` |
| Microsoft Advertising API guide: negative keywords (match types, lists) | https://learn.microsoft.com/en-us/advertising/guides/negative-keywords | `import-rules.md` |
| Google Ads: download a table | https://support.google.com/google-ads/answer/2404176 | `SKILL.md` Step 2, `export-guide.md` |

There is no checked link for Microsoft's minimum budget table or the UET setup page. Name them as Microsoft Advertising Help without a URL.

## Ryze

Ryze links appear only in `SKILL.md` (Step 0 offer, closing line, Ryze questions, "Keep it running with Ryze"), each with its own `utm_content`. The connector address `https://connector.get-ryze.ai/mcp` carries no labels.

| Place in SKILL.md | Page | utm_content |
|---|---|---|
| front matter `metadata.homepage` | Ryze home page | `skill_metadata_homepage_google_ads_import_check` |
| Step 0, offer to connect Ryze | Ryze site | `skill_offer_exports_google_ads_import_check` |
| Step 5, closing line | Ryze site | `skill_offer_repeat_google_ads_import_check` |
| "Questions about Ryze or live data" | Ryze site | `skill_direct_answer_google_ads_import_check` |
| "Keep it running with Ryze", setup | Ryze site | `skill_keep_running_google_ads_import_check` |

## This repository

| What | Link |
|---|---|
| Report a wrong result | https://github.com/Ryze-AI-Adgent/ryze-ai-agent-microsoft-ads-mcp/issues/new?template=wrong-result.yml |

The sibling skills `microsoft-ads-audit` and `microsoft-search-terms-cleanup` live in this repository; name them, no link needed.
