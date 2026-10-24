#!/usr/bin/env python3
"""Fixed seven-prefix first-departure analysis; no trajectories or new rows."""
import hashlib
import json
import time
from fractions import Fraction
from pathlib import Path

ROOT=Path(__file__).resolve().parent

def count_window(residue, modulus, lo, hi):
    # Separate CRT progressions modulo 3*modulus; do not enumerate the window.
    count, minima = 0, []
    for shift in range(3):
        b=residue+shift*modulus
        if b%3==0 or b%4!=3:
            continue
        step=3*modulus
        first=b+step*(-((b-lo)//step))
        if first<=hi:
            count+=(hi-first)//step+1
            minima.append(first)
    return count, min(minima) if minima else None

def main():
    start=time.monotonic()
    print('Phase B: seven fixed prefix cylinders; no new trajectories', flush=True)
    c=json.loads((ROOT/'certificate.json').read_text())
    head=c['native_head'][:21]
    lo,hi=c['minimum_interval']
    rows=[]
    for j,bit in enumerate(head):
        if bit!='0':
            continue
        prefix=head[:j]+'1'
        t=head[:j].count('1')
        assert (3**t).bit_length()-1==j+1
        rho,a=0,0
        for k,b in enumerate(map(int,prefix)):
            rho=(3 if b else 1)*rho+b*(1<<k)
            a+=b
            assert (1<<(k+1))<3**a
        modulus=1<<len(prefix)
        residue=(-rho*pow(3**a,-1,modulus))%modulus
        count,smallest=count_window(residue,modulus,lo,hi)
        loss=Fraction(1<<j,3**(t+1))
        rows.append({'first_departure_position':j,'prior_odds':t,'prefix':prefix,
                     'residue':residue,'modulus':modulus,'count':count,'smallest':smallest,
                     'normalized_loss':[loss.numerator,loss.denominator]})
    admitted=[x for x in rows if x['count']]
    alpha=min(Fraction(*x['normalized_loss']) for x in admitted)
    n,u=c['row'];D=(1<<n)-3**u
    caps=[]
    for rec in c['profiles']:
        h,N,K=rec['h'],rec['N'],rec['K'];r,v=n-N,u-K
        R,power=0,1
        for t in range(K):
            R=3*R+(1<<(power.bit_length()-1))
            power*=3
        loss=alpha*3**K
        assert loss.denominator==1
        numer=((1<<r)-3**v)*(R-loss.numerator)-((1<<N)-3**K)*(3**v-(1<<v))
        bound=Fraction(numer,D)
        caps.append({'h':h,'integer_specific_gap_scaled_floor':bound.numerator*10**12//bound.denominator,
                     'scale':10**12,'even_gap_upper':2*(bound.numerator//(2*bound.denominator)),
                     'previous_even_gap_upper':rec['even_gap_upper'],
                     'improvement_scaled_floor':(Fraction(((1<<r)-3**v)*loss.numerator,D)*10**12).__floor__()})
    output={'status':'PASS_AUTHOR_CHECKED','row':[n,u],'minimum_interval':[lo,hi],
            'branches':rows,'admitted_branch_count':len(admitted),
            'sum_disjoint_branch_counts':sum(x['count'] for x in admitted),
            'minimum_normalized_loss':[alpha.numerator,alpha.denominator],
            'minimizers':[x['first_departure_position'] for x in admitted if Fraction(*x['normalized_loss'])==alpha],
            'gap_bounds':caps,'new_integer_transitions':0,'new_rational_transitions':0,
            'source_certificate_sha256':hashlib.sha256((ROOT/'certificate.json').read_bytes()).hexdigest(),
            'code_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            'elapsed_seconds':time.monotonic()-start,
            'independent_review':False}
    with (ROOT/'head-loss.json').open('x') as f:json.dump(output,f,indent=2);f.write('\n')
    line=f"PASS: {len(rows)} fixed heads; admitted {len(admitted)}; loss {alpha}; even caps {[x['even_gap_upper'] for x in caps]}; zero new transitions"
    with (ROOT/'head-loss.log').open('x') as f:f.write(line+'\n')
    print(line,flush=True)

if __name__=='__main__':main()
