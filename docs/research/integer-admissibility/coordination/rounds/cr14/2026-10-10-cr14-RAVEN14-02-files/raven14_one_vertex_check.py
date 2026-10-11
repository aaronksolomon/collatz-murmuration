#!/usr/bin/env python3
"""RAVEN14/02: bounded exact adjacent-two-seam audit; see sibling run.md."""
import json
import math
from pathlib import Path

WORDS = {
    'RAVEN13-19-example': (1,2,1,2,1,1,2,1,2,2,2,2,2),
    'RAVEN13-21-PIN-control': tuple(map(int, '1112221222121122222')),
}

def rho(e):
    u, total, E = len(e), 0, 0
    for i, a in enumerate(e):
        total += (1 << E) * 3 ** (u - 1 - i)
        E += a
    return total

def nu2(x):
    return (x & -x).bit_length() - 1

def audit(name, e):
    u, n = len(e), sum(e)
    D = (1 << n) - 3**u
    E = [0]
    for v in e:
        E.append(E[-1] + v)
    Mfloor = [i*n//u for i in range(u+1)]
    L = [Mfloor[i]-E[i] for i in range(u+1)]
    assert 3 <= u <= 19 and n <= 31
    assert set(e) <= {1,2} and 3**u < (1 << n) < 2*3**u
    assert L[0] == L[u] == 0 and all(0 <= h <= 2 for h in L)
    rho_mech = sum((1 << Mfloor[i]) * 3**(u-1-i) for i in range(u))
    assert rho_mech < 2*u*3**(u-1)
    capD = [(1 << (L[i]+1))*rho_mech for i in range(u)]
    rt = [rho(tuple(e[(t+k)%u] for k in range(u))) for t in range(u)]
    assert all(0 < rt[i] < capD[i] for i in range(u))
    assert all((1 << e[i])*rt[(i+1)%u] == 3*rt[i]+D for i in range(u))
    inverse = pow(3**(u-1), -1, D)
    cutoff = (64*u+2)//3  # integer j must satisfy 5<=j<64u/3
    residues, candidates, first_rejections = [], [], []
    for m in range(u):
        em=e[m]
        C=rho(tuple(e[(m+1+k)%u] for k in range(u-1)))
        assert rt[m] == 3**(u-1) + (1 << em)*C
        assert rt[(m+1)%u] == (1 << (n-em)) + 3*C
        assert math.gcd(C,3) == 1
        rem=(- (1 << em)*C*inverse) % D
        residues.append({'m':m,'C':C,'j_mod_D':rem})
        available=[j for j in range(5,cutoff) if j % D == rem]
        if not available:
            first_rejections.append({'m':m,'why':'no_residue_in_linear_window'})
        for j in available:
            why=None
            if j%2==0: why='j_not_odd'
            elif C%j: why='j_not_divisor_of_C'
            elif j*(1 << (n-em))+3*C >= capD[(m+1)%u]: why='successor_cap_failure'
            else:
                rootnum=3**(u-1)+(1 << em)*(C//j)
                if rootnum%D: why='nonintegral_root'
                else:
                    x=[None]*u
                    x[m]=rootnum//D
                    x[(m+1)%u] = j*(3*x[m]+1)//(1 << em)
                    for k in range(1,u-1):
                        t=(m+k)%u
                        if (3*x[t]+1)%(1 << e[t]):
                            why='internal_noninteger_step';break
                        x[(t+1)%u]=(3*x[t]+1)//(1 << e[t])
                    if why is None:
                        y=[(3*xx+1)//(1 << e[t]) for t,xx in enumerate(x)]
                        good=(all(xx>0 and xx%2==1 and xx%3!=0 for xx in x)
                              and all(nu2(3*xx+1)==e[t] for t,xx in enumerate(x))
                              and all(D*x[t]<capD[t] for t in range(u))
                              and all((1 << e[t])*x[(t+1)%u]==3*x[t]+1
                                      for t in range(u) if t not in {(m-1)%u,m})
                              and y[(m-1)%u] == j*x[m]
                              and x[(m+1)%u] == j*y[m]
                              and math.prod(3*xx+1 for xx in x) == (1 << n)*math.prod(x))
                        if not good: why='physical_or_product_test_failed'
            candidates.append({'m':m,'j':j,'outcome':why or 'all_tests_pass'})
            if why is not None: first_rejections.append({'m':m,'why':why})
    return {'sample':name,'u':u,'n':n,'D':D,'canonical_heights':L,
            'rho_mechanical':rho_mech,'linear_j_bound_strict_numerator':64*u,
            'linear_j_bound_denominator':3,'exact_formula_checks':True,
            'phases_tested':u,'phase_residues':residues,
            'candidate_checks':candidates,'first_rejections':first_rejections,
            'survivor_count':sum(v['outcome']=='all_tests_pass' for v in candidates)}

def main():
    out={'prerecord':'2026-10-10-cr14-RAVEN14-02-files/run.md',
         'method':'Python 3 exact integer arithmetic; two fixed legal binary words',
         'cases':[audit(name,e) for name,e in WORDS.items()]}
    Path(__file__).with_name('splice-check-output.json').write_text(
        json.dumps(out,indent=2,sort_keys=True)+'\n',encoding='utf-8')
    for c in out['cases']:
        print(c['sample'], 'u',c['u'],'D',c['D'],
              'tested',c['phases_tested'],'candidates',len(c['candidate_checks']),
              'survivors',c['survivor_count'])

if __name__=='__main__':
    main()
