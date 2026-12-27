---
name: product-discovery
description: "Use when clarify a product problem before implementation, conduct user discovery, define outcomes, prioritize opportunities, or write a product brief or PRD. Do not use for decomposing an already-approved implementation plan."
license: LicenseRef-Kayan-Owner-Terms
---
# Product discovery

## Scope
Turn an uncertain product request into a testable problem definition and a decision-ready brief. This skill covers discovery and prioritization, not code architecture or task-by-task implementation planning.

## Workflow
1. **Clarify the decision.** Identify the intended user, their context, the problem, business constraints, and the decision the work must enable. Separate facts, hypotheses, and unknowns.
2. **Choose proportionate research.** Use existing support, analytics, and interview evidence first. Propose interviews, observation, or prototype tests only when they can resolve a material uncertainty. Do not fabricate customer evidence.
3. **Define the opportunity.** Describe the user problem in their terms. Record affected segments, frequency, severity, current workaround, and evidence quality where known.
4. **Set outcomes and guardrails.** Name a measurable user or business outcome, a baseline if available, a target or decision threshold, and metrics that must not regress. Do not invent numeric targets.
5. **Compare options.** Include doing nothing and a smaller alternative. State expected value, effort, risks, assumptions, and reversibility. Recommend a prioritization method only when it fits the decision.
6. **Write the brief.** Include context, target user, problem, evidence, goals and non-goals, proposed direction, alternatives, requirements, open questions, risks, and a validation plan. Mark unknowns explicitly.
7. **Review before handoff.** Check that requirements follow from evidence, scope is bounded, success can be observed, and no implementation detail has been mistaken for a user need.

## Boundaries
- Obtain authorization before contacting users, accessing private analytics, or changing a roadmap or external system.
- Treat legal, medical, financial, and safety-critical product decisions as requiring qualified review.
- Do not claim statistical confidence from small or biased samples.
- Hand off an approved brief to the repository's planning or engineering workflow for implementation decomposition.

## Output
Return a concise decision brief, with assumptions and unresolved questions separated from validated findings. Cite internal evidence by its actual source and date when available.

## Provenance
Original Kayan-authored guidance. Consult current product research references and the project's own evidence. License: repository owner terms; see root `LICENSE`. No open-source license grant is implied.
