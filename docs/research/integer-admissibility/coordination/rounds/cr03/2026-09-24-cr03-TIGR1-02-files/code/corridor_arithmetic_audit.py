#!/usr/bin/env python3
"""Bounded exact checks for CR03/TIGR1/02; never searches integer cycles.

Run the three preregistered phases separately. Output is append-only JSONL.
All proof-critical comparisons use integers or Fraction, not floating point.
"""
from __future__ import annotations

import argparse
from bisect import bisect_right
from collections import Counter, defaultdict
from fractions import Fraction as F
import hashlib
from itertools import product
import json
from math import gcd
from pathlib import Path
import platform
import sys
import time
from typing import Any, Iterable, TextIO


class CheckFailure(RuntimeError):
    pass


def require(ok: bool, label: str, **data: Any) -> None:
    if not ok:
        raise CheckFailure(json.dumps({"label": label, **data}, default=str))


def emit(out: TextIO, kind: str, **data: Any) -> None:
    rec = {"kind": kind, **data}
    out.write(json.dumps(rec, sort_keys=True, default=str) + "\n")
    out.flush()
    print(json.dumps(rec, sort_keys=True, default=str), flush=True)


def rank(rows: Iterable[tuple[int, ...]], n: int) -> int:
    basis: dict[int, list[F]] = {}
    for row in rows:
        a = [F(v) for v in row]
        for j in sorted(basis):
            if a[j]:
                m = a[j]
                a = [x - m * y for x, y in zip(a, basis[j])]
        pivot = next((j for j, x in enumerate(a) if x), None)
        if pivot is not None:
            v = a[pivot]
            basis[pivot] = [x / v for x in a]
            if len(basis) == n:
                break
    return len(basis)


