#!/usr/bin/env python3
"""Independent exact audit of LYNX2 CW1/CW2/CW3, from the frozen R1 clauses.

Only the seven stated profiles and two stated distributions are evaluated.
No author/discovery module is imported. See ../run.md in the repository.
"""
from __future__ import annotations
from collections import Counter
from fractions import Fraction as Q
import json
from math import gcd
from time import perf_counter

n, u, z, H, gap, R, root = 65, 41, 24, 2, 2, 3, 383
D = 2**n - 3**u
O = (1, 3, 11)
A = (0, 1, 2, 3, 4, 11, 12, 40)
hist = (2, 25, 14)
CHECKS = 0


def ck(value: bool, label: str) -> None:
    global CHECKS
    CHECKS += 1
    if CHECKS > 10_000:
        raise RuntimeError('Registered check cap exceeded')
    if not value:
        raise AssertionError(label)


def emit(record: dict) -> None:
    print(json.dumps(record, sort_keys=True, default=str), flush=True)


def m(t: int) -> int:
    return t * n // u


def a(t: int) -> int:
    return m(t + 1) - m(t) - 1


def dy(h: int) -> Q:
    return Q(1, 2**h)


def v2(x: int) -> int:
    if x <= 0:
        raise ValueError('Positive valuation input required')
    return (x & -x).bit_length() - 1


def unit(x: Q | int) -> bool:
    return x > 0 and x.denominator == 1 and int(x) % 2 == 1 and int(x) % 3 != 0


def oddnext(x: int) -> int:
    return (3 * x + 1) // 2**v2(3 * x + 1)


def shortcut(x: int) -> int:
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


def horizon(target: Q) -> int:
    l = 1
    while 2**l < target:
        l += 1
    return l


def entropy_pass(N: int, l: int) -> bool:
    if 3 * R >= N:
        return N <= (2 * l + 1) * 3**l
    left = R ** (2 * R * l) * (N - 2 * R) ** ((N - 2 * R) * l)
    right = (2 * l + 1) ** N * N ** (N * (l - 1))
    ck(max(left.bit_length(), right.bit_length()) <= 20_000, 'entropy bit cap')
    return left <= right


def pairs(keys: list[int] | tuple[int, ...]):
    keys = sorted(keys)
    return list(zip(keys, keys[1:] + [keys[0] + u]))


def variation(heights: dict[int, int]) -> int:
    return sum(max(0, heights[q % u] - heights[p]) for p, q in pairs(list(heights)))


def profile(k: int) -> tuple[int, ...]:
    return tuple(0 if t in (0, 1) else
                 2 if 4 <= t <= 3 + k or 12 <= t <= 25 - k else 1
                 for t in range(u))


def source_numerator(y: list[Q] | tuple[Q, ...]) -> Q:
    return sum((Q(2**m(t) * 3 ** (u - 1 - t)) * y[t] for t in range(u)), Q(0))


def propagate(y: list[Q], start: Q) -> list[Q]:
    values = [start]
    for t in range(u):
        values.append((3 * values[-1] + y[t]) / 2 ** (1 + a(t)))
    ck(values[-1] == start, 'full periodic closure')
    return values


profiles = {k: profile(k) for k in range(1, 8)}
heights = {t: profiles[1][t] for t in A}
geo = {i: {L[i] for L in profiles.values()} for i in range(u)}
mmech = source_numerator([Q(1)] * u) / D
b = horizon(3 * mmech + Q(1, 2))
ellH = horizon(3 * 2**H * mmech + Q(1, 2))
ell0 = horizon(2 * mmech)
profile_data: dict[int, dict] = {}
profile_responses: dict[int, list[Q]] = {}


