"""Exercise the packaged CLI in a clean temporary project, not the native hosts."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import zipfile

ROOT=Path(__file__).resolve().parents[1]
PATHS={'codex':'.agents/skills','claude':'.claude/skills','copilot':'.github/skills','generic':'.agents/skills','gemini':'.gemini/skills','cursor':'.cursor/skills','opencode':'.opencode/skills'}

class AdapterCLI(unittest.TestCase):
    def run_cli(self, cli, *args):
        result=subprocess.run([sys.executable,str(cli),*map(str,args)],capture_output=True,text=True,timeout=30)
        self.assertEqual(result.returncode,0,result.stderr)
        return json.loads(result.stdout)

    def exercise(self, agent):
        with tempfile.TemporaryDirectory() as tmp:
            base=Path(tmp); archive=base/'skill.zip'; unpack=base/'unpack'; project=base/'project'; project.mkdir()
            with zipfile.ZipFile(archive,'w') as z:
                for file in (ROOT/'real-skill-founder').rglob('*'):
                    if file.is_file() and '__pycache__' not in file.parts and file.suffix!='.pyc':
                        z.write(file,file.relative_to(ROOT))
            with zipfile.ZipFile(archive) as z: z.extractall(unpack)
            skill=unpack/'real-skill-founder'; cli=skill/'scripts/rsf.py'; stage=base/'stage'
            review=self.run_cli(cli,'prepare-local',skill,'--out',stage)
            self.assertFalse(review['blocked'])
            flags=['--project',project,'--agent',agent]
            approval=self.run_cli(cli,'approval',stage,*flags)
            # Test fixture only: simulates a human approval for our own package.
            installed=self.run_cli(cli,'install',stage,*flags,'--approve',approval['approval_sha256'])
            dest=project/PATHS[agent]/'real-skill-founder'
            self.assertEqual(Path(installed['installed']),dest.resolve())
            self.assertEqual((dest/'SKILL.md').read_bytes(),(skill/'SKILL.md').read_bytes())
            self.assertEqual(self.run_cli(cli,'list',*flags)['skills'][0]['name'],'real-skill-founder')
            self.assertEqual(self.run_cli(cli,'verify','real-skill-founder',*flags)['status'],'manifest-matches')
            self.assertIn('not verified',installed['activation'])

for target in PATHS:
    setattr(AdapterCLI,'test_'+target,lambda self,target=target:self.exercise(target))
