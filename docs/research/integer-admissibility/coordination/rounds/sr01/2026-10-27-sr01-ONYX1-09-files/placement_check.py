#!/usr/bin/env python3
"""Fixed ONYX1/09 return-window scalar and two-endpoint ambiguity audit.
No tree, family, branch, or trajectory search. All three words are prescribed.
"""
from __future__ import annotations
import argparse
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import resource
import signal
import sys
import time

OPS=0

def check(p:bool,label:str)->None:
    global OPS
    OPS+=1
    if not p: raise AssertionError(label)
    if OPS>100000: raise RuntimeError('operation ceiling')

def fdata(q:Fraction)->dict:
    return {'numerator':str(q.numerator),'denominator':str(q.denominator),
            'decimal':float(q)}

def compose(word:str)->tuple[int,int]:
    a=p=0
    for j,b in enumerate(word):
        if b=='1': a+=1;p=3*p+(1<<j)
    return a,p

def word_at(x:int,word:str)->dict:
    states=[x];a=p=0;coeffs=[]
    for j,ch in enumerate(word):
        check(states[-1]%2==int(ch),'native source bit')
        if ch=='1':a+=1;p=3*p+(1<<j)
        numer=3**a*x+p
        check(numer%(1<<(j+1))==0,'affine integrality')
        states.append(numer//(1<<(j+1)))
        check(states[-1]>x,'positive locally minimum-compatible prefix')
        check(3**a>1<<(j+1),'proper coefficient expansion')
        coeffs.append([j+1,a])
    address=(-p*pow(3**a,-1,1<<len(word)))%(1<<len(word))
    check(x%(1<<len(word))==address,'inverse prefix address')
    return {'root':x,'word':word,'weight':a,'affine_numerator':p,
            'address':address,'modulus':1<<len(word),'states':states,
            'prefix_counts':coeffs}

def first_hit_reference(K:int,N:int)->tuple[int,list[int]]:
    check((3**K).bit_length()==N,'first-hit length')
    rem=3**(K-1); forward=1;F=0;caps=[]
    for t in range(K):
        ft=forward.bit_length()-1
        caps.append(ft)
        F+=rem*(1<<ft)
        forward*=3
        rem//=3
        global OPS
        OPS+=1
    return F,caps

def hull(K:int,N:int,word:str,F:int,caps:list[int])->dict:
    h=len(word);a,p=compose(word);v=K-a
    positions=[i for i,b in enumerate(word) if b=='1']
    check(0<=v<=N-h,'count feasibility')
    check(all(p0<=caps[t] for t,p0 in enumerate(positions)),'observed caps')
    check(not v or h<=caps[a],'next-odd guard')
    original_seen=sum(3**(K-1-t)*(1<<caps[t]) for t in range(a))
    actual_seen=3**v*p
    low=actual_seen+(1<<h)*(3**v-(1<<v))
    high=F-original_seen+actual_seen
    check(low<=high,'nonempty formal hull')
    return {'length':N,'odd_count':K,'head':word,'head_odd_count':a,
            'low':str(low),'high':str(high),'reference':str(F),
            'low_over_3K':fdata(Fraction(low,3**K)),
            'high_over_3K':fdata(Fraction(high,3**K))}

def main()->None:
    ap=argparse.ArgumentParser();ap.add_argument('--out',type=Path,required=True)
    args=ap.parse_args();args.out.mkdir(exist_ok=False)
    resource.setrlimit(resource.RLIMIT_AS,(256*1024**2,256*1024**2))
    signal.alarm(30);start=time.monotonic()
    n,u,M=10456,6597,960407
    Q=Fraction(1<<485,3**306)
    b=(Q-1)*M
    check(0<b<1024,'universal ten-bit displacement width')
    gamma=1-Fraction(2,3)**306
    tighter=b-gamma
    f=tighter.numerator//tighter.denominator
    check(f<=tighter<f+1,'sharp scalar floor brackets')
    lattice=4*(f//4)
    check(lattice<1024,'four-unit cap inside ten-bit range')
    N,A=6809,4296;L,V=n-N,u-A
    check((N,A)==(485+1054*6,306+665*6),'selected late branch')
    check((L,V)==(3647,2301),'complementary counts')
    check(665*N-1054*A==665*L-1054*V==1,'two determinant-one blocks')
    DP=(1<<N)-3**A;DS=(1<<L)-3**V
    check(DP>0 and DS>0,'positive separations')
    m=614395; ys=[614399,614911]
    check(m==1200*512-5,'fixed selected minimum')
    W='110110110';Z='111111111'
    fullwords=['1101101101','1111111111','1111111110']
    wordrecords=[word_at(x,w) for x,w in zip([m]+ys,fullwords)]
    for r in wordrecords:
        check(r['root']%4==3 and r['root']%3!=0,'native roots')
        check(68059<=r['root']<=M,'fixed reviewed height sector')
    check(m%512==507 and all(y%512==511 for y in ys),'identical nine-bit observation')
    FA,capsA=first_hit_reference(A,N);FV,capsV=first_hit_reference(V,L)
    Pbounds=hull(A,N,W,FA,capsA);Sbounds=hull(V,L,Z,FV,capsV)
    cases=[]
    for y in ys:
        d=y-m
        P=(1<<N)*y-3**A*m;S=(1<<L)*m-3**V*y
        qret=Fraction(1<<L,3**V)
        ppass=int(Pbounds['low'])<=P<=int(Pbounds['high'])
        spass=int(Sbounds['low'])<=S<=int(Sbounds['high'])
        ratio=Fraction(y,m)<qret
        decoded=(y%1024-m%1024)%1024
        check(decoded==d and 0<d<1024 and d%4==0,'ten-bit exact gap')
        check(decoded+1024> b,'invalid gap lift rejected by return allowance')
        check(ratio,'specific returning ratio allowance')
        # Preserve failure of proposed accommodation rather than searching a new pair.
        cases.append({'m':m,'y':y,'gap':d,'decoded_gap_10_bits':decoded,
                      'nine_bit_residues':[m%512,y%512],
                      'ten_bit_residues':[m%1024,y%1024],
                      'ratio_below_specific_return':ratio,
                      'P_in_same_endpoint_head_hull':ppass,
                      'S_in_same_endpoint_head_hull':spass,
                      'required_P':str(P),'required_S':str(S),
                      'P_over_3A':fdata(Fraction(P,3**A)),
                      'S_over_3V':fdata(Fraction(S,3**V)),
                      'P_upper_margin_over_3A':fdata(Fraction(int(Pbounds['high'])-P,3**A)),
                      'S_upper_margin_over_3V':fdata(Fraction(int(Sbounds['high'])-S,3**V)),
                      'S_lower_margin_over_3V':fdata(Fraction(S-int(Sbounds['low']),3**V))})
    negative=False
    try: word_at(m,'0101101101')
    except AssertionError: negative=True
    check(negative,'wrong bit negative control')
    result={'status':'PASS_FIXED_SCALAR_AND_HEAD_CHECKS',
            'all_two_segment_hulls_pass':all(c['P_in_same_endpoint_head_hull'] and c['S_in_same_endpoint_head_hull'] for c in cases),
            'row':[n,u],'branch':[N,A,L,V], 'fixed_root_cap':M,
            'Q':fdata(Q),'raw_maximum_gap':fdata(b),'with_grouped_return_floor':fdata(tighter),
            'integer_gap_floor':f,'four_unit_gap_cap':lattice,
            'word_checks':wordrecords,'P_hull':Pbounds,'S_hull':Sbounds,'cases':cases,
            'wrong_bit_rejected':negative,
            'counts':{'reference_terms':A+V,'prescribed_native_word_transitions':30,
                      'new_tree_nodes':0,'census_roots':0,'fixed_entrances':3,
                      'counted_scalar_and_term_actions':OPS},
            'proof_status':'ONYX author scalar validation; no peer review or complete cycle attainment',
            'python':sys.version,'seconds':time.monotonic()-start,
            'peak_resident_kib':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
            'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    check(result['peak_resident_kib']<262144,'RSS')
    text=json.dumps(result,sort_keys=True,indent=2)+'\n'
    check(len(text.encode())<1024**2,'output size')
    (args.out/'placement-results.json').write_text(text)
    small={k:result[k] for k in ('status','all_two_segment_hulls_pass','integer_gap_floor','four_unit_gap_cap','counts','seconds','peak_resident_kib')}
    small['bounds_decimal']={k:result[k]['decimal'] for k in ('raw_maximum_gap','with_grouped_return_floor')}
    small['hull_decimals']={k:{s:result[k][s]['decimal'] for s in ('low_over_3K','high_over_3K')} for k in ('P_hull','S_hull')}
    small['case_summary']=[{k:(v['decimal'] if isinstance(v,dict) and 'decimal' in v else v) for k,v in c.items() if k not in ('required_P','required_S')} for c in cases]
    print(json.dumps(small,indent=2));signal.alarm(0)

if __name__=='__main__': main()
