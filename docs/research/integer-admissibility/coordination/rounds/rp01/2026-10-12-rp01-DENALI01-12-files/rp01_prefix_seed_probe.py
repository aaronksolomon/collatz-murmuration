#!/usr/bin/env python3
"""DENALI01/12: exact, preregistered dyadic-prefix-compatible legal seed pilot."""
from math import gcd
import json
import platform
import sys

ROWS=((485,306,179),(1600,1009,591),(3197,2017,1180),(4757,3001,1756))
MAX_SEED=4095
MAX_STEPS=200


def parity_prefix(x, b):
    bits=[]
    while len(bits)<b:
        if len(bits)>=MAX_STEPS:
            return None
        bit=x&1
        bits.append(bit)
        x=(3*x+1)//2 if bit else x//2
    return bits


def test_candidate(x, B, u, z, a):
    L=[0]
    bits=[]
    state=x
    odd_index=0
    while len(bits)<B and odd_index<=u//4 and len(bits)<=MAX_STEPS:
        if not state&1:
            return {'failure':'odd_root_lost','time':odd_index},None
        y=(3*state+1)//2
        g=0
        while not y&1:
            g+=1
            y//=2
            if g>MAX_STEPS:
                return {'failure':'step_cap','time':odd_index},None
        bits.append(1)
        bits.extend([0]*g)
        nxt=L[-1]+a[odd_index]-g
        if nxt<0:
            return {'failure':'negative_L','time':odd_index,'L':nxt},None
        L.append(nxt)
        state=y
        odd_index+=1
    if len(bits)<B:
        return {'failure':'step_or_time_cap','time':odd_index},None
    truth=parity_prefix(x,B)
    if truth is None or bits[:B]!=truth:
        return {'failure':'prefix_mismatch','time':odd_index},None
    assert len(L)==odd_index+1
    if odd_index<u:
        L.append(0)
    L.extend([0]*(u+1-len(L)))
    assert len(L)==u+1 and L[0]==L[-1]==0
    gaps=[a[t]+L[t]-L[t+1] for t in range(u)]
    assert min(gaps)>=0 and sum(gaps)==z
    word_bits=[]
    for g in gaps:
        word_bits.append(1)
        word_bits.extend([0]*g)
    assert len(word_bits)==u+z and sum(word_bits)==u
    assert word_bits[:B]==truth
    return None,{'L':L,'gaps':gaps,'word_bits':word_bits,
                 'prefix_odd_count':odd_index,'prefix_bits':len(bits),
                 'prefix_max_height':max(L),'prefix_support':sum(v>0 for v in L)}


def main():
    results=[]
    for n,u,z in ROWS:
        assert n==u+z and gcd(n,u)==1
        a=[((t+1)*z)//u-(t*z)//u for t in range(u)]
        omega=[(1<<(t+(t*z)//u))*pow(3,u-1-t) for t in range(u)]
        rho_mech=sum(omega)
        D=(1<<n)-pow(3,u)
        assert D>1
        m_floor=rho_mech//D
        B=1
        while (1<<B)*D<=rho_mech:
            B+=1
        total=0
        feasible=0
        failures={}
        first_examples=[]
        min_fail_times={}
        for x in range(3,min(MAX_SEED,m_floor)+1,4):
            total+=1
            failure,w=test_candidate(x,B,u,z,a)
            if failure:
                reason=failure['failure']
                failures[reason]=failures.get(reason,0)+1
                if reason not in min_fail_times:
                    min_fail_times[reason]=failure['time']
                continue
            feasible+=1
            L=w['L']
            rho=sum(omega[t]//(1<<L[t]) for t in range(u))
            residue=(rho*pow(D,-1,1<<B))%(1<<B)
            assert residue==x, ('cylinder inconsistency',n,u,x,B,residue)
            if len(first_examples)<3:
                first_examples.append({
                    'x':x,'B':B,'R_B':residue,
                    'L_prefix':L[:min(len(L),40)],
                    'complete_odd_steps_for_prefix':w['prefix_odd_count'],
                    'prefix_support':w['prefix_support'],
                    'max_height':max(L),'rooted_loss_ratio':float((rho_mech-rho)/rho_mech),
                    'D_divides_rho':rho%D==0,
                    'actual_root_x0_equals_seed':(rho==D*x),
                })
        results.append({'n':n,'u':u,'z':z,'B_first_large_modulus':B,
            'mechanical_root_floor':m_floor,'seed_limit':min(MAX_SEED,m_floor),
            'seeds_tested':total,'feasible_prefix_seeds':feasible,
            'failures':failures,'first_fail_times':min_fail_times,
            'first_three_feasible':first_examples})
    out={'program':'rp01_prefix_seed_probe.py','python':sys.version.split()[0],
         'platform':platform.platform(),'seed_domain':'x=3 mod 4, 3<=x<=min(4095,floor(m_mech))',
         'results':results,'warning':'Finite prefix cylinder compatibility never proves full-D integrality'}
    print(json.dumps(out,indent=2))


if __name__=='__main__':
    main()
