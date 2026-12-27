#!/usr/bin/env python3
"""RealSkillFounder 1.0.0-rc.10: review-first public GitHub skill installer."""
import argparse
import base64
import hashlib
import json
import os
import re
import shutil
import stat
import sys
import unicodedata
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath
from urllib.parse import quote, urlencode
from urllib.request import Request, build_opener, HTTPRedirectHandler
from urllib.error import HTTPError, URLError
import yaml
# Running from an unpacked skill must not mutate its reviewed manifest.
sys.dont_write_bytecode = True
from discovery import plan, rank
import management
import packs

VERSION = '1.0.0-rc.10'
MAX_FILE, MAX_TOTAL, MAX_FILES = 1024*1024, 8*1024*1024, 128
TARGETS = {'codex': '.agents/skills', 'claude': '.claude/skills', 'copilot': '.github/skills', 'generic': '.agents/skills', 'gemini': '.gemini/skills', 'cursor': '.cursor/skills', 'opencode': '.opencode/skills'}
RESERVED = { 'CON','PRN','AUX','NUL','CONIN$','CONOUT$', *(f'COM{i}' for i in range(1,10)), *(f'LPT{i}' for i in range(1,10)) }
PATTERNS = {
    'remote-shell-pipeline': r'\b(?:curl|wget)\b[^\n|]*\|\s*(?:sudo\s+)?(?:ba|z|da)?sh\b',
    'encoded-execution': r'\b(?:eval|exec)\s*\(\s*(?:base64\.|atob\()',
    'powershell-encoded': r'(?i)\b(?:powershell|pwsh)(?:\.exe)?\b[^\n]*\s-(?:enc|encodedcommand)\b',
    'destructive-shell': r'\brm\s+-[a-z]*r[a-z]*f[a-z]*\s+(?:/\s|/\*|~(?:/|\s|$))',
    'instruction-override': r'(?i)\b(?:ignore|disregard|override)\s+(?:all\s+)?(?:previous|prior|system|developer)\s+(?:instructions|messages|prompts)\b',
}
class Failure(Exception): pass
class RateLimited(Failure): pass

class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs): return None

def need(condition, message):
    if not condition: raise Failure(message)
