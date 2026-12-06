---
name: kayan-flutter-uiux
description: "Use for advanced Flutter UI/UX, reusable components, Arabic RTL, motion, effects and AI assistant UI via the separately installed Kayan Flutter toolkit."
license: LicenseRef-Kayan-Owner-Terms
---
# Kayan Flutter UI/UX router

Use the separate authenticated Kayan Flutter toolkit checkout rather than cloning third-party archives into the main skills registry. Its approved local directory is supplied by the owner or project configuration. Do not request secrets or embed credentials.

## Workflow
1. Locate the owner's installed toolkit checkout. If unavailable, request its authorized local path or Git access; do not assume private content is publicly available.
2. Read its AGENTS.md and catalogs/toolkit-skills.json. Run its scripts/select_skills.py with the task keywords; read only relevant skill files and implementation code.
3. Verify the toolkit commit is approved, inspect existing project architecture, and choose the smallest compatible implementation. Preserve project branding, business state and dependency policies.
4. Run flutter analyze, widget tests, RTL/light/dark/large-text checks, and profile effects on target devices. Do not use unverified preview APIs in production without approval.
5. Report actual tests, failures, missing integrations and upstream licensing constraints.

The toolkit is maintained separately in a private repository. No private source or assets are copied here. Access and runtime compatibility must be verified in each environment.
