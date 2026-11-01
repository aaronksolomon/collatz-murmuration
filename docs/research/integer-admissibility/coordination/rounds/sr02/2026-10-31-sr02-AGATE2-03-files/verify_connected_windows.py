"""Fixed E64/h=64 native-overlap refinement, preregistered in run.md.

No new root population or increased native horizon. Ambient E64 completeness
is an imported premise, not established by this checker.
"""
from __future__ import annotations
import hashlib
import itertools
import json
import platform
import resource
import signal
import sys
import time
from pathlib import Path
from typing import Any

ROOT=Path(__file__).resolve().parent
START=time.monotonic()

def emit(**event: Any) -> None:
    data={"elapsed_seconds":time.monotonic()-START,**event}
    line=json.dumps(data,sort_keys=True)
    with (ROOT/'progress.jsonl').open('a',encoding='utf-8') as f:
        f.write(line+'\n'); f.flush()
    print(line,flush=True)

def require(ok: bool, label: str, **detail: Any) -> None:
    if not ok:
        emit(status='FAIL',predicate=label,**detail)
        raise AssertionError(label)

def main() -> None:
    signal.alarm(20)
    resource.setrlimit(resource.RLIMIT_CPU,(20,20))
    resource.setrlimit(resource.RLIMIT_AS,(256*1024**2,256*1024**2))
    emit(status='START',domain='70 fixed E64 roots, exactly 64 native steps, bands 0..4')
    raw=(ROOT/'e64-input.json').read_bytes()
    blob=hashlib.sha1(f'blob {len(raw)}\0'.encode()+raw).hexdigest()
    require(blob=='1ad48fd8f215bde3d521776d5ebf199e9cf26394','exact input blob',actual=blob)
    source=json.loads(raw)
    E: list[int]=source['survivors']
    require(len(E)==70 and E==sorted(set(E)),'fixed input count/order')
    phases=[0]+[1054*k for k in range(1,10)]
    phases += [r+1054*k for r in [569,84,653,168] for k in range(10)]
    phases.sort()
    gaps=[y-x for x,y in zip(phases,phases[1:])]+[10456-phases[-1]]
    require(len(phases)==50 and len(set(phases))==50,'fifty permitted source/strip phases')
    require(min(gaps)==84,'minimum circular slot gap',gaps=gaps)
    histories: dict[int,list[int]]={}
    first_indices: dict[int,dict[int,int]]={}
    for x in E:
        states=[x]; odd_count=0
        for k in range(1,65):
            v=states[-1]; odd_count+=v&1
            states.append((3*v+1)//2 if v&1 else v//2)
            require(3**odd_count>2**k,'imported expanding head regression',root=x,time=k)
        histories[x]=states
        first_indices[x]={}
        for a,v in enumerate(states): first_indices[x].setdefault(v,a)
    hist_bytes=(json.dumps(histories,sort_keys=True,indent=2)+'\n').encode()
    (ROOT/'native-histories.json').write_bytes(hist_bytes)
    emit(status='PASS',phase='fixed native histories',roots=len(E),transitions=70*64)
    powers={x:x**665 for x in E}
    pair_witness: dict[tuple[int,int],dict[str,int] | None]={}
    for x,y in itertools.combinations(E,2):
        shared=set(first_indices[x])&set(first_indices[y])
        if shared:
            v=min(shared,key=lambda v:(max(first_indices[x][v],first_indices[y][v]),first_indices[x][v]+first_indices[y][v],v))
            pair_witness[x,y]={'x':x,'y':y,'a':first_indices[x][v],'b':first_indices[y][v],'shared_state':v}
        else: pair_witness[x,y]=None
    bands=[]
    for depth in range(5):
        window_records=[]
        for x in E:
            window=[y for y in E if y>=x and powers[y] < (1<<(depth+2))*powers[x]]
            require(1<=len(window)<=3,'old static window size',depth=depth,root=x,window=window)
            conflicts=[pair_witness[a,b] for a,b in itertools.combinations(window,2) if pair_witness[a,b] is not None]
            admissible=[]
            for size in range(1,len(window)+1):
                for subset in itertools.combinations(window,size):
                    if x not in subset: continue
                    if all(pair_witness[a,b] is None for a,b in itertools.combinations(subset,2)):
                        admissible.append(list(subset))
            max_size=max(map(len,admissible))
            maximizers=[s for s in admissible if len(s)==max_size]
            window_records.append({'source':x,'window':window,'conflicts':conflicts,'compatible_capacity':max_size,'maximizers':maximizers})
        old=max(len(r['window']) for r in window_records)
        new=max(r['compatible_capacity'] for r in window_records)
        bands.append({'depth':depth,'old_total_capacity':old,'connected_total_capacity':new,'proper_capacity':new-1,'maximizers':[{'source':r['source'],'subsets':r['maximizers']} for r in window_records if r['compatible_capacity']==new], 'nonsingleton_windows':[r for r in window_records if len(r['window'])>1]})
        emit(status='PASS',phase='band',depth=depth,old=old,connected=new,conflicted_windows=sum(bool(r['conflicts']) for r in window_records))
    require([b['old_total_capacity'] for b in bands]==[2,2,2,3,3],'old capacities reproduced')
    receipt={'status':'COMPLETE_FIXED_CONNECTED_AUDIT','row':[10456,6597], 'horizon':64,'root_count':70,'native_transition_count':4480,'minimum_circular_slot_gap':min(gaps),'native_history_sha256':hashlib.sha256(hist_bytes).hexdigest(),'input_git_blob':blob,'input_sha256':hashlib.sha256(raw).hexdigest(),'code_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'bands':bands,'global_colliding_pairs':sum(v is not None for v in pair_witness.values()),'scope':'Same fixed 70-set and horizon; no independent ambient coverage or canonical adoption; author-run only.','python':sys.version,'platform':platform.platform(),'elapsed_seconds':time.monotonic()-START,'peak_resident_kib':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}
    (ROOT/'connected-receipt.json').write_text(json.dumps(receipt,sort_keys=True,indent=2)+'\n',encoding='utf-8')
    emit(status='COMPLETE',capacities=[b['connected_total_capacity'] for b in bands],seconds=receipt['elapsed_seconds'])

if __name__=='__main__':
    try: main()
    except BaseException as e:
        emit(status='ABORTED',exception=type(e).__name__,message=str(e));raise
