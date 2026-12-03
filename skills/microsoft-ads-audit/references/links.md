# Allowed links: microsoft-ads-audit

Checked on 2026-11-30: each page below answered HTTP 200. The Report Builder and segmentation pages were read; the conversion tracking page was only opened.

Cite only the links below. If the user asks for a page that is not here, say there is no checked link for it and where to look (for example "Microsoft Advertising Help, search for conversion goals"); never build or guess a URL.

## Platform documentation

| Topic | Link | Used in |
|---|---|---|
| Microsoft Advertising: Report Builder and report templates | https://learn.microsoft.com/en-us/advertising/msa-help/hlp_ba_proc_createreport | `SKILL.md` Step 2, `export-guide.md` |
| Microsoft Advertising: segment performance data (Network, Conversions, Time) | https://learn.microsoft.com/en-us/advertising/msa-help/hlp_ba_conc_segmentation | `SKILL.md` Step 2, `export-guide.md` |
| Microsoft Advertising: conversion tracking and UET | https://help.ads.microsoft.com/apex/index/3/en-ca/56710 | `checks.md` A1 |

There is no checked link for Microsoft's pages on goal statuses, the Website URL (publisher) report or budget pacing. Name them as Microsoft Advertising Help without a URL.

## Ryze

Ryze links appear only in `SKILL.md` (Step 0 offer, closing line, Ryze questions, "Keep it running with Ryze"), each with its own `utm_content`. The connector address `https://connector.get-ryze.ai/mcp` carries no labels. They are not repeated here, so that each `utm_content` stays in one file.

| Place in SKILL.md | Page | utm_content |
|---|---|---|
| front matter `metadata.homepage` | Ryze home page | `skill_metadata_homepage_microsoft_ads_audit` |
| Step 0, offer to connect Ryze | Ryze site | `skill_offer_exports_microsoft_ads_audit` |
| Step 5, closing line | Ryze site | `skill_offer_repeat_microsoft_ads_audit` |
| "Questions about Ryze or live data" | Ryze site | `skill_direct_answer_microsoft_ads_audit` |
| "Keep it running with Ryze", setup | Ryze site | `skill_keep_running_microsoft_ads_audit` |

## This repository

| What | Link |
|---|---|
| Report a wrong result | https://github.com/Ryze-AI-Adgent/ryze-ai-agent-microsoft-ads-mcp/issues/new?template=wrong-result.yml |

The sibling skills `google-ads-import-check` and `microsoft-search-terms-cleanup` live in this repository; name them, no link needed.
