#!/usr/bin/env python3
"""Exact all-placement H=1 local return graph, on the preregistered row.

A local return is not a common-source witness. This program exports graph
returns for a separately checked common-histogram lift. No LP is used here.
"""
from __future__ import annotations
from collections import Counter
from datetime import datetime
from fractions import Fraction as F
from functools import lru_cache
import argparse, hashlib, json, math, platform, time
from pathlib import Path
from zoneinfo import ZoneInfo

N,U=65,41
D=2**N-3**U
MEC=[i*N//U for i in range(U+1)]
A=[MEC[i+1]-MEC[i]-1 for i in range(U)]
OMEGA=[2**MEC[i]*3**(U-1-i) for i in range(U)]
MM=F(sum(OMEGA),D)
LIMITS={'root_pairs':200,'states':200000,'transitions':2000000,'closed_traces':10000}

def v2(x):
    assert x>0
    return (x&-x).bit_length()-1

def oddunit(x):return x>0 and x%2==1 and x%3!=0

def ceildiv(a,b):return -(-a//b)

def first_rise(x):
    state=x;trace=[state]
    for p,a in enumerate(A):
        e=v2(3*state+1)
        if e!=1+a:
            if a==1 and e==1:return {'status':'rise','p':p,'r':state,'trace':trace}
            return {'status':'downward_exit','p':p,'r':state,'e':e,'nominal':1+a,'trace':trace}
        state=(3*state+1)//2**e;trace.append(state)
    return {'status':'no_rise','trace':trace}

@lru_cache(None)
def table(p,q):
    d=q-p; w=[2**(MEC[i]-MEC[p])*3**(q-1-i) for i in range(p,q)]
    cs=[2*sum(w)]
    for k in range(1,d):cs.append(cs[-1]-w[k])
    return 2*3**d,2**(MEC[q]-MEC[p]+1),tuple(cs)

def first_ks(p,q,r):
    d=q-p
    if d<2:return []
    f=3+A[p+1]-v2(9*r+5)
    if f==0:return [1]
    if f==1:return list(range(2,d))
    return []

def last_ks(p,q,s,ks):
    return [k for k in ks if (2**(1+A[q-1]+int(k==q-p-1))*s)%9 in (4,7)]

def make_edge(p,q,r,s,ks,final=False,g=1):
    P,Q,C=table(p,q)
    return {'p':p,'q':q,'r':r,'s':s,'ks':ks,'P':P,'Q':Q,'C':[C[k] for k in ks],
            'target':Q*s-P*r,'terminal':final,'g':g}

def outgoing(p,r,stats):
    for q in range(p+2,U-1):
        if A[q]!=1:continue
        ks=first_ks(p,q,r)
        if not ks:continue
        P,Q,C=table(p,q)
        low=ceildiv(P*r+C[ks[-1]],Q);high=(P*r+C[ks[0]])//Q
        low=max(1,low);high=min(high,ceildiv(2*MM.numerator,MM.denominator)-1)
        for s in range(low+((3-low)%4),high+1,4):
            stats['transitions']+=1
            if stats['transitions']>LIMITS['transitions']:raise RuntimeError('transition limit')
            if not oddunit(s):continue
            ok=last_ks(p,q,s,ks)
            target=Q*s-P*r
            if ok and C[ok[-1]]<=target<=C[ok[0]]:
                yield make_edge(p,q,r,s,ok)

def terminal(p,r,x,g):
    end=U-1;s=(2**(g+1)*x-1)//3
    if not oddunit(s):return None
    P,Q,C=table(p,end);d=end-p
    if g==1:
        ks=last_ks(p,end,s,first_ks(p,end,r))
        floor={19:3,31:2,55:1,67:4,91:0,103:1}.get(x%108,99)
        ks=[k for k in ks if floor<=1 and (floor==0 or k>=d-2)]
        target=Q*s-P*r
        if ks and C[ks[-1]]<=target<=C[ks[0]]:
            return make_edge(p,end,r,s,ks,True,g)
        return None
    # End is high: all heights after the last rise remain one. There is no
    # source freedom on this terminal corridor. Count includes the endpoint.
    if 2*(P*r+C[d-1])!=Q*s:return None
    f=3+A[p+1]-v2(9*r+5)
    if f!=(1 if d>=2 else 0):return None
    hprev=1 if d>=2 else 0
    e=1+A[end-1]+hprev-1
    if e<1 or (2**e*s)%9 not in (4,7):return None
    z=make_edge(p,end,r,s,[d-1],True,g)
    z['target']=F(Q*s,2)-P*r
    z['high_count_extra']=1
    return z

def tuple_check(x,g,fr,edges):
    states={0:x,1:(3*x+1)//2,U-1:(2**(g+1)*x-1)//3}
    for edge in edges:
        p,r=edge['p'],edge['r']
        for t,v in ((p,r),(p+1,(3*r+1)//2)):
            if t in states and states[t]!=v:return False,'same_position',states
            states[t]=v
    if not all(oddunit(v) for v in states.values()):return False,'unit',states
    if len(set(states.values()))!=len(states):return False,'distinctness',states
    images=[(3*v+1)>>v2(3*v+1) for v in states.values()]
    if len(set(images))!=len(images):return False,'OddNext_injection',states
    return True,'passed',states

def stringify(x):
    if isinstance(x,F):return str(x)
    raise TypeError(type(x).__name__)

def main():
    parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path,required=True);parser.add_argument('--wall',type=float,default=40);args=parser.parse_args()
    start=time.monotonic();started=datetime.now(ZoneInfo('America/Los_Angeles')).isoformat()
    stats=Counter();roots=[];closed=[];status='complete'
    def checkpoint():
        o={'status':status,'started':started,'completed':datetime.now(ZoneInfo('America/Los_Angeles')).isoformat(),'python':platform.python_version(),
           'row':[N,U],'D':str(D),'mechanical_root':str(MM),'root_bounds':[ceildiv(MM.numerator,2*MM.denominator),int(MM)],
           'limits':LIMITS,'counts':dict(stats),'roots':roots,'closed_traces':closed,
           'elapsed_seconds':time.monotonic()-start,'code_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
        args.output.parent.mkdir(parents=True,exist_ok=True);args.output.write_text(json.dumps(o,default=stringify,indent=2)+'\n')
    try:
      for g in (1,2):
       for x in range(ceildiv(MM.numerator,2*MM.denominator),int(MM)+1):
        if x%4!=3 or (2**(g+1)*x)%3!=1:continue
        stats['root_pairs']+=1
        if stats['root_pairs']>LIMITS['root_pairs']:raise RuntimeError('root limit')
        info={'x':x,'g':g};rootstats=Counter()
        end=(2**(g+1)*x-1)//3
        if not oddunit(end):info['status']='terminal_unit';roots.append(info);continue
        if g==1 and {19:3,31:2,55:1,67:4,91:0,103:1}.get(x%108,99)>1:
            info['status']='G25_height';roots.append(info);continue
        fr=first_rise(x);info['first_rise']=fr
        if fr['status']!='rise' or fr['p']>=U-3+g:
            info['status']='initial_corridor';roots.append(info);continue
        nodes={(fr['p'],fr['r']):[]};byphase={fr['p']:{fr['r']}}
        for p in range(fr['p'],U-1):
          for r in sorted(byphase.get(p,())):
            stats['states']+=1;rootstats['states']+=1
            if stats['states']>LIMITS['states']:raise RuntimeError('state limit')
            if time.monotonic()-start>args.wall:raise TimeoutError('wall limit')
            final=terminal(p,r,x,g)
            if final:
                stats['terminal_returns']+=1;rootstats['terminal_returns']+=1
                # Enumerate incoming paths only when a terminal closure exists.
                def paths(node):
                    if node==(fr['p'],fr['r']):yield [];return
                    for prev,e in nodes[node]:
                        for path in paths(prev):yield path+[e]
                for path in paths((p,r)):
                    es=path+[final];ok,reason,states=tuple_check(x,g,fr,es)
                    stats['closed_traces']+=1;rootstats['closed_traces']+=1
                    if stats['closed_traces']>LIMITS['closed_traces']:raise RuntimeError('closed trace limit')
                    closed.append({'x':x,'g':g,'rises':[e['p'] for e in es],
                        'tuple_pass':ok,'tuple_failure':reason,'states':states,'components':es})
            for e in outgoing(p,r,stats):
                node=(e['q'],e['s']);nodes.setdefault(node,[]).append(((p,r),e));byphase.setdefault(e['q'],set()).add(e['s'])
                rootstats['edges']+=1
        info|={'status':'graph_complete','counts':dict(rootstats)};roots.append(info);checkpoint()
    except (RuntimeError,TimeoutError) as exc:
        status='stopped:'+str(exc)
    checkpoint()
    print(status,dict(stats));print('tuple passes',sum(c['tuple_pass'] for c in closed))
    for c in closed[:10]:print(c['x'],c['g'],c['rises'],c['tuple_failure'],[e['ks'] for e in c['components']])

if __name__=='__main__':main()
