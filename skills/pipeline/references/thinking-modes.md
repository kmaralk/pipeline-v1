# Thinking Modes Ladder

Brainstorming, plan grilling, premortem, decision doubt, and review lenses are not
alternative modes to pick from. They are stages of one funnel. Each stage answers one
question and produces an artifact that the next stage consumes. Rigor is not a stage:
it is an amplitude dial applied across all stages.

Three independent axes:
- **when** a challenge happens — the ladder stage below;
- **how much** pressure is applied — the rigor level;
- **where** doubt is directed — the autonomy level (A1/A2 into dialogue, A3/A4 into artifacts), per `autonomy-levels.md`.

## The Ladder

| Stage | Question | Input | Output | Consumed by |
|---|---|---|---|---|
| 1. Brainstorming (`superpowers:brainstorming`) | What are we building? Which options exist? | raw idea, task brief | provisional direction + explicit assumptions list | Stage 1a gate, grilling, spec |
| 1a. Divergent Frame Fan-out (`divergent-frames.md`, trial) | What non-obvious strategy families exist before direction lock? | open-ended design choice w/ material premature-convergence cost + ≥2 viable families + evidence cannot cheaply discriminate | cluster map (`DF-Cxx`) + traps (`DF-Txx`) + deepened top-3 + ★ non-obvious-viable pick + provocation + blind-spot record | grilling (resolves across clusters), premortem (traps as candidate holes), spec (Alternative Ledger) |
| Coverage Gate (`§Coverage Gate`) | Which product directions need decisions? | task brief or revision evidence + grilling_scope | direction table + accepted scope (`orchestration.grilling_accepted_scope`) | Stage 2 grilling |
| 2. Plan Grilling (`premortem-plan-review.md` §Plan Grilling) | Which decisions are still open? | Coverage Gate output + draft spec/plan + assumptions list | resolved decisions written into spec sections; safe unresolved items recorded as assumptions with residual risk | premortem |
| 3. Premortem + Decision Doubt (`premortem-plan-review.md`) | The finished plan failed — what happened? | approved spec/plan with no open blocking branches | holes, top 1-3 accepted mitigations; each accepted hole yields one verifiable check in the plan | execute, verify |
| 4. Execute | Does it work as planned? | plan + checks from stage 3 | evidence; new doubts go to assumptions/deferred per autonomy level, not into blocking debate | verify/review |
| 5. Review lenses / cross-check (`review-quality-lenses.md`) | Did we miss what premortem predicted? | diff + evidence + stage-3 check list | review findings, explicitly covering stage-3 checks by hole id | report, retro |
| 6. Retro / learnings | What should the next cycle assume? | report, residual risks | updated assumptions, memory/runbook notes | next cycle stage 1 |

Ordering rule: never run premortem on a plan with unresolved blocking decision
branches. An open branch is not a hole; resolve it via grilling first, then attack the
resolved plan with premortem.

Stage 1a is a controlled trial sub-stage. Its eligibility, privacy, budget, isolation, dossier/state, and eval contracts live in `skills/pipeline/references/divergent-frames.md` — load only when eligibility triggers. The Stage 1 direction remains provisional until 1a resolves or aborts; research must not run first and bias the option space. Divergence runs BEFORE direction lock and does not auto-activate from rigor or unresolved-branch count. Canon promotion requires 5-10 recorded trial runs plus the active suite; future-canon scenarios are separate.

Artifact chaining rules (the glue between stages):
- brainstorming output must include an explicit assumptions list, not only a chosen direction;
- grilling answers become spec sections; what stays open but safe becomes an assumption with residual risk;
- each accepted premortem hole must add one verifiable check to the plan's validation/verification checklist (test, observable gate, or explicit manual check);
- review verifies those checks explicitly, referencing hole ids;
- plan grilling must maintain a Grilling Decisions Ledger per `skills/pipeline/references/grilling-decisions-template.md` — verbatim Q/A (secrets redacted), direction table, locked baseline when applicable; if the repo path is not writable, return the ledger block in chat and record the path in `orchestration.grilling_ledger_path` or `residual_risk`.

## Delivery Mode (orthogonal to rigor)

How the ladder is **shown**, not how deep product coverage goes.

**Priority when rules conflict:** explicit user request (`interactive` / `batch` / «простыми словами») → nature of the decision (product-owner vs implementer) → `orchestration.autonomy` → rigor default.

| Mode | When | First response shape |
|---|---|---|
| `interactive` | Product owner in chat; «проведи», «прожарь»; A1/A2 product choices | Coverage Gate direction table → scope pick → grilling per `§Grilling Delivery By Autonomy` |
| `batch` | Handoff, solo agent, «дай сводку», «без вопросов», A3/A4 artifact-first | Compact summary + direction table + ledger path + open blocking rows |

