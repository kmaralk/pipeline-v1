# Premortem Plan Review

This is not a fourth pipeline mode. It is a short plan-quality gate inside the selected mode.

Stage placement among brainstorming/grilling/review and the rigor amplitude profile: see `skills/pipeline/references/thinking-modes.md`.

Use it before the pipeline commits to a costly plan, autonomous implementation, Codex-heavy batch, broad refactor, launch, pricing change, contract change, or other medium/high-risk decision.

## Optional Run-Control Flag

Record the control state as:

```text
`premortem_plan_review`: `auto | forced | skipped`
```

- `P` forces premortem plan review, even if the automatic risk gate would skip it.
- No `P` keeps `premortem_plan_review=auto`: the pipeline still runs premortem when task risk, mode placement, or autonomous/Codex-heavy execution requires it.
- `-P` marks optional premortem as skipped for low-risk work. Do not use `-P` to bypass a mandatory high-risk safety gate without recording residual risk.

When parsing user shorthand, treat `-P` and `P` as exact tokens and check exact `-P` before exact `P`.

## Relation To Run Control

The selected `run_control` remains sticky. Premortem can find holes, but it must not reset the chosen collaboration profile or autonomy level.

- Collaboration profile decides who helps inspect the plan.
- Autonomy level decides whether accepted mitigations can be executed without asking again.
- In `C4` Codex-heavy, Codex may help find technical holes or implementation details, but Claude/current orchestrator keeps guardrails and ratifies scope decisions.
- In `A1`, ask before accepting mitigations.
- In `A2`, execute only safe reversible mitigations; ask for scope, cost, or risk changes.
- In `A3`/`A4`, accepted blocking holes inherit the current `run_control`; continue autonomously within accepted scope.
- New features require explicit acceptance or a new pipeline, even in `A3`/`A4`.

Do not let premortem holes silently expand scope. Classify each hole before action:
- blocking current acceptance;
- non-blocking bug or risk;
- new feature/scope.

Only accepted blocking holes inherit the current `run_control`. Non-blocking holes are recorded as deferred/backlog unless explicitly accepted, and new features require explicit acceptance.

## Mode Placement

- `pipeline-lite`: use only for medium/high-risk, behavior-changing, multi-file, user-facing, contract, migration, or unclear work. Skip for trivial docs, typo, or obvious one-file fixes. Run before Phase 3 Execute.
- `pipeline-deep`: run in Phase 4 before spec approval and before Phase 5 Planning and Handoff.
- `pipeline-hard`: run in Phase 5 Consolidation before Phase 6 Implementation Planning, and before Codex-heavy or autonomous implementation.

Small-model pressure case: Pipeline-lite typo/docs still triggers lite; skip premortem, do not decline the skill. For risky deep/hard plans, run premortem before asking broad configuration questions if enough context is already present.

Weak-model anchors:
- first line should be `Local pipeline skill activated: premortem gate`;
- concrete risky plan first response gives the premortem packet before Run Control;
- do not stop at the Run Control menu when the risky plan is already present;
- Frame: by the chosen horizon, this plan failed; what specifically happened;
- ask exactly one blocking plan question first and include the recommended answer;
- stress-test the API under load is performance/load-testing work, not plan grilling.
- if local files are unavailable, state that and proceed from the conversation as an assumption.
- minimum risky-plan packet: 3 concrete holes, top 1-3 mitigations, deferred holes, and owners/checks before implementation planning.

Use this first-response packet before Run Control when the user already gave a risky plan:
```md
## Premortem Plan Review
- Frame: by the chosen horizon, this plan failed; what specifically happened?
- Holes: 3 concrete holes, each with why it matters, classification, owner, and check.
- Top 1-3 mitigations:
- Deferred holes:
```

## Minimum Context

Use what is already in files and conversation. Ask at most two focused questions at a time. If something stays unclear after a short pass, write it as an assumption instead of blocking forever.

Minimum fields:
- subject: what plan or change is being evaluated;
- audience or affected user;
- success signal;
- horizon: when failure is judged;
- reference class: what similar past project or known example this resembles.

## Plan Grilling

Use this variant when the user asks to grill, прожарь, interrogate, or stress-test a plan before building.

