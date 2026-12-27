---
name: terraform-infrastructure-as-code
description: "Use when create or review Terraform or OpenTofu infrastructure-as-code, manage reusable modules and environments, plan cloud changes, or diagnose state and drift. Do not use as a provider-specific deployment guide."
license: LicenseRef-Kayan-Owner-Terms
---
# Terraform infrastructure as code

## Scope
Plan, review, and maintain declarative infrastructure safely. Confirm the provider, tool version, backend, and repository conventions before suggesting commands or configuration.

## Workflow
1. **Inspect the project.** Read existing modules, version constraints, provider configuration, state backend, workspaces or environment layout, and CI validation. Do not initialize against a remote backend without authorization.
2. **Define boundaries.** Identify ownership, resource lifecycle, naming, tags, network exposure, identity, secrets, and dependencies. Separate environments and credentials.
3. **Design reusable configuration.** Prefer small composable modules with explicit inputs, outputs, validation, and pinned provider/module versions. Avoid unnecessary abstraction and hidden defaults.
4. **Protect state.** Use an approved remote backend with encryption, access control, locking, and backup. Never commit state, plan files containing secrets, or credentials. Treat state moves and imports as high-risk changes.
5. **Validate locally.** Run formatting, initialization without applying, validation, linting and policy checks as available. Review the complete plan for replacement, deletion, public exposure, privilege expansion, and cost impact.
6. **Apply only when authorized.** Require explicit approval for changes to shared or production infrastructure. Use the same reviewed plan where the tool supports saved plans, and capture the resulting state or deployment evidence safely.
7. **Recover and document.** Define rollback limits, drift handling, import procedure, ownership, and emergency access. Infrastructure changes may not be reversible; state recovery is not equivalent to restoring a service.

## Guardrails
- Never run `apply`, destroy, state mutation, or cloud CLI writes without explicit authorization for the target environment.
- Do not assume a plan is safe because it reports no syntax errors.
- Do not expose provider credentials or secret values in logs, plans, examples, or generated files.
- Stop when the backend, account, region, or target environment is ambiguous.

## Output
Report files changed, validation commands and results, plan risks, authorization needed, and a rollback or recovery outline.

## Provenance
Original Kayan-authored guidance. Use current official Terraform/OpenTofu and provider documentation. License: repository owner terms; see root `LICENSE`. No open-source license grant is implied.