Default when the product owner is in chat: **`interactive`**, even at rigor 10. Rigor sets pressure and completeness, not message size or a question-count cap.

### Grilling Delivery By Autonomy

Autonomy levels A1–A4 are defined in `autonomy-levels.md`. Must-ask and stop rules there override delivery shortcuts for architecture, contract, security, production, and irreversible decisions.

| Autonomy | Delivery in chat | Question shape |
|---|---|---|
| A1 / A2 | `interactive` | **One** blocking product question per message (plain language); rigor ≤4 may batch **up to 3** questions **inside the same direction** only |
| A3 / A4 | `batch` or `proposal-pack` | Agent writes a **decision proposal** for the current direction in the ledger; owner approves / edits / rejects — not a long Q-by-Q interview |

A3/A4 do **not** invent product-owner decisions without evidence; they may record `[Agent Assumed]` only per `§Agent Assumed Escape Hatch`.

## Revision Entry And Grilling Scope

When input is an **existing** project (code, branch, ops doc, partial spec) rather than a raw idea — including retroactive «прожарка задним числом» — do **not** restart Stage 1 as greenfield brainstorming.

**In chat with the product owner, use plain Russian mode names; record tech ids in `orchestration.grilling_scope` only.**

| Plain name (chat) | Tech id | Behavior |
|---|---|---|
| **«Готовое не трогаем»** | `locked-baseline` | Read project; list evidenced decisions as locked; grill **only** directions the owner names |
| **«Только пробелы»** (recommend default) | `open-only` | Evidenced code/docs → `locked` or `verify`; grill `open` / not-yet-built / `deferred` only |
| **«Проверить всё заново»** | `verify-all` | Every direction gets at least one confirm/adjust/defer cycle, including implemented behavior |

Steps:

1. Read available artifacts and implementation evidence first.
2. Record `orchestration.grilling_scope` (`locked-baseline` | `open-only` | `verify-all`).
3. Output **locked baseline** (evidence pointers + confidence) before the first grilling question when scope is `locked-baseline` or `open-only`.
4. Stage 1 output becomes **delta assumptions + locked list**, not «what are we building» from scratch.
5. **Stage 1a (Divergent Frames)** stays separate: run only when `divergent-frames.md` trial eligibility triggers on an **open delta fork** — Coverage Gate is not divergence.

If scope is unspecified, recommend **`open-only`** for «убедиться перед запуском» and **`verify-all`** for «перепроверить даже то, что в коде».

**Evidence rule:** code/docs prove **implemented behavior**, not that the product decision is still correct. Code/doc conflict → row status `verify`, not silent `locked`.

## Coverage Gate

**Chat name:** «таблица направлений». Runs **before** Stage 2 Plan Grilling. Not Stage 1a Divergent Frames.

Publish a **direction table** — product **categories** to discuss, not specific grilling questions yet. Rows are derived from the task; the types below are **minimum types to consider**, not a mandatory identical eight-row checklist (omit with explicit skip reason).

Minimum direction types:

- first entry / onboarding
- core happy path (product UX, not infra failure modes)
- product errors and failure UX (what the user sees)
- money / access / permissions (if applicable)
- notifications / reminders
- support / escalation
- content / copy / legal (if applicable)
- launch: test vs production (product gate only — technical deploy failure modes belong in premortem)

Each row carries **three fields** (see `grilling-decisions-template.md`):

- `decision_status`: `open` | `verify` | `locked` | `closed` | `deferred` | `excluded`
- `owner`: `maral` | `agent` | `external:<role>`
- `blocking`: `yes` | `no`

**Scope pick (plain language, one message):** owner chooses **all directions** / **named subset** / **one direction first**. Subset controls **interview order**, not silent scope shrink: every non-selected row must become `excluded` or `deferred` with residual risk before Stage 3 premortem. Owner may **promote** an `excluded` row back to `open` mid-run; add it back to accepted scope with recorded reason.

Record accepted rows in `orchestration.grilling_accepted_scope`.

**Status transitions:** do not reopen `closed` or `locked` rows without explicit owner promote + recorded reason. `locked` rows: do not schedule questions regardless of `blocking` value.

**Grilling vs premortem split at this gate:**

- **Stage 2 (grilling):** what we build for the user — flows, copy, money rules, support paths.
- **Stage 3 (premortem):** what breaks technically — outages, bad deploy, duplicate webhooks, data loss. Do not grill infra failure modes here.

## Direction Drill-Down Flow