def prefix_bits(ds: tuple[int, ...], ts: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(int(j < t) for d, t in zip(ds, ts) for j in range(d))


def components(n: int, edges: set[tuple[int, int]]) -> list[int]:
    parent = list(range(n))

    def root(i: int) -> int:
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    for a, b in edges:
        parent[root(a)] = root(b)
    ids: dict[int, int] = {}
    return [ids.setdefault(root(i), len(ids)) for i in range(n)]


def exchange_phase(out: TextIO) -> None:
    systems = visits = lift_checks = 0
    for k in range(1, 5):
        for ds in product(range(1, 5), repeat=k):
            n = sum(ds)
            if n > 10:
                continue
            offsets = [sum(ds[:i]) for i in range(k)]
            by_total: dict[int, list[tuple[int, ...]]] = defaultdict(list)
            for ts in product(*(range(d + 1) for d in ds)):
                by_total[sum(ts)].append(ts)
            for total, tv in sorted(by_total.items()):
                systems += 1
                visits += len(tv)
                edges: set[tuple[int, int]] = set()
                for a in range(k):
                    for b in range(a + 1, k):
                        for j in range(1, ds[a] + 1):
                            for m in range(1, ds[b] + 1):
                                if 0 <= total - j - m + 1 <= n - ds[a] - ds[b]:
                                    edges.add((offsets[a] + j - 1, offsets[b] + m - 1))
                actual: set[tuple[int, int]] = set()
                for ts in tv:
                    for a in range(k):
                        for b in range(k):
                            if a != b and ts[a] < ds[a] and ts[b] > 0:
                                actual.add(tuple(sorted((offsets[a] + ts[a],
                                                         offsets[b] + ts[b] - 1))))
                require(edges == actual, "exchange edges", ds=ds, total=total)
                comp = components(n, edges)
                nc = max(comp) + 1
                bv = [prefix_bits(ds, ts) for ts in tv]
                ref = bv[0]
                totals = [sum(ref[j] for j in range(n) if comp[j] == c)
                          for c in range(nc)]
                for bits in bv:
                    require(all(sum(bits[j] for j in range(n) if comp[j] == c)
                                == totals[c] for c in range(nc)),
                            "component invariant", ds=ds, total=total)
                observed_rank = rank((tuple(x - y for x, y in zip(b, ref))
                                      for b in bv[1:]), n)
                require(observed_rank == n - nc, "source affine rank", ds=ds,
                        total=total, actual=observed_rank, expected=n - nc)
                # One possible signed-unit internal-state pivot per component.
                pivots: dict[int, tuple[int, int]] = {}
                for a, d in enumerate(ds):
                    for j in range(1, d):
                        if comp[offsets[a] + j - 1] == comp[offsets[a] + j]:
                            pivots.setdefault(comp[offsets[a] + j], (a, j))
                if len(pivots) == nc:
                    for port_case, coef_case in product(range(2), repeat=2):
                        coeffs = [[2 if coef_case == 0 or (a + j) % 2 == 0 else 4
                                   for j in range(d)] for a, d in enumerate(ds)]
                        ws = [[0] * (d + 1) for d in ds]
                        for a, d in enumerate(ds):
                            ws[a][0] = 3 * a + port_case
                            ws[a][d] = 5 * a - port_case + 2

                        def get_bits() -> list[int]:
                            return [2 + 3 * ws[a][j] - coeffs[a][j] * ws[a][j + 1]
                                    for a, d in enumerate(ds) for j in range(d)]

                        base = get_bits()
                        for c, (a, j) in pivots.items():
                            residual = totals[c] - sum(base[i] for i in range(n)
                                                       if comp[i] == c)
                            sign = 3 - coeffs[a][j - 1]
                            require(sign in (-1, 1), "unit pivot")
                            ws[a][j] = residual * sign
                        lifted = get_bits()
                        require(all(sum(lifted[i] for i in range(n) if comp[i] == c)
                                    == totals[c] for c in range(nc)),
                                "unbounded affine lift", ds=ds, total=total)
                        lift_checks += 1
                require(systems <= 5000 and visits <= 500000, "exchange cap")
                if systems % 50 == 0:
                    emit(out, "exchange_progress", systems=systems, vertices=visits,
                         unbounded_lifts=lift_checks)
    emit(out, "exchange_complete", systems=systems, vertices=visits,
         unbounded_lifts=lift_checks, discrepancies=0)


def ports_phase(out: TextIO) -> None:
    count = bounded = unimodular_bounded = 0
    example = None
    for ca, ea, cb, eb in product((2, 4), repeat=4):
        delta = ca * cb - 9
        for a0, a2, b0, b2 in product(range(6), repeat=4):
            e1, e2 = eb * b2 - 3 * a0 - 3, ea * a2 - 3 * b0 - 3
            u = F(-cb * e1 - 3 * e2, delta)
            v = F(-3 * e1 - ca * e2, delta)
            require(-ca * u + 3 * v == e1 and 3 * u - cb * v == e2,
                    "two-corridor solve")
            integral = u.denominator == v.denominator == 1
            require(integral == ((cb * e1 + 3 * e2) % abs(delta) == 0),
                    "single exact congruence")
            bits = (2 + 3 * a0 - ca * u, 2 + 3 * u - ea * a2,
                    2 + 3 * b0 - cb * v, 2 + 3 * v - eb * b2)
            require(bits[0] + bits[3] == 1 and bits[1] + bits[2] == 1,
                    "coupled count identities")
            hull = all(0 <= b <= 1 for b in bits) and bits[0] >= bits[1] and bits[2] >= bits[3]
            if hull:
                bounded += 1
                if integral:
                    require(bits in ((0, 0, 1, 1), (1, 0, 1, 0), (1, 1, 0, 0)),
                            "integer hull rigidity")
                if ca != cb:
                    unimodular_bounded += 1
                    require(integral, "unimodular rigidity")
                elif not integral and example is None:
                    example = {"coefficients": [ca, ea, cb, eb],
                               "ports": [a0, a2, b0, b2],
                               "states": [str(u), str(v)],
                               "occupancies": [str(b) for b in bits],
                               "scope": "local algebra, not an R1 witness"}
            count += 1
    require(count == 20736, "port terminal count", count=count)
    emit(out, "ports_complete", systems=count, hull_feasible=bounded,
         unimodular_hull_feasible=unimodular_bounded,
         fractional_local_example=example, discrepancies=0)


def mechanical(n: int, u: int) -> tuple[list[int], list[int], list[int]]:
    m = [i * n // u for i in range(u + 1)]
    a = [m[i + 1] - m[i] - 1 for i in range(u)]
    weights = [3 ** (u - 1)]
    for t in range(u - 1):
        weights.append(weights[-1] * (1 << (1 + a[t])) // 3)
    return m, a, weights


def power_horizon(value: F) -> int:
    b = 1
    while (1 << b) * value.denominator < value.numerator:
        b += 1
    return b


def greedy_rises(a: list[int]) -> list[int]:
    u = len(a)
    rs = [1]
    while True:
        p = rs[-1] + 8
        while p < u and not a[p]:
            p += 1
        if p > u - 10:
            break
        rs.append(p)
    if len(rs) % 2:
        rs.pop()
    return rs


def interior_counts(ds: list[int], total: int) -> list[int]:
    require(sum(1 for _ in ds) <= total <= sum(d - 1 for d in ds),
            "interior total", ds=ds, total=total)
    ts = [1] * len(ds)
    left = total - len(ds)
    for k, d in enumerate(ds):
        add = min(left, d - 2)
        ts[k] += add
        left -= add
    require(left == 0, "interior allocation")
    return ts


def greedy_profiles(a: list[int]) -> tuple[list[int], list[list[int]], dict[str, Any]]:
    u = len(a)
    rs = greedy_rises(a)
    require(len(rs) >= 2, "sufficient fixed-row rises")
    blocks = [list(range(r + 3, (rs[i + 1] - 1) if i + 1 < len(rs) else u - 2))
              for i, r in enumerate(rs)]
    ds = [len(b) for b in blocks]
    nfree = sum(ds)
    total = nfree // 2
    ts = interior_counts(ds, total)
    variants = [ts]
    for k in sorted(set((0, len(rs) - 2))):
        for sign in (-1, 1):
            other = ts.copy()
            other[k] += sign
            other[k + 1] -= sign
            variants.append(other)
    profiles: list[list[int]] = []
    for counts in variants:
        ll = [0] * u
        for k, r in enumerate(rs):
            ll[r + 1] = ll[r + 2] = 1
            for t in blocks[k][:counts[k]]:
                ll[t] = 1
        if ll not in profiles:
            profiles.append(ll)
    return rs, profiles, {"blocks": blocks, "lengths": ds, "counts": ts,
                          "N": nfree, "T": total}


def grid_profiles(a: list[int]) -> tuple[list[int], list[list[int]], dict[str, Any]]:
    u = len(a)
    rcount = (u - 9) // 8
    rs = [8 * j + 1 + int(not a[8 * j + 1]) for j in range(rcount)]
    m = 3 * ((rcount - 1) // 3)
    require(m >= 3, "grid active groups")
    base = [1] * m
    variants = [base]
    for k in sorted(set((0, m - 2))):
        for sign in (-1, 1):
            other = base.copy()
            other[k] += sign
            other[k + 1] -= sign
            variants.append(other)
    profiles = []
    for counts in variants:
        ll = [0] * u
        for j, r in enumerate(rs):
            ll[r + 1] = 1
            if j < m:
                ll[r + 2] = 1
                for t in range(counts[j]):
                    ll[r + 3 + t] = 1
        if ll not in profiles:
            profiles.append(ll)
    return rs, profiles, {"active": m, "N": 2 * m, "T": m}


def decoder_check(a: list[int], ll: list[int], rs: list[int], t: int,
                  q: int, policy: str) -> tuple[Any, tuple[int, ...]]:
    """Decode regular windows. Grid code retains nine past mechanical entries."""
    u = len(a)
    if policy == "greedy":
        prev = rs[bisect_right(rs, t) - 1]
        age = t - prev
        require(0 <= age <= 9, "greedy counter", age=age)
        am = tuple(a[t:t + q + 1])
        rel_rises = [-age]
        while True:
            r = rel_rises[-1] + 8
            if r >= q:
                break
            while r < q and not am[r]:
                r += 1
            if r >= q:
                break
            rel_rises.append(r)
        code_prefix: tuple[Any, ...] = (am, age)
        max_corridors = q // 8 + 2
    else:
        am = tuple(a[t - 9:t + q + 3])
        require(len(am) == q + 12, "grid padded factor length")
        phase = t % 8
        candidates = []
        for s in range(-9, q + 2):
            if (s + phase - 1) % 8 == 0:
                r = s if am[s + 9] else s + 1
                candidates.append(r)
        previous = max(r for r in candidates if r <= 0)
        rel_rises = [r for r in candidates if previous <= r < q]
        code_prefix = (am, phase)
        max_corridors = q // 8 + 3
    actual_previous = rs[bisect_right(rs, t) - 1]
    actual_rises = [r - t for r in rs if actual_previous <= r < t + q]
    require(rel_rises == actual_rises, "rise decoder", policy=policy, t=t, q=q,
            decoded=rel_rises, actual=actual_rises)
    require(len(rel_rises) <= max_corridors, "corridor code length")
    falls = []
    for r in rel_rises:
        drop = r + t + 2
        while ll[drop % u] == 1:
            drop += 1
        offset = drop - (r + t)
        require(2 <= offset <= 9, "regular fall alphabet", offset=offset)
        falls.append(offset)
    # The rise count is decoded from the first two fields, so padding is unique.
    fall_code = tuple(falls + [2] * (max_corridors - len(falls)))
    heights = []
    for j in range(q + 1):
        k = bisect_right(rel_rises, j) - 1
        r = rel_rises[k]
        heights.append(int(r < j < r + falls[k]))
    require(heights == ll[t:t + q + 1], "height decoder", policy=policy, t=t, q=q)
    decoded = tuple(a[t + j] + heights[j] - heights[j + 1] for j in range(q))
    actual = tuple(a[(t + j) % u] + ll[(t + j) % u] - ll[(t + j + 1) % u]
                   for j in range(q))
    require(decoded == actual, "gap decoder", policy=policy, t=t, q=q)
    return (*code_prefix, fall_code), actual


def row_phase(out: TextIO) -> None:
    row_count = profile_count = code_checks = pair_checks = 0
    fixed_rows = ((65, 41), (485, 306), (2024, 1277), (24727, 15601))
    for n, u in fixed_rows:
        m, a, weights = mechanical(n, u)
        aa, bb = 3 ** u, 1 << n
        dd = bb - aa
        require(dd > 1 and gcd(n, u) == 1 and n < 2 * u, "core row", n=n, u=u)
        lam, delta, mech = F(bb, aa), F(dd, aa), F(sum(weights), dd)
        gate = u >= 512 and 5 * n < 8 * u and 2 * u * dd > aa and u * dd < 12 * aa
        b = power_horizon(3 * mech + F(1, 2))
        bh = power_horizon(6 * mech + F(1, 2))
        b0 = power_horizon(2 * mech)
        qstar = 1
        while (1 << (qstar * n // u - 1)) * dd < 4 * sum(weights):
            qstar += 1
        if gate:
            require(F(u * u, 72) < mech < F(4 * u * u, 3), "mechanical gate bound")
        for policy, builder in (("greedy", greedy_profiles), ("grid", grid_profiles)):
            rs, profiles, meta = builder(a)
            rr = len(rs)
            expected_hist = Counter(profiles[0])
            sigma = expected_hist[1]
            # An all-support certificate uses N_h <= n, not favorable per-profile counts.
            g1 = bh >= n or n <= bh + 1 + rr + (bh - 1) * 2 * rr
            g17 = n <= b + 1 + rr + (b - 1) * 2 * rr
            g18 = all(2 * (b + h) >= n or
                      (20 * rr >= n and (2 * (b + h) + 1) ** 2 * (1 << (b + h)) >= n * n)
                      for h in (0, 1))
            zero_height = 2 * b0 >= n or (20 * rr >= expected_hist[0] and
                                         (2 * b0 + 1) ** 2 * (1 << b0) >= expected_hist[0] ** 2)
            loss = 3 * sigma >= 4 * rr
            cert = bool(g1 and g17 and g18 and zero_height and loss)
            if gate and policy == "greedy":
                require(cert, "G1 all-support screens", n=n, u=u)
                require(u <= 10 * rr and 8 * rr <= u, "linear-rise bounds")
                ds = meta["lengths"]
                require(max(ds) <= 22 and min(ds) >= 4, "free lengths")
                require(meta["N"] == u - 2 - 4 * rr, "free count")
                require(2 * max(ds) <= meta["T"] <= meta["N"] - 2 * max(ds),
                        "complete exchange graph sufficient gate")
            for ll in profiles:
                profile_count += 1
                rises = [t for t in range(u) if ll[(t + 1) % u] > ll[t]]
                gaps = [a[t] + ll[t] - ll[(t + 1) % u] for t in range(u)]
                require(rises == rs and all(g >= 0 for g in gaps), "legal same rise", policy=policy)
                require(Counter(ll) == expected_hist and ll[0] == ll[1] == ll[-1] == 0,
                        "same record histogram", policy=policy)
                require(sum(1 + g for g in gaps) == n, "physical length")
                require(sum(ll[t] != ll[(t + 1) % u] for t in range(u)) == 2 * rr,
                        "exact changes")
                eff = Counter()
                for t, g in enumerate(gaps):
                    eff[ll[t]] += 1
                    for k in range(1, g + 1):
                        eff[ll[t] + 1 - k] += 1
                require(sum(eff.values()) == n and min(eff) >= 0 and max(eff) <= 1,
                        "physical effective heights")
                temporal = Counter()
                for t in range(u):
                    temporal[ll[t]] += 1 + a[(t - 1) % u]
                require(eff == temporal, "effective census identity")
                rho = sum(w if h == 0 else w // 2 for w, h in zip(weights, ll))
                require(12 * (sum(weights) - rho) > sigma * aa, "exact root loss sigma")
                if loss:
                    require(9 * (sum(weights) - rho) > rr * aa, "exact root loss rise")
                for q in range(1, 25):
                    margin = 30 if policy == "greedy" else 50
                    if q >= u - margin:
                        continue
                    if policy == "greedy":
                        lo, hi = 2, rs[-1] - q - 1
                    else:
                        lo, hi = 11, rs[-1] - q - 3
                    regular_count = max(0, hi - lo + 1)
                    exception_count = u - regular_count
                    require(exception_count <= q + margin, "exception count", policy=policy,
                            q=q, actual=exception_count, bound=q + margin)
                    starts = {j * u // min(u, 128) for j in range(min(u, 128))}
                    for center in (0, rs[-1]):
                        starts.update((center + j) % u for j in range(-30, 31))
                    seen = {}
                    for t in sorted(starts):
                        if lo <= t <= hi:
                            code, word = decoder_check(a, ll, rs, t, q, policy)
                            require(code not in seen or seen[code] == word, "code collision")
                            seen[code] = word
                            code_checks += 1
                        physical = sum(1 + gaps[(t + j) % u] for j in range(q))
                        require(physical >= q * n // u - 1, "gap cylinder length")
            det_min = None
            if policy == "greedy":
                blocks, ts = meta["blocks"], meta["counts"]
                for i in range(0, rr, 2):
                    kappas = []
                    for j in (i, i + 1):
                        endpoint = rs[j + 1] if j + 1 < rr else u + 1
                        cell = blocks[j][ts[j] - 1]
                        km = F(3 ** (endpoint - 1 - cell), 2 * (1 << (endpoint * n // u - cell * n // u)))
                        kp = F(3 ** (endpoint - 2 - cell), 2 * (1 << (endpoint * n // u - (cell + 1) * n // u)))
                        require(F(1, 12) / lam < km < F(1, 3), "kappa bounds")
                        require(kp / km == F(1 << (1 + a[cell]), 3), "kappa ratio")
                        kappas.append((km, kp))
                    (am, ap), (bm, bp) = kappas
                    det = ap * bp - am * bm
                    require(det != 0 and abs(det) > F(1, 1296) / lam ** 2, "pair determinant")
                    invnorm = max(bp + am, bm + ap) / abs(det)
                    require(invnorm < 864 * lam ** 2, "inverse bound")
                    det_min = abs(det) if det_min is None else min(det_min, abs(det))
                    pair_checks += 1
            fbound = (10 * (qstar + 2) * 8 ** (qstar // 8 + 2) + qstar + 30
                      if policy == "greedy" else
                      8 * (qstar + 13) * 8 ** (qstar // 8 + 3) + qstar + 50)
            record = {"n": n, "u": u, "policy": policy, "G1_row_gate": gate,
                      "R": rr, "histogram": dict(expected_hist),
                      "screen_certificate_all_legal_support": cert,
                      "G25_root_class": "91 mod 108 only", "q_star": qstar,
                      "factor_upper_bound": fbound, "factor_rejection_fires": u > fbound,
                      "mechanical_root_floor": mech.numerator // mech.denominator,
                      "delta_times_u_approx": float(delta * u),
                      "representative_profiles": len(profiles),
                      "N_free": meta["N"], "T_high": meta["T"],
                      "full_R1_integer_witness": False,
                      "proof_source_recipe": "G1 or cited RABT1 SG3, no row search"}
            if policy == "greedy":
                eta = F(1, 5184) / lam ** 2
                e = 1 - 1 / lam
                record.update({"source_dimension": meta["N"] - 1,
                               "response_rank": rr,
                               "generic_source_fiber_dimension": meta["N"] - 1 - rr,
                               "root_box_halfwidth_approx": float(eta / (3 * e)),
                               "transverse_halfwidth_approx": float(eta / 6),
                               "minimum_local_determinant": str(det_min)})
            emit(out, "row_policy_complete", **record)
        row_count += 1
    require(code_checks <= 200000, "window-check cap", count=code_checks)
    emit(out, "rows_complete", rows=row_count, profiles=profile_count,
         decoded_regular_windows=code_checks, paired_determinants=pair_checks,
         full_R1_integer_witnesses=0, discrepancies=0)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--phase", choices=("exchange", "ports", "rows"), required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    source_sha = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    start = time.monotonic()
    with args.output.open("a", encoding="utf-8") as out:
        emit(out, "phase_start", phase=args.phase, python=sys.version,
             platform=platform.platform(), source_sha256=source_sha)
        try:
            {"exchange": exchange_phase, "ports": ports_phase, "rows": row_phase}[args.phase](out)
        except Exception as exc:
            emit(out, "phase_failed", phase=args.phase, error_type=type(exc).__name__,
                 detail=str(exc), seconds=time.monotonic() - start)
            raise
        emit(out, "phase_finished", phase=args.phase, seconds=time.monotonic() - start)


if __name__ == "__main__":
    main()
