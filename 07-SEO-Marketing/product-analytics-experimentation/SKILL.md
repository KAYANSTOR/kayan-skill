---
name: product-analytics-experimentation
description: "Use when define product events and metrics, analyze activation or retention funnels, diagnose user journeys, design an A/B test, or interpret product experiment results. Use seo-posthog only for its narrower SEO/PostHog workflows."
license: LicenseRef-Kayan-Owner-Terms
---
# Product analytics and experimentation

## Scope
Plan and interpret product measurement and controlled experiments. This skill is vendor-neutral; it does not configure a particular analytics provider unless the user requests that implementation.

## Workflow
1. **State the product question.** Identify the decision, population, relevant journey, time window, and plausible action for each likely result.
2. **Define the metric contract.** Specify the numerator, denominator, unit of analysis, event properties, inclusion and exclusion rules, time window, segmentation, and source of truth. Distinguish leading indicators from outcomes.
3. **Audit instrumentation.** Check event names, identity rules, duplicate events, missing values, consent state, timezone, and platform parity. Minimize collected data and avoid sensitive attributes.
4. **Analyze the journey.** Inspect acquisition or entry cohorts, conversion steps, activation, retention, and relevant failure paths. Compare like-for-like cohorts and disclose missing or delayed data.
5. **Design experiments only when suitable.** Record the hypothesis, primary metric, guardrails, randomization unit, eligibility, assignment persistence, expected duration, and stopping rule. Check interference, novelty effects, sample-ratio mismatch, and multiple comparisons.
6. **Interpret results.** Report effect size and uncertainty, not only a p-value or dashboard status. Separate statistical evidence from practical value and note limits to generalization.
7. **Recommend action.** Choose ship, iterate, or stop against the pre-agreed decision rule. Record the analysis and any follow-up measurement needed.

## Guardrails
- Never invent event volumes, baselines, sample sizes, or experiment outcomes.
- Do not repeatedly peek and stop when a favorable result appears; use a valid sequential method if continuous monitoring is required.
- Do not run an experiment that withholds essential safety, access, or legally required functionality.
- Confirm consent and applicable privacy requirements before tracking or joining user-level data.

## Output
Provide a reproducible metric definition, a concise analysis with caveats, and the decision the evidence supports. Keep raw personal data out of reports.

## Provenance
Original Kayan-authored guidance. Check the current analytics vendor documentation and statistical method before implementation. License: repository owner terms; see root `LICENSE`. No open-source license grant is implied.
