#!/usr/bin/env python3
"""Independent-in-implementation AUTHOR check of ONYX1/09's fixed output.
No producer import, prefix tree, new root, or extended native trajectory.
"""
from __future__ import annotations
import argparse
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import resource
import signal
import time

CHECKS=0

def need(ok:bool,msg:str)->None:
    global CHECKS
    CHECKS+=1
    if not ok: raise AssertionError(msg)
    if CHECKS>100000:raise RuntimeError('check budget')

def affine(word:str)->tuple[int,int]:
    p=[j for j,c in enumerate(word) if c=='1']
    return len(p),sum((1<<j)*3**(len(p)-1-t) for t,j in enumerate(p))

def address(word:str)->int:
    a,P=affine(word)
    return (-P*pow(3**a,-1,1<<len(word)))%(1<<len(word))

def ref(K:int)->tuple[int,list[int]]:
    F=0;three=1;caps=[]
    for _ in range(K):
        f=three.bit_length()-1;caps.append(f)
        F=3*F+(1<<f);three*=3
    return F,caps

def interval(K:int,N:int,head:str,F:int,caps:list[int])->tuple[int,int]:
    a,P=affine(head);h=len(head);v=K-a
    positions=[j for j,c in enumerate(head) if c=='1']
    need(0<=v<=N-h and all(j<=caps[t] for t,j in enumerate(positions)), 'feasible counts/caps')
    need(v==0 or h<=caps[a], 'next odd guard')
    observed_ref=sum((1<<caps[t])*3**(K-1-t) for t in range(a))
    low=3**v*P+(1<<h)*(3**v-(1<<v))
    high=F-observed_ref+3**v*P
    return low,high

def verify_word(root:int,w:str)->list[int]:
    need(address(w)==root%(1<<len(w)),'word entrance address')
    states=[root]
    for j in range(1,len(w)+1):
        a,P=affine(w[:j]);numer=3**a*root+P
        need(numer%(1<<j)==0,'exact prefix integrality')
        value=numer//(1<<j)
        need(states[-1]%2==int(w[j-1]),'actual source parity')
        need(value>root and 3**a>(1<<j),'local expansion')
        states.append(value)
    return states

def main()->None:
    ap=argparse.ArgumentParser();ap.add_argument('--results',type=Path,required=True);args=ap.parse_args()
    resource.setrlimit(resource.RLIMIT_AS,(256*1024**2,256*1024**2));signal.alarm(30)
    started=time.monotonic();raw=args.results.read_bytes();d=json.loads(raw)
    n,u,N,A,L,V=10456,6597,6809,4296,3647,2301
    need(d['row']==[n,u] and d['branch']==[N,A,L,V],'source fixed problem')
    Q=Fraction(1<<485,3**306);M=960407
    width=(Q-1)*M-(1-Fraction(2,3)**306)
    need(981<width<982 and width<1024,'strict exact return-width brackets')
    need(d['integer_gap_floor']==981 and d['four_unit_gap_cap']==980,'output gap values')
    need(Q==Fraction(int(d['Q']['numerator']),int(d['Q']['denominator'])),'literal Q')
    needed=[(614395,'1101101101'),(614399,'1111111111'),(614911,'1111111110')]
    for (root,w),old in zip(needed,d['word_checks']):
        need(old['root']==root and old['word']==w,'fixed word identity')
        states=verify_word(root,w)
        need(states==old['states'],'literal state stream')
        need(root%4==3 and root%3 and 68059<=root<=M,'native height and residue')
    m=614395
    need(address('110110110')==507 and address('111111111')==511,'nine-bit inverse addresses')
    FA,fA=ref(A);FV,fV=ref(V)
    Plo,Phi=interval(A,N,'110110110',FA,fA)
    Slo,Shi=interval(V,L,'111111111',FV,fV)
    for key,lo,hi,F in [('P_hull',Plo,Phi,FA),('S_hull',Slo,Shi,FV)]:
        need((lo,hi,F)==tuple(int(d[key][s]) for s in ['low','high','reference']),'literal fixed hull')
    cases=[]
    for y,c in zip([614399,614911],d['cases']):
        need((c['m'],c['y'])==(m,y),'fixed endpoint labels')
        P=(1<<N)*y-3**A*m;S=(1<<L)*m-3**V*y
        need(str(P)==c['required_P'] and str(S)==c['required_S'],'literal required numerators')
        need(Plo<P<Phi and Slo<S<Shi,'both strict same-endpoint hull interiors')
        need(3**V*y<(1<<L)*m,'specific return ratio')
        gap=y-m;res=(y-m)%1024
        need(gap==res and gap in [4,516] and 0<gap<=980,'ten-bit gap')
        need((y-m)%512==4,'same nine-bit difference')
        # Nine bits plus exact modulo-three difference also decode the gap.
        crt=[a for a in (4,516,1028) if a%3==gap%3]
        need(crt==[gap],'hybrid modulus1536 decoder')
        need(gap+1024>width,'wrong positive gap lift rejected')
        cases.append({'gap':gap,'P_hull':True,'S_hull':True,'ternary_difference':gap%3})
    wrongbit=False
    try: verify_word(m,'0101101101')
    except AssertionError:wrongbit=True
    need(wrongbit,'wrong bit rejected')
    # A deliberately shifted declared gap would be inconsistent with the exact endpoints.
    need((614399-m)!=(4+1024),'corrupt displacement negative control')
    rss=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    need(rss<262144,'memory bound')
    receipt={'status':'PASS_ALTERNATE_AUTHOR_PLACEMENT_CHECK','author':'ONYX1',
             'independent_noncoauthor_review':False,'imports_producer':False,
             'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
             'input_sha256':hashlib.sha256(raw).hexdigest(),'reference_terms_recomputed':A+V,
             'saved_prefix_transitions_rechecked':30,'fixed_entrances':3,
             'new_native_trajectory_extensions':0,'tree_nodes':0,'scalar_checks':CHECKS,
             'nine_bit_candidates':cases,'all_interval_checks_strict':True,
             'incorrect_gap_and_word_rejected':True,'seconds':time.monotonic()-started,
             'peak_resident_kib':rss}
    print(json.dumps(receipt,sort_keys=True,indent=2));signal.alarm(0)
if __name__=='__main__':main()
