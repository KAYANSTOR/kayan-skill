---
name: privacy-data-governance
description: "Use when map personal or sensitive data, define purpose and retention, review data minimization and access, plan deletion or subject-request workflows, or assess privacy implications of a product or data pipeline. Not a substitute for legal advice or security testing."
license: LicenseRef-Kayan-Owner-Terms
---
# Privacy and data governance

## Scope
Create an operational inventory and controls for personal and sensitive data. Apply the laws, contracts, and internal policies that actually govern the organization; do not infer jurisdiction or legal basis.

## Workflow
1. **Establish scope.** Identify product, data flows, affected people, processing purpose, jurisdictions, processors, and accountable owner. Ask for missing facts that change the assessment.
2. **Inventory data.** For each field or dataset, record category, source, purpose, sensitivity, access roles, recipients, storage location, retention trigger, deletion behavior, and downstream copies.
3. **Minimize collection.** Challenge each field and use. Prefer aggregation, pseudonymization, or local processing where suitable. Do not treat pseudonymous data as automatically anonymous.
4. **Review lifecycle controls.** Check notice and consent where applicable, purpose limitation, least privilege, encryption expectations, retention and deletion, backups, exports, logs, analytics, and processor boundaries.
5. **Plan user and operator workflows.** Define how access, correction, export, restriction, and deletion requests are authenticated, propagated, audited, and handled across systems, subject to applicable rules.
6. **Assess changes.** Identify new data, new uses, new recipients, cross-border transfers, model training or inference use, and changed retention. Route material or regulated risks to privacy counsel or the designated privacy owner.
7. **Record decisions.** Keep a data map, control owners, unresolved risks, review date, and evidence. Revisit it when systems or purposes change.

## Guardrails
- Do not claim legal compliance or determine a lawful basis without jurisdiction-specific qualified review.
- Never expose personal data in examples or reports; use synthetic or properly minimized samples.
- Do not collect or access production data merely to complete this assessment.
- Coordinate security vulnerabilities through authorized security processes; this skill does not authorize testing.

## Output
Return a concise data-flow inventory and prioritized control gaps, with assumptions, owners, and decisions requiring privacy or legal review clearly marked.

## Provenance
Original Kayan-authored guidance. Consult current regulator guidance, applicable law, contracts, and internal policy. License: repository owner terms; see root `LICENSE`. No open-source license grant is implied.
