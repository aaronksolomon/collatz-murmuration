"""Registered static interpretation of ONE saved even valuation per E64 head."""
from __future__ import annotations
import argparse, hashlib, json, platform, resource, signal, time
from pathlib import Path

def timed_out(_s, _f): raise TimeoutError('registered 30-second wall limit')

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--input',type=Path,required=True); ap.add_argument('--output',type=Path,required=True); args=ap.parse_args()
    resource.setrlimit(resource.RLIMIT_AS,(384*1024**2,384*1024**2)); resource.setrlimit(resource.RLIMIT_CPU,(25,25))
    signal.signal(signal.SIGALRM,timed_out); signal.alarm(30); start=time.monotonic()
    raw=args.input.read_bytes(); old=json.loads(raw); assert old['status']=='PASS_FIXED_DOMAIN'
    rows=old['per_root']; assert len(rows)==70
    data={}
    for row in rows:
        x=row['m']; s=row['forced_initial_even_count']; a=row['a']; core=row['endpoint_odd_core']
        assert s<=55 and 64+s<=119 and 10139+64+s<10456
        data[x]={'s':s,'a':a,'core':core,'d':665*(64+s)-1054*a,'budget_pass':row['new_margin_sign']>=0}
    exclusions={'budget':[],'minimum':[],'phase':[]}; sources=[]
    for x,v in data.items():
        if not v['budget_pass']: exclusions['budget'].append(x)
        if v['core']<=x: exclusions['minimum'].append(x)
        if v['d']>0: exclusions['phase'].append(x)
        if v['budget_pass'] and v['core']>x and v['d']<=0: sources.append(x)
    powers={x:x**665 for x in data}
    windows=[]; maxima=[]; max_windows=[]
    for c in range(5):
        group=[]
        for m in sources:
            window=[x for x,v in data.items() if x>=m and powers[x]<2**(c+2)*powers[m]
                    and v['budget_pass'] and v['core']>m and v['d']<=c]
            assert m in window
            group.append({'depth':c,'source':m,'window':window,'total_capacity':len(window)})
        maximum=max(t['total_capacity'] for t in group)
        maxima.append(maximum); max_windows.append([r for r in group if r['total_capacity']==maximum]); windows+=group
    result={'status':'PASS_FIXED_PLACEMENT_DOMAIN','preregistration_commit':'258b0dabc5ee08689670f466dcacc66d15d6c88d',
            'python':platform.python_version(),'input_sha256':hashlib.sha256(raw).hexdigest(),
            'code_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            'root_count':70,'new_native_updates':0,'exclusions_by_predicate':exclusions,
            'surviving_sources':sources,'source_count':len(sources),'per_root_data':data,
            'max_total_capacities':maxima,'max_proper_capacities':[a-1 for a in maxima],
            'maximizing_windows':max_windows,'all_windows':windows,'elapsed_seconds':time.monotonic()-start}
    out=(json.dumps(result,indent=2)+'\n').encode(); assert len(out)<2*1024**2; args.output.write_bytes(out); signal.alarm(0)
    print(json.dumps({k:result[k] for k in ['status','source_count','surviving_sources','exclusions_by_predicate','max_total_capacities','max_proper_capacities','elapsed_seconds']},indent=2))
    print('depth4_maximizers',max_windows[4]); print('receipt_bytes',len(out))
if __name__=='__main__': main()
