from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class CatalogTests(unittest.TestCase):
    def test_validator_passes_without_executing_skill_code(self) -> None:
        result = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "validate_catalog.py"), "--root", str(ROOT)],
            text=True,
            capture_output=True,
            check=False,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_validator_ignores_example_snapshot_links_in_fenced_code(self) -> None:
        sys.path.insert(0, str(ROOT / "scripts"))
        try:
            from validate_catalog import markdown_links
            sample = "[actual](reference.md)\n````bash\n[example](.playwright-cli/page.yml)\n```\n````\n~~~text\n[other](generated.yml)\n~~~\n[after](after.md)"
            self.assertEqual(markdown_links(sample), ["reference.md", "after.md"])
        finally:
            sys.path.pop(0)

    def test_registry_matches_skill_count(self) -> None:
        registry = json.loads((ROOT / "registry" / "SKILLS_REGISTRY.json").read_text(encoding="utf-8"))
        actual = list(ROOT.rglob("SKILL.md"))
        self.assertEqual(registry["skill_count"], len(actual))
        self.assertEqual(len(registry["skills"]), len(actual))
        self.assertEqual(sum(item["scope"] == "active-catalog" for item in registry["skills"]), 349)
        self.assertEqual(sum(item["scope"] == "upstream-archive" for item in registry["skills"]), 272)

    def test_all_governance_files_exist(self) -> None:
        for name in ("SECURITY_POLICY.md", "AGENT_COMPATIBILITY.md", "WORKFLOW_POLICY.md"):
            self.assertTrue((ROOT / "00-MASTER" / name).is_file(), name)
        for name in ("SOURCES_MANIFEST.json", "COMPATIBILITY_MATRIX.json"):
            self.assertTrue((ROOT / "registry" / name).is_file(), name)

    def test_index_has_routing_metadata_without_skill_content(self) -> None:
        registry = json.loads((ROOT / "registry" / "SKILLS_REGISTRY.json").read_text(encoding="utf-8"))
        self.assertEqual(registry["agent_read_policy"], "READ_INDEX_FIRST__LOAD_ONE_EXACT_SKILL_ONLY")
        self.assertTrue(registry["skills"])
        for skill in registry["skills"]:
            self.assertTrue(skill["keywords"])
            self.assertRegex(skill["content_sha256"], r"^[0-9a-f]{64}$")
            self.assertNotIn("content", skill)

    def test_selector_uses_index_and_loader_hits_cache(self) -> None:
        selector = ROOT / "scripts" / "select-skill"
        loader = ROOT / "scripts" / "load-skill"
        selected = subprocess.run(
            [sys.executable, str(selector), "--task", "اختبار رحلة المستخدم باستخدام Playwright", "--json"],
            text=True,
            capture_output=True,
            check=False,
        )
        self.assertEqual(selected.returncode, 0, selected.stderr)
        self.assertIn("playwright", selected.stdout.lower())
        with tempfile.TemporaryDirectory() as cache:
            env = {**os.environ, "KAYAN_SKILL_CACHE": cache}
            first = subprocess.run(
                [sys.executable, str(loader), "15-Testing-QA/playwright-testing", "--json"],
                text=True,
                capture_output=True,
                env=env,
                check=False,
            )
            second = subprocess.run(
                [sys.executable, str(loader), "15-Testing-QA/playwright-testing", "--json"],
                text=True,
                capture_output=True,
                env=env,
                check=False,
            )
            self.assertEqual(first.returncode, 0, first.stderr)
            self.assertEqual(second.returncode, 0, second.stderr)
            self.assertEqual(json.loads(first.stdout)["mode"], "source-read-and-cached")
            self.assertEqual(json.loads(second.stdout)["mode"], "cache-hit-source-not-read")


if __name__ == "__main__":
    unittest.main()
