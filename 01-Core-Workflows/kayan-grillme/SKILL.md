---
name: kayan-grillme
description: "Mandatory pre-execution decision gate and adaptive interview for new projects, new phases, substantial topics, major features, architecture or business decisions, and material scope changes. Invoke via /grillme or /grill-me or when starting a new project, phase, initiative, or high-impact decision (ابدأ مشروع، مرحلة جديدة، موضوع جديد، قرار جوهري). Reuse verified approved decisions; do not restart routine fixes or unchanged approved work."
---

# Kayan GrillMe — بوابة الفهم والاعتماد قبل التنفيذ

## 1. Start with evidence

- Announce the gate and its scope briefly. Remain read-only; respect the user's authorization and the central security/workflow policies.
- Identify the objective, project/topic, current stage, stakeholders, requested deliverable and known constraints. For existing projects, inspect only relevant project instructions, current branch/revision, phase plan, prior decisions, implementation, available components and evidence. Reuse verified work instead of rebuilding. For nontechnical topics use relevant supplied documents/context.
- Separate confirmed facts (source), assumptions, conflicting requirements, unanswered decisions and explicit exclusions. Never ask for facts already available or invent evidence. Do not read unrelated skills, sensitive data, or modify project files during discovery.
- If a current approved gate covers the identical scope and context, reuse it; verify prerequisites and show what was reused. Reopen only affected decisions if scope or evidence changes.

## 2. Conduct an adaptive interview

Ask one consequential question at a time in the user's language (Arabic by default for Arabic users). Prioritize blockers and decisions with cascading consequences. For every question include why it matters, realistic options when helpful, and a clear recommended option with its tradeoff. Do not lead the user into agreement; challenge contradictions respectfully and offer simpler alternatives or doing nothing as appropriate.

Cover only relevant dimensions; mark N/A with a reason instead of forcing generic questions:

| Dimension | Resolve |
|---|---|
| Goal and value | Problem, target audience, intended outcomes, success measures, real evidence |
| Scope and rules | Must-have, excluded, priorities, edge cases, user roles, permissions, business rules |
| Existing work | Current state, accepted prior phases, reusable components, dependencies, conflicting contracts |
| Experience | User journeys, accessibility, RTL/localization, responsive behavior, states, error handling, identity |
| Architecture and data | Interfaces, source of truth, isolation, integrations, migrations, compatibility, constraints |
| Security and operations | Auth, privacy, secrets, failure modes, backups, rollback, environments, permissions |
| Delivery feasibility | Cost/time/resources, sequencing, risks, measurable acceptance tests, release boundaries |
| Decision quality | Alternatives, reversibility, assumptions, deferred items, ownership and evidence |

For a well-specified brief, summarize already-resolved decisions and ask only remaining material questions; if none remain, present the gate record directly. For a new phase, verify closure/acceptance and outstanding defects from the previous phase and boundaries with parallel work. Never fabricate a sign-off, tests, credentials, data or deployment status. If the user delegates a low-risk decision, record the delegation and chosen default; for a material unknown or conflicting instructions, block affected execution until resolved. If the user says "start now", treat that as a request to start the gate unless an existing approval explicitly covers the execution scope.

## 3. Produce a decision record and obtain approval

Return a short decision record with the following stable structure. Use an existing project planning file/format when authorized; otherwise keep the record in the conversation.

- Gate ID / project or topic / stage / scope / source revision or date.
- Goal, measurable acceptance criteria, in-scope and out-of-scope items.
- Confirmed constraints, evidence and reusable assets.
- Decision log: question, options, selected answer, reason, owner or explicit delegation; distinguish assumptions.
- Prerequisites and dependencies; risks, edge cases, mitigation and rollback where applicable.
- Unresolved blockers vs deferred non-blocking items (owner and consequence); relevant skills to load after approval.
- Proposed work sequence, test/verification plan and authorized environment limits.
- Status: `PENDING` (awaiting confirmation), `BLOCKED` (material unknown), or `APPROVED` (explicit user approval of this record or verified equivalent previous approval); include approval reference and scope. `APPROVED` is never inferred from silence.

Ask for approval of the summarized scope and plan; stop affected implementation while pending/blocked. No implementation, commits, deployment, third-party contact or external state changes on the basis of the gate alone. Keep the authorization requirements of the central policies: approval of a design does not automatically authorize publishing or production access.

## 4. Handoff and continuity

After gate approval, load only the necessary domain/planning skills from the index (document why), then proceed with the authorized stage. Carry the approved record to subsequent agents; do not force repeated interviews for the same unchanged, approved scope. Compare final acceptance evidence against the record and reopen it before implementing any material change. If the user refuses the gate, report the pending/blocked state and offer discovery-only help; no silent exemption.

For clearly scoped, reversible minor fixes, factual questions, read-only inspections and continuation of unchanged explicitly approved work, the full gate is not required unless requested via its command or a material decision emerges. Record the reason when classifying such work. Emergencies may use read-only triage and specifically authorized containment under central security policy; once stable, gate any material remediation.

## 5. Interaction examples

- "ابدأ المرحلة السادسة في مندب": inspect approved previous phase and U6 brief; ask the highest-impact missing scope question, then agree acceptance and handoff.
- "/grillme نظام الباقات": uncover subscription lifecycle, exception rules, authorization, existing implementation and acceptance tests before execution.
- "ابدأ موضوع تسويقي جديد": clarify audience, proposition, channels, budget, outcomes and approval; do not pretend it is a software project.
- "أصلح خطأ مطبعيًا في زر": no full gate, unless the fix unexpectedly changes a material contract.

Original Kayan workflow. The upstream mattpocock/grill-me skill remains unchanged.
