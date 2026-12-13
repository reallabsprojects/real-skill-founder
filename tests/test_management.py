import sys, tempfile, unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'real-skill-founder/scripts'))
import rsf as r
import management as m
GOOD=b'---\nname: example\ndescription: Example\n---\nReview the task.\n'
class Lifecycle(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(); self.addCleanup(self.tmp.cleanup); self.root=Path(self.tmp.name); self.p=self.root/'project'; self.p.mkdir(); self.s=self.root/'stage'; self.source={'repository':'demo/repo','path':'skills/example','commit':'a'*40}
        r.stage(self.s,{'SKILL.md':GOOD},self.source); self.dest=Path(r.install(self.s,self.p,'codex',r.approval_request(self.s,self.p,'codex')['approval_sha256'])['installed'])
    def act(self,operation,**kwargs): return m.action(r,self.p,'codex','example',operation,**kwargs)
    def approved(self,operation,**kwargs): return self.act(operation,approve=self.act(operation,**kwargs)['approval_sha256'],**kwargs)
    def test_verify(self): self.assertEqual(m.verify(r,self.p,'codex','example')['status'],'manifest-matches')
    def test_tamper(self):
        (self.dest/'SKILL.md').write_bytes(GOOD+b'changed')
        with self.assertRaises(r.Failure): self.act('remove')
    def test_remove_restore(self):
        self.act('remove'); self.assertTrue(self.dest.exists()); result=self.approved('remove'); self.assertFalse(self.dest.exists()); self.assertEqual(len(m.archives(r,self.p,'codex','example')),1); self.approved('restore',archive_id=result['archive_id']); self.assertEqual((self.dest/'SKILL.md').read_bytes(),GOOD)
    def test_update(self):
        s=self.root/'new'; r.stage(s,{'SKILL.md':GOOD+b'New'},dict(self.source,commit='b'*40)); result=self.approved('update',stage=s); self.assertEqual((self.dest/'SKILL.md').read_bytes(),GOOD+b'New'); self.assertIn('previous_archive_id',result)
        self.approved('remove'); self.approved('restore',archive_id=result['previous_archive_id']); self.assertEqual((self.dest/'SKILL.md').read_bytes(),GOOD)
    def test_update_wrong_repo(self):
        s=self.root/'new'; r.stage(s,{'SKILL.md':GOOD},dict(self.source,repository='evil/repo',commit='b'*40));
        with self.assertRaises(r.Failure): self.act('update',stage=s)
    def test_wrong_approval(self):
        with self.assertRaises(r.Failure): self.act('remove',approve='0'*64)
        self.assertTrue(self.dest.exists())
    def test_restore_collision(self):
        result=self.approved('remove'); self.dest.mkdir();
        with self.assertRaises(r.Failure): self.act('restore',archive_id=result['archive_id'])
if __name__=='__main__': unittest.main()
