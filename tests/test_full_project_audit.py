"""Exercise skill routing, index integrity, and audit ledger edge cases."""
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
ID = "01-Core-Workflows/kayan-full-project-audit"
SKILL = ROOT / ID
CHECK = SKILL / "scripts/check_coverage.py"


def document(items, snapshot="repo@sha:full", universe="files"):
    return {"snapshot": snapshot, "universe": universe, "items": items}


def reviewed(key):
    return {"id": key, "status": "reviewed", "evidence": f"{key}:1", "reviewer": "qa"}


class AuditTests(unittest.TestCase):
    def run_check(self, inventory, ledger):
        with tempfile.TemporaryDirectory() as tmp:
            paths = [Path(tmp) / name for name in ("inventory.json", "ledger.json")]
            for path, payload in zip(paths, (inventory, ledger)):
                path.write_text(json.dumps(payload), encoding="utf-8")
            result = subprocess.run([sys.executable, str(CHECK), *map(str, paths)], capture_output=True, text=True)
        return result.returncode, json.loads(result.stdout or result.stderr)

    def select(self, task, stage="routine"):
        result = subprocess.run([sys.executable, str(ROOT / "scripts/select-skill"), "--task", task,
                                 "--stage", stage, "--json"], capture_output=True, text=True, check=True)
        return json.loads(result.stdout)[0]["id"]

    def test_index_and_routing(self):
        records = json.loads((ROOT / "registry/SKILLS_REGISTRY.json").read_text())["skills"]
        entry = next(record for record in records if record["id"] == ID)
        self.assertEqual(entry["content_sha256"], hashlib.sha256((SKILL / "SKILL.md").read_bytes()).hexdigest())
        self.assertEqual(entry["source"]["repository"], "Kayan Soft (original)")
        self.assertFalse(entry["source"]["copied_verbatim"])
        for task in ("فحص المشروع بالكامل", "full project audit", "/kayan-full-project-audit full",
                     "/kayan-full-project-audit phase", "/kayan-full-project-audit diff"):
            self.assertEqual(self.select(task), ID)
        self.assertEqual(self.select("/kayan-full-project-audit phase", "new-phase"), "01-Core-Workflows/kayan-grillme")
        with tempfile.TemporaryDirectory() as cache:
            for mode in ("source-read-and-cached", "cache-hit-source-not-read"):
                proc = subprocess.run([sys.executable, str(ROOT / "scripts/load-skill"), ID,
                                       "--cache-dir", cache, "--json"], capture_output=True, text=True, check=True)
                self.assertEqual(json.loads(proc.stdout)["mode"], mode)
        routes = (SKILL / "references/routing.md").read_text()
        for target in re.findall(r"`(\d{2}-[^ `]+)`", routes):
            self.assertTrue(any(item["id"] == target for item in records), target)

    def test_complete_with_exclusions(self):
        code, result = self.run_check(document([{"id": "src"}, {"id": "binary", "excluded_reason": "vendor"}]),
                                      document([reviewed("src")]))
        self.assertEqual(code, 0)
        self.assertEqual(result["coverage_rate"], 100)
        self.assertEqual(result["excluded"], 1)

    def test_unreviewed_not_counted(self):
        ids = ["a", "b", "c", "d", "e"]
        code, result = self.run_check(document([{"id": x} for x in ids]), document([
            reviewed("a"), {"id": "b", "status": "skipped", "reason": "binary"},
            {"id": "c", "status": "blocked", "reason": "missing access"},
            {"id": "d", "status": "pending", "reason": "unassigned"},
        ]))
        self.assertEqual(code, 1)
        self.assertEqual(result["coverage_rate"], 20)
        self.assertEqual(result["pending"], 2)
        self.assertEqual(result["missing_ids"], ["e"])

    def test_invalid_ledgers(self):
        inventory = document([{"id": "a"}, {"id": "b", "excluded_reason": "vendor"}])
        variants = [
            document([reviewed("a"), reviewed("a")]), document([reviewed("b")]),
            document([reviewed("unknown")]), document([{"id": "a", "status": "reviewed"}]),
            document([{"id": "a", "status": "skipped"}]), document([{"id": "a", "status": []}]),
            document([reviewed("a")], snapshot="other"), document([reviewed("a")], universe="requirements"),
        ]
        for ledger in variants:
            with self.subTest(ledger=ledger):
                self.assertEqual(self.run_check(inventory, ledger)[0], 2)
        self.assertEqual(self.run_check(document([{"id": "a"}, {"id": "a"}]), document([]))[0], 2)

    def test_empty_is_not_100_percent(self):
        code, result = self.run_check(document([]), document([]))
        self.assertEqual(code, 0)
        self.assertIsNone(result["coverage_rate"])
        self.assertEqual(result["status"], "N/A")

    def test_diff_path_status_ids_do_not_collide(self):
        ids = ["src/a.py:deleted", "src/a.py:untracked"]
        code, result = self.run_check(document([{"id": x} for x in ids], snapshot="repo@sha:diff"),
                                      document([reviewed(x) for x in ids], snapshot="repo@sha:diff"))
        self.assertEqual(code, 0)
        self.assertEqual(result["reviewed"], 2)
