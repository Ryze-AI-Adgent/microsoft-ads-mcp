# Changelog

## [1.2.0] - 2026-12-02

- Add a tested local CSV quickstart and terminal preview. Clarify local install, hosted OAuth, and prerequisites.

## [1.1.0] - 2026-12-01

- Added budget pacing and bid strategy checks, with sample exports and recorded runs. The pack now has five skills.
- Updated each skill's connection steps and read-only schedule. Confirm each exact change in chat before applying it.
- Budget pacing uses documented monthly campaign limits for cap checks and shows a range when a mid-month change lacks intraday spend.
- The import check treats campaign reactivation as possible when the schedule omits its status option.
- Search terms cleanup holds potential negatives out of bulk files until it has checked the keyword and negative inventories.
- The bid check supports CPA and ROAS targets under Microsoft's newer bidding strategies.
- Reworked the README, rebuilt the comparison animation, and reran all five examples from exports.

## [1.0.1] - 2026-11-30

Short descriptions for the Claude.ai archives:
- `microsoft-ads-audit`: Microsoft Ads (Bing Ads) audit for Claude from Report Builder exports: conversion goals, spend without results, ROAS against break-even, search partners and budget headroom. Read only.
- `google-ads-import-check`: Microsoft Ads (Bing Ads) check of an Import from Google Ads: status, budgets, locations, networks, goals, negatives and the import schedule, with a hold or ready verdict. Read only.
- `microsoft-search-terms-cleanup`: Microsoft Ads (Bing Ads) search terms cleanup for Claude: exact negatives per ad group as bulk rows, with conflict checks. Read only.

### Fixed
- `examples/real-run.md`: the chance of zero purchases for "Generic - Camping Stoves" (2 expected) corrected from 37% to about 14%; 37% is the figure at 1 expected. Marked in the file and in `tests/microsoft-ads-audit/runs.md`.
- `google-ads-import-check`: an imported multi-word broad negative becomes a phrase negative that no longer blocks the same words in another order. The skill and `references/import-rules.md` no longer give examples that also change the words in between, because Microsoft's guide does not say whether phrase negatives need the words next to each other. Found in the first recorded run; the two cells in `examples/real-run-import.md` are corrected and marked.

### Added
- Each `SKILL.md` has a short worked example on the sample data, taken from the recorded runs in `examples/`.

### Changed
- README rewritten shorter and plainer: one install section for Claude Code, Claude.ai and Claude Desktop, the animation directly above the "On your own or with Ryze AI" table, and a FAQ with practical questions.

## [1.0.0] - 2026-11-30

Short description for the Claude.ai archive: Microsoft Ads (Bing Ads) audit, Google Ads import check and search terms cleanup from your Microsoft Advertising exports. Read only.

### Added
- `microsoft-ads-audit`: audits Microsoft Advertising Search campaigns and ranks problems by money at stake: conversion goals and UET first, zero-result and below-target campaigns, search partners against the rest of Search, and a capped budget test.
- `google-ads-import-check`: compares Google Ads campaigns with their Microsoft copies after an Import from Google Ads, setting by setting, and gives hold, ready for paused staging or ready for owner to activate, with an ID mapping.
- `microsoft-search-terms-cleanup`: classifies every search term, protects converting, brand and offer terms, and proposes exact negatives per ad group as Microsoft bulk file rows, with duplicate and conflict checks.
- Sample exports and expected results in `tests/`, with scripts that recompute the numbers.
- Plugin for Claude Code, extension for Gemini CLI, install through `npx skills` for Cursor and Codex (Codex not tested).
- `ryze-connector` plugin in the same marketplace: the Ryze AI MCP connector.