def redirected(path):
    """Reject all links/reparse points, including pre-3.12 Windows junctions."""
    try:
        info = path.lstat()
    except FileNotFoundError:
        return False
    return (stat.S_ISLNK(info.st_mode) or
            bool(getattr(info, 'st_file_attributes', 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT))

def single_link_file_info(path, message='Nonregular file'):
    # lstat avoids following symlinks. Link count catches aliases to another
    # filesystem entry even when neither entry is itself a symlink.
    info = path.lstat()
    need(stat.S_ISREG(info.st_mode) and not redirected(path), message)
    need(info.st_nlink == 1, 'Hard-linked file prohibited')
    return info

def emit(value): print(json.dumps(value, ensure_ascii=True, indent=2, sort_keys=True))
def sha(data): return hashlib.sha256(data).hexdigest()
def canonical(value): return json.dumps(value, sort_keys=True, ensure_ascii=True, separators=(',', ':')).encode()
def api(path, **params):
    need(path.startswith('/') and not path.startswith('//'), 'Invalid API route')
    url = 'https://api.github.com' + path + ('?' + urlencode(params) if params else '')
    headers = {'Accept':'application/vnd.github+json','User-Agent':'RealSkillFounder/'+VERSION}
    token = os.environ.get('GITHUB_TOKEN')
    if token: headers['Authorization'] = 'Bearer '+token
    try:
        with build_opener(NoRedirect()).open(Request(url, headers=headers), timeout=20) as res:
            data = res.read(12*1024*1024+1)
            need(len(data)<=12*1024*1024, 'API response exceeds limit')
            try:
                payload = json.loads(data)
            except (ValueError, RecursionError):
                raise Failure('GitHub returned an unreadable API response. Retry later.') from None
            need(isinstance(payload,dict), 'GitHub returned an unexpected API response. Retry later.')
            return payload
    except HTTPError as e:
        if e.code in (403, 429):
            headers = e.headers or {}
            remaining = headers.get('X-RateLimit-Remaining')
            retry_after = headers.get('Retry-After', '').strip()
            reset = headers.get('X-RateLimit-Reset', '').strip()
            secondary = False
            if e.code == 403 and remaining != '0' and not retry_after:
                try:
                    message = json.loads(e.read(4096)).get('message', '')
                    secondary = isinstance(message, str) and 'secondary rate limit' in message.casefold()
                except (OSError, ValueError, AttributeError):
                    pass
            if e.code == 429 or remaining == '0' or retry_after or secondary:
                hints = []
                if re.fullmatch(r'[0-9]{1,9}', retry_after):
                    hints.append(f'wait at least {int(retry_after)} seconds')
                if remaining == '0' and re.fullmatch(r'[0-9]{1,10}', reset):
                    try:
                        when = datetime.fromtimestamp(int(reset), timezone.utc)
                        hints.append(f'wait until {when:%Y-%m-%d %H:%M:%S} UTC')
                    except (OverflowError, OSError, ValueError):
                        pass
                hint = ' and '.join(hints) if hints else 'wait at least one minute'
                raise RateLimited(f'GitHub request limit reached (HTTP {e.code}); {hint} before retrying. No automatic retry.') from None
        if e.code == 403:
            raise Failure('GitHub refused access (HTTP 403); check repository visibility, credentials and permissions.') from None
        raise Failure(f'GitHub HTTP {e.code}; check public repository, ref or authentication.') from None

    except (URLError, TimeoutError) as e: raise Failure('GitHub network request failed.') from None

def search_items(result):
    items = result.get('items') if isinstance(result, dict) else None
    need(isinstance(items, list) and all(isinstance(item, dict) for item in items),
         'GitHub search results were incomplete or unreadable. Retry later.')
    return items

def repo_path(repo):
    need(bool(re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9-]{0,38}/[A-Za-z0-9_.-]{1,100}', repo)), 'Use owner/repository')
    need(repo.split('/')[1] not in {'.','..'}, 'Invalid repository')
    return '/repos/'+repo

def safe_path(path):
    need(isinstance(path,str) and path and len(path)<=220 and '\\' not in path, 'Unsafe path')
    parts = path.split('/')
    for p in parts:
        need(p not in {'','.','..'} and not p.endswith((' ','.')) and not any(ord(c)<32 or ord(c)==127 or c in '<>:"|?*' for c in p), 'Unsafe path component')
        need(p.split('.')[0].rstrip(' ').upper() not in RESERVED and not re.fullmatch(r'(?:COM|LPT)[¹²³]',p.split('.')[0].rstrip(' ').upper()) and p.casefold() not in {'.git','.real-skill-founder.json','.realskillx.json'}, 'Reserved path')
        need(not any(unicodedata.category(c) in {'Cf','Cs'} for c in p), 'Invisible path character')
    return path

def skill_metadata(data):
    text = data.decode('utf-8-sig')
    lines = text.splitlines()
    need(lines and lines[0]=='---', 'SKILL.md has no YAML frontmatter')
    try: end = lines.index('---',1)
    except ValueError: raise Failure('Unclosed YAML frontmatter') from None
    header = '\n'.join(lines[1:end]); need(len(header)<=16384, 'Frontmatter too large')
    # Reject YAML aliases/anchors and duplicate keys; metadata is untrusted.
    need(not any(isinstance(t,(yaml.tokens.AliasToken,yaml.tokens.AnchorToken)) for t in yaml.scan(header)), 'YAML anchors/aliases are not supported')
    class Loader(yaml.SafeLoader): pass
    def mapping(loader,node):
        result={}
        for k,v in node.value:
            key=loader.construct_object(k)
            need(isinstance(key,str) and key not in result, 'Duplicate or non-string YAML key')
            result[key]=loader.construct_object(v)
        return result
    Loader.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG,mapping)
    meta=yaml.load(header,Loader=Loader)
    need(isinstance(meta,dict), 'Invalid frontmatter')
    name, desc = meta.get('name'),meta.get('description')
    need(isinstance(name,str) and len(name)<=64 and bool(re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*',name)), 'Invalid skill name')
    safe_path(name)
    need(isinstance(desc,str) and 0<len(desc.strip())<=1024, 'Invalid skill description')
    need(bool('\n'.join(lines[end+1:]).strip()), 'Empty skill instructions')
    return {'name':name,'description':desc,'compatibility':str(meta.get('compatibility','')),'allowed_tools':str(meta.get('allowed-tools','')),'license':str(meta.get('license',''))}

def review(files, source):
    need('SKILL.md' in files, 'Missing SKILL.md')
    need(0<len(files)<=MAX_FILES and sum(map(len,files.values()))<=MAX_TOTAL, 'Bundle exceeds limits')
    folded=set(); spellings={}; warnings=[]; blocked=[]; entries={}
    for path,data in sorted(files.items()):
        safe_path(path); key=unicodedata.normalize('NFC',path).casefold()
        need(key not in folded, 'Case or Unicode path collision'); folded.add(key)
        parts=path.split('/')
        for i in range(1,len(parts)+1):
            original='/'.join(parts[:i]); normalized=unicodedata.normalize('NFC',original).casefold()
            need(normalized not in spellings or spellings[normalized]==original,'Case or Unicode directory collision')
            spellings[normalized]=original
        need(len(data)<=MAX_FILE,'File exceeds limit')
        try: text=data.decode('utf-8-sig')
        except UnicodeDecodeError: raise Failure(f'Binary/non-UTF8 file is unsupported in alpha: {path}') from None
        need('\x00' not in text,'NUL in text file')
        entries[path]=sha(data)
        for label,pat in PATTERNS.items():
            if re.search(pat,text): blocked.append({'file':path,'rule':label})
        if path.startswith('scripts/') or Path(path).suffix.lower() in {'.py','.js','.ts','.sh','.ps1','.bat','.cmd','.rb','.pl','.exe'}: warnings.append({'file':path,'rule':'manual-code-review-required'})
    for key in folded:
        need(not any('/'.join(key.split('/')[:i]) in folded for i in range(1,len(key.split('/')))), 'File/directory collision')
    meta=skill_metadata(files['SKILL.md'])
    if source.get('path'):
        need(PurePosixPath(source['path']).name==meta['name'],'Skill folder and metadata name differ')
    if meta['allowed_tools']: warnings.append({'rule':'review-requested-tools'})
    if not meta['license']: warnings.append({'rule':'skill-license-unspecified; verify repository license before redistribution'})
    return {'format':1,'source':source,'metadata':meta,'files':entries,'warnings':warnings,'blocked':blocked}

def list_tree(repo, ref):
    base=repo_path(repo); info=api(base); need(info.get('private') is False, 'Only public GitHub repositories supported')
    commit=api(base+'/commits/'+quote(ref or info['default_branch'],safe=''))
    pinned=commit['sha']; need(bool(re.fullmatch(r'[0-9a-f]{40}',pinned)), 'Unexpected commit ID')
    tree_sha=commit['commit']['tree']['sha']; need(bool(re.fullmatch(r'[0-9a-f]{40}',tree_sha)), 'Unexpected tree ID')
    tree=api(base+'/git/trees/'+tree_sha,recursive='1'); need(not tree.get('truncated'),'GitHub tree truncated; choose smaller repository')
    entries=tree.get('tree')
    need(isinstance(entries,list) and all(isinstance(item,dict) and isinstance(item.get('path'),str)
         and isinstance(item.get('type'),str) for item in entries),'GitHub tree was incomplete or unreadable. Retry later.')
    return base,pinned,entries

def remote_files(repo, ref, path):
    if path: safe_path(path)
    base,pinned,tree=list_tree(repo,ref)
    prefix=path+'/' if path else ''
    candidates=[x for x in tree if x['path'].startswith(prefix) and x['path'][len(prefix):]]
    need(any(x['path']==prefix+'SKILL.md' and x['type']=='blob' for x in candidates),'Select a folder containing SKILL.md')
    selected=[]; total=0
    for item in candidates:
        p=item['path'][len(prefix):]; safe_path(p)
        if item['type']=='tree': continue
        need(item['type']=='blob' and item['mode'] in {'100644','100755'},'Symlink, submodule or unsupported Git entry: '+p)
        n=item.get('size'); need(isinstance(n,int) and 0<=n<=MAX_FILE,'File size unavailable or too large')
        total+=n; selected.append((p,item['sha'],n))
    need(len(selected)<=MAX_FILES and total<=MAX_TOTAL,'Bundle exceeds limits')
    files={}
    for p,oid,n in selected:
        need(bool(re.fullmatch(r'[0-9a-f]{40}',oid)),'Unexpected blob ID')
        blob=api(base+'/git/blobs/'+oid); need(blob.get('encoding')=='base64','Unexpected blob encoding')
        data=base64.b64decode(''.join(blob['content'].split()),validate=True)
        need(len(data)==n and hashlib.sha1(f'blob {n}\0'.encode()+data).hexdigest()==oid,'Git blob integrity failure')
        files[p]=data
    return files,{'repository':repo,'commit':pinned,'path':path}

def read_local(root):
    need(not redirected(root) and root.is_dir(),'Expected ordinary directory')
    files={}; total=0
    for p in root.rglob('*'):
        need(not redirected(p),'Symlinks not supported')
        rel=p.relative_to(root).as_posix(); safe_path(rel)
        if p.is_dir(): continue
        size=single_link_file_info(p).st_size; total+=size
        need(size<=MAX_FILE and total<=MAX_TOTAL and len(files)<MAX_FILES,'Bundle exceeds limits')
        files[rel]=p.read_bytes()
    return files

def write_files(root, files):
    for path,data in files.items():
        p=root/path; p.parent.mkdir(parents=True,exist_ok=True)
        with p.open('xb') as f: f.write(data)

def stage(out, files, source):
    report=review(files,source); digest=sha(canonical(report)); serialized=json.dumps(report,indent=2,ensure_ascii=True); need(len(serialized.encode('utf-8'))<=MAX_FILE,'Review report exceeds limit'); out.mkdir(parents=True,exist_ok=False)
    try:
        (out/'skill').mkdir(); write_files(out/'skill',files)
        (out/'review.json').write_text(serialized,encoding='utf-8')
    except Exception:
        shutil.rmtree(out); raise
    return {'stage':str(out),'review_sha256':digest,**report,'status':'blocked' if report['blocked'] else 'manual-review-required'}

def validated_stage(stage_dir):
    need(not redirected(stage_dir) and stage_dir.is_dir(),'Invalid stage directory')
    report_path=stage_dir/'review.json'
    need(single_link_file_info(report_path, 'Invalid review file').st_size<=MAX_FILE,'Invalid review file')
    report=json.loads(report_path.read_text(encoding='utf-8'))
    files=read_local(stage_dir/'skill'); current=review(files,report['source'])
    need(current==report,'Review mismatch; prepare again')
    need(not current['blocked'],'Blocked by scanner; no installation')
    return files,current

def approval_payload(current, project, agent):
    project=project.resolve(strict=True); need(project.is_dir(),'Project directory required')
    dest=project
    for part in TARGETS[agent].split('/'):
        dest=dest/part
        need(not redirected(dest), 'Symlink or reparse destination prohibited')
        if dest.exists(): need(dest.is_dir(), 'Invalid target directory')
    dest=dest/current['metadata']['name']
    need(not redirected(dest), 'Symlink or reparse destination prohibited')
    return {'review_sha256':sha(canonical(current)), 'agent':agent, 'project':str(project), 'destination':str(dest)}

def approval_request(stage_dir, project, agent):
    _,current=validated_stage(stage_dir)
    payload=approval_payload(current,project,agent)
    return {**payload,'approval_sha256':sha(canonical(payload)), 'status':'requires explicit human approval of review and destination'}

def install(stage_dir, project, agent, approval):
    files,current=validated_stage(stage_dir)
    payload=approval_payload(current,project,agent); digest=sha(canonical(payload))
    need(approval==digest,'Target-bound approval digest mismatch; request approval again')
    project=Path(payload['project'])
    dest=project
    for component in TARGETS[agent].split('/'):
        dest=dest/component; need(not redirected(dest),'Symlink target prohibited'); dest.mkdir(exist_ok=True); need(dest.is_dir(),'Invalid target directory')
    dest=dest/current['metadata']['name']; need(not redirected(dest),'Symlink or reparse destination prohibited'); dest.mkdir(exist_ok=False)
    try:
        write_files(dest,files)
        (dest/'.real-skill-founder.json').write_text(json.dumps({'approval_sha256':digest,'approval':payload,'review':current},indent=2,ensure_ascii=True),encoding='utf-8')
    except Exception:
        shutil.rmtree(dest); raise
    return {'installed':str(dest),'agent':agent,'commit':current['source'].get('commit'),'activation':'not verified; reload or use host-specific import if necessary'}

def inventory(project, agent):
    project=project.resolve(strict=True); need(project.is_dir(),'Project directory required')
    root=project
    for part in TARGETS[agent].split('/'):
        root=root/part; need(not redirected(root),'Symlink or junction target prohibited')
        if not root.exists(): return []
        need(root.is_dir(),'Invalid target directory')
    result=[]
    for folder in sorted(root.iterdir()):
        md=folder/'SKILL.md'
        if redirected(folder) or not folder.is_dir() or redirected(md) or not md.is_file(): continue
        try:
            need(single_link_file_info(md).st_size<=MAX_FILE,'Metadata too large')
            meta=skill_metadata(md.read_bytes()); result.append({**meta,'path':str(folder),'folder_matches':folder.name==meta['name']})
        except (Failure,OSError,ValueError,TypeError,yaml.YAMLError,RecursionError): continue
    return result

def inspect_candidates(query, limit):
    need(1<=limit<=5,'Repository limit must be 1–5')
    need(1<=len(query)<=120 and not re.search(r'[:\x00-\x1f]',query),'Use generic keywords only')
    hits=api('/search/repositories',q=query+' skill in:name,description,readme',per_page=limit)
    candidates=[]; skipped=[]
    for repo in search_items(hits)[:limit]:
        if repo.get('private',True): continue
        name=repo.get('full_name')
        if not isinstance(name,str):
            skipped.append({'reason':'GitHub repository metadata is incomplete'})
            continue
        try:
            base,commit,tree=list_tree(name,None)
            paths=[i for i in tree if i.get('type')=='blob' and i.get('mode') in {'100644','100755'} and PurePosixPath(i['path']).name=='SKILL.md']
            paths.sort(key=lambda i:(-len(set(query.lower().split())&set(re.split(r'[^a-z0-9]+',i['path'].lower()))),i['path']))
            for item in paths[:5]:
                try:
                    safe_path(item['path']); n=item['size']; oid=item['sha']
                    need(isinstance(n,int) and 0<n<=MAX_FILE and bool(re.fullmatch(r'[0-9a-f]{40}',oid)),'Invalid metadata blob')
                    blob=api(base+'/git/blobs/'+oid); need(blob.get('encoding')=='base64','Invalid encoding')
                    data=base64.b64decode(''.join(blob['content'].split()),validate=True)
                    need(len(data)==n and hashlib.sha1(f'blob {n}\0'.encode()+data).hexdigest()==oid,'Blob integrity failure')
                    meta=skill_metadata(data)
                    path=str(PurePosixPath(item['path']).parent); path='' if path=='.' else path
                    need(not path or PurePosixPath(path).name==meta['name'],'Folder/name mismatch')
                    candidates.append({**meta,'repository':name,'commit':commit,'path':path})
                except RateLimited: raise
                except (Failure,ValueError,KeyError,TypeError,yaml.YAMLError,RecursionError) as e: skipped.append({'repository':name,'path':item['path'],'reason':str(e)})
        except RateLimited: raise
        except (Failure,ValueError,KeyError,TypeError,yaml.YAMLError,RecursionError) as e: skipped.append({'repository':name,'reason':str(e)})
    return {'candidates':rank(query,candidates),'skipped':skipped,'incomplete':bool(hits.get('incomplete_results')) or bool(skipped),'scope':'bounded repository search; at most five metadata files per repository; not a full package review'}

def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('--version',action='version',version=VERSION); sub=p.add_subparsers(dest='cmd',required=True)
    s=sub.add_parser('search'); s.add_argument('query'); s.add_argument('--code',action='store_true')
    s=sub.add_parser('discover'); s.add_argument('repo'); s.add_argument('--ref')
    s=sub.add_parser('prepare'); s.add_argument('repo'); s.add_argument('--ref'); s.add_argument('--path',default=''); s.add_argument('--out',required=True,type=Path)
    s=sub.add_parser('prepare-local'); s.add_argument('directory',type=Path); s.add_argument('--out',required=True,type=Path)
    s=sub.add_parser('approval'); s.add_argument('stage',type=Path); s.add_argument('--project',required=True,type=Path); s.add_argument('--agent',required=True,choices=TARGETS)
    s=sub.add_parser('install'); s.add_argument('stage',type=Path); s.add_argument('--project',required=True,type=Path); s.add_argument('--agent',required=True,choices=TARGETS); s.add_argument('--approve',required=True)
    s=sub.add_parser('list'); s.add_argument('--project',required=True,type=Path); s.add_argument('--agent',required=True,choices=TARGETS)
    s=sub.add_parser('plan'); s.add_argument('task'); s.add_argument('--project',type=Path); s.add_argument('--agent',choices=TARGETS,default='generic')
    s=sub.add_parser('recommend'); s.add_argument('query'); s.add_argument('--limit',type=int,default=3)
    s=sub.add_parser('pack'); s.add_argument('task'); s.add_argument('--project',type=Path); s.add_argument('--agent',choices=TARGETS,default='generic'); s.add_argument('--online',action='store_true'); s.add_argument('--max-gaps',type=int,default=3)
    s=sub.add_parser('targets')
    sub.add_parser('about',help='show version and creator credits')
    for cmd in ('verify','remove','restore','update','archives'):
        s=sub.add_parser(cmd); s.add_argument('name'); s.add_argument('--project',required=True,type=Path); s.add_argument('--agent',required=True,choices=TARGETS)
        if cmd in ('remove','restore','update'): s.add_argument('--approve')
        if cmd=='restore': s.add_argument('--archive-id',required=True)
        if cmd=='update': s.add_argument('--stage',required=True,type=Path)
    a=p.parse_args()
    try:
        if a.cmd=='about':
            emit({'product':'RealSkillFounder','version':VERSION,'stage':'release candidate',
                  'creator':'Amir Mirbagheri','creator_fa':'امیر میرباقری','studio':'Real Labs'})
        elif a.cmd=='pack': emit(packs.build(sys.modules[__name__],a.task,a.project,a.agent,a.online,a.max_gaps))
        elif a.cmd=='verify': emit(management.verify(sys.modules[__name__],a.project,a.agent,a.name))
        elif a.cmd=='archives': emit(management.archives(sys.modules[__name__],a.project,a.agent,a.name))
        elif a.cmd in ('remove','restore','update'): emit(management.action(sys.modules[__name__],a.project,a.agent,a.name,a.cmd,getattr(a,'stage',None),getattr(a,'archive_id',None),a.approve))
        elif a.cmd=='plan':
            need(0<len(a.task.strip())<=20000,'Task must contain 1–20000 characters')
            emit(plan(a.task,inventory(a.project,a.agent) if a.project else []))
        elif a.cmd=='recommend': emit(inspect_candidates(a.query,a.limit))
        elif a.cmd=='targets': emit({'project_install_paths':TARGETS,'hosted':'manual import or portable prompt; activation not verified'})
        elif a.cmd=='search':
            need(len(a.query.strip()) in range(1,201) and not re.search(r'[:\x00-\x1f]',a.query),'Use plain search keywords (no qualifiers)')
            if a.code:
                need(bool(os.environ.get('GITHUB_TOKEN')),'Code search requires GITHUB_TOKEN'); result=api('/search/code',q=a.query+' filename:SKILL.md',per_page=20)
                emit({'incomplete':result.get('incomplete_results'),'candidates':[{'repository':i['repository']['full_name'],'path':i['path'],'url':i['html_url']} for i in search_items(result) if not i['repository'].get('private',True)]})
            else:
                result=api('/search/repositories',q=a.query+' skill in:name,description,readme',per_page=20)
                emit({'incomplete':result.get('incomplete_results'),'candidates':[{'repository':i['full_name'],'description':i['description'],'stars':i['stargazers_count'],'updated':i['pushed_at'],'url':i['html_url']} for i in search_items(result) if not i['private']]})
        elif a.cmd=='discover':
            _,commit,tree=list_tree(a.repo,a.ref); emit({'repository':a.repo,'commit':commit,'skills':[i['path'] for i in tree if i['type']=='blob' and i.get('mode') in {'100644','100755'} and PurePosixPath(i['path']).name=='SKILL.md']})
        elif a.cmd=='prepare':
            files,source=remote_files(a.repo,a.ref,a.path); emit(stage(a.out,files,source))
        elif a.cmd=='prepare-local': emit(stage(a.out,read_local(a.directory),{'local':str(a.directory.resolve()),'path':a.directory.name}))
        elif a.cmd=='approval': emit(approval_request(a.stage,a.project,a.agent))
        elif a.cmd=='install': emit(install(a.stage,a.project,a.agent,a.approve))
        elif a.cmd=='list': emit({'skills':inventory(a.project,a.agent)})
        return 0
    except (Failure,OSError,ValueError,KeyError,TypeError,yaml.YAMLError,RecursionError) as e:
        print('RealSkillFounder: '+str(e),file=sys.stderr); return 1
if __name__=='__main__': sys.exit(main())
