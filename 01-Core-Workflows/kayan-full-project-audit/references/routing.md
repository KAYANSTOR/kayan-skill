# Specialist routing

Choose only the relevant skills from the registry, one exact ID at a time. This table is a routing map, not a checklist to preload. If an ID is unavailable, use the selector to resolve the equivalent indexed skill or report the gap; do not scan all skills.

| Need | Indexed ID |
|---|---|
| New scope or material implementation decision | `01-Core-Workflows/kayan-grillme` |
| Git diff review | `01-Core-Workflows/alibaba-open-code-review/open-code-review-delegate` |
| Dependency/architecture map and cross-module tracing | `06-Code-Analysis/graphify` |
| Parallel workers | `01-Core-Workflows/superpowers/dispatching-parallel-agents` |
| Consolidation | `02-Architecture-Quality/multi-reviewer-patterns` |
| Completion claims | `01-Core-Workflows/verification-before-completion` |
| Code quality | `02-Architecture-Quality/code-review-and-quality` |
| Architecture | `02-Architecture-Quality/architecture-patterns` |
| API contracts | `02-Architecture-Quality/api-design-principles` |
| Schema, migrations, transactions | `11-Database-Engineering/database-schema-design`, `11-Database-Engineering/database-migrations`, `11-Database-Engineering/database-transactions` |
| Security / tenant boundaries | `08-Security-Auditing/security-audit-27`, `13-SaaS-Architecture/tenant-isolation`, `13-SaaS-Architecture/rbac-abac` |
| UI/UX behavior | `02-Architecture-Quality/ui-ux-behavior-qa-audit` |
| Performance | `02-Architecture-Quality/performance-optimization` |
| Integrations | `14-API-Integrations/integration-resilience`, `14-API-Integrations/webhook-engineering` |
| CI and operational readiness | `12-DevOps-Cloud/github-actions-cicd`, `12-DevOps-Cloud/production-monitoring` |
| Real browser journeys / API tests | `15-Testing-QA/playwright-testing`, `15-Testing-QA/api-contract-testing` |
| Flutter journey | `15-Testing-QA/flutter-integration-testing` |

## OCR delegation contract

Check `ocr --version` and availability. Follow the indexed OCR skill for preview, rules, actual diffs, classification and fallback for CLI versions. OCR delegates analysis to the host model, not necessarily parallel agents; do not conflate the two. No separate OCR model key is required, but host quotas apply. Never invoke OCR native review as a silent replacement. Use identical target flags for preview/rules and preserve OCR's explicit exclusions. Where a full or phase audit has no actual change range, perform source review and mark OCR not applicable to that subset; do not create a fake root commit. In diff mode if OCR is unavailable, report the missing prerequisite; a separately authorized direct Git comparison is a clearly labeled alternative, never an OCR review.

## Graphify contract

Select Graphify for large or structural investigations; prefer an existing compatible graph. Record graph revision/freshness, covered paths and edge confidence. Reconcile inferred/ambiguous edges with source and check whether the graph misses dynamic routes, generated calls, migrations or external dependencies. Never count graph nodes as reviewed files. Respect the central security policy above any automatic installation or outbound push instructions from a specialist skill.
