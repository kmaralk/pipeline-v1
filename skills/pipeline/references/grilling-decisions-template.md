# Grilling Decisions Ledger — template

Use for all Plan Grilling runs (`interactive` or `batch`). Project-agnostic: paths and zone names come from the task, not from any fixed product.

Create or update this artifact **before the first grilling answer** and append after **every** Q/A pair without waiting for the user to ask.

Suggested path (adapt to project conventions):

```text
docs/plans/<YYYY-MM-DD>-<topic>-grilling-decisions.md
```

Or, when the repo has no `docs/plans/` yet:

```text
AIS-OS/workbench/<project>-grilling-decisions-<YYYY-MM-DD>.md
```

Record `orchestration.grilling_ledger_path` in run_control / state.json when pipeline state exists.

---

## File header (copy and fill)

```md
# <Topic> — grilling decisions

**Date:** <YYYY-MM-DD>
**Grilling scope (plain):** «Только пробелы» | «Готовое не трогаем» | «Проверить всё заново»
**Grilling scope (tech id):** `open-only` | `locked-baseline` | `verify-all`
**Accepted scope:** <direction ids or names>
**Delivery mode:** `interactive` | `batch` (proposal-pack is a batch **shape**, not a third mode)
**Rigor:** <0-10>
**For:** <decision owner>, implementers, next agent

Single source for product decisions from this grilling run. Use before implementation, e2e, and merge/release gates.
```

---

## Section 1 — Locked baseline (revision runs only)

List what is **not** being re-opened in this run. Each row needs evidence (file, doc, or prior decision id).

| ID | Zone | Decision (short) | Evidence | Owner |
|----|------|------------------|----------|-------|
| L-01 | | | `path/to/doc or code` | |

Skip this section on greenfield brainstorming-only runs.

---

## Section 2 — Direction table (Coverage Gate)

Show **all** relevant directions before drill-down. Adapt row labels to the project.

| ID | Direction (plain) | decision_status | owner | blocking | Notes |
|----|-------------------|-----------------|-------|----------|-------|
| D-01 | | open / verify / locked / closed / deferred / excluded | maral / agent / external:… | yes / no | |

**decision_status legend**

- **open** — needs product-owner input
- **verify** — evidenced but needs confirm (required in `verify-all`; also on code/doc conflict)
- **locked** — accepted from evidence; not re-opened this run (`open-only` / `locked-baseline`)
- **closed** — decided in this ledger
- **deferred** — explicitly postponed with residual risk
- **excluded** — out of this run's accepted scope with reason

**Stop rule:** the run may stop scheduling new owner questions only when accepted scope has **no** `blocking=yes` rows with `decision_status` in (`open`, `verify`). Checkpoints may pause; defer/exclude must record residual risk. No question-count cap.

**Scope pick record:**

```md
Owner chose: all | subset: [D-01, …] | one-first: D-…
Non-selected blocking rows marked: excluded | deferred — <reason>
```

---

## Section 3 — Decisions table (verbatim)

Record question and answer **as spoken**. Do not paraphrase the user's answer into jargon.

| ID | Zone | Question (verbatim) | Answer (verbatim) | Date | Owner |
|----|------|---------------------|-------------------|------|-------|
| G-01 | | | | | Maral |

Rules:

- One ID per decision. Use sub-IDs (`G-01a`, `G-01b`) after a **scenario fork** (see `thinking-modes.md` §Scenario Fork).
- Link related e2e rows in Section 5.
- Append a row immediately after each answer.
- Redact secrets and unnecessary PII in ledger as `[REDACTED]`; keep decision meaning verbatim. Do **not** copy env var values, token-like strings (long alphanumeric blobs, `sk-…`, `AIza…`), or raw email/phone — use masks like `[USER_EMAIL_MASKED]`.
- Mark agent-filled decisions as `[Agent Assumed]` when owner used escape hatch.
- Support `superseded_by` / correction note when owner revises an answer (keep old row, link new id).

---

## Section 3b — Proposal-pack (A3/A4 batch shape)

One block per direction when using proposal-pack delivery:

```md
### Proposal D-01 — <direction name>
- **Recommended decision_status:** closed | deferred
- **Rationale:** <brief>
- **Evidence:** <paths or prior ids>
- **Owner action:** approve | edit | reject
- **If rejected:** <next step>
```

---

## Section 4 — Plan delta

```md
### Before this run
- ...

### After this run
- ...

### Blocking gates (plain language)
1. ...
```

---

## Section 5 — Verification scenarios

Map decisions to observable checks. Not limited to four scenarios.

| ID | Scenario | Expected | Tied decisions |
|----|----------|----------|----------------|
| C-01 | | | G-01 |

---

## Section 6 — Open / deferred / proposals

| ID | Question or proposal | decision_status | owner | blocking | Notes |
|----|----------------------|-----------------|-------|----------|-------|
| | | open / verify / deferred / excluded | maral / agent / external:… | yes / no | pending approval / `[Agent Assumed]` |

---

## Section 7 — Q/A history (optional duplicate for readability)

```md
**Q1:** ...
**A1:** ...
```

Keep in sync with Section 3.

---

## Chat rules while filling this file

- **A1/A2:** one blocking product question per message (rigor ≤4: up to 3 in the same direction).
- **A3/A4:** proposal-pack per direction, then approve/edit — not long Q-by-Q.
- Plain language in chat; technical detail in ledger columns and evidence paths.
- Numbered options (typically 2–4) plus **«N. Другое / своё»**.
- Mark one option as *(совет)* when recommending.
- User expansion («вариант 2, но …») → record verbatim; fork if it splits user journeys.
- Checkpoint after each direction: continue / pause / defer.

---

## Section 8 — Resume contract

Next agent/session continues from:

1. `orchestration.grilling_scope` + `grilling_accepted_scope`
2. Direction table with statuses
3. First direction where `blocking=yes` and `decision_status` ∈ (`open`, `verify`)
4. Linked ledger path or last pasted ledger block wrapped in `<!-- GRILLING_LEDGER_STATE_v2 -->` … `<!-- /GRILLING_LEDGER_STATE_v2 -->` when repo write failed
