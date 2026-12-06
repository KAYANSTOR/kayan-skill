---
name: kayan-flutter-toolkit
description: Use when developing Flutter UI, Arabic RTL, responsive layouts, animations, GPU effects, AI chat interfaces, or widget and visual quality tests with the private Kayan Flutter toolkit.
---

# Kayan Flutter Toolkit

The canonical source is [KAYANSTOR/kayan-flutter-uiux](https://github.com/KAYANSTOR/kayan-flutter-uiux). This router does not duplicate or redistribute its 80 skills or archived third-party assets.

## Procedure

1. Read the host repository and central security/workflow policies. Do not modify the host or install dependencies without authorization.
2. Locate an authorized local checkout of the toolkit, pinned to a reviewed full commit. If unavailable, ask the host operator to authorize access and use the toolkit's documented light checkout procedure. Never embed credentials in URLs, skill files or logs.
3. Read AGENTS.md and catalogs/toolkit-skills.json in that checkout. Inspect scripts/select_skills.py before running it. Select only the relevant skills, then read their SKILL.md files and referenced implementations.
4. Prefer the toolkit's reusable packages where compatible with the host. Check SDK constraints and licenses before any dependency change. Preserve the host's business logic, brand, Arabic RTL, dark/light modes, accessibility and reduced-motion behavior.
5. Run the affected Flutter analysis and widget tests. Use reviewed visual baselines and physical-device profile measurements before claiming visual/performance readiness. Distinguish tested APIs from demonstrations and pending work.

The currently approved base reference for the router is ca8e24200f1fc82e729363998107ed7ba4e68915. Later toolkit revisions require review. Agent-specific installation and discovery instructions are in docs/AGENT_INTEGRATION.md in that checkout.
