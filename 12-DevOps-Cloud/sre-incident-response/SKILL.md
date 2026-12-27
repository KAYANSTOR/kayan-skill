---
name: sre-incident-response
description: "Use when define service reliability targets, prepare or coordinate an incident response, diagnose a production outage, write a blameless post-incident review, or plan reliability improvements. Do not use for routine monitoring setup or disaster-recovery planning alone."
license: LicenseRef-Kayan-Owner-Terms
---
# SRE and incident response

## Scope
Help teams operate reliable services and respond to production incidents. This complements, rather than replaces, monitoring, alerting, and disaster-recovery skills.

## Reliability workflow
1. Identify user-facing service indicators and define measurable SLIs. Set SLOs from user needs, current capability, and business risk; do not invent targets.
2. Define error-budget policy and operational ownership. Ensure alerts signal actionable user impact rather than every internal anomaly.
3. Check dependency maps, runbooks, escalation roles, access, communication channels, and rollback mechanisms before an incident.

## Incident workflow
1. Declare an incident when impact warrants it. Assign an incident lead, operations lead, and communications owner as appropriate.
2. Establish impact, scope, start time, affected services and users, and known unknowns. Maintain a timestamped log and communicate at an agreed cadence.
3. Stabilize first. Prefer reversible mitigations, feature disablement, or rollback over speculative changes. Preserve evidence and protect data integrity.
4. Verify recovery from the user's perspective. Check error rates, latency, queues, data consistency, and dependent services before resolving.
5. Complete a blameless review. Record a factual timeline, contributing conditions, detection and response gaps, customer impact, and prioritized actions with owners and due dates.
6. Track corrective work to closure and update alerts, runbooks, tests, and SLOs based on evidence.

## Guardrails
- Do not make destructive or production changes without the incident authority and the applicable approval process.
- Do not include secrets, personal data, or unsupported blame in incident reports.
- Keep facts, hypotheses, and root-cause confidence distinct. A single apparent trigger may not explain systemic causes.
- Escalate security, privacy, safety, and regulated-data incidents through the relevant response process.

## Output
Provide incident status or review in a concise structure: impact, timeline, actions, recovery evidence, unresolved risks, and owned follow-ups.

## Provenance
Original Kayan-authored guidance. Follow current SRE references and the service's own incident policy. License: repository owner terms; see root `LICENSE`. No open-source license grant is implied.
