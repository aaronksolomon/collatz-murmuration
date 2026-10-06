"""Fixed exact checks of the CR03-R0 wide-corridor moment construction.

The two row fixtures generally do not meet the asymptotic CRT-width gate.
They are rational common-source checks, NOT finite integer seed witnesses.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import math
import platform
import time
from fractions import Fraction as F
from pathlib import Path

O = (1, 3, 5, 11, 13, 18, 20)
PREFIX_ONES = (0,1,2,3,4,5,6,8,11,13,14,16,17,18,19,20,23,25,27,28,29,30,31)
P = tuple(int(j in PREFIX_ONES) for j in range(32))
V = (1,1,0,0,1,0)


def rho(bits: tuple[int, ...]) -> int:
    ans = 0
    for j, bit in enumerate(bits):
        if bit:
            ans = 3 * ans + 2**j
    return ans


def profile(u: int, k: int) -> list[int]:
    L = [1] * u
    for t in (0,1,u-1): L[t] = 0
    for t in (4,5,12,13,19,20): L[t] = 2
    for t in (6,7,14,15,21,22): L[t] = 3
    for t in (16,17)[:k]: L[t] = 2
    for t in (23,24)[:2-k]: L[t] = 2
    return L


def word(L: list[int], a: list[int]) -> tuple[int, ...]:
    out = []
    for t in range(len(L)):
        gap = a[t] + L[t] - L[(t+1) % len(L)]
        if gap < 0:
            raise ValueError('illegal profile')
        out.extend([1] + [0] * gap)
    return tuple(out)


def step(x: int) -> int:
    return (3*x+1)//2 if x % 2 else x//2


def odd_next(x: int) -> int:
    y = 3*x+1
    return y // (y & -y)


def valuation(x: int) -> int:
    return (x & -x).bit_length()-1


def chord(z: F, values: list[F]) -> F:
    values = sorted(set(values))
    if z in values: return z*z
    for a,b in zip(values,values[1:]):
        if a < z < b: return (a+b)*z-a*b
    raise ValueError('mean outside supported interval')


def main(output: Path) -> None:
    output.mkdir(parents=True, exist_ok=True)
    start = time.monotonic()
    report = {'status':'running', 'python':platform.python_version(),
              'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              'scope':'fixed rational row fixtures and one integer finite arc; no finite full-seed witness',
              'rows':[], 'checks':0}
    stream = (output/'progress.jsonl').open('w')
    def check(ok: bool, label: str, **detail):
        report['checks'] += 1
        if not ok: raise ValueError(json.dumps({'test':label, **detail}, default=str))
    def checkpoint(phase: str, **detail):
        event = {'phase':phase,'checks':report['checks'], **detail}
        stream.write(json.dumps(event, sort_keys=True, default=str)+'\n');stream.flush()
        print(json.dumps(event, sort_keys=True, default=str), flush=True)
        (output/'wide-lift-audit.json').write_text(json.dumps(report,indent=2,sort_keys=True,default=str)+'\n')
        if time.monotonic()-start>30: raise TimeoutError('30-second preregistered limit')
    try:
        check(sum(P)==23 and rho(V)==31, 'prefix_suffix_grades')
        ent = (-rho(P)*pow(3**23,-1,2**32)) % 2**32
        Q=2**32*81
        xi=ent+2**32*(((49-ent)*pow(2**32,-1,81))%81)
        coeff=[(F(64,27),F(-31,27))]
        for bit in V+P:
            a,b=coeff[-1]
            coeff.append((a*(3 if bit else 1)/2, (b*(3 if bit else 1)+bit)/2))
        check(coeff[6]==(1,0),'suffix_returns_symbolic_root')
        check(len({a for a,b in coeff})==len(coeff),'distinct_affine_slopes')
        threshold=1+max([F(0)]+[-b/a for a,b in coeff]+
                        [abs(b-d)/abs(a-c) for i,(a,b) in enumerate(coeff)
                         for c,d in coeff[i+1:]])
        root=xi+Q*max(0,(threshold-xi)//Q+1)
        arc=[(64*root-31)//27]
        check((64*root-31)%27==0,'suffix_entrance_integral')
        for bit in V+P:
            check(arc[-1]%2==bit,'prepared_bit',bit=bit,state=arc[-1])
            arc.append(step(arc[-1]))
        check(arc[6]==root,'prepared_root_seam')
        check(all(x>0 and x%3 for x in arc),'positive_unit_arc')
        check(len(set(arc))==len(arc),'distinct_prepared_arc')
        check(root%108==103,'root_terminal_class')
        check(all(a*root+b==x for (a,b),x in zip(coeff,arc)),'affine_arc_agreement')
        report['prepared_arc']={'P':''.join(map(str,P)), 'P_rho':rho(P), 'P_entrance':ent,
                                'V':''.join(map(str,V)), 'CRT_modulus':Q,'CRT_representative':xi,
                                'threshold':str(threshold),'root':root,'states':arc}
        checkpoint('prepared_arc')
        for n,u in ((65,41),(485,306)):
            check(math.gcd(n,u)==1 and F(19,12)<F(n,u)<F(27,17),'row_domain')
            D=2**n-3**u;delta=F(D,3**u)
            m=[t*n//u for t in range(u+1)]
            a=[m[t+1]-m[t]-1 for t in range(u)]
            Ls=[profile(u,k) for k in range(3)]
            alt=Ls[1][:]
            alt[7:11]=[2,2,1,1];alt[15:18]=[3,3,3];alt[22:u-1]=[1]*(u-23)
            A=tuple(sorted({0,1,u-1,*O,*(t+1 for t in O)}))
            hist=(3,u-17,8,6)
            for L in Ls+[alt]:
                bits=word(L,a)
                check(len(bits)==n and sum(bits)==u,'word_grade')
                check(tuple(t for t in range(u) if L[(t+1)%u]==L[t]+1)==O,'same_complete_rises')
                check(tuple(L.count(h) for h in range(4))==hist,'same_histogram')
                check([L[t] for t in A]==[Ls[1][t] for t in A],'same_anchors')
                check(all(bits[m[t]-L[t]:m[t]-L[t]+2]==(1,1) for t in O),'all_rise_observations')
            ref=Ls[1];bits=word(ref,a)
            check(bits[:32]==P and bits[-6:]==V,'stated_prefix_suffix')
            check((m[16],m[17],m[23],m[24])==(25,26,36,38),'fixed_floor_values')
            check({L[17] for L in Ls+[alt]}=={1,2,3},'geometric_projection_witnesses')
            Z=[[F(1,2**h) for h in L] for L in Ls]
            Zstar=[(2*x+3*y)/5 for x,y in zip(Z[0],Z[2])]
            diff=[Zstar[t]-Z[1][t] for t in range(u)]
            check({t:diff[t] for t in range(u) if diff[t]}==
                  {16:F(1,10),17:F(-3,20),23:F(3,20),24:F(-1,10)},'source_differences')
            omega=[2**m[t]*3**(u-1-t) for t in range(u)]
            r1=sum(w*z for w,z in zip(omega,Z[1]))/D
            rstar=sum(w*z for w,z in zip(omega,Zstar))/D
            check(rstar-r1==F(omega[23],60*D),'root_width')
            states={t:arc[6+m[t]-ref[t]] for t in A if t!=u-1}
            states[u-1]=(4*root-1)//3
            check(all(x%2 and x%3 for x in states.values()),'anchored_odd_units')
            check(len(set(states.values()))==len(A),'anchored_distinct')
            check(len({odd_next(x) for x in states.values()})==len(A),'oddnext_injection')
            check(len({step(step(states[t])) for t in O})==len(O),'T2_injection')
            for t in A:
                predicted=ref[t]+1+a[t]-valuation(3*states[t]+1)
                check(predicted==ref[(t+1)%u],'successor_height',n=n,t=t)
                prev=(t-1)%u; exponent=1+a[prev]+ref[prev]-ref[t]
                check(exponent>=1 and (2**exponent*states[t])%9 in (4,7),'reference_predecessor_unit',t=t)
            check(states[18]%9==1,'anchor18_mod9')
            allowed=[h for h in (1,2,3) if pow(2,1+h,9)*(states[18]%9)%9 in (4,7)]
            check(allowed==[1,3],'phase17_actual_arithmetic_support')
            M2=sum(F(c,4**h) for h,c in enumerate(hist))
            row={'n':n,'u':u,'width_gate':rstar-r1>2*Q,'root_threshold_gate':r1>threshold,
                 'fixture_is_full_integer_seed':False,'mixtures':[]}
            for tau in (F(1,5),F(1,2),F(4,5)):
                y=[(1-tau)*p+tau*q for p,q in zip(Z[1],Zstar)]
                x=sum(w*z for w,z in zip(omega,y))/D
                v=[x]
                for t in range(u):v.append((3*v[-1]+y[t])/2**(1+a[t]))
                check(v[-1]==x,'Green_cyclic_closure')
                physical=[x]
                for bit in P:physical.append((3*physical[-1]+1)/2 if bit else physical[-1]/2)
                check(all(2**ref[t]*v[t]==physical[m[t]-ref[t]] for t in A if t!=u-1),
                      'same_root_reference_anchor',n=n,tau=str(tau))
                check(v[u-1]==(4*x-1)/3,'terminal_common_anchor')
                check(all(y[t]==F(1,8) for t in (7,15,22)),'successor_source_equalities')
                check(F(1,8)<y[17]<F(1,2),'seed_predecessor_interval')
                unfiltered=sum(chord(z,[F(1,2**h) for h in range(4)]) for z in y)
                check(unfiltered==M2,'zero_unfiltered_slack')
                gap=chord(y[17],[F(1,8),F(1,2)])-chord(y[17],[F(1,4),F(1,2)])
                check(gap==3*tau/160,'exact_moment_gap')
                loss=F(sum(omega),D)-x
                check(loss>max(F(u-3,12)/delta,F(7,9)/delta),'root_loss_gate')
                row['mixtures'].append({'tau':str(tau),'gap':str(gap),'root_is_integer':x.denominator==1})
            report['rows'].append(row);checkpoint('row',n=n,u=u)
        report['status']='complete';report['discrepancies']=0
        checkpoint('complete')
    except Exception as exc:
        report['status']='partial_timeout' if isinstance(exc,TimeoutError) else 'failed'
        report['error']=repr(exc);checkpoint('stopped');raise
    finally:
        report['elapsed_seconds']=round(time.monotonic()-start,6)
        (output/'wide-lift-audit.json').write_text(json.dumps(report,indent=2,sort_keys=True,default=str)+'\n')
        stream.close()


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path,default=Path('data'))
    main(parser.parse_args().output)
