---
name: playwright-testing
description: "اختبر رحلات المستخدم الحقيقية بالمتصفح، من التفاعل على الجوال وسطح المكتب إلى إثبات الحفظ وجمع أدلة القبول."
license: LicenseRef-Kayan-Owner-Terms
---
# playwright-testing

## Scope
Test browser user journeys. Apply only when relevant to the requested task; inspect the existing project and installed versions first.

## Implementation workflow
1. Identify the affected boundaries, existing conventions, dependencies and failure modes.
2. Use role based locators isolated data and deterministic waits.
3. Run the real journey in the authorized environment; do not change application code unless requested.
4. Run Chromium and relevant mobile viewport tests. See [real-journey acceptance](references/real-journey-acceptance.md) for evidence, mobile coverage, and the KayanStor registration example.

## Acceptance criteria
- The implementation satisfies the stated scope and the verification step above with recorded evidence.
- Error handling, authorization and data integrity are verified wherever applicable.
- No secrets are exposed; no external deployment, destructive operation or unrelated change is performed without explicit authorization.
- Report tests actually run, remaining risks and rollback or recovery procedure where applicable.

## Reference and provenance
Original Kayan-authored guidance, not copied from upstream. Consult the applicable version-specific official documentation before implementation. Starting reference: https://playwright.dev/docs/intro
License: repository owner terms; see root LICENSE. No open-source license grant is implied.
