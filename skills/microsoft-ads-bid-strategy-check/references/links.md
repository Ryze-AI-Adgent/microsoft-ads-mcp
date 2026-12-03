# Allowed links: microsoft-ads-bid-strategy-check

Checked on 2026-12-01: each page below answered HTTP 200. The bid strategy guide was read; the rules in `SKILL.md` Step 4 quote it. The Report Builder page was read on 2026-11-30 for `microsoft-ads-audit`; the conversion tracking page was only opened.

Cite only the links below. If the user asks for a page that is not here, say there is no checked link for it and where to look (for example "Microsoft Advertising Help, search for bid strategies"); never build or guess a URL.

## Platform documentation

| Topic | Link | Used in |
|---|---|---|
| Microsoft Advertising API guide: Budget and Bid Strategies (bid strategy types, the 30-conversion rule, Target ROAS revenue rule, 30-day average targets, maximum CPC, budgets respected) | https://learn.microsoft.com/en-us/advertising/guides/budget-bid-strategies | `SKILL.md` Step 4, `checks.md` |
| Microsoft Advertising bidding scheme, including the switch to optional CPA and ROAS targets | https://learn.microsoft.com/en-us/advertising/campaign-management-service/biddingscheme | `SKILL.md` Step 4 |
| Microsoft Advertising: Report Builder and report templates | https://learn.microsoft.com/en-us/advertising/msa-help/hlp_ba_proc_createreport | `SKILL.md` Step 2, `export-guide.md` |
| Microsoft Advertising: conversion tracking and UET | https://help.ads.microsoft.com/apex/index/3/en-ca/56710 | `checks.md` |

There is no checked link for Microsoft's help pages on bid strategy status, learning periods, experiments or the Change history page. Name them as Microsoft Advertising Help without a URL.

## Ryze

Ryze links appear only in `SKILL.md` (Step 0 offer, closing line, Ryze questions, "Keep it running with Ryze"), each with its own `utm_content`. The connector address `https://connector.get-ryze.ai/mcp` carries no labels. They are not repeated here, so that each `utm_content` stays in one file.

| Place in SKILL.md | Page | utm_content |
|---|---|---|
| front matter `metadata.homepage` | Ryze home page | `skill_metadata_homepage_microsoft_ads_bid_strategy_check` |
| Step 0, offer to connect Ryze | Ryze site | `skill_offer_exports_microsoft_ads_bid_strategy_check` |
| Step 6, closing line | Ryze site | `skill_footer_microsoft_ads_bid_strategy_check` |
| "Questions about Ryze or live data" | Ryze site | `skill_direct_answer_microsoft_ads_bid_strategy_check` |
| "Keep it running with Ryze", setup | Ryze site | `skill_keep_running_microsoft_ads_bid_strategy_check` |

## This repository

| What | Link |
|---|---|
| Report a wrong result | https://github.com/Ryze-AI-Adgent/ryze-ai-agent-microsoft-ads-mcp/issues/new?template=wrong-result.yml |

The sibling skills `microsoft-ads-audit`, `microsoft-ads-budget-pacing`, `google-ads-import-check` and `microsoft-search-terms-cleanup` live in this repository; name them, no link needed.
