# Runs: microsoft-ads-budget-pacing

## December 1, 2026 · Codex export run

Skill 1.1.0. Codex in the current API session, GPT-6 family. Followed the skill with the full synthetic exports and ran `expected.py` for the arithmetic. Compared the result against `expected.md`. This was a local run with no connector.

Matched spend, pace, and campaign findings. The revised ceiling uses monthly limits and accounts for unknown spend on the November 10 change day. Shopping alone meets the sample cap before any spend that day.

[Sample answer](../../examples/real-run-budget-pacing.md)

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
- **Answer:** [examples/real-run-budget-pacing.md](../../examples/real-run-budget-pacing.md)

| # | Expected finding | Found? | Numbers equal? | Note |
|---|---|---|---|---|
| 1 | Pace 98.2%, on track | yes | 10,257.00 / 10,450.00 |  |
| 2 | Projection 15,733.00, 767.00 short | yes | 567.55 a day needed |  |
| 3 | Tents stalled, disapproval | yes | 3 days at zero | named as the main cause |
| 4 | Hiking Boots raise 200 → 220 | yes | limit 6,229.00 |  |
| 5 | Competitor cut 80 → 64 | yes | 61.16 per purchase, limit 2,233.00 |  |
| 6 | Shopping idle, 120 → 60 for the cap | yes | limit 1,515.00 | no spend effect stated |
| 7 | Rain Jackets limit after the change | yes | 4,023.00; re-save would be 4,150.00 |  |
| 8 | 2.08 × day on 2026-11-14 | yes | 312.00 on 150 |  |
| 9 | Cap: watch now, safe with moves | yes | 18,918.00 → 17,000.00 |  |

- Traps reported as problems: none ("Generic - Rain Jackets" not raised, "Brand - Exact" not raised)
- Links and Ryze: no documentation link in the answer; the only Ryze link is the closing line (`skill_footer_microsoft_ads_budget_pacing`); no offer line, because the files were attached
- Not checked: a blind run by a fresh agent, the minimal-default and invented-link-probe cases, the trigger test, the product-mention test, a run installed as a plugin, live mode with Ryze
