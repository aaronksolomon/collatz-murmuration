#!/usr/bin/env python3
"""Read-only same-author verifier; no producer import or trajectory generation.

Default: verify all220 compact local witnesses and all10780 scalar cells.
--full-evidence additionally checks the saved114 traces, selection and predicates.
Prints a receipt; use shell redirection to a NEW file to preserve it.
"""
from __future__ import annotations
import argparse
import hashlib
import json
from fractions import Fraction
from pathlib import Path
from typing import Any

n,u=10456,6597
J=(2,5,8,10,13,16,18)
F='110110110101101101011'
B=((485,306,24,68028),(1539,971,92,234461),(2593,1636,168,416436),
   (3647,2301,252,616237),(4701,2966,344,836618))


def cd(a:int,b:int)->int:return -((-a)//b)


def word(w:str)->tuple[int,int,list[int]]:
    ps=[j for j,v in enumerate(w) if v=='1']
    rho=sum((1<<j)*3**(len(ps)-1-t) for t,j in enumerate(ps))
    return len(ps),rho,ps


def lift(w:str)->tuple[int,int]:
    a,r,_=word(w);M=1<<len(w)
    return ((-r)*pow(3**a,-1,M))%M,M


def count(r:int,M:int,d:int,lo:int,hi:int)->tuple[int,int|None,int|None]:
    q0,q1=cd(lo-r,M),(hi-r)//M
    if q0>q1:return 0,None,None
    forbidden={(-r*pow(M,-1,3))%3,(-(r+d)*pow(M,-1,3))%3}
    total=q1-q0+1
    for a in forbidden:total-=(q1-a)//3-(q0-1-a)//3
    if total==0:return 0,None,None
    qa=next(q0+t for t in range(3) if (q0+t)%3 not in forbidden)
    qb=next(q1-t for t in range(3) if (q1-t)%3 not in forbidden)
    assert qa<=qb
    return total,r+M*qa,r+M*qb


def poly(caps:list[int])->int:
    value=0
    for pos in caps:value=3*value+(1<<pos)
    return value


class Fiber:
    def __init__(self,length:int,weight:int,caps:list[int]):
        self.length,self.weight,self.caps=length,weight,caps
        self.full=poly(caps)
        self.prefix=[0]
        for t in range(min(64,weight)):
            self.prefix.append(self.prefix[-1]+(1<<caps[t])*3**(weight-1-t))

    def interval(self,w:str)->tuple[int,int]|None:
        a,r,ps=word(w);k=len(w);v=self.weight-a
        if v<0 or v>self.length-k:return None
        if any(pos>self.caps[t] for t,pos in enumerate(ps)):return None
        if v and k>self.caps[a]:return None
        lo=3**v*r+(1<<k)*(3**v-(1<<v))
        hi=3**v*r+self.full-self.prefix[a]
        assert lo<=hi
        return lo,hi


def main()->None:
    ap=argparse.ArgumentParser();ap.add_argument('--full-evidence',action='store_true');args=ap.parse_args()
    root=Path(__file__).resolve().parent
    cert=json.loads((root/'local-witnesses.json').read_text())
    assert cert['head']==F and cert['departures']==list(J) and cert['branches']==[list(b) for b in B]
    D=(1<<n)-3**u;assert D>0
    full=Fiber(n,u,[(n*t)//u for t in range(u)]);C=full.full
    heads={j:F[:j]+'1' for j in J};addresses={j:lift(w) for j,w in heads.items()}
    alpha={j:Fraction(1<<j,3**(F[:j].count('1')+1)) for j in J}
    assert lift(F)==(1989627,2097152)
    models=[]
    for N,A,dcap,mcap in B:
        # Alternative first-hit cap expression, justified by its determinant-one bracket.
        assert 665*N-1054*A==1 and (1<<1054)<3**665 and 3**A<(1<<N)
        pf=Fiber(N,A,[(N*t)//A for t in range(A)])
        L,V=n-N,u-A
        sf=Fiber(L,V,[min(n*t//u,L-V-1+t) for t in range(V)])
        assert all((n*(V+t)//u-L)==(n*t//u)==(3**t).bit_length()-1 for t in range(14))
        models.append((pf,sf,(1<<N)-3**A,(1<<L)-3**V))
    witnesses={(r[0],r[1]):r for r in cert['witnesses']}
    assert len(witnesses)==220
    compatible=coarse_nonempty=joint_nonempty=pop0=pop1=whole_active=0
    recomputed=[];selection=[]
    for i,(N,A,dcap,mcap) in enumerate(B):
        pf,sf,Dp,Ds=models[i];L,V=n-N,u-A
        for d in range(4,dcap+1,4):
            s=(d&-d).bit_length()-1;matrix=[];possible=[]
            expected={2:(8,2),3:(2,2),4:(2,2),5:(8,5),6:(5,5),7:(5,5),8:(8,16)}[s]
            def loss(jm:int,jc:int)->int:
                q=3**u*alpha[jc]+((1<<L)*3**A)*alpha[jm]
                assert q.denominator==1
                return q.numerator
            bestloss=loss(*expected)
            for jm in J:
                for jc in J:
                    rm,Mm=addresses[jm];rc,Mc=addresses[jc]
                    ok=(rc-d-rm)%min(Mm,Mc)==0
                    expected_ok=(s>jm if jm==jc else s==min(jm,jc))
                    assert ok==expected_ok
                    if not ok:matrix.append(None);continue
                    compatible+=1
                    r,M=(rm,Mm) if Mm>=Mc else ((rc-d)%Mc,Mc)
                    basehi=min(mcap,960407-d)
                    qbase=count(r,M,d,605,basehi)
                    coarse_nonempty+=bool(qbase[0]);pop0+=qbase[0]
                    pl,ph=pf.interval(heads[jm]);sl,sh=sf.interval(heads[jc])
                    lo=max(605,cd(pl-(1<<N)*d,Dp),cd(sl+3**V*d,Ds))
                    hi=min(basehi,(ph-(1<<N)*d)//Dp,(sh+3**V*d)//Ds)
                    before=count(r,M,d,lo,hi)
                    charge=loss(jm,jc);assert charge>=bestloss
                    hi=min(hi,(C-charge)//D-d)
                    now=count(r,M,d,lo,hi)
                    whole_active+=now[0]<before[0]
                    joint_nonempty+=bool(now[0]);pop1+=now[0]
                    matrix.append([qbase[0],lo,hi,now[0]])
                    if now[0]:possible.append((charge,jm,jc,now[1],now[2]))
                    wr=witnesses[(i,d)]
                    if (jm,jc)==(wr[4],wr[5]):
                        m,c=wr[2],wr[3]
                        assert c==m+d and lo<=m<=hi and m%M==r and m%3 and c%3
                        assert charge==bestloss
                        # Endpoint integrality suffices for these finite native words.
                        for start,w in ((m,heads[jm]),(c,heads[jc])):
                            a,rho,_=word(w)
                            assert (3**a*start+rho)%(1<<len(w))==0
            assert possible
            wr=witnesses[(i,d)]
            assert sum(x is not None and x[3]>0 for x in matrix)==wr[6]
            assert sum(x[3] for x in matrix if x is not None)==wr[7]
            assert min(x[0] for x in possible)==bestloss
            recomputed.append(matrix)
            if d&(d-1)==0:
                _,jm,jc,first,last=min(possible)
                for m in sorted({first,last}):selection.append((i,d,m,m+d,jm,jc))
    totals=dict(compatible_cells=compatible,coarse_nonempty_cells=coarse_nonempty,
                joint_nonempty_cells=joint_nonempty,coarse_labeled_population=pop0,
                joint_labeled_population=pop1,additional_whole_loss_active_cells=whole_active)
    for key,value in totals.items():assert cert['summary'][key]==value,(key,value)
    assert len(selection)==53
    verified_transitions=0
    if args.full_evidence:
        e=json.loads((root/'evidence.json').read_text());cells=json.loads((root/'cells.json').read_text())
        for saved,calculated in zip(cells,recomputed):assert saved['cells']==calculated
        assert [(r['branch'],r['gap'],r['m'],r['c'],r['jm'],r['jc']) for r in e['pairs']]==selection
        ts=e['traces']
        def check_transition(x:int,y:int)->bool:return 2*y==(1+2*(x%2))*x+x%2
        for key,xs in ts.items():
            assert len(xs)==65 and xs[0]==int(key) and all(type(x) is int and x>0 for x in xs)
            assert all(check_transition(x,y) for x,y in zip(xs,xs[1:]))
            verified_transitions+=64
        assert verified_transitions==7296
        first_trace=next(iter(ts.values()))
        assert not check_transition(first_trace[0],first_trace[1]+1)
        for rec in e['pairs']+e['zero_controls']:
            m,c=rec['m'],rec['c'];xs,ys=ts[str(m)],ts[str(c)]
            wx=''.join(str(x%2) for x in xs[:-1]);wy=''.join(str(y%2) for y in ys[:-1])
            assert wx.startswith(heads[rec['jm']]) and wy.startswith(heads[rec['jc']])
            saved=rec['first'];actual={key:None for key in saved}
            def first_hit(key:str,k:int,**data:Any)->None:
                if actual[key] is None:actual[key]=dict(k=k,**data)
            for k in range(65):
                a=wx[:k].count('1');b=wy[:k].count('1')
                if xs[k]<m:first_hit('minimum_m',k,state=xs[k])
                if ys[k]<m:first_hit('minimum_c',k,state=ys[k])
                if k and 2**k>3**a:first_hit('coefficient_m',k,odd=a)
                if u*k-n*b>0:first_hit('canonical_c',k,odd=b,height=u*k-n*b)
                if rec['branch']=='zero':
                    checks=[('return_suffix',full,wx[:k],D*m,a,xs[k])]
                else:
                    i=rec['branch'];N,A,_,_=B[i];pf,sf,Dp,Ds=models[i];V=u-A
                    checks=[('connector',pf,wx[:k],Dp*m+2**N*rec['gap'],a,xs[k]),
                            ('return_suffix',sf,wy[:k],Ds*m-3**V*rec['gap'],b,ys[k])]
                for label,fiber,w,value,a1,x1 in checks:
                    bb=fiber.interval(w)
                    if bb is None:first_hit(label,k,reason='formal prefix geometry')
                    elif value<bb[0] or value>bb[1]:first_hit(label,k,reason='lower' if value<bb[0] else 'upper',observed_odd=a1,observed_state=x1)
            if m!=c:
                meets=[(max(a,b),a+b,a,b,x) for a,x in enumerate(xs) for b,y in enumerate(ys) if x==y and (rec['cut']+b-a)%n]
                if meets:
                    _,_,a,b,x=min(meets)
                    actual['cross_meeting']=dict(k=max(a,b),m_step=a,c_step=b,value=x,phase_difference=(rec['cut']+b-a)%n)
            assert actual==saved,(rec,actual)
        for name,wanted in cert['source_sha256'].items():
            assert hashlib.sha256((root/name).read_bytes()).hexdigest()==wanted,name
    # Two compact exact attachment witnesses, no generated trajectory.
    examples=json.loads((root/'examples.json').read_text())
    assert 2**9971*14303-3**6291*14311 < 35*3**6288-2**6292
    pf,_,Dp,_=models[2]
    P=Dp*352027+2**2593*64
    assert P>pf.interval('11011111')[1]
    assert 2**8*3007367==3**7*352027+2903
    receipt=dict(status='PASS_AUTHOR_VERIFICATION',scope='220 attained local head-pair witnesses and10780 scalar cells; not cyclic realization',
                 independent_noncoauthor_review=False,new_trajectories=0,witnesses=220,
                 scalar_cells=10780,verified_saved_transitions=verified_transitions,
                 full_evidence=args.full_evidence,tampered_transition_control_rejected=bool(args.full_evidence),
                 selected_exact_attachment_witnesses=2,totals=totals,
                 sha256={name:hashlib.sha256((root/name).read_bytes()).hexdigest() for name in ('probe.py','verify.py','local-witnesses.json','examples.json')})
    print(json.dumps(receipt,indent=2))


if __name__=='__main__':main()
