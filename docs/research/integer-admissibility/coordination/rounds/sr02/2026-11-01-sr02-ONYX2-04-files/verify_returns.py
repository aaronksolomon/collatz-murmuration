"""Author-native replay of exactly the registered inverse-unit matches."""
from __future__ import annotations
import gzip
import hashlib
import json
import math
import platform
import time
from pathlib import Path

ROOT=Path(__file__).resolve().parent
START=time.monotonic()
TOTAL=0
LIMIT_TOTAL=2_000_000
LIMIT_PER=100_000

def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()

def step(x: int) -> int:
    global TOTAL
    if TOTAL >= LIMIT_TOTAL:
        raise RuntimeError('combined native-update ceiling')
    if time.monotonic()-START>30:
        raise RuntimeError('30-second verifier ceiling')
    if x.bit_length()>4096:
        raise RuntimeError('4096-bit source ceiling')
    TOTAL+=1
    return (3*x+1)//2 if x&1 else x//2

def main() -> None:
    rows=[json.loads(s) for s in (ROOT/'inverse-matches.jsonl').read_text().splitlines() if s]
    inv_events=[json.loads(s) for s in (ROOT/'inverse-events.jsonl').read_text().splitlines() if s]
    complete=bool(inv_events and inv_events[-1]['kind']=='complete')
    results=[]
    with (ROOT/'native-events.jsonl').open('x') as log:
        def emit(obj: dict) -> None:
            text=json.dumps(obj,sort_keys=True)
            log.write(text+'\n');log.flush();print(text,flush=True)
        emit({'kind':'start','inverse_complete':complete,'matches':len(rows)})
        for r in rows:
            x=int(r['X']);value=x;rho=0;word='';selected=[x];odds=[0]
            for j in range(r['N']):
                bit=value&1;word+=str(bit)
                if bit:rho=3*rho+(1<<j)
                value=step(value);selected.append(value);odds.append(odds[-1]+bit)
            if word!=r['word'] or word.count('1')!=r['u'] or value!=x+r['d'] or rho!=int(r['rho']):
                raise ValueError(f'native mismatch: {r}')
            if (1<<r['N'])-3**r['u']!=int(r['D']):raise ValueError('D mismatch')
            j_best=min(range(1,len(selected)),key=lambda j:abs(selected[j]-x))
            r['selected_horizon']={'E':str(abs(selected[j_best]-x)), 'earliest_time':j_best, 'odd_count':odds[j_best], 'state':str(selected[j_best]), 'peak':str(max(selected))}
        emit({'kind':'selected_endpoints_verified','count':len(rows),'updates':TOTAL})
        roots=sorted({int(r['X']) for r in rows})
        if len(roots)>10000:raise RuntimeError('10000-candidate follow-through ceiling')
        paths={}
        for x in roots:
            states=[x];seen={x:0};odd=0;E=None;best=None;peak=x;peak_at=0;repeat=None;censored=None
            try:
                for k in range(1,LIMIT_PER+1):
                    odd+=states[-1]&1
                    value=step(states[-1]);states.append(value)
                    if value>peak:peak=value;peak_at=k
                    err=abs(value-x)
                    if E is None or err<E:
                        E=err;best={'time':k,'odd_count':odd,'state':str(value),'signed_residual':str(value-x)}
                    if value in seen:
                        repeat={'time':k,'first_occurrence':seen[value],'state':str(value)};break
                    seen[value]=k
                else:censored='per-orbit update ceiling'
            except RuntimeError as exc:censored=str(exc)
            if E is None:raise RuntimeError('no first update available')
            result={'X':str(x),'E':str(E),'earliest_minimizer':best,'start_bit_length':x.bit_length(),
                    'peak':str(peak),'peak_time':peak_at,'updates':len(states)-1,'repeat':repeat,
                    'status':'EXACT_RETURN' if E==0 else ('ALL_TIME_CERTIFIED' if repeat else 'CENSORED'),
                    'censor_reason':censored,'H_display':math.log2(x),
                    'Q_display':None if E==0 else 1-math.log2(E)/math.log2(x),
                    'selected_rows':[r for r in rows if int(r['X'])==x]}
            paths[str(x)]=[str(v) for v in states]
            results.append(result);emit({'kind':'orbit',**result})
            if TOTAL>=LIMIT_TOTAL or time.monotonic()-START>30:break
        with gzip.open(ROOT/'native-paths.json.gz','wt',encoding='utf-8') as f:json.dump(paths,f,sort_keys=True)
        receipt={'status':'PASS_EXACT_INVERSE_AND_NATIVE_REPLAY' if complete and len(results)==len(roots) else 'PARTIAL',
                 'inverse_complete':complete,'root_count':len(roots),'followed_root_count':len(results),
                 'selected_word_count':len(rows),'native_updates':TOTAL,'results':results,
                 'python':platform.python_version(),'elapsed_seconds':time.monotonic()-START,
                 'code_sha256':{'inverse_unit.cpp':sha(ROOT/'inverse_unit.cpp'),'verify_returns.py':sha(ROOT/'verify_returns.py')},
                 'evidence_sha256':{'inverse-matches.jsonl':sha(ROOT/'inverse-matches.jsonl'),'inverse-events.jsonl':sha(ROOT/'inverse-events.jsonl'),'native-paths.json.gz':sha(ROOT/'native-paths.json.gz')},
                 'review':'Author execution and separate native replay; not noncoauthor review or asymptotic certification.'}
        (ROOT/'return-receipt.json').write_text(json.dumps(receipt,indent=2,sort_keys=True)+'\n')
        emit({'kind':'complete','status':receipt['status'],'roots':len(roots),'native_updates':TOTAL})

if __name__=='__main__':main()
