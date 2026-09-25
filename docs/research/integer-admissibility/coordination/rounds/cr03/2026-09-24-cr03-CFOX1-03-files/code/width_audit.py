"""Exact bounded audit of CFOX1/03 W1--W5; no integer R1 witness search."""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import platform
import resource
import sys
import time
from collections import defaultdict
from fractions import Fraction
from pathlib import Path
from typing import Any

SMALL_ROWS = ((8, 5), (13, 8), (19, 12))
DENSE_ROWS = ((65, 41), (485, 306), (24727, 15601))


class Audit:
    def __init__(self, out: Path) -> None:
        out.mkdir(parents=True, exist_ok=True)
        self.out = out
        self.start = time.process_time()
        self.counts = dict(candidates=0, legal_profiles=0, transfer_checks=0,
                           groups=0, dense_phase_visits=0, scalar_checks=0)
        self.rows: list[dict[str, Any]] = []

    def require(self, condition: bool, label: str, **case: Any) -> None:
        if not condition:
            self.emit(dict(status="discrepancy", label=label, case=case))
            raise ArithmeticError(f"{label}: {case}")

    def limits(self) -> None:
        if (time.process_time() - self.start > 60 or
                resource.getrusage(resource.RUSAGE_SELF).ru_maxrss > 256 * 1024 or
                self.counts["transfer_checks"] > 100_000 or
                self.counts["dense_phase_visits"] > 50_000):
            raise RuntimeError("preregistered resource limit")

    def emit(self, event: dict[str, Any]) -> None:
        with (self.out / "progress.jsonl").open("a") as stream:
            stream.write(json.dumps(event, sort_keys=True) + "\n")
            stream.flush()
        print(json.dumps(event, sort_keys=True), flush=True)
        self.save("active")

    def save(self, status: str) -> None:
        obj = dict(status=status, shared_model="CR03-R1", rows=self.rows,
                   counters=self.counts, cpu_seconds=time.process_time()-self.start,
                   peak_rss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
                   python=platform.python_version(), full_integer_R1_witness=False,
                   source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
        (self.out / "receipt.json").write_text(json.dumps(obj, indent=2, sort_keys=True)+"\n")


def pow_bound(num: int, den: int) -> int:
    """Least j>=1 with 2**j >= num/den, using exact integer comparisons."""
    j = max(1, num.bit_length()-den.bit_length())
    while (den << j) < num:
        j += 1
    while j > 1 and (den << (j-1)) >= num:
        j -= 1
    return j


def small_row(audit: Audit, n: int, u: int) -> None:
    m = [t*n//u for t in range(u+1)]
    a = [m[t+1]-m[t]-1 for t in range(u)]
    determinant = (1 << n)-3**u
    weights = [(1 << m[t])*3**(u-1-t) for t in range(u)]
    groups: dict[tuple[Any, ...], list[tuple[int, ...]]] = defaultdict(list)
    for mask in range(1 << (u-2)):
        audit.counts["candidates"] += 1
        heights = (0, 0)+tuple((mask >> t) & 1 for t in range(u-2))
        if any(heights[(t+1) % u] > heights[t]+a[t] for t in range(u)):
            continue
        audit.counts["legal_profiles"] += 1
        rises = tuple(t for t in range(u) if heights[(t+1) % u] > heights[t])
        if not rises:
            continue
        groups[(rises, sum(heights), 1+heights[-1])].append(heights)
    row_edges = 0
    for (rises, _, _), profiles in groups.items():
        audit.counts["groups"] += 1
        ends = rises[1:]+(rises[0]+u,)
        coefs: list[tuple[Fraction, list[tuple[int, Fraction]]]] = []
        for p, q in zip(rises, ends):
            mp, mq = p*n//u, q*n//u
            multiplier = Fraction(3**(q-p), 1 << (mq-mp))
            terms = [(t % u, Fraction(3**(q-1-t), 1 << (mq-t*n//u)))
                     for t in range(p, q)]
            audit.require(all(c < Fraction(2, 3) for _, c in terms), "coefficient ceiling")
            coefs.append((multiplier, terms))
        audit.require(math.prod(x[0] for x in coefs) == Fraction(3**u, 1 << n),
                      "cyclic multiplier")
        flux_values: list[list[Fraction]] = [[] for _ in rises]
        for heights in profiles:
            source = [Fraction(1, 1 << h) for h in heights]
            rho = sum(w*y for w, y in zip(weights, source))
            v = [rho/determinant]
            for t in range(u):
                v.append((3*v[-1]+source[t])/(1 << (1+a[t])))
            audit.require(v[-1] == v[0], "Green closure")
            for i, ((p, q), (multiplier, terms)) in enumerate(zip(zip(rises, ends), coefs)):
                flux = sum(c*source[t] for t, c in terms)
                audit.require(v[q % u] == multiplier*v[p]+flux, "transfer recurrence")
                flux_values[i].append(flux)
                audit.counts["transfer_checks"] += 1
                row_edges += 1
        widths = [max(values)-min(values) for values in flux_values]
        for (p, q), width in zip(zip(rises, ends), widths):
            audit.require(width <= Fraction(q-p-2, 3), "local oscillation", n=n, u=u)
        audit.require(sum(widths) <= Fraction(u-2*len(rises), 3), "total oscillation")
    audit.limits()
    result = dict(kind="small_complete", n=n, u=u, groups=len(groups),
                  transfer_checks=row_edges, legal_nonzero_profiles=sum(map(len, groups.values())))
    audit.rows.append(result)
    audit.emit(result)


def dense_row(audit: Audit, n: int, u: int) -> None:
    z = n-u
    p3 = 3**u
    determinant = (1 << n)-p3
    audit.require(math.gcd(n, u) == 1 and 0 < z < u and determinant > 1, "core row")
    audit.require(5*n < 8*u and 2*z > u, "dense slope")
    mandatory: set[int] = set()
    free_by_residue: set[int] = set()
    free_weights: list[tuple[int, int]] = []
    mechanical_sum = 0
    mandatory_weight = 0
    weight = p3//3
    for t in range(u):
        mt, mn = t*n//u, (t+1)*n//u
        at = mn-mt-1
        if t and at == 0:
            mandatory.add(t)
            mandatory_weight += weight
            audit.require(4*weight > p3, "mandatory weight floor", t=t)
        if (t*z) % u >= 2*u-2*z:
            free_by_residue.add(t)
            free_weights.append((weight, t))
        mechanical_sum += weight
        if t+1 < u:
            weight = (weight << (mn-mt))//3
        audit.counts["dense_phase_visits"] += 1
    rises = {t-1 for t in mandatory}
    anchors = {0, 1, u-1} | rises | mandatory
    free = set(range(u))-anchors
    R, B = len(rises), len(free)
    S = B//2
    audit.require(R == 2*u-n-1 and B == 2*n-3*u, "dense counts")
    audit.require(len(anchors) == 2*R+2 and free == free_by_residue, "free residue interval")
    audit.require(free <= {(t+1) % u for t in mandatory}, "one-generation coverage")
    audit.require(0 < S < B, "nontrivial hypersimplex")
    ordered = sorted(free_weights)
    selections = ({t for _, t in ordered[-S:]}, {t for _, t in ordered[:S]})
    numerators = []
    for chosen in selections:
        occupied = mandatory | chosen
        seen_rises = set()
        chi = 0
        for t in range(u):
            ht, hn = int(t in occupied), int((t+1) % u in occupied)
            at = (t+1)*n//u-t*n//u-1
            audit.require(hn <= ht+at, "dense legality", n=n, u=u, t=t)
            if hn > ht:
                seen_rises.add(t)
            chi += ht != hn
            audit.counts["dense_phase_visits"] += 1
        audit.require(seen_rises == rises and chi == 2*R, "same all-rise support")
        audit.require(0 not in occupied and 1 not in occupied and u-1 not in occupied,
                      "canonical g1 anchors")
        audit.require(len(occupied) == R+S, "same histogram")
        selected_weight = sum(w for w, t in free_weights if t in chosen)
        audit.require((mandatory_weight+selected_weight) % 2 == 0, "integral numerator")
        numerators.append(mechanical_sum-(mandatory_weight+selected_weight)//2)
    rho_low, rho_high = numerators
    audit.require(rho_low < rho_high, "root width positive")
    x = 91+108*((rho_low-91*determinant)//(108*determinant)+1)
    root_fit = rho_low < determinant*x < rho_high
    b = pow_bound(6*mechanical_sum+determinant, 2*determinant)
    ell = b+1
    ell0 = pow_bound(2*mechanical_sum, determinant)
    ellH = pow_bound(12*mechanical_sum+determinant, 2*determinant)
    sigma = R+S
    uniform_global = (5*R >= n and (2*b-1)*R >= n and
                      (determinant << b) > n*determinant and
                      (determinant << ell0) > n*determinant)
    loss = mechanical_sum-determinant*x
    root_loss = 12*loss > sigma*p3 and 9*loss > R*p3
    rho_g_min = 5*3**(u-2)+(1 << (n-2))+12*(3**(u-3)-(1 << (u-3)))
    ps_pins = (rho_g_min <= determinant*x <= mechanical_sum and
               x % 4 == 3 and (4*x) % 3 == 1)
    finite_cell_gate = (n**13*24**(12*ell) > (2*ell+1)**13*26**(13*ell))
    audit.require(all(Fraction(num, determinant) < Fraction(mechanical_sum, determinant)
                      for num in numerators), "mechanical loss positive")
    audit.limits()
    result = dict(kind="dense_geometric_control", n=n, u=u, g=1, H=1, R=R,
                  anchors=len(anchors), observations=R, free_positions=B,
                  source_dimension_before_conditioning=B-1,
                  dimension_at_any_R1_integer_tuple=0, histogram=[u-sigma, sigma],
                  completion_count=math.comb(B, S), b=b, ell=ell, ellH=ellH,
                  root=x, exact_root_fit=root_fit,
                  root_interval_floor=[rho_low//determinant, rho_high//determinant],
                  width_approx=float(Fraction(rho_high-rho_low, determinant)),
                  uniform_all_profile_global_gates=uniform_global,
                  RR_root_loss=root_loss, PS_window_and_pins=ps_pins,
                  terminal_G25_zero_floor=(x % 108 == 91),
                  all_metadata_at_selected_root=bool(root_fit and uniform_global and root_loss and ps_pins),
                  finite_W3_threshold=finite_cell_gate,
                  full_integer_R1_witness=False,
                  missing_clause="all anchored integers; if they exist, successor alignment forces an actual legal dyadic profile")
    audit.rows.append(result)
    audit.emit({key: val for key, val in result.items() if key != "completion_count"})


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    audit = Audit(args.out)
    try:
        for name, condition in (("entropy_1_26", 26**26 < 2**13*24**24),
                                ("density_constant", 729 > 722),
                                ("entropy_1_5", 5**5 > 2**5*3**3)):
            audit.require(condition, name)
            audit.counts["scalar_checks"] += 1
        for row in SMALL_ROWS:
            small_row(audit, *row)
        for row in DENSE_ROWS:
            dense_row(audit, *row)
        audit.save("complete")
        print(json.dumps(dict(status="complete", counters=audit.counts), sort_keys=True), flush=True)
        return 0
    except Exception as exc:
        audit.emit(dict(status="failed_or_partial", error=repr(exc)))
        audit.save("failed_or_partial")
        raise


if __name__ == "__main__":
    sys.exit(main())
