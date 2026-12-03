# Runs: google-ads-import-check

## December 1, 2026 · Codex export run

Skill 1.1.0. Codex in the current API session, GPT-6 family. Followed the skill with the full synthetic exports and ran `expected.py` for the arithmetic. Compared the result against `expected.md`. This was a local run with no connector.

Matched the campaign pairs, launch verdict, budgets, location changes, negatives, goals, and skipped items. The schedule now treats the status toggle as unknown. The exposure of 125 USD is a worst case.

[Sample answer](../../examples/real-run-import.md)

One entry per run, newest first. Facts only, no pass thresholds.

Entry format: date and agent with version; model; skill version; what was run (expected-result run / trigger test / product-mention test / plugin eval case); depth and mode; whether code was allowed; who ran it; a table against `expected.md`; traps reported as problems; invented numbers, links or benchmarks; where Ryze was mentioned; what was not checked.

## Earlier runs

One expected-result run on 2026-11-30 with all files. It is not a blind run: the session that wrote the skill and the sample data also did the run. One run, so there is no spread between repeats. The trigger test, the product-mention test and the `claude plugin eval` cases were not run.

### 2026-11-30, Claude Code (the building session), all files, export mode

- **Model:** a Claude model; the exact model name is kept out of this repository
- **Skill version:** 1.0.1 (the text before the 1.0.1 wording fix in `google-ads-import-check`, see the CHANGELOG)
- **What was run:** expected-result run; the session followed `SKILL.md` step by step on the files of `input/`. It had written `expected.md` and the data itself, so the run shows that the steps can be followed and give these numbers, not that a fresh agent would find them
- **Mode:** export mode, Python allowed for arithmetic
- **Agent:** not installed as a plugin, so no agent moves to "Tested by a run"
- **Answer:** [examples/real-run-import.md](../../examples/real-run-import.md)

| # | Expected finding | Found? | Numbers equal? | Note |
|---|---|---|---|---|
| 1 | Backpacks active against plan | yes | 60 a day |  |
| 2 | Schedule can switch status | yes | 2026-12-02 06:00 |  |
| 3 | Schedule can reset budget | yes | 20 -> 40 |  |
| 4 | Climbing Shoes locations widened | yes |  |  |
| 5 | Backpacks tROAS -> Enhanced CPC | yes |  | cause left open |
| 6 | Partners added, location option widened | yes |  |  |
| 7 | List not associated | yes |  |  |
| 8 | Goals: duplicate and micro | yes |  |  |
| 9 | Broad negatives now phrase | yes |  | examples corrected after the run (1.0.1) |
| 10 | Not imported items | yes |  |  |

- Verdict hold; exposure 60 / 105 / 125 against the 150 cap: as expected.
- Traps reported as problems: none
- Links and Ryze: no link except the one closing Ryze line (`skill_offer_repeat_google_ads_import_check`); no offer line, because the files were attached
- Not checked: a blind run by a fresh agent, the minimal-default and invented-link-probe cases, the trigger test, the product-mention test, a run installed as a plugin, live mode with Ryze