def audit_carrier() -> None:
    ck(gcd(n, u) == 1 and n == u + z and 0 < z < u and D > 1, 'core domain')
    ck(D == 420491770248316829, 'determinant')
    ck(tuple(sorted({0, 1, u - 1} | set(O) | {t + 1 for t in O})) == A, 'original anchors')
    ck(len(A) <= min(u, 2 * R + 3) and len(O) == R, 'original budgets')
    ck(mmech == Q(364625035073295549935, D), 'exact mechanical root')
    ck((b, ellH, ell0) == (12, 14, 11), 'literal horizons')
    for k, L in profiles.items():
        Lnext = L[1:] + (0,)
        gaps = [a(t) + L[t] - Lnext[t] for t in range(u)]
        ck(L[0] == L[1] == 0 and L[-1] == gap - 1, f'profile {k}: endpoint pins')
        ck(min(gaps) >= 0 and min(L) >= 0, f'profile {k}: legal')
        ck(tuple(t for t in range(u) if Lnext[t] > L[t]) == O, f'profile {k}: complete rises')
        ck(tuple(Counter(L)[h] for h in range(H + 1)) == hist, f'profile {k}: histogram')
        ck(all(L[t] == heights[t] for t in A), f'profile {k}: anchor heights')
        word: list[int] = []
        effective: list[int] = []
        for t, g in enumerate(gaps):
            ck(len(word) == m(t) - L[t], f'profile {k}: physical odd location {t}')
            word += [1] + [0] * g
            effective += [L[t]] + [L[t] + 1 - j for j in range(1, g + 1)]
            cap = min(heights[s] + sum(a(s + j) for j in range((t - s) % u)) for s in A)
            ck(L[t] <= cap, f'profile {k}: mechanical anchor cap {t}')
        ck(len(word) == n and sum(word) == u, f'profile {k}: physical counts')
        ck(word[:2] == [1, 1] and word[-3:] == [1, 0, 0], f'profile {k}: head/tail')
        physical_rho = sum(2**j * 3**sum(word[j + 1:]) for j in range(n) if word[j])
        y = [dy(h) for h in L]
        ck(source_numerator(y) == physical_rho, f'profile {k}: independent physical numerator')
        ck(physical_rho % D != 0, f'profile {k}: no deterministic zero')
        for t in O:
            j = m(t) - L[t]
            ck(word[j:j + 2] == [1, 1], f'profile {k}: observed factor {t}')
            ck(L[t + 1] == m(t + 1) - m(t) + L[t] - 1, f'profile {k}: induced height {t}')
            ck(L[t + 2] <= m(t + 2) - m(t) + L[t] - 2, f'profile {k}: next-odd cap {t}')
        chi = sum(L[t] != Lnext[t] for t in range(u))
        Ns = [sum(e <= h for e in effective) for h in range(H + 1)]
        ck(len(effective) == n and max(effective) <= H and min(effective) >= 0, 'effective heights')
        ck(ellH >= n or n <= ellH + 1 + R + (ellH - 1) * chi, f'profile {k}: G1')
        for h, N in enumerate(Ns):
            ck(N <= h + b + 1 + R + (h + b - 1) * chi, f'profile {k}: G17 h{h}')
            ck(2 * (h + b) >= n or entropy_pass(N, h + b), f'profile {k}: G18 h{h}')
        profile_data[k] = {'rho': physical_rho, 'root_floor': physical_rho // D,
                           'remainder': physical_rho % D, 'chi': chi, 'physical_low_counts': Ns}
        vv = propagate(y, Q(physical_rho, D))
        profile_responses[k] = [2**heights[t] * vv[t] for t in A]
    emit({'type': 'complete_stated_carrier', 'profiles': profile_data,
          'histogram': hist, 'original_anchors': A, 'all_deterministic_roots_noninteger': True,
          'completeness_basis': 'two monotone corridors, first high count k=1..7 and second 14-k',
          'checks': CHECKS})


