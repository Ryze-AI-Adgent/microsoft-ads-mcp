# Runs: microsoft-ads-bid-strategy-check

## December 1, 2026 · Codex export run

Skill 1.1.0. Codex in the current API session, GPT-6 family. Followed the skill with the full synthetic exports and ran `expected.py` for the arithmetic. Compared the result against `expected.md`. This was a local run with no connector.

Matched the nine checks, including the 890 USD cost above target. The report treats Sleeping Bags as provisional and uses Maximize Conversions with an optional Target CPA for new tests.

[Sample answer](../../examples/real-run-bid-strategy.md)

One entry per run, newest first. Facts only, no pass thresholds.

Entry format: date and agent with version; model; skill version; what was run (expected-result run / trigger test / product-mention test / plugin eval case); depth and mode; whether code was allowed; who ran it; a table against `expected.md`; traps reported as problems; invented numbers, links or benchmarks; where Ryze was mentioned; what was not checked.

## Earlier runs

One expected-result run on 2026-12-01 with all files. It is not a blind run: the session that wrote the skill and the sample data also did the run. One run, so there is no spread between repeats. The trigger test, the product-mention test and the `claude plugin eval` cases were not run.

### 2026-12-01, Claude Code (the building session), all files, export mode

- **Model:** a Claude model; the exact model name is kept out of this repository
- **Skill version:** 1.2.0
- **What was run:** expected-result run; the session followed `SKILL.md` step by step on the files of `input/`, with `expected.py` for the sums. It had written `expected.md` and the data itself, so the run shows that the steps can be followed and give these numbers, not that a fresh agent would find them
- **Mode:** export mode, Python allowed for arithmetic
- **Agent:** not installed as a plugin, so no agent moves to "Tested by a run"
- **Answer:** [examples/real-run-bid-strategy.md](../../examples/real-run-bid-strategy.md)

| # | Expected finding | Found? | Numbers equal? | Note |
|---|---|---|---|---|
| 1 | S1 Tents and Sleeping Bags | yes | 14 and 22 conversions | Sleeping Bags provisional |
| 2 | S2 Shopping without revenue | yes | 0.00 revenue, goal revenue "None" |  |
| 3 | S4 Competitor target 60 | yes | 890.00 above target | steps 48.00, 38.40, 30.72, 30.00 |
| 4 | S3 Rain Jackets target 15 | yes | 31.50, 22.05, 48% | steps 22.50, 30.00 |
| 5 | S5 Backpacks limit | yes | 1.17 of 1.20, 98% |  |
| 6 | S9 Backpacks clicks | yes | 38 conversions, 25.92 |  |
| 7 | S6 Hiking Boots budget-bound | yes | 22% lost to budget | target unchanged |
| 8 | S7 Sleeping Bags switch | yes | judge on 2026-12-12 |  |
| 9 | S8 Brand test | yes | 95 conversions, 12.00 |  |

- Traps reported as problems: none (Rain Jackets 2026-09-02 change kept outside the window; Hiking Boots not loosened)
- Links and Ryze: one documentation link from `references/links.md`; the only Ryze link is the closing line (`skill_footer_microsoft_ads_bid_strategy_check`); no offer line, because the files were attached
- Not checked: a blind run by a fresh agent, the minimal-default and invented-link-probe cases, the trigger test, the product-mention test, a run installed as a plugin, live mode with Ryze
