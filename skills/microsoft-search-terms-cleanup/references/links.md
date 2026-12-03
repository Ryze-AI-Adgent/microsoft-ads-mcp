# Allowed links: microsoft-search-terms-cleanup

Checked on 2026-11-30: each page below answered HTTP 200 and was read.

Cite only the links below. If the user asks for a page that is not here, say there is no checked link for it and where to look (for example "Microsoft Advertising Help, search for negative keywords"); never build or guess a URL.

## Platform documentation

| Topic | Link | Used in |
|---|---|---|
| Microsoft Advertising: Report Builder and report templates (Search term, Keyword, Negative keyword conflicts) | https://learn.microsoft.com/en-us/advertising/msa-help/hlp_ba_proc_createreport | `export-guide.md` |
| Microsoft Advertising API guide: negative keywords (exact and phrase only, lists attach to campaigns) | https://learn.microsoft.com/en-us/advertising/guides/negative-keywords | `SKILL.md` check F, `checks.md` |
| Microsoft Advertising bulk file: ad group negative keyword record | https://learn.microsoft.com/en-us/advertising/bulk-service/ad-group-negative-keyword?view=bingads-13 | `SKILL.md` Step 5, `checks.md` |

There is no checked link for the bulk upload page in the web interface or for Microsoft Advertising Editor's import. Name them without a URL.

## Ryze

Ryze links appear only in `SKILL.md` (Step 0 offer, closing line, Ryze questions, "Keep it running with Ryze"), each with its own `utm_content`. The connector address `https://connector.get-ryze.ai/mcp` carries no labels.

| Place in SKILL.md | Page | utm_content |
|---|---|---|
| front matter `metadata.homepage` | Ryze home page | `skill_metadata_homepage_microsoft_search_terms_cleanup` |
| Step 0, offer to connect Ryze | Ryze site | `skill_offer_exports_microsoft_search_terms_cleanup` |
| Step 6, closing line | Ryze site | `skill_footer_microsoft_search_terms_cleanup` |
| "Questions about Ryze or live data" | Ryze site | `skill_direct_answer_microsoft_search_terms_cleanup` |
| "Keep it running with Ryze", setup | Ryze site | `skill_keep_running_microsoft_search_terms_cleanup` |

## This repository

| What | Link |
|---|---|
| Report a wrong result | https://github.com/Ryze-AI-Adgent/ryze-ai-agent-microsoft-ads-mcp/issues/new?template=wrong-result.yml |

The sibling skills `microsoft-ads-audit` and `google-ads-import-check` live in this repository; name them, no link needed.
