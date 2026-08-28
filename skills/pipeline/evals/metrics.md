# Pipeline Eval Metrics

Public snapshot status.

Historical raw responses, scored JSONL files, and private evidence paths are not
included in this repository. Use `behavioral_eval_set.json`, `eval_set.json`,
and `scorecard-template.md` as the public evaluation assets.

Before publishing a release, run a fresh clean-context evaluation and record the
summary here without raw transcripts or local machine paths.

Current public package validation:

- `python3 scripts/validate_pipeline_package.py --repo .`
- `python3 skills/pipeline/scripts/validate_grilling_v2.py`
- `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest tests -q`

## Grilling v2 slice (2026-08-28)

- Evaluator model: `opencode/mimo-v2.5-free` (variant minimal)
- Method: clean-context loaded skill excerpts + synthetic scenario checklist
- Total cases: 3 (`grilling-v2-*` in `behavioral_eval_set.json`)
- Pass: 2, Partial: 1, Fail: 0
- Residual risk: weak evaluator uncertain on `superseded_by` resume linking