After Coverage Gate and scope pick:

1. For each **accepted** direction with `decision_status` in (`open`, `verify`) and `blocking=yes`, list subtopics still unclear (not final questions yet).
2. Run grilling cycles per direction until **direction closed** (see below) or owner checkpoint.
3. Owner may jump between directions; ledger holds canonical state — do not lose blocking rows.

**Direction** = one top-level row in the direction table (one `D-xx` id); subtopics within that row share one checkpoint.

**Direction closed when:** decisions recorded; dependencies handled or deferred with risk; verification scenario linked; no «потом разберём» without `deferred`.

**Checkpoint after each direction (plain language):** «Продолжаем следующее направление / пауза / откладываем это направление?» — not a question-count cap.

**Non-linear answers:** if the owner brings up another direction mid-answer, append both to ledger; finish blocking thread or mark `deferred`.

## Scenario Fork

Before accepting an answer, check whether the question hides **multiple user journeys** (e.g. system failed to deliver vs user received but did not act).

If yes:

- split into sub-questions and sub-IDs (`G-01a`, `G-01b`);
- separate ledger rows and verification scenarios;
- do not collapse into one multiple-choice answer.

Fork guard: one split level (`G-01a` / `G-01b`) by default. Deeper nesting requires explicit owner ask («разверни ещё») or `blocking=yes` safety gap.

## Agent Assumed Escape Hatch

When the owner says «на твоё усмотрение», «default», «skip», «потом», or declines to decide:

- record `[Agent Assumed]` in the ledger with brief rationale;
- set row `decision_status=deferred` or `closed` per autonomy rules;
- do **not** block the run waiting for an answer on non-blocking rows;
- A1/A2: confirm assumed decisions at the next checkpoint; A3/A4: may proceed within accepted scope.

## Grilling Completeness (no artificial question cap)

- **No cap** on questions **inside accepted directions** — five or fifty is OK if needed for clarity.
- **No cap** is not infinite scope: completeness = all **accepted-scope** rows with `blocking=yes` reach `closed`, `locked`, `deferred`, or `excluded` with recorded residual risk.
- Question count follows **accepted directions** and **`grilling_scope`**, not rigor alone.
- Rigor 7–10: do not skip accepted directions; do not stop with «enough for today» while `blocking=yes` rows remain `open` or `verify`.
- The `≥3 unresolved decision branches` auto-trigger is a **minimum to start** grilling, counted on **candidate directions / unresolved branches before Coverage Gate** — not on `grilling_accepted_scope`, which exists only after scope pick. Accepted scope governs completeness and Stage 3 gate only.
- **Stage 3 premortem** remains forbidden while any `blocking=yes` row in accepted scope is still `open` or `verify` (unless explicitly `deferred` / `excluded` with residual risk).
- **Checkpoints** after each direction prevent fatigue without capping necessary questions.

## Rigor As Amplitude

Rigor (`/rigor`, `/dushno`) is one 0-10 dial set once per run, then applied with a
per-stage profile. Record it as `orchestration.rigor` in run_control chat state and
state.json alongside autonomy and collaboration profile. Missing field means the mode
default applies.

Mode defaults when the user has not set a level:
- `pipeline-lite`: 4
- `pipeline-deep`: 7
- `pipeline-hard`: 10 (Phase -1 `/dushno 10` stays as is)

Per-stage profile for the effective level:

| Stage | Low rigor (0-3) | Mid (4-6) | High rigor (7-10) |
|---|---|---|---|
| Brainstorming | as is | as is | **capped at 5**: divergence needs freedom; record doubts into the assumptions list instead of blocking criticism, then apply full rigor to them at stages 2-3 |
| Grilling | only on explicit user request | on request or when the spec is clearly undecided | auto-trigger when the spec/plan has ≥3 unresolved decision branches |
| Premortem | mandatory safety gates only | standard mode placement | full: 6 lenses + decision doubt + reverse premortem when triggered |
| Execute | proceed | doubts per autonomy level | doubts recorded into assumptions/premortem/deferred (A3/A4) or raised in dialogue (A1/A2); do not stall safe autonomous work |
| Review | baseline lenses | standard lenses | all applicable lenses; consider cross-check where the mode supports it |

Interaction rules:
- `P`/`-P` premortem tokens are point overrides on top of the rigor default; exact-token parsing order from `premortem-plan-review.md` is unchanged, and `-P` still cannot bypass a mandatory high-risk safety gate without a residual-risk note.
- Rigor never changes autonomy or collaboration profile; those axes stay sticky per run_control rules.
- Rigor does not add stages. A low-rigor run still follows the ladder order; it just skips optional stages faster.
