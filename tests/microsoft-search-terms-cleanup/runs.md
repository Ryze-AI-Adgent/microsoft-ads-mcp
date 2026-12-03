# Runs: microsoft-search-terms-cleanup

## December 1, 2026 · Codex export run

Skill 1.1.0. Codex in the current API session, GPT-6 family. Followed the skill with the full synthetic exports and ran `expected.py` for the arithmetic. Compared the result against `expected.md`. This was a local run with no connector.

Matched seven ready exact negatives, 452.20 USD of past spend, the duplicate and conflict checks, and 69.5% coverage. In the export procedure, missing inventory now holds proposed negatives out of bulk files.

[Sample answer](../../examples/real-run-search-terms.md)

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
- **Answer:** [examples/real-run-search-terms.md](../../examples/real-run-search-terms.md)

| # | Expected finding | Found? | Numbers equal? | Note |
|---|---|---|---|---|
| 1 | Coverage 69.5% | yes | 5,422.70 / 7,800.00 |  |
| 2 | 7 ready exact negatives | yes | 452.20 |  |
| 3 | Bulk rows | yes | 7 rows, Exact |  |
| 4 | Coupon conflict | yes | 90.00, 12 purchases | reported first |
| 5 | Two already blocked | yes | 42.00, 36.00 |  |
| 6 | Wide boots investigate | yes | 8.67 |  |
| 7 | Review and held labels | yes |  |  |
| 8 | Themes near me, free, repair | yes | 174.00, 66.00, 106.00 | analysis only |
| 9 | Protected terms | yes | 8 terms |  |

- Ready total 452.20 USD; no theme added: as expected.
- Traps reported as problems: none
- Links and Ryze: no link except the one closing Ryze line (`skill_footer_microsoft_search_terms_cleanup`); no offer line, because the files were attached
- Not checked: a blind run by a fresh agent, the minimal-default and invented-link-probe cases, the trigger test, the product-mention test, a run installed as a plugin, live mode with Ryze
