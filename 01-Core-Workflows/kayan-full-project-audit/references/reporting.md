# Audit report and coverage contract

Keep each universe separate: files, phase requirements, journeys, mandatory tests/checks, and applicable domains. Record the scope snapshot (repository/revision/mode and dirty-state fingerprint if applicable); use the same snapshot identifier in inventories and ledgers. Freeze IDs and exclusions before assigning work. Excluded IDs need a reason in the inventory; retain them even when not eligible. A skipped or blocked eligible item remains in the denominator.

For each universe, create two UTF-8 JSON files outside the target repository (examples):

```json
{"snapshot":"repo@sha:full","universe":"files","items":[{"id":"src/app.ts"},{"id":"vendor/binary","excluded_reason":"vendored binary"}]}
```

```json
{"snapshot":"repo@sha:full","universe":"files","items":[{"id":"src/app.ts","status":"reviewed","evidence":"src/app.ts:1-80; import and error flow checked","reviewer":"backend"}]}
```

Each eligible ID has exactly one ledger row. Status is `reviewed`, `skipped`, `blocked` or `pending`; reviewed rows require evidence and reviewer; all other rows require reason. Excluded IDs are inventory-only. Run:

```bash
python3 /path/to/kayan-full-project-audit/scripts/check_coverage.py inventory.json ledger.json
```

Exit 0 means all eligible units reviewed (empty universe is N/A, not 100%). Exit 1 means partial coverage. Exit 2 means invalid ledger/inventory (duplicates, unknown/excluded rows, mismatched snapshot/universe, malformed schema). The tool calculates only declared coverage; independently verify that the frozen inventory is exhaustive and evidence is truthful. Missing rows count as pending and are listed. Coverage = reviewed / eligible * 100; report total inventory, excluded, eligible, reviewed, skipped, blocked, pending and coverage rate per universe.

## Unified report structure

1. Scope, pinned revision/dirty state, mode, requirement source, exclusions, permissions; tools/versions, loaded skill IDs and reason.
2. Architecture and interfaces, actors, data/dependency map with source/graph confidence.
3. Coverage table with separate rows per universe and relevant domain; attach inventory/ledger paths and checker output. Distinguish static-only from executed testing.
4. Finding records: ID, title, severity P0–P3, confidence/status, domain, exact evidence path/line/revision and reproduction or reason not run, affected roles/flows, impact, root cause, permanent proposed fix, dependency, acceptance test and reviewer/verifier disposition. Do not expose secrets.
5. Requirement matrix: requirement ID/source, implementation/API/data evidence, status (implemented-and-tested, static-only, incomplete, missing, mocked/unwired, blocked, N/A), acceptance evidence, linked finding. Unspecified requirements remain unknown.
6. Test/environment results: command, environment, exit/result (PASS/FAIL/BLOCKED/SKIPPED), output reference, limit; never fabricate result.
7. Verification: independent agent or self-check, reviewer identities, sample and all P0/P1/disputed finding resolutions, unverified areas and scope drift.
8. Prioritized remediation stages with dependencies, risks, durable fixes, acceptance criteria and rollback where relevant. No target changes unless separately authorized.
9. Audit status (COMPLETE/PARTIAL/BLOCKED), project readiness separately, remaining unknowns and next action. Complete requires reviewed eligible universe, reconciled requirements and evidence, completed independent verification or transparently reported unavailable independent verifier (then report PARTIAL if independence is required); no unresolved mandatory checks. Findings may remain open even if audit work is complete.
