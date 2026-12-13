import unittest
import tempfile
from pathlib import Path
from unittest.mock import patch
from test_core import r, GOOD, SOURCE
import hashlib, base64
from discovery import plan, rank

class Discovery(unittest.TestCase):
    def test_persian_plan(self):
        p=plan('طراحی رابط کاربری با Figma و ساخت ویدیو برای انتشار')
        self.assertIn('design',{x['domain'] for x in p['domains']})
        self.assertIn('media',{x['domain'] for x in p['domains']})
    def test_secret_not_echoed(self):
        self.assertNotIn('secret123',str(plan('React secret123')))
    def test_unknown(self): self.assertTrue(plan('unrecognized xyz')['needs_manual_analysis'])
    def test_no_false_substring(self): self.assertFalse(plan('chair')['domains'])
    def test_overlap(self):
        p=plan('React',[{'name':'frontend-testing','description':'frontend testing'}])
        self.assertEqual(next(x for x in p['capabilities'] if x['capability']=='frontend testing')['status'],'possible-existing-coverage')
    def test_ranking(self):
        a={'name':'sql-testing','description':'SQL tests','repository':'a/b','path':'sql-testing'}
        b={'name':'graphics','description':'graphics','repository':'c/d','path':'graphics'}
        self.assertEqual(rank('sql testing',[b,a])[0]['relevance_score'],100)
    def test_remote_metadata_rank(self):
        oid=hashlib.sha1(f'blob {len(GOOD)}\0'.encode()+GOOD).hexdigest()
        search={'items':[{'private':False,'full_name':'demo/repo'}]}
        blob={'encoding':'base64','content':base64.b64encode(GOOD).decode()}
        tree=[{'path':'skills/example/SKILL.md','type':'blob','mode':'100644','size':len(GOOD),'sha':oid}]
        with patch.object(r,'api',side_effect=[search,blob]),patch.object(r,'list_tree',return_value=('/repos/demo/repo','a'*40,tree)):
            self.assertEqual(r.inspect_candidates('example',1)['candidates'][0]['commit'],'a'*40)
    def test_bound_approval(self):
        with tempfile.TemporaryDirectory() as t:
            root=Path(t).resolve(strict=True); st=root/'s'; p=root/'p'; q=root/'q'; p.mkdir(); q.mkdir(); r.stage(st,{'SKILL.md':GOOD},SOURCE)
            digest=r.approval_request(st,p,'gemini')['approval_sha256']
            for dest,agent in [(p,'claude'),(q,'gemini')]:
                with self.assertRaises(r.Failure): r.install(st,dest,agent,digest)
            result=r.install(st,p,'gemini',digest)
            self.assertEqual(Path(result['installed']),p/'.gemini/skills/example')
            self.assertEqual(r.inventory(p,'gemini')[0]['name'],'example')
    def test_all_targets(self):
        with tempfile.TemporaryDirectory() as t:
            root=Path(t).resolve(strict=True); st=root/'s'; r.stage(st,{'SKILL.md':GOOD},SOURCE)
            for agent,loc in r.TARGETS.items():
                project=root/agent; project.mkdir()
                digest=r.approval_request(st,project,agent)['approval_sha256']
                self.assertEqual(Path(r.install(st,project,agent,digest)['installed']),project/loc/'example')
    def test_inventory_symlink(self):
        with tempfile.TemporaryDirectory() as t:
            p=Path(t); (p/'actual').mkdir()
            try: (p/'.gemini').symlink_to(p/'actual',target_is_directory=True)
            except OSError: self.skipTest('symlinks unavailable')
            with self.assertRaises(r.Failure): r.inventory(p,'gemini')
