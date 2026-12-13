"""Exercise actual packaged CLI with Persian input and immutable files."""
import unittest
import json
import tempfile
import shutil
import subprocess
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
class PersianRelease(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.skill = self.root/'real-skill-founder'
        shutil.copytree(ROOT/'real-skill-founder', self.skill, ignore=shutil.ignore_patterns('__pycache__','*.pyc'))
        self.cli = self.skill/'scripts/rsf.py'
    def call(self,*args):
        p = subprocess.run([sys.executable,str(self.cli),*map(str,args)],capture_output=True,encoding='utf-8',timeout=30)
        self.assertEqual(p.returncode,0,p.stderr)
        return json.loads(p.stdout)
    def test_persian_dashboard(self):
        task='برای طراحی رابط کاربری داشبورد با React و امنیت و مستندات پروژه کمک می‌خواهم'
        result=self.call('plan',task)
        self.assertTrue({'frontend','design','security','documentation'} <= {d['domain'] for d in result['domains']})
        self.assertIn('frontend testing',{x['capability'] for x in result['capabilities']})
    def test_persian_privacy(self):
        result=self.call('plan','پروژه اندروید با شناسه محرمانه PrivateXYZ123 و امنیت')
        self.assertNotIn('PrivateXYZ123',json.dumps(result))
        self.assertIn('mobile',{d['domain'] for d in result['domains']})
    def test_persian_privacy_phrase_with_no_english_trigger(self):
        for phrase in ('حریم خصوصی', 'حریم‌خصوصی', 'حفاظت از داده‌ها'):
            with self.subTest(phrase=phrase):
                result=self.call('plan', 'داشبورد React با ' + phrase + ' و طراحی رابط کاربری')
                self.assertIn('security', {d['domain'] for d in result['domains']})
                self.assertIn('security review', {x['capability'] for x in result['capabilities']})
    def test_local_install_in_persian_windows_path(self):
        project=self.root/'پروژه آزمایشی 01'
        project.mkdir()
        stage=self.root/'stage'
        self.call('prepare-local',self.skill,'--out',stage)
        flags=['--project',project,'--agent','codex']
        self.assertEqual(self.call('list',*flags)['skills'],[])
        approval=self.call('approval',stage,*flags)
        self.call('install',stage,*flags,'--approve',approval['approval_sha256'])
        self.assertEqual(self.call('verify','real-skill-founder',*flags)['status'],'manifest-matches')
    def test_repeat_cli_does_not_mutate_skill(self):
        before={p.relative_to(self.skill):p.read_bytes() for p in self.skill.rglob('*') if p.is_file()}
        self.call('plan','طراحی رابط کاربری')
        self.call('prepare-local',self.skill,'--out',self.root/'stage1')
        self.call('prepare-local',self.skill,'--out',self.root/'stage2')
        after={p.relative_to(self.skill):p.read_bytes() for p in self.skill.rglob('*') if p.is_file()}
        self.assertEqual(before,after)
