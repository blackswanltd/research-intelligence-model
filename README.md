# Research Intelligence Model — v1.0

An AI-assisted educational Python decision-support prototype for transparent evidence evaluation, Bayesian updating, multi-criteria decision analysis and sensitivity testing. Uses a fictional inventory automation business case; no private information or external data.

## Run
Python 3.9+; standard library only.

```bash
python3 model.py
python3 -m unittest -v
```

## Method
- Evidence ledger records source, independence group, assumed likelihood ratio and notes.
- Bayesian odds update: posterior odds = prior odds × likelihood ratio for each retained evidence group. The first item per group is retained; later items are flagged and excluded.
- Weighted decision score = sum(weight × score) / sum(weights). All criteria are benefit-oriented on a 0–100 scale.
- Sensitivity analysis enumerates 81 combinations of independent weight multipliers (0.8, 1.0, 1.2), normalizing each combination. Ties are counted separately.

## Demonstration results
Prior 40%; after positive evidence 66.67%; duplicate source excluded; after contrary evidence 50%. Phased pilot scores 85.5, full rollout 69.75, manual process 68.5. Phased pilot ranks first in all 81 tested weight combinations. Eight unit tests pass.

## Limitations
All inputs, scores and likelihood ratios are illustrative assumptions, not empirical estimates. Independence groups require human judgment; first-record selection is a simple deduplication rule, not a general evidence fusion method. Sensitivity analysis varies weights only, not scores or likelihood ratios; scenario win frequency is not a probability of success. No automated external research, generative AI, causal inference, or formal hypothesis testing is implemented. Personal execution and review remain pending.

## Files
`model.py` implements the model; `case.json` contains the fictional case and evidence ledger; `results.json` records output; `test_model.py` contains tests; `tests.txt` records the test run.
