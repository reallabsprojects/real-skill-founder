import tempfile, unittest
from pathlib import Path
from unittest.mock import patch
from test_core import r, GOOD, SOURCE
import test_management as tm
class Hardening(unittest.TestCase):
    def test_directory_aliases(self):
        for a,b in [('Refs/a','refs/b'),('café/a','cafe\u0301/b')]:
            with self.subTest(a=a,b=b), self.assertRaises(r.Failure): r.review({'SKILL.md':GOOD,a:b'a',b:b'b'},SOURCE)
    def test_reserved_windows(self):
        for path in ['COM¹.txt','LPT².md','CON .txt']:
            with self.subTest(path=path), self.assertRaises(r.Failure): r.safe_path(path)
    def test_missing_visibility(self):
        with patch.object(r,'api',return_value={'default_branch':'main'}), self.assertRaises(r.Failure): r.list_tree('demo/repo',None)
    def test_valid_directory(self):
        self.assertIn('refs/b',r.review({'SKILL.md':GOOD,'refs/a':b'a','refs/b':b'b'},SOURCE)['files'])
class UpdateHardening(unittest.TestCase):
    setUp=tm.Lifecycle.setUp
    act=tm.Lifecycle.act
    def test_stage_changes_during_update(self):
        import rsf as core
        from unittest.mock import patch
        s=self.root/'next'; core.stage(s,{'SKILL.md':tm.GOOD+b'Next'},dict(self.source,commit='c'*40))
        # Generate approval on the original package, then swap stage after the old copy is archived.
        approval=self.act('update',stage=s)['approval_sha256']
        real_install=core.install
        def swap(stage,project,agent,digest):
            import shutil
            shutil.rmtree(s); core.stage(s,{'SKILL.md':tm.GOOD+b'Other'},dict(self.source,commit='d'*40))
            return real_install(stage,project,agent,digest)
        with patch.object(core,'install',side_effect=swap), self.assertRaises(core.Failure): self.act('update',stage=s,approve=approval)
        self.assertTrue(self.dest.exists())
