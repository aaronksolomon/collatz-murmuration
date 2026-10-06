#!/usr/bin/env python3
"""Prepare/place the reviewed CR03 integration, without network, commits, or proof searches."""
from __future__ import annotations
import argparse
import hashlib
import json
import os
import posixpath
import re
import tempfile
from pathlib import Path


def blob(data: bytes) -> str:
    return hashlib.sha1(f'blob {len(data)}\0'.encode()+data).hexdigest()


def safe(root: Path, relative: str) -> Path:
    if not relative or Path(relative).is_absolute(): raise ValueError(f'Unsafe path: {relative}')
    p=(root/relative).resolve()
    if not p.is_relative_to(root.resolve()): raise ValueError(f'Escaping path: {relative}')
    return p


def section(text: str, start: str | None, stop: str | None) -> str:
    if start is None: a=0
    else:
        if text.count(start)!=1: raise ValueError(f'Start marker not unique: {start}')
        a=text.index(start)
    if stop is None: b=len(text)
    else:
        b=text.find(stop,a+len(start or ''))
        if b<0: raise ValueError(f'Missing stop marker: {stop}')
    return text[a:b].rstrip()+'\n'


def rebase(text: str, source_path: str, destination: str, redirects: dict[str,str]) -> str:
    def target(raw: str) -> str:
        if not raw or raw.startswith(('http:','https:','mailto:','#')): return raw
        path,sep,anchor=raw.partition('#')
        absolute=posixpath.normpath(posixpath.join(posixpath.dirname(source_path),path))
        # Retain original provenance when an original section anchor is named.
        if not sep: absolute=redirects.get(absolute,absolute)
        return posixpath.relpath(absolute,posixpath.dirname(destination))+(sep+anchor if sep else '')
    text=re.sub(r'(\]\()([^\s)]+)(\))',lambda m:m[1]+target(m[2])+m[3],text)
    return re.sub(r'^(\[[^\]]+\]:\s*)(\S+)',lambda m:m[1]+target(m[2]),text,flags=re.M)


def normalize(text: str, aliases: dict[str,str], shift: int=0) -> str:
    for old,new in sorted(aliases.items(),key=lambda kv:-len(kv[0])): text=text.replace(old,new)
    # Change proof-status qualifiers only inside explicit bold status declarations.
    def status(m):
        value=m[1]
        if not re.search(r'\b(Status|Candidate|candidate)\b',value): return m[0]
        value=re.sub(r'\b[Cc]andidate\b\s*','',value)
        value=value.replace('not yet independently reviewed','independently reviewed by REX1')
        value=value.replace('pending review','REX1-reviewed').replace('pending independent review','REX1-reviewed')
        if 'Status:' not in value: value='Status: Proved; '+value
        bound='Bound Result.' in value
        if bound:value=value.replace('Bound Result.','').strip()
        return ('**Bound Result.** ' if bound else '')+'**'+value+'**'
    text=re.sub(r'\*\*([^*\n]+)\*\*',status,text)
    if shift: text=re.sub(r'^(#{1,5})( )',lambda m:'#'*min(6,len(m[1])+shift)+m[2],text,flags=re.M)
    return text


def tag_math(text: str, prefix: str) -> str:
    i=0
    def tagged(m):
        nonlocal i
        indent,value=m[1],m[2]
        if '\\tag{' not in value:
            i+=1;value=value.rstrip()+f'\n{indent}\\tag{{{prefix}.aux{i}}}\n'
        return indent+'```math\n'+value+indent+'```'
    return re.sub(r'^([ \t]*)```math\n(.*?)^\1```',tagged,text,flags=re.S|re.M)


def render(spec: dict, sources: dict[str,str], plan: dict) -> bytes:
    dest=spec['path'];base=posixpath.dirname(dest)
    standard=posixpath.relpath('docs/research/results-file-standard.md',base)
    audit=posixpath.relpath(plan['review_path'],base)
    lines=[f"# {spec['title']}\n\nDate: 2026-09-24. Status: {spec['status']}\n\n",
           f"This file follows the [results standard]({standard}). [Independent verification and attribution]({audit}).\n\n",spec.get('preamble','')+'\n\n']
    for part in spec['parts']:
        if 'text' in part:
            lines.append(normalize(part['text'],plan.get('aliases',{})).rstrip()+'\n\n');continue
        src=plan['sources'][part['source']]['path'];txt=section(sources[part['source']],part.get('start'),part.get('stop'))
        for old,new in part.get('replace',[]):
            if old not in txt: raise ValueError(f'Absent exact replacement in {part["source"]}: {old}')
            txt=txt.replace(old,new)
        txt=rebase(txt,src,dest,plan.get('redirects',{}))
        txt=normalize(txt,{**plan.get('aliases',{}),**part.get('aliases',{})},part.get('shift',0))
        lines.append(txt+'\n')
    result=tag_math(''.join(lines).rstrip()+'\n',spec['tag_prefix'])
    if re.search(r'[\x00-\x08\x0b\x0c\x0e-\x1f]',result): raise ValueError(f'Control character in {dest}')
    if result.count('```')%2:raise ValueError(f'Unbalanced fence in {dest}')
    tags=re.findall(r'\\tag\{([^}]+)\}',result)
    if len(tags)!=len(set(tags)):raise ValueError(f'Duplicate equation tags in {dest}')
    return result.encode()


def append_version(current: bytes, before_blob: str, prerequisite: bytes, addition: bytes) -> bytes:
    if blob(current)==before_blob:return current+prerequisite+addition
    if current.endswith(prerequisite) and blob(current[:-len(prerequisite)])==before_blob:return current+addition
    suffix=prerequisite+addition
    if current.endswith(suffix) and blob(current[:-len(suffix)])==before_blob:return current
    raise ValueError('Append target differs from the guarded base or already-applied suffixes')