def audit_distribution(weights: dict[int, Q], name: str) -> dict:
    ck(sum(weights.values()) == 1 and all(w > 0 for w in weights.values()), name + ': probabilities')
    y = [sum((w * dy(profiles[k][t]) for k, w in weights.items()), Q(0)) for t in range(u)]
    ck(source_numerator(y) == D * root, name + ': one cyclic root numerator')
    v = propagate(y, Q(root))
    actual = {t: 2**heights[t] * v[t] for t in A}
    expected = (383, 575, 863, 1295, 1943, 1039, 1559, 1021)
    ck(tuple(actual[t] for t in A) == expected, name + ': entire original tuple')
    ck(all(unit(x) for x in actual.values()) and len(set(actual.values())) == len(A), name + ': distinct odd unit anchors')
    xs = {t: int(x) for t, x in actual.items()}
    ck(all(0 < yi <= 1 for yi in y), name + ': positive source')
    ck(all(2**a(t) * y[(t + 1) % u] >= y[t] for t in range(u)), name + ': old mean-source inequalities')
    vb, bmid = u - 3, n - gap - 3
    cg = 5 * 3**(u - 2) + 2**(n - gap - 1)
    ps_lo = cg + 12 * (3**vb - 2**vb)
    pplus = [min(m(i + 2) - 2, bmid - vb + i) for i in range(vb)]
    ps_hi = cg + 12 * sum(2**pplus[i] * 3**(vb - 1 - i) for i in range(vb))
    ck(ps_lo <= D * root <= ps_hi, name + ': actual PS window')
    ck(root % 4 == 3 and (2**(gap + 1) * root) % 3 == 1, name + ': root pins')
    ck(xs[u - 1] == (2**(gap + 1) * root - 1) // 3, name + ': terminal state')
    nextstates = {t: oddnext(xs[t]) for t in A}
    ck(len(set(nextstates.values())) == len(A), name + ': OddNext injection')
    endpoints = []
    for t in O:
        ck(xs[t] % 4 == 3, name + ': observed entrance cylinder')
        ck(xs[t] % 2 and shortcut(xs[t]) % 2, name + ': actual two odd steps')
        endpoints.append(shortcut(shortcut(xs[t])))
    ck(len(set(endpoints)) == R, name + ': observed endpoint injection')
    F = {t: set(geo[t]) for t in range(u)}
    pre = {}
    for s in A:
        t = (s - 1) % u
        allowed = {h for h in geo[t] if 1 + a(t) + h - heights[s] >= 1
                   and (2**(1 + a(t) + h - heights[s]) * xs[s]) % 9 in (4, 7)}
        ck(bool(allowed), name + ': nonempty original PRE')
        ck(min(dy(h) for h in allowed) <= y[t] <= max(dy(h) for h in allowed), name + ': scalar PRE mean')
        F[t] &= allowed
        pre[t] = sorted(allowed)
    merged = dict(heights)
    predictions = {}
    for t in A:
        i = (t + 1) % u
        hp = heights[t] + 1 + a(t) - v2(3 * xs[t] + 1)
        ck(hp >= 0, name + ': successor nonnegative')
        if i in merged:
            ck(merged[i] == hp, name + ': coincident predicted height')
        merged[i] = hp
        ck(y[i] == dy(hp), name + ': original successor mean equality')
        ck(2**hp * v[i] == nextstates[t], name + ': same-mean predicted state')
        F[i] &= {hp}
        predictions[t] = {'site': i, 'height': hp, 'state': nextstates[t]}
    for t in A:
        F[t] &= {heights[t]}
    screened = [k for k, L in profiles.items() if all(L[t] in F[t] for t in range(u))]
    ck(screened == [2, 3, 4, 5, 6], name + ': joint original support')
    ck(set(weights) <= set(screened), name + ': all positive atoms jointly supported')
    slack = R - variation(heights)
    envelope_record = {}
    new = sorted(set(merged) - set(A))
    for i in new:
        containing = next((p, q) for p, q in pairs(A) if p < i < q)
        p, q = containing
        hp, hq = heights[p], heights[q % u]
        lo = max(0, hq - sum(a(t) for t in range(i, q)), min(hp, hq) - slack)
        hi = min(hp + sum(a(t) for t in range(p, i)), max(hp, hq) + slack)
        ck(lo <= merged[i] <= hi, name + ': original one-point envelope')
        envelope_record[i] = [lo, hi]
    ck(variation(merged) <= R, name + ': joint predicted variation')
    for p, q in pairs(list(merged)):
        ck(merged[q % u] - merged[p] <= sum(a(t) for t in range(p, q)), name + ': joint mechanical cap')
    inventory = []
    for h in range(H + 1):
        demand = sum(merged[i] == h for i in new)
        available = hist[h] - sum(heights[t] == h for t in A)
        ck(demand <= available, name + ': residual successor inventory')
        inventory.append([demand, available])
    sigma = u - hist[0]
    delta = Q(D, 3**u)
    ck(1 <= R <= sigma and H <= R <= z - 1, name + ': scalar metadata')
    loss_margin = mmech - root - max(Q(sigma, 12) / delta, Q(R, 9) / delta)
    ck(loss_margin > 0, name + ': old strict root-loss gate')
    ck(2 * ell0 >= n or entropy_pass(hist[0], ell0), name + ': old zero-height entropy')
    for d in (1, 2):
        ck(2 * d >= n or entropy_pass(1, d), name + ': distinct-prefix entropy')
    ck(gap != 1, name + ': G25 specialization is inapplicable')
    for k in weights:
        ck(profile_data[k]['chi'] == 6, name + ': actual support change count')
    second_bad = []
    for t in (4, 12):
        i = (t + 1) % u
        h1 = predictions[t]['height']
        z1 = predictions[t]['state']
        h2 = h1 + 1 + a(i) - v2(3 * z1 + 1)
        ck(h2 == 3 and h2 > H, name + ': omitted second-generation cap fails')
        second_bad.append({'original_anchor': t, 'first_state': z1,
                           'second_state': oddnext(z1), 'second_height': h2})
    result = {'type': 'distribution', 'name': name, 'root': root, 'weights': weights,
              'all_original_clauses_pass': True, 'mean_source': y, 'green': v,
              'original_tuple': xs, 'successors': predictions, 'PRE_allowed': pre,
              'joint_support': screened, 'PS_bounds': [ps_lo, ps_hi],
              'root_loss_margin': loss_margin, 'new_site_envelopes': envelope_record,
              'new_height_inventory': inventory, 'observed_endpoints': endpoints,
              'second_step_diagnostic': second_bad, 'checks': CHECKS}
    emit(result)
    return result


def family_audit(w: dict[int, Q]) -> None:
    basis = (2, 4, 6)
    for target, coeffs in ((3, (Q(132, 119), -Q(5, 7), Q(72, 119))),
                            (5, (Q(72, 119), -Q(5, 7), Q(132, 119)))):
        ck(sum(coeffs) == 1, 'family: affine coefficient sum')
        for j in range(len(A)):
            ck(profile_responses[target][j] == sum(coeffs[i] * profile_responses[basis[i]][j]
                                                   for i in range(3)), 'family: every original response preserved')
    differences = []
    for k in range(2, 6):
        changed = {t for t in range(u) if profiles[k][t] != profiles[k + 1][t]}
        ck(len(changed) == 2 and all(not changed & old for old in differences), 'family: independent source directions')
        differences.append(changed)
    ck(w[2] > Q(1, 4) and w[6] > Q(3, 10), 'family: weight lower bounds')
    ck(Q(204, 11900) < min(w[2], w[6]), 'family: full parameter-square positivity')
    emit({'type': 'affine_family', 'parameters': '0<epsilon,eta<=1/100',
          'dimension': 2, 'disjoint_source_differences': [sorted(s) for s in differences],
          'entire_original_response_preserved': True, 'checks': CHECKS})


def main() -> None:
    start = perf_counter()
    audit_carrier()
    weights = {2: Q(48911658584, 194277823488), 4: Q(85136678725, 194277823488),
               6: Q(60229486179, 194277823488)}
    audit_distribution(weights, 'CW1_three_atom')
    eps = eta = Q(1, 100)
    interior = {2: weights[2] - (132 * eps + 72 * eta) / 119,
                3: eps, 4: weights[4] + 5 * (eps + eta) / 7, 5: eta,
                6: weights[6] - (72 * eps + 132 * eta) / 119}
    audit_distribution(interior, 'CW2_interior')
    family_audit(weights)
    emit({'type': 'terminal', 'complete': True, 'checks': CHECKS, 'profiles': 7,
          'supplied_distributions': 2, 'root_searches': 0, 'LA_graph_replays': 0,
          'elapsed_seconds': perf_counter() - start})


if __name__ == '__main__':
    try:
        main()
    except Exception as exc:
        emit({'type': 'failure', 'label': str(exc), 'class': type(exc).__name__, 'checks': CHECKS})
        raise
