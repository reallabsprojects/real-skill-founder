import contextlib
import io
import json
import sys
import stat
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from types import SimpleNamespace
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'real-skill-founder/scripts'))
import rsf as r

GOOD=b'---\nname: example\ndescription: Fixture only\n---\nReview the task.\n'
SOURCE={'repository':'demo/repo','path':'skills/example','commit':'a'*40}

class SafetyRegressions(unittest.TestCase):
    def test_device_names(self):
        for name in ('CONIN$','conout$.txt','CONIN$ .md'):
            with self.subTest(name=name), self.assertRaises(r.Failure):
                r.safe_path(name)

    def test_reparse_metadata_without_path_is_junction(self):
        fake=SimpleNamespace(lstat=lambda: SimpleNamespace(
            st_mode=stat.S_IFDIR, st_file_attributes=stat.FILE_ATTRIBUTE_REPARSE_POINT))
        self.assertTrue(r.redirected(fake))

    def test_missing_path(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertFalse(r.redirected(Path(d)/'missing'))

    def test_approval_and_install_preflight_redirect(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d); stage=root/'stage'; project=root/'project'; project.mkdir()
            r.stage(stage,{'SKILL.md':GOOD},SOURCE)
            valid=r.approval_request(stage,project,'codex')['approval_sha256']
            foreign=root/'foreign'; foreign.mkdir()
            try: (project/'.agents').symlink_to(foreign, target_is_directory=True)
            except OSError: self.skipTest('symbolic link creation unavailable')
            with self.assertRaises(r.Failure):
                r.approval_request(stage,project,'codex')
            with self.assertRaises(r.Failure):
                r.install(stage,project,'codex',valid)
            self.assertFalse(list(foreign.iterdir()))

    def test_approval_file_redirect_rejected(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d); stage=root/'stage'; project=root/'project'; project.mkdir()
            r.stage(stage,{'SKILL.md':GOOD},SOURCE)
            report=stage/'review.json'; foreign=root/'report.json'; report.rename(foreign)
            try: report.symlink_to(foreign)
            except OSError: self.skipTest('symbolic link creation unavailable')
            with self.assertRaises(r.Failure): r.approval_request(stage,project,'codex')

    def test_missing_repo_name_does_not_prevent_later_recommendation(self):
        with patch.object(r,'api',return_value={'items':[{'private':False},{'private':False,'full_name':'demo/repo'}]}), \
             patch.object(r,'list_tree',return_value=('/repos/demo/repo','a'*40,[])) as tree:
            result=r.inspect_candidates('example',2)
        tree.assert_called_once_with('demo/repo',None)
        self.assertTrue(result['incomplete'])
        self.assertEqual(len(result['skipped']),1)

    def test_reparse_target_approval_rejected_preflight(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d); stage=root/'stage'; project=root/'project'; project.mkdir()
            r.stage(stage,{'SKILL.md':GOOD},SOURCE)
            # The runtime canonicalizes the project before checking target paths.
            # Hosted Windows temp paths may use aliases; explicitly exercise one
            # here and match the canonical path so the simulated reparse point
            # really reaches the rejection branch on every platform.
            alias=project/'..'/'project'
            canonical=project.resolve(strict=True)
            self.assertEqual(alias.resolve(strict=True),canonical)
            original=r.redirected
            with patch.object(r,'redirected',side_effect=lambda p: p==canonical/'.agents' or original(p)) as probe:
                with self.assertRaises(r.Failure): r.approval_request(stage,alias,'codex')
                probe.assert_any_call(canonical/'.agents')
            self.assertFalse((project/'.agents').exists())

    def test_bad_tree_provider_response(self):
        for entries in (None, {}, ['invalid'], [{'path':{'bad':1},'type':'blob'}]):
            responses=[{'private':False,'default_branch':'main'},
                       {'sha':'a'*40,'commit':{'tree':{'sha':'b'*40}}},
                       {'tree':entries,'truncated':False}]
            with self.subTest(entries=entries), patch.object(r,'api',side_effect=responses), self.assertRaises(r.Failure):
                r.list_tree('demo/repo',None)

    def test_discover_regular_files_only(self):
        entries=[{'path':'one/SKILL.md','type':'blob','mode':'100644'},
                 {'path':'link/SKILL.md','type':'blob','mode':'120000'}]
        out=io.StringIO()
        with patch.object(r,'list_tree',return_value=('/repos/demo/repo','a'*40,entries)), \
             patch.object(sys,'argv',['rsf.py','discover','demo/repo']), contextlib.redirect_stdout(out):
            self.assertEqual(r.main(),0)
        self.assertEqual(json.loads(out.getvalue())['skills'],['one/SKILL.md'])
