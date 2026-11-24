"""Exact finite certificate for ZIRCON1/02 Z4; see run.md before running.

No Collatz trajectories are enumerated. The two generators cover the same
bounded arithmetic packet population, and all comparisons use Fractions.
"""

from collections import defaultdict
from fractions import Fraction as F
from pathlib import Path
import hashlib
import json
import platform

B = 2**20
T = 2**17
MA = 191069
MB = 2256663


def v2(n):
    assert n > 0
    return (n & -n).bit_length() - 1


def av(v):
    return 1 + F(1, 3*v)


def score(b, a):
    return (1 + (1 - F(2, 3)**a)/b)/av(T)**a


def rational(x):
    return str(x.numerator) + "/" + str(x.denominator)


def describe(pair):
    a, t = pair
    b = 2**a*t - 1
    p = 2*3**(a-1)*t - 1
    q = v2(3*p + 1)
    Q = score(b, a)
    weak = F(1, b) - F(a, 3*T+1)
    return dict(a=a, t=t, b=b, p=p, q=q, Q=rational(Q),
                Q_gt_one=Q > 1, weak_log_bound=rational(weak))


def main():
    checks = {}
    progression = []
    for a in range(1, 12):
        lower = (B+1)//3**a + 1
        upper = min(T//2**a, B//(2*3**(a-1)))
        lower += (lower+1) % 2
        for t in range(lower, upper+1, 2):
            b = 2**a*t-1
            p = 2*3**(a-1)*t-1
            assert 0 < b < T and 3*p > 2*B-1 and p < B
            assert v2(b+1) == a and v2(3*p+1) >= 2
            progression.append((a, t))

    # An independent generator from odd starts, without progression bounds.
    direct = []
    examined = 0
    for b in range(1, T, 2):
        examined += 1
        a = v2(b+1)
        if a > 11:
            continue
        t = (b+1)//2**a
        p = 2*3**(a-1)*t-1
        if 3*p > 2*B-1 and p < B:
            direct.append((a, t))
    checks['odd_starts_examined'] = examined
    assert examined == 65536
    assert set(direct) == set(progression)
    checks['independent_population_agreement'] = True

    cover = [(8,t) for t in range(161,192,2)]
    cover += [(9,t) for t in range(55,80,2)]
    cover += [(10,t) for t in [19,21,23,25]] + [(11,7)]
    assert len(cover) == 34 and set(cover) <= set(progression)
    positive = [x for x in progression if score(2**x[0]*x[1]-1,x[0]) > 1]
    assert set(positive) <= set(cover)
    for a in range(1,8):
        assert a*(F(2,3)**a*(B+1)-1) > 3*T+1
    checks['small_length_pruning'] = True
    checks['all_positive_scores_in_34_pair_cover'] = True

    escapes = [(8191,12),(20479,10),(24575,10),(26623,10),
               (29695,9),(32767,9),(33791,9),(35839,9),(41983,8)]
    ustar = av(MB)**87 * av(MA)**73 * av(T)**51 * av(B)**9
    for b, r in escapes:
        ustar *= 1 + (1-F(2,3)**r)/b
    theta = F(3**306, 2**485)
    assert 0 < theta < 1
    lower = (3+theta)/(4*theta)
    upper = (5-theta)/(4*theta)
    assert 1 < lower < 1/theta < upper
    checks['two_sided_interval_order'] = True

    by_q = defaultdict(dict)
    # Strong envelope: distinct-reset maxima from the FULL eligible population.
    for a,t in progression:
        b = 2**a*t-1
        p = 2*3**(a-1)*t-1
        q = v2(3*p+1)
        old = by_q[q].get(p)
        if old is None or score(b,a) > old[0]:
            by_q[q][p] = (score(b,a), a,t,b)

    weak_by_q = defaultdict(lambda: F(0))
    table_by_q = defaultdict(list)
    for a,t in cover:
        b = 2**a*t-1
        p = 2*3**(a-1)*t-1
        q = v2(3*p+1)
        weak_by_q[q] += max(F(0), F(1,b)-F(a,3*T+1))
        table_by_q[q].append((a,t))

    results = []
    for q in sorted(by_q):
        product = F(1)
        reps = []
        for p,(Q,a,t,b) in sorted(by_q[q].items()):
            if Q > 1:
                product *= Q
                reps.append(dict(a=a,t=t,b=b,p=p,Q=rational(Q)))
        coarse = weak_by_q[q]
        capacity = ustar*product
        # These outcomes are recorded whether or not a proposed exclusion holds.
        results.append(dict(q=q,eligible_reset_count=len(by_q[q]),
            profitable_reset_count=len(reps),representatives=reps,
            P=rational(product),P_minus_one=float(product-1),
            exact_capacity_below_L=capacity < lower,
            exact_L_minus_capacity=rational(lower-capacity),
            gap_approx=float(lower-capacity),
            coarse_pair_count=len(table_by_q[q]),
            coarse_log_bound=rational(coarse),coarse_log_bound_approx=float(coarse),
            coarse_below_1_over_10000=coarse < F(1,10000),
            coarse_exclusion=ustar-1+coarse < (lower-1)/lower))

    all_pass = all(r['exact_capacity_below_L'] for r in results)
    coarse_pass = all(r['coarse_below_1_over_10000'] for r in results)
    rational_bridge = ustar-1+F(1,10000) < (lower-1)/lower
    checks['unrepresented_q_capacity_below_L'] = ustar < lower
    checks['every_q_exact_capacity_below_L'] = all_pass
    checks['every_q_coarse_bound_below_1_over_10000'] = coarse_pass
    checks['rational_log_bridge'] = rational_bridge
    checks['rational_log_bridge_margin'] = rational((lower-1)/lower-(ustar-1)-F(1,10000))

    out = dict(purpose='Z4 common-valuation high-reset arithmetic capacity',
        python=platform.python_version(),checker_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        constants=dict(B=B,T=T,MA=MA,MB=MB,theta=rational(theta),
            L=rational(lower),U=rational(upper),Ustar=rational(ustar)),
        counts=dict(eligible_pairs=len(progression),positive_pairs=len(positive),
            table_pairs=len(cover),table_distinct_resets=len({2*3**(a-1)*t-1 for a,t in cover})),
        checks=checks,valuation_results=results,
        cover=[describe(pair) for pair in cover],
        eligible_population=[describe(pair) for pair in progression])
    path = Path(__file__).with_name('uniform_reset_capacity.json')
    path.write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
    print(json.dumps(dict(counts=out['counts'],checks=checks,
        valuations=[{k:r[k] for k in ['q','profitable_reset_count','coarse_pair_count',
            'P_minus_one','coarse_log_bound_approx','gap_approx','exact_capacity_below_L']}
            for r in results],artifact=path.name),indent=2))


if __name__ == '__main__':
    main()
