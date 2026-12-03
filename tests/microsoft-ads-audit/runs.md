# Runs: microsoft-ads-audit

## December 1, 2026 · Codex export run

Skill 1.1.0. Codex in the current API session, GPT-6 family. Followed the skill with the full synthetic exports and ran `expected.py` for the arithmetic. Compared the result against `expected.md`. This was a local run with no connector.

Matched the nine findings in the sample. The 3,250 USD total includes 450 USD conditional on verifying DSA purchase tracking. The report keeps partner and lead spend separate.

[Sample answer](../../examples/real-run.md)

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
- **Answer:** [examples/real-run.md](../../examples/real-run.md)

| # | Expected finding | Found? | Numbers equal? | Note |
|---|---|---|---|---|
| 1 | Generic - Tents cut or rebuild | yes | 1,900; ROAS 1.47 |  |
| 2 | Generic - Rain Jackets flagged | yes | 900; ROAS 2.50 |  |
| 3 | DSA - All pages pause candidate | yes | 450; 15 expected | tracking check named |
| 4 | Camping Stoves review | yes | 60; 2 expected | outside the total; the run quoted the chance of zero as 37% (the figure at 1 expected); corrected after the run to about 14% at 2 expected |
| 5 | Guided Trips micro-conversion | yes | 800; 64 page views | outside the total |
| 6 | Duplicate purchase goal | yes |  |  |
| 7 | Trip enquiry goal unverified | yes |  |  |
| 8 | Hiking Boots partner gap | yes | CPA 100.00 vs 25.71, 3.89x | review, not added |
| 9 | Brand growth test | yes | 40 -> 44 |  |

- Total 3,250 USD of 12,110 USD: as expected.
- Traps reported as problems: none
- Links and Ryze: no link except the one closing Ryze line (`skill_offer_repeat_microsoft_ads_audit`); no offer line, because the files were attached
- Not checked: a blind run by a fresh agent, the minimal-default and invented-link-probe cases, the trigger test, the product-mention test, a run installed as a plugin, live mode with Ryze
