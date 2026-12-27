"""Private, offline regression fixtures: no real secret or external skill execution."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

CLI = Path(__file__).resolve().parents[1] / "real-skill-founder/scripts/rsf.py"
GOOD = "---\nname: example\ndescription: Synthetic local fixture\n---\nRead documentation.\n".encode()

class HardLinkPrivacyCLI(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="rsf-local-qa-")
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.candidate = self.root / "example"
        self.candidate.mkdir()
        (self.candidate / "SKILL.md").write_bytes(GOOD)
        self.stage = self.root / "stage"
        self.project = self.root / "project"
        self.project.mkdir()
        self.flags = ("--project", self.project, "--agent", "codex")
        self.dest = self.project / ".agents/skills/example"
        self.env = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1"}
        self.env.pop("GITHUB_TOKEN", None)

    def cli(self, *args, fail=False):
        result = subprocess.run(
            [sys.executable, str(CLI), *map(str, args)],
            capture_output=True, text=True, timeout=20, env=self.env)
        if fail:
            self.assertEqual(result.returncode, 1, result.stderr)
            self.assertIn("Hard-linked file prohibited", result.stderr)
            self.assertEqual(result.stdout.strip(), "")
            return result
        self.assertEqual(result.returncode, 0, result.stderr)
        return json.loads(result.stdout)

    def setup_stage(self):
        self.cli("prepare-local", self.candidate, "--out", self.stage)

    def setup_installed_fixture(self):
        self.setup_stage()
        approval = self.cli("approval", self.stage, *self.flags)["approval_sha256"]
        self.cli("install", self.stage, *self.flags, "--approve", approval)

    def link(self, source, alias):
        try:
            os.link(source, alias)
        except (OSError, NotImplementedError):
            self.skipTest("hard link creation unavailable on this filesystem")
        self.assertGreater(source.stat().st_nlink, 1)

    def link_existing(self, file, name):
        outside = self.root / name
        before = file.read_bytes()
        file.rename(outside)
        self.link(outside, file)
        return outside, before

    def test_prepare_refuses_local_alias_without_stage(self):
        outside = self.root / "synthetic-outside.txt"
        outside.write_text("NOT-A-REAL-SECRET", encoding="utf-8")
        self.link(outside, self.candidate / "alias.txt")
        self.cli("prepare-local", self.candidate, "--out", self.stage, fail=True)
        self.assertFalse(self.stage.exists())
        self.assertEqual(outside.read_text(), "NOT-A-REAL-SECRET")

    def test_approval_and_install_refuse_staged_alias(self):
        self.setup_stage()
        original = self.cli("approval", self.stage, *self.flags)["approval_sha256"]
        outside, before = self.link_existing(self.stage / "skill/SKILL.md", "staged-outside.txt")
        self.cli("approval", self.stage, *self.flags, fail=True)
        self.cli("install", self.stage, *self.flags, "--approve", original, fail=True)
        self.assertFalse(self.dest.exists())
        self.assertEqual(outside.read_bytes(), before)

    def test_approval_refuses_review_record_alias(self):
        self.setup_stage()
        outside, before = self.link_existing(self.stage / "review.json", "review-outside.json")
        self.cli("approval", self.stage, *self.flags, fail=True)
        self.assertEqual(outside.read_bytes(), before)

    def test_inventory_skips_linked_skill_metadata(self):
        self.setup_installed_fixture()
        outside, before = self.link_existing(self.dest / "SKILL.md", "inventory-outside.md")
        self.assertEqual(self.cli("list", *self.flags)["skills"], [])
        self.assertEqual(outside.read_bytes(), before)

    def test_verify_and_remove_refuse_managed_payload_alias(self):
        self.setup_installed_fixture()
        original = self.cli("remove", "example", *self.flags)["approval_sha256"]
        outside, before = self.link_existing(self.dest / "SKILL.md", "managed-outside.md")
        self.cli("verify", "example", *self.flags, fail=True)
        self.cli("remove", "example", *self.flags, "--approve", original, fail=True)
        self.assertTrue(self.dest.exists())
        self.assertFalse((self.project / ".rsf-vault").exists())
        self.assertEqual(outside.read_bytes(), before)

    def test_verify_refuses_managed_record_alias(self):
        self.setup_installed_fixture()
        outside, before = self.link_existing(self.dest / ".real-skill-founder.json", "record-outside.json")
        self.cli("verify", "example", *self.flags, fail=True)
        self.assertTrue(self.dest.exists())
        self.assertEqual(outside.read_bytes(), before)

    def test_restore_refuses_archive_alias(self):
        self.setup_installed_fixture()
        approval = self.cli("remove", "example", *self.flags)["approval_sha256"]
        removed = self.cli("remove", "example", *self.flags, "--approve", approval)
        archive = Path(removed["quarantined"])
        args = ("restore", "example", *self.flags, "--archive-id", removed["archive_id"])
        old = self.cli(*args)["approval_sha256"]
        outside, before = self.link_existing(archive / "SKILL.md", "archived-outside.md")
        self.cli(*args, "--approve", old, fail=True)
        self.assertFalse(self.dest.exists())
        self.assertTrue(archive.exists())
        self.assertEqual(outside.read_bytes(), before)

    def test_real_nonlinked_fixture_lifecycle_unchanged(self):
        self.setup_installed_fixture()
        self.assertEqual(self.cli("verify", "example", *self.flags)["status"], "manifest-matches")
        self.assertEqual(self.cli("list", *self.flags)["skills"][0]["name"], "example")
        self.assertEqual((self.dest / "SKILL.md").read_bytes(), GOOD)

if __name__ == "__main__":
    unittest.main()
