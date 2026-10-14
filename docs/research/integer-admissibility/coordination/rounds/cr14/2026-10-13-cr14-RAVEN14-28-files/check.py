#!/usr/bin/env python3
"""RAVEN14/28 preregistered fixed exact root-anchored two-block test."""
from fractions import Fraction
from pathlib import Path
import json, math

HERE = Path(__file__).resolve().parent

def numerator(exps):
    length = len(exps)
    e = 0
    rho = 0
    for j, v in enumerate(exps):
        rho += (1 << e) * 3 ** (length - 1 - j)
        e += v
    return rho

def pair(q):
    return [q.numerator, q.denominator]

def propagate(start, exps):
    out = [start]
    x = start
    for e in exps:
        x = (3*x + 1)/(1 << e)
        out.append(x)
    return out

def case(u, n, planned_large):
    assert u >= 3 and math.gcd(u,n)==1
    e = [((i+1)*n//u - i*n//u) for i in range(u)]
    assert set(e).issubset({1,2})
    D = (1 << n) - 3**u
    assert D > 0
    assert sum(e) == n
    E = [i*n//u for i in range(u+1)]
    assert E[-1] == n
    rho = numerator(e)
    q0 = Fraction(rho, D)
    q_states = propagate(q0, e)
    assert q_states[-1] == q0
    assert all(0 < q < 2*q0 for q in q_states[:-1])
    root_cap = 2*q0
    res = {
        'u':u, 'n':n, 'D':D, 'mechanical_exponents':e,
        'mechanical_rho':rho, 'M':pair(q0),
        'all_L_zero':True,
        'positive_prefix_cuts':[],
        'all_cuts':[]
    }
    for t in range(1,u):
        j = (t*n)%u
        N = E[t]
        A_pos = (1 << N) > 3**t
        expected_j_max = math.ceil(6) # less-than bound applies only when eta*u<6
        rec = {'t':t,'fractional_remainder_numerator':j, 'prefix_positive':A_pos}
        assert j >= 1
        if not A_pos:
            rec['split_branch']='not_positive'
        else:
            da = (1 << N) - 3**t
            db = (1 << (n-N)) - 3**(u-t)
            assert da>0 and db>0
            ra = Fraction(numerator(e[:t]), da)
            rb = Fraction(numerator(e[t:]), db)
            assert ra>0 and rb>0 and ra!=rb
            xa = propagate(ra, e[:t])
            xb = propagate(rb, e[t:])
            assert xa[-1]==ra and xb[-1]==rb
            states = xa[:-1]+xb[:-1]
            outgoing = [(3*x+1)/(1<<v) for x,v in zip(states,e)]
            assert all(outgoing[i]==states[(i+1)%u] for i in range(u) if i not in (t-1,u-1))
            assert outgoing[t-1]==ra and outgoing[-1]==rb
            assert outgoing[t-1]!=rb and outgoing[-1]!=ra
            assert sum(outgoing)==sum(states)
            px=math.prod(states)
            py=math.prod(outgoing)
            assert px==py
            assert all(x>0 for x in states)
            caps_ok = all(x<root_cap for x in states)
            rec.update({
                'split_branch':'positive_rational_nonclosing',
                'prefix_fixed_root':pair(ra), 'suffix_fixed_root':pair(rb),
                'starts_both_within_cap':ra<root_cap and rb<root_cap,
                'full_phase_cap_ok':caps_ok,
                'max_phase_to_M':pair(max(states)/q0),
                'all_integer_phases':all(x.denominator==1 for x in states),
                'root_canonical_cap_x0_less_M':ra<q0,
                'seam_residuals':[pair((1<<e[t-1])*states[t]-3*states[t-1]-1),
                                  pair((1<<e[-1])*states[0]-3*states[-1]-1)],
                'exact_product_equal':True,
                'exact_first_moment_equal':True,
                'any_terminal_odd_integer':all(x.denominator==1 and x.numerator%2==1 for x in outgoing),
            })
            res['positive_prefix_cuts'].append(rec)
        res['all_cuts'].append({'t':t,'j':j,'prefix_positive':A_pos})
    if planned_large:
        assert u==22 and n==35
        assert all(c['fractional_remainder_numerator']<=5 for c in res['positive_prefix_cuts'])
        assert len(res['positive_prefix_cuts'])<=5
    else:
        assert u==3 and n==5 and not res['positive_prefix_cuts']
    return res

def main():
    large=case(22,35,True)
    small=case(3,5,False)
    result={'method':'Python3 exact standard-library Fraction and integer arithmetic',
            'preregistration':'2026-10-13-cr14-RAVEN14-28-files/run.md',
            'cases':[large,small]}
    out=HERE/'results.json'
    out.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    for r in result['cases']:
        print('u',r['u'],'n',r['n'],'D',r['D'],
              'positive_prefix_cuts',len(r['positive_prefix_cuts']))
        for k in r['positive_prefix_cuts']:
            print(' cut',k['t'],'j',k['fractional_remainder_numerator'],
                  'caps',k['full_phase_cap_ok'],'integer',k['all_integer_phases'],
                  'M',r['M'],'roots',k['prefix_fixed_root'],k['suffix_fixed_root'])
if __name__=='__main__':
    main()
