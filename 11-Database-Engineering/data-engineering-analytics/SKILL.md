---
name: data-engineering-analytics
description: "Use when design analytical data pipelines, ingest and transform batch or streaming data, model a warehouse or lakehouse, enforce data quality, or make datasets reliable for reporting. Do not use for ordinary application database schema or query tuning."
license: LicenseRef-Kayan-Owner-Terms
---
# Data engineering and analytics

## Scope
Build trustworthy, maintainable analytical datasets from operational sources. This skill does not replace application database engineering or product analytics interpretation.

## Workflow
1. **Map the data contract.** Identify source systems, owners, consumers, grain, latency, volume, sensitivity, retention, and freshness expectations. Record authoritative identifiers and semantics.
2. **Choose the smallest suitable design.** Select batch, incremental, or streaming based on business latency and recovery needs. Prefer supported managed services and established project conventions; do not introduce a platform without a reason.
3. **Design ingestion and transformation.** Make jobs idempotent where possible, handle late and duplicate records, define schema evolution, and isolate raw, cleaned, and curated layers.
4. **Model for use.** State table grain, keys, dimensions, measures, and time semantics. Preserve source lineage and avoid ambiguous metric definitions.
5. **Build quality controls.** Validate schema, uniqueness, nullability, referential integrity, freshness, volume anomalies, and reconciliation against the source. Route failures visibly; do not silently drop records.
6. **Plan operations.** Add ownership, access boundaries, cost and performance checks, retry behavior, backfills, alert thresholds, and recovery procedures. Test a representative replay before production use.
7. **Document and hand off.** Publish data contracts, lineage, known limitations, and example queries. Confirm downstream reports use the approved dataset.

## Guardrails
- Minimize sensitive data and apply least-privilege access, retention, and deletion controls.
- Never claim a pipeline is exactly-once unless the end-to-end design and tests establish it.
- Do not backfill or alter production data without explicit authorization and a recovery plan.
- Treat source-of-truth conflicts as a data ownership issue to resolve, not a transformation assumption.

## Output
Provide a concise architecture, key data contracts, quality checks, operational risks, and verification evidence. Name technology choices only after confirming the project environment.

## Provenance
Original Kayan-authored guidance. Consult official documentation for the selected database, warehouse, orchestrator, and transformation tools. License: repository owner terms; see root `LICENSE`. No open-source license grant is implied.
