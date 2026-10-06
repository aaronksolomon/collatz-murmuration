#!/usr/bin/env python3
"""Independent literal IBEX3 P2b check; no cycle or R1 admission claim."""
from __future__ import annotations
import argparse, hashlib, itertools, json
from datetime import datetime
from fractions import Fraction
from pathlib import Path
from zoneinfo import ZoneInfo

def now(): return datetime.now(ZoneInfo('America/Los_Angeles')).isoformat()
def v2(n):
    assert n>0
    return (n & -n).bit_length()-1

def check_family(canonical: bool):
    word=list(map(int,'101011010110101011010110101011010110101011'))
    rises=[0,9,16,24,33,40]
    heights=[0]*43
    for p in rises:
        heights[p+1]=heights[p+2]=1
    root=10624980849223765687
    period=3*2**68
    expected_B=1414837382083929560497
    expected_E=66
    if canonical:
        word=[0]+word; heights=[0]+heights; rises=[p+1 for p in rises]
        root=203848590685717727695; period=3*2**69
        expected_B=2939093753299371480203; expected_E=67
    q=len(word)
    exponents=[1+a+h-hn for a,h,hn in zip(word,heights,heights[1:])]
    E=[0]; B=0
    for e in exponents:
        assert e>=1
        B=3*B+2**E[-1]; E.append(E[-1]+e)
    assert E[-1]==expected_E and B==expected_B
    def orbit(r):
        xs=[r]
        for e in exponents:
            n=3*xs[-1]+1
            assert v2(n)==e
            xs.append(n//2**e)
        assert all(x>0 and x%2 and x%3 for x in xs)
        assert len(set(xs))==len(xs)
        return xs
    xs=orbit(root)
    if canonical:
        assert xs[1]==305772886028576591543==(3*root+1)//2
        assert root%24 in (7,23)
    anchors=sorted(set(rises)|{p+1 for p in rises}|({0} if canonical else set()))
    counts={'pre':0,'suc':0,'observed':0,'corridor':0}
    m=[0]
    for a in word: m.append(m[-1]+1+a)
    def local(z):
        assert len({z[i] for i in anchors})==len(anchors)
        images=[]; obs=[]
        for i in anchors:
            if i:
                assert (2**exponents[i-1]*z[i])%9 in (4,7)
                assert (2**exponents[i-1]*z[i]-1)//3==z[i-1]
                counts['pre']+=1
            assert i<q
            e=v2(3*z[i]+1)
            assert heights[i]+1+word[i]-e==heights[i+1]
            assert (3*z[i]+1)//2**e==z[i+1]
            images.append(z[i+1]); counts['suc']+=1
        assert len(set(images))==len(images)
        for p in rises:
            assert z[p]%4==3
            assert 3+word[p+1]-v2(9*z[p]+5)==1
            endpoint=Fraction(9*z[p]+5,4)
            assert endpoint.denominator==1
            obs.append(int(endpoint)); counts['observed']+=1
        assert len(set(obs))==len(obs)
        for p,t in zip(rises,rises[1:]):
            C2=sum(2**(m[i]-m[p])*3**(t-1-i)*2**(1-int(p+1<=i<=p+2))
                   for i in range(p,t))
            assert 2**(m[t]-m[p]+1)*z[t]-2*3**(t-p)*z[p]==C2
            counts['corridor']+=1
    slopes=[period*3**i//2**E[i] for i in range(q+1)]
    crossing_count=0; positive=[]
    for i,j in itertools.combinations(range(q+1),2):
        assert slopes[i]!=slopes[j]
        k=Fraction(xs[j]-xs[i],slopes[i]-slopes[j]); crossing_count+=1
        if k>=0: positive.append({'i':i,'j':j,'k':str(k)})
    assert not positive
    translations=[]
    for k in (0,1,2,17,1000):
        zs=orbit(root+k*period)
        assert zs==[x+k*s for x,s in zip(xs,slopes)]
        local(zs)
        translations.append({'k':k,'root':zs[0],'last':zs[-1]})
    return {'canonical':canonical,'q':q,'root':root,'period':period,
            'total_exponent':E[-1],'B':B,'rises':rises,
            'rise_states':[xs[i] for i in rises], 'states':xs,
            'crossing_pairs':crossing_count,'nonnegative_rational_crossings':positive,
            'checks':counts,'translations':translations,
            'periodic_R1_witness':False,'status':'accepted_local_certificate'}

def main():
    p=argparse.ArgumentParser();p.add_argument('--output',type=Path,required=True);args=p.parse_args()
    out={'owner':'cr05/TIGR2B/02','source_blob':'181997e7f7ddf4e299bbeeb51cf31fe1b8151f67',
         'started':now()}
    out['families']=[check_family(False),check_family(True)]
    out['crossing_pairs']=sum(x['crossing_pairs'] for x in out['families'])
    assert out['crossing_pairs']==1849
    out['finished']=now();out['status']='passed'
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(out,separators=(',',':'))+'\n',encoding='utf-8')
    print(json.dumps(out,indent=2))
if __name__=='__main__':main()