def prepare(root: Path, package: Path, plan: dict) -> tuple[dict[str,bytes],dict[str,bytes | None]]:
    originals={};sources={}
    for key,entry in plan['sources'].items():
        raw=safe(root,entry['path']).read_bytes()
        if blob(raw)!=entry['blob']:raise ValueError(f'Audited source changed: {entry["path"]}')
        sources[key]=raw.decode()
    for rel,wanted in plan['required_result_blobs'].items():
        if blob(safe(root,rel).read_bytes())!=wanted:raise ValueError(f'Canonical dependency changed: {rel}')
    outputs={spec['path']:render(spec,sources,plan) for spec in plan['files']}
    for rel,wanted in outputs.items():
        p=safe(root,rel);old=p.read_bytes() if p.exists() else None; originals[rel]=old
        if old is not None and old!=wanted:raise ValueError(f'Refuse replacement of existing destination: {rel}')
    # Do not silently collide with results independently integrated after this package.
    wanted_codes=plan['proposed_codes']
    for folder in plan['namespace_dirs']:
        for p in safe(root,folder).glob('*.md'):
            if p.relative_to(root).as_posix() in outputs:continue
            text=p.read_text()
            for code in wanted_codes:
                if re.search(r'^#{1,4}[^\n]*\b'+re.escape(code)+r'(?!\d)',text,re.M):raise ValueError(f'Namespace collision: {code} in {p}')
    prereq=safe(root,plan['prerequisite_plan']['path']).read_bytes()
    if blob(prereq)!=plan['prerequisite_plan']['blob']:raise ValueError('CR02 metadata plan changed')
    prior=json.loads(prereq)
    for rel,wanted in prior['required_result_blobs'].items():
        if blob(safe(root,rel).read_bytes())!=wanted:raise ValueError(f'CR02 source changed: {rel}')
    prior_by_path={item['path']:item for item in prior['appends']}
    for entry in plan['appends']:
        rel=entry['path'];old=safe(root,rel).read_bytes();originals[rel]=old;pre=prior_by_path[rel]
        outputs[rel]=append_version(old,pre['before_blob'],pre['append_text'].encode(),entry['text'].encode())
    # File targets of local Markdown links must exist or be in this exact package.
    for rel,raw in outputs.items():
        if rel not in {s['path'] for s in plan['files']}:continue
        txt=raw.decode();targets=re.findall(r'\]\(([^\s)]+)\)',txt)+re.findall(r'^\[[^\]]+\]:\s*(\S+)',txt,re.M)
        for link in targets:
            if link.startswith(('http:','https:','mailto:','#')):continue
            path=link.split('#',1)[0]
            if not path:continue
            target=posixpath.normpath(posixpath.join(posixpath.dirname(rel),path))
            if target not in outputs and not safe(root,target).exists():raise ValueError(f'Unresolved link in {rel}: {link}')
    return outputs,originals


def install(root: Path, outputs: dict[str,bytes], originals: dict[str,bytes | None]) -> None:
    # All source-hash and rendering checks finish before the first write. Recheck each path.
    for rel,new in outputs.items():
        p=safe(root,rel);now=p.read_bytes() if p.exists() else None
        if now!=originals[rel]:raise ValueError(f'Concurrent target change before write: {rel}')
    done=[]
    try:
        for rel,new in outputs.items():
            p=safe(root,rel);old=originals[rel]
            if new==old:continue
            now=p.read_bytes() if p.exists() else None
            if now!=old:raise ValueError(f'Concurrent target change: {rel}')
            p.parent.mkdir(parents=True,exist_ok=True)
            fd,tmp=tempfile.mkstemp(prefix='.cr03-',dir=p.parent)
            try:
                with os.fdopen(fd,'wb') as f:f.write(new);f.flush();os.fsync(f.fileno())
                os.replace(tmp,p)
            finally:
                if os.path.exists(tmp):os.unlink(tmp)
            done.append(rel)
    except Exception:
        # Roll back only our exact output; do not overwrite a concurrent edit.
        for rel in reversed(done):
            p=safe(root,rel)
            if p.read_bytes()==outputs[rel]:
                old=originals[rel]
                if old is None:p.unlink()
                else:p.write_bytes(old)
        raise


def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--repo',type=Path,default=Path.cwd())
    group=ap.add_mutually_exclusive_group();group.add_argument('--check',action='store_true');group.add_argument('--apply',action='store_true');group.add_argument('--stage',action='store_true')
    args=ap.parse_args();root=args.repo.resolve();package=Path(__file__).resolve().parents[1];plan=json.loads((package/'integration-plan.json').read_text())
    outputs,originals=prepare(root,package,plan)
    report=[{'path':p,'bytes':len(b),'blob':blob(b),'change':b!=originals[p]} for p,b in outputs.items()]
    if args.apply:install(root,outputs,originals)
    elif args.stage:
        # Staging is inside the owned round package, never an inferred workspace.
        stage=package/'proposed'
        result_paths={item['path'] for item in plan['files']}
        for rel,raw in outputs.items():
            if rel not in result_paths:continue
            p=safe(stage,rel);p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(raw)
    print(json.dumps({'mode':'apply' if args.apply else 'stage' if args.stage else 'check','pending_before':sum(item['change'] for item in report),'files':report},indent=2))

if __name__=='__main__':
    try:main()
    except (ValueError,KeyError,OSError) as exc:raise SystemExit(f'Placement stopped without approval override: {exc}')