Auto-trigger: also run Plan Grilling without a user request when the effective rigor level is 7 or higher (see `thinking-modes.md` §Rigor As Amplitude) and the spec or plan still contains 3 or more unresolved decision branches. Run it before the premortem frame: grilling resolves open branches, premortem then attacks the resolved plan. An open decision branch is not a premortem hole. The `≥3` rule is a **start** trigger on unresolved branches / candidate directions **before** Coverage Gate, not a cap on total questions — see `thinking-modes.md` §Grilling Completeness. `-P` skips optional premortem only; it does **not** skip Coverage Gate or Plan Grilling, and does **not** allow Stage 3 while blocking grilling rows remain `open`/`verify`.

### Revision runs and grilling scope

When grilling an **existing** project, read `thinking-modes.md` §Revision Entry And Grilling Scope.

**Chat names:** «Готовое не трогаем» / «Только пробелы» / «Проверить всё заново».  
**Tech ids:** `locked-baseline` / `open-only` / `verify-all` in `orchestration.grilling_scope`.

Inspect repo/docs before asking. Evidenced behavior → `locked` or `verify`; never treat «code exists» as product-approved without owner confirm in `verify-all` or explicit lock.

### Coverage Gate, delivery, and ledger

1. Run **Coverage Gate** (`thinking-modes.md` §Coverage Gate): direction table → scope pick → record `orchestration.grilling_accepted_scope`.
2. Create **Grilling Decisions Ledger** before the first answer — `skills/pipeline/references/grilling-decisions-template.md`. If write fails, paste ledger sections in chat.
3. Follow **`§Grilling Delivery By Autonomy`** in `thinking-modes.md`:
   - A1/A2 + owner in chat: **one** blocking question per message (rigor ≤4: up to 3 in the **same** direction);
   - A3/A4: **proposal-pack** in ledger, then approve/edit.
4. After each **direction**, run a **checkpoint** (continue / pause / defer).
5. Do not dump all ladder stages in one message when the owner asked to be walked through grilling.
6. Grilling covers **product/user** decisions; route infra failure modes to premortem Stage 3.

### Audience register (product owner in chat)

When the owner is not the implementer, or says «простыми словами»:

- ask in plain language; no env vars, branch names, or internal IDs in the question body;
- offer numbered options (typically 2–4) plus «Другое / своё» when useful;
- mark one option as *(совет)* when recommending;
- keep technical translation in the ledger (evidence paths, spec links), not in the chat question.

Owner routing: use row fields `owner` + `blocking`. Do not ask the product owner to pick implementer-only facts. `owner=external:<role>` continues the run; if that row is `blocking=yes`, the plan is not **ready** for Stage 3 until resolved, deferred, or excluded with residual risk.

**Escape hatch:** owner tokens «на твоё усмотрение», «default», «skip» → `[Agent Assumed]` per `thinking-modes.md` §Agent Assumed Escape Hatch.

**Scope pick rule:** choosing a subset of directions does not delete other rows — mark unselected blocking rows `excluded` or `deferred` explicitly.

Preserve this source wording as the intent anchor:

```text
Interview me relentlessly about every aspect of this plan until we reach a shared understanding. Walk down each branch of the design tree, resolving dependencies between decisions one-by-one. For each question, provide your recommended answer.

Ask the questions one at a time, waiting for feedback on each question before continuing. Asking multiple questions at once is bewildering.

If a question can be answered by exploring the codebase, explore the codebase instead.

Do not enact the plan until I confirm we have reached a shared understanding.
```

- A1/A2: ask one blocking product question at a time instead of a questionnaire; rigor ≤4 may batch up to 3 in one direction.
- Small-model pressure case: one blocking question with a recommended answer (or one proposal-pack per direction for A3/A4).
- For each question, include a recommended answer so the user can accept, edit, or reject it quickly.
- Walk the plan's decision tree one branch at a time; do not jump to later branches while an earlier blocking branch is unresolved.
- Resolve dependencies between decisions before asking downstream questions.
- If the answer can be found by reading local files, inspect the files first and ask only if the decision still needs the user.
- Do not start implementation until shared understanding is confirmed, or until autonomy rules allow a safe assumption with residual risk recorded.

This is an interaction shape inside premortem or plan repair, not a new mode. Do not apply it to performance/load-testing requests such as stress-testing an API under load.

## Frame

Do not ask "is this a good plan" or "what could go wrong". Use past-tense failure framing:

```text
By <horizon>, this plan failed. What specifically happened?
```

The point is concrete failure causes, not generic risk lists.

## Lenses

