"""Run actual public API calls via RSF. No candidate code execution or writes."""
import json
from pathlib import Path
import re
import subprocess
import sys

ROOT=Path(__file__).resolve().parents[1]
CLI=ROOT/'real-skill-founder/scripts/rsf.py'

def run(*args):
    proc=subprocess.run([sys.executable,str(CLI),*args],capture_output=True,text=True,timeout=120)
    if proc.returncode: raise RuntimeError(proc.stderr.strip())
    return json.loads(proc.stdout)

def main():
    initial=run('discover','anthropics/skills')
    commit=initial['commit']; assert re.fullmatch(r'[0-9a-f]{40}',commit), 'Invalid commit'
    assert initial['skills'], 'No skills found'
    pinned=run('discover','anthropics/skills','--ref',commit)
    assert initial['skills']==pinned['skills'] and pinned['commit']==commit, 'Pinned discovery changed'
    search=run('search','agent skills'); assert search['candidates'], 'No public search results'
    print(json.dumps({'status':'PASS','repository':initial['repository'],'commit':commit,'skills_count':len(initial['skills']),'search_results':len(search['candidates']),'scope':'live discovery and search; no remote package install or native activation'},indent=2))
if __name__=='__main__': main()
