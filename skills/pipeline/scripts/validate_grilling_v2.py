#!/usr/bin/env python3
"""Regression checks for pipeline grilling ladder v2 merge."""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SKILLS = ROOT / "skills"
REF = SKILLS / "pipeline" / "references"
EVAL = SKILLS / "pipeline" / "evals" / "behavioral_eval_set.json"
DEEP = SKILLS / "pipeline-deep" / "SKILL.md"

THINKING_SECTIONS = [
    "## Coverage Gate",
    "## Direction Drill-Down Flow",
    "## Agent Assumed Escape Hatch",
    "## Grilling Completeness (no artificial question cap)",
    "### Grilling Delivery By Autonomy",
    "Coverage Gate (`§Coverage Gate`)",
    "orchestration.grilling_accepted_scope",
    "before Coverage Gate",
]

TEMPLATE_MARKERS = [
    "## Section 2 — Direction table (Coverage Gate)",
    "## Section 3b — Proposal-pack",
    "## Section 8 — Resume contract",
    "GRILLING_LEDGER_STATE_v2",
    "decision_status",
    "blocking",
]

PREMORTEM_MARKERS = [
    "### Coverage Gate, delivery, and ledger",
    "before** Coverage Gate",
    "proposal-pack",
    "§Agent Assumed Escape Hatch",
]

STALE_MARKERS = [
    "## Stage 2a — Journey Coverage Map",
    "### Interactive delivery and ledger",
    "Stage 2a **Coverage Map**",
]

GRILLING_EVAL_IDS = {
    "grilling-v2-open-only-interactive-rigor10",
    "grilling-v2-a3-batch-fork-external",
    "grilling-v2-resume-redaction",
}


def fail(msg: str) -> None:
    print(f"FAIL: {msg}")
    sys.exit(1)


def read(path: Path) -> str:
    if not path.is_file():
        fail(f"missing file {path}")
    return path.read_text(encoding="utf-8")


def check_thinking_modes(text: str) -> None:
    for marker in THINKING_SECTIONS:
        if marker not in text:
            fail(f"thinking-modes.md missing: {marker}")
    for stale in STALE_MARKERS:
        if stale in text:
            fail(f"thinking-modes.md stale marker: {stale}")


def check_template(text: str) -> None:
    for marker in TEMPLATE_MARKERS:
        if marker not in text:
            fail(f"grilling-decisions-template.md missing: {marker}")


def check_premortem(text: str) -> None:
    for marker in PREMORTEM_MARKERS:
        if marker not in text:
            fail(f"premortem-plan-review.md missing: {marker}")
    for stale in STALE_MARKERS:
        if stale in text:
            fail(f"premortem-plan-review.md stale marker: {stale}")


def check_pipeline_deep(text: str) -> None:
    for field in (
        "orchestration.grilling_scope",
        "orchestration.grilling_accepted_scope",
        "§Coverage Gate",
        "§Grilling Delivery By Autonomy",
    ):
        if field not in text:
            fail(f"pipeline-deep/SKILL.md missing: {field}")


def check_evals(path: Path) -> None:
    data = json.loads(read(path))
    if not isinstance(data, list):
        fail("behavioral_eval_set.json must be a JSON array")
    ids = [item.get("id") for item in data if isinstance(item, dict)]
    if len(ids) != len(set(ids)):
        fail("duplicate eval ids in behavioral_eval_set.json")
    by_id = {item["id"]: item for item in data if isinstance(item, dict) and "id" in item}
    missing = GRILLING_EVAL_IDS - set(by_id)
    if missing:
        fail(f"missing grilling-v2 eval ids: {sorted(missing)}")
    for eval_id in GRILLING_EVAL_IDS:
        item = by_id[eval_id]
        for key in ("expected_behavior", "forbidden_behavior", "query"):
            if key not in item or not item[key]:
                fail(f"eval {eval_id} missing non-empty {key}")


def main() -> None:
    check_thinking_modes(read(REF / "thinking-modes.md"))
    check_template(read(REF / "grilling-decisions-template.md"))
    check_premortem(read(REF / "premortem-plan-review.md"))
    check_pipeline_deep(read(DEEP))
    check_evals(EVAL)
    print("OK: grilling v2 validation passed (sections, evals, no stale markers)")


if __name__ == "__main__":
    main()