Use 4-6 lenses depending on task size:
- customer/user: why the target person rejects, ignores, or misunderstands it;
- executor/team: what the people building or operating it cannot actually do;
- competitor/alternative: what wins instead;
- assumptions/evidence: what the plan treats as true without proof;
- future maintainer/operator: how this breaks after attention moves elsewhere;
- situational lens: security, pricing, migration, rollout, support, legal, data, or performance when relevant.

The named lenses are a starting set, not a closed taxonomy. Keep the 4-6 lens budget: substitute a standard lens for a more relevant viewpoint such as accessibility, privacy, compliance, localization, data quality, or operational recovery when the task clearly needs it. If the plan appears to need more than 6 lenses, split or narrow the review instead of adding more roles.

Always include one WYSIATI check: whose view or information is missing from the room?

## Decision Doubt Inside Premortem

Decision doubt is a default extra evaluator inside premortem when the plan contains a concrete risky decision. It is not a separate mode, flag, or function.

Use it for a specific decision, not for the whole plan. Typical triggers: architecture, API, migration, security, expensive implementation, Codex-heavy, or autonomous execution.

Frame it as:

```text
This decision is wrong or incomplete. What specifically breaks?
```

Check only 1-3 decisions in a normal deep/hard premortem. Keep it bounded for lite, and skip it for trivial work. The goal is to catch a wrong decision before implementation, not to create a second review ceremony.

For each decision-doubt finding:
- name the decision being tested;
- explain what breaks if it is wrong;
- classify it as blocking, non-blocking, or new scope;
- choose fix, defer, accept risk, or reject.

Weak-model anchor: when answering whether a separate doubt-review mode is needed, still include the exact line "classify findings as blocking, non-blocking, or new scope before action"; classify decision-doubt findings as blocking, non-blocking, or new scope before action.

Do not duplicate the main premortem holes. If a decision-doubt finding is already covered by a hole, merge it into that hole and keep the output compact.

## Output Shape

Keep the output compact:
- 5-8 concrete holes for deep/hard; 3-5 for lite unless the risk justifies more.
- Each hole gets a short title, why it matters, confidence marker, and classification.
- Confidence markers: `backed by context`, `needs verification`, `assumption`.
- For each accepted hole, record one first step and owner: `agent`, `human`, or `both`.
- Each accepted hole must also add one verifiable check to the plan's validation/verification checklist (test, observable gate, or explicit manual check). Review later verifies these checks by hole id.
- Select top 1-3 accepted holes. Do not try to fix every hole at once.
- Final recommendation must be one of: `continue | reduce_stake | delay | abort`.

Recommended report block:

```md
## Premortem Plan Review
- Frame: By <horizon>, this plan failed. What specifically happened?
- Lenses: <used lenses>

### Holes
1. H-001 - <title>
   - Why it matters: <plain language>
   - Confidence: backed by context | needs verification | assumption
   - Classification: blocking | non-blocking | new scope
   - Decision: accepted | deferred | rejected
   - First step: <only if accepted>
   - Owner: agent | human | both

### Top 1-3
- H-001 - <first step>

### Recommendation
continue | reduce_stake | delay | abort
```

## Reverse Premortem

Reverse premortem is required when the recommendation is `reduce_stake`, `delay`, or `abort`.

Standalone reverse-premortem questions still activate the local pipeline skill. Start with `Local pipeline skill activated: premortem gate` before the reverse frame.

Use this frame:

```text
By <horizon>, we did not do it, or did much less. That turned out to be a mistake. Why?
```

Return 2-3 strong reasons and one sentence saying what outweighs what. This prevents the review from becoming automatic pessimism.

## Non-Goals

- Do not assign numeric probabilities.
- Do not run heavyweight FMEA unless the user asks for that kind of formal risk method.
- Do not create a separate decision journal when the current design/report/state files can hold the result.
- Do not run premortem for trivial changes where it would be ceremony.
- Do not regenerate the divergent set. Divergent traps `DF-T*` arrive as candidate holes with provenance, not as accepted holes.

## Divergent-Trap Provenance Rule

When Stage 1a (`divergent-frames.md`, trial) produced a trap list `DF-T*`, premortem treats them as candidate holes, not accepted holes:

- When any plan/spec links a divergence dossier, including a standalone premortem invocation, load that dossier before generating holes.
- Revalidate each `DF-T*` against the chosen plan.
- Dedup against premortem's own findings.
- Discard traps attached only to rejected alternatives.
- Promote traps attached to the chosen direction that survive revalidation to premortem holes `H-*` with `source: DF-Tnn`.
- Add one counterfactual check: "if the chosen option fails, which rejected cluster would we regret not testing?"
