"""Local managed-skill lifecycle. No execution; trusted single-writer workspace."""
import json
from pathlib import Path
import uuid

RECORD='.real-skill-founder.json'

def location(r, project, agent, name, create=False, archive=False):
    r.need(isinstance(name,str) and __import__('re').fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*',name) and len(name)<=64,'Invalid skill name')
    r.safe_path(name)
    p=project.resolve(strict=True); r.need(p.is_dir(),'Project directory required')
    parts=('.rsf-vault/'+agent if archive else r.TARGETS[agent]).split('/')
    for part in parts:
        p=p/part; r.need(not p.is_symlink() and not getattr(p,'is_junction',lambda:False)(),'Symlink prohibited')
        if create: p.mkdir(exist_ok=True)
        if p.exists(): r.need(p.is_dir(),'Invalid directory')
    return p/name

def snapshot(r, path):
    r.need(path.is_dir() and not path.is_symlink() and not getattr(path,'is_junction',lambda:False)(),'Managed skill not found')
    rec=path/RECORD
    r.need(rec.is_file() and not rec.is_symlink() and rec.stat().st_size<=r.MAX_FILE,'Managed record missing')
    record=json.loads(rec.read_text(encoding='utf-8')); files={}; total=0
    for p in path.rglob('*'):
        r.need(not p.is_symlink() and not getattr(p,'is_junction',lambda:False)(),'Symlink prohibited')
        if p==rec: continue
        rel=p.relative_to(path).as_posix(); r.safe_path(rel)
        if p.is_dir(): continue
        r.need(p.is_file(),'Nonregular file'); n=p.stat().st_size; total+=n
        r.need(n<=r.MAX_FILE and total<=r.MAX_TOTAL and len(files)<r.MAX_FILES,'Bundle exceeds limits')
        files[rel]=p.read_bytes()
    current=r.review(files,record['review']['source'])
    r.need(current==record['review'] and not current['blocked'],'Managed skill changed or blocked; manual review required')
    r.need(record['approval']['review_sha256']==r.sha(r.canonical(current)) and record['approval_sha256']==r.sha(r.canonical(record['approval'])),'Invalid managed record')
    return current,record

def verify(r,project,agent,name):
    dest=location(r,project,agent,name); current,record=snapshot(r,dest)
    r.need(current['metadata']['name']==name and record['approval']['destination']==str(dest) and record['approval']['agent']==agent,'Managed record destination mismatch')
    return {'path':str(dest),'status':'manifest-matches','source':current['source'],'files':len(current['files']),'activation':'not verified'}

def action(r,project,agent,name,operation,stage=None,archive_id=None,approve=None):
    r.need(operation in {'update','remove','restore'},'Unknown lifecycle operation')
    dest=location(r,project,agent,name); vault=location(r,project,agent,name,archive=True)
    if operation=='restore':
        r.need(isinstance(archive_id,str) and __import__('re').fullmatch(r'[0-9a-f]{32}',archive_id),'Invalid archive ID')
        r.need(not vault.is_symlink() and not getattr(vault,'is_junction',lambda:False)(),'Symlink prohibited')
        old=vault/archive_id; current,record=snapshot(r,old)
        r.need(not dest.exists() and not dest.is_symlink(),'Destination already exists')
    else:
        old=dest; current,record=snapshot(r,old)
    r.need(current['metadata']['name']==name and record['approval']['destination']==str(dest) and record['approval']['agent']==agent,'Managed record destination mismatch')
    payload={'operation':operation,'destination':str(dest),'old_review':r.sha(r.canonical(current)),'archive_id':archive_id}
    if operation=='update':
        _,new=r.validated_stage(stage)
        r.need(new['metadata']['name']==name,'Replacement name differs')
        r.need(all(current['source'].get(k)==new['source'].get(k) for k in ('repository','path')) and bool(new['source'].get('repository')),'Update must retain remote repository and skill path')
        r.need(current['source'].get('commit')!=new['source'].get('commit'),'Already at this commit')
        payload['new_review']=r.sha(r.canonical(new))
    digest=r.sha(r.canonical(payload))
    if approve is None: return {**payload,'approval_sha256':digest,'status':'requires explicit human approval','old_source':current['source'],**({'new_source':new['source']} if operation=='update' else {})}
    r.need(approve==digest,'Lifecycle approval mismatch')
    if operation=='restore':
        location(r,project,agent,name,create=True); old.rename(dest)
        return {'restored':str(dest),'activation':'not verified'}
    vault=location(r,project,agent,name,create=True,archive=True)
    r.need(not vault.is_symlink() and not getattr(vault,'is_junction',lambda:False)(),'Symlink prohibited'); vault.mkdir(exist_ok=True)
    aid=uuid.uuid4().hex; backup=vault/aid; r.need(not backup.exists(),'Archive collision'); dest.rename(backup)
    if operation=='remove': return {'quarantined':str(backup),'archive_id':aid,'deleted':False}
    try:
        install_digest=r.sha(r.canonical(r.approval_payload(new,project,agent)))
        result=r.install(stage,project,agent,install_digest)
    except Exception:
        if not dest.exists() and not dest.is_symlink(): backup.rename(dest)
        raise
    return {**result,'previous_archive_id':aid,'previous_backup':str(backup)}

def archives(r,project,agent,name):
    vault=location(r,project,agent,name,archive=True); r.need(not vault.is_symlink() and not getattr(vault,'is_junction',lambda:False)(),'Symlink prohibited')
    if not vault.exists(): return []
    return [{'archive_id':p.name,'source':snapshot(r,p)[0]['source']} for p in sorted(vault.iterdir()) if not p.is_symlink() and not getattr(p,'is_junction',lambda:False)() and p.is_dir() and __import__('re').fullmatch(r'[0-9a-f]{32}',p.name)]
