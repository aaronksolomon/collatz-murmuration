#!/usr/bin/env python3
"""Preregistered CR10 RAVN10/02 exact common-parent GL/R1 nonvacuity probe.

One deterministic restricted profile family; no inference from failure to the
whole legal language. Standard library only. See the matching files/run.md.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import time
from pathlib import Path
from typing import Any


class LimitReached(Exception):
    """The registered budget has been reached."""


class Probe:
    def __init__(self) -> None:
        self.started = time.monotonic()
        self.counts = dict(rows=0, parents=0, empty=0, candidates=0,
                           window_admissions=0, target_attempts=0,
                           decoder_steps=0, proper_children=0, witnesses=0)
        self.failures: dict[str, int] = {}
        self.diagnostics: list[dict[str, Any]] = []
        self.frontier: dict[str, Any] = {}

    def budget(self) -> None:
        if time.monotonic() - self.started >= 20.0:
            raise LimitReached("20-second wall cap")

    def increment(self, key: str, ceiling: int) -> None:
        self.budget()
        if self.counts[key] >= ceiling:
            raise LimitReached(f"{key} cap {ceiling}")
        self.counts[key] += 1

    def failed(self, reason: str) -> None:
        self.failures[reason] = self.failures.get(reason, 0) + 1


def legal(L: tuple[int, ...], U: tuple[int, ...]) -> bool:
    return (len(L) == len(U) and L[0] == L[-1] == 0
            and all(v >= 0 for v in L)
            and all(L[t + 1] <= L[t] + U[t + 1] - U[t]
                    for t in range(len(L) - 1)))


def numerator(L: tuple[int, ...], U: tuple[int, ...], p3: list[int]) -> int:
    u = len(L) - 1
    return sum((1 << (t + U[t] - L[t])) * p3[u - 1 - t]
               for t in range(u))


def decode(value: int, n: int, u: int, U: tuple[int, ...],
           p3: list[int], probe: Probe) -> tuple[tuple[int, ...] | None, str]:
    """Decode exactly u one positions, then verify canonical legality."""
    probe.increment("target_attempts", 10_000)
    remainder, previous = value, -1
    positions: list[int] = []
    for t in range(u):
        probe.increment("decoder_steps", 100_000)
        if remainder <= 0:
            return None, "nonpositive_numerator_remainder"
        d = (remainder & -remainder).bit_length() - 1
        if d <= previous or d >= n:
            return None, "invalid_one_position"
        positions.append(d)
        remainder -= (1 << d) * p3[u - 1 - t]
        previous = d
    if remainder != 0:
        return None, "nonzero_terminal_remainder"
    K = tuple(t + U[t] - positions[t] for t in range(u)) + (0,)
    if not legal(K, U):
        return None, "noncanonical_or_illegal_child"
    if numerator(K, U, p3) != value:
        raise AssertionError("Decoder round-trip mismatch")
    return K, "decoded"


def cell_mass(L: tuple[int, ...], U: tuple[int, ...], p3: list[int]) -> int:
    """Direct cell-weight check, independent of numerator subtraction."""
    u = len(L) - 1
    if sum(L) > 10_000:
        raise LimitReached("10,000-cell witness-check cap")
    total = 0
    for t in range(1, u):
        for h in range(1, L[t] + 1):
            exponent = t + U[t] - h - 2
            if exponent < 0:
                raise AssertionError("Negative cell exponent")
            total += (1 << exponent) * p3[u - 1 - t]
    return total


def verify_witness(w: dict[str, Any]) -> None:
    n, u, z = w["n"], w["u"], w["z"]
    p3 = [3**i for i in range(u + 1)]
    U = tuple(t * z // u for t in range(u + 1))
    L = tuple(w["parent"])
    assert legal(L, U)
    S = cell_mass(L, U, p3)
    assert S == w["S"]
    D, Q, q, s, R = w["D"], w["Q"], w["q"], w["s"], w["R"]
    assert D == (1 << n) - p3[u] and Q == (1 << (n + w["beta"] - 2))
    assert (q, s) == divmod(Q, D) and 0 < s < D
    bottoms = []
    for gap in range(1, z):
        a = (-pow(u, -1, z) * gap) % z
        b = u - (a*u + gap) // z
        t = u - b
        height = U[t] - a + 1
        if 1 <= height <= L[t]:
            bottoms.append((1 << (u + a - b - 3)) * p3[b - 1])
    assert bottoms and min(bottoms) == w["mu"]
    assert w["E"] == S - w["mu"] and w["E"] // D == q + R
    for label, child in w["children"].items():
        K = tuple(child)
        assert legal(K, U) and any(K)
        assert K != L and all(k <= l for k, l in zip(K, L))
        assert S - cell_mass(K, U, p3) == w["targets"][label]
    assert q % 8 == 6 and 243 * D > 19 * p3[u]
    assert 19 * w["mu"] <= 9 * (D - s)
    plus = [tuple(v) for k, v in w["children"].items() if k.startswith("P")]
    minus = [tuple(v) for k, v in w["children"].items() if k.startswith("N")]
    bulk = sum((1 << (t + U[t] - height - 2)) * p3[u - 1 - t]
               for t in range(1, u) for height in range(1, L[t] + 1)
               if all(height > K[t] for K in plus)
               and all(height <= K[t] for K in minus))
    assert 19 * (S - bulk) < (85 if R == 2 else 227) * D
    w["pure_plus_mass"] = bulk
    w["exceptional_mass"] = S - bulk
    w["direct_cell_check"] = "passed"
    w["parent_rho_mod_D"] = numerator(L, U, p3) % D


def search(probe: Probe) -> dict[str, Any] | None:
    for u in range(20, 97):
        p3 = [3**i for i in range(u + 1)]
        n0 = p3[u].bit_length()
        for n in (n0, n0 + 1):
            z = n - u
            if math.gcd(u, z) != 1 or not (u < 2*z and 3*z < 2*u):
                continue
            assert n <= 156
            probe.counts["rows"] += 1
            D = (1 << n) - p3[u]
            U = tuple(t*z//u for t in range(u + 1))
            zero = (0,) * (u + 1)
            rho_mech = numerator(zero, U, p3)
            seen: set[tuple[int, ...]] = set()
            for c in (0, 1, 2, 4):
                for h in (1, 2, 4, 8, 16, u):
                    for p in sorted({u//2, 3*u//4, u}):
                        probe.budget()
                        L = tuple(max(0, min(h, U[t] - c)) if 0 < t < p else 0
                                  for t in range(u + 1))
                        if L in seen:
                            continue
                        seen.add(L)
                        if not any(L):
                            probe.counts["empty"] += 1
                            continue
                        assert legal(L, U)
                        probe.counts["parents"] += 1
                        rho = numerator(L, U, p3)
                        assert (rho_mech - rho) % 4 == 0
                        S = (rho_mech - rho) // 4
                        # Ambient bottom cells: height one with 0 < z*t mod u < z.
                        bottom = [(1 << (t + U[t] - 3)) * p3[u - 1 - t]
                                  for t in range(1, u)
                                  if L[t] > 0 and 0 < (z*t) % u < z]
                        assert bottom
                        mu = min(bottom)
                        E = S - mu
                        for beta in range(2, 9):
                            probe.increment("candidates", 80_000)
                            probe.frontier = dict(n=n, u=u, c=c, h=h, p=p, beta=beta)
                            Q = 1 << (n + beta - 2)
                            q, s = divmod(Q, D)
                            R = E // D - q
                            if R not in (2, 4):
                                continue
                            probe.counts["window_admissions"] += 1
                            targets = {"P2": 2*D + Q, "N1": D - s, "N2": 2*D - s}
                            if R == 4:
                                targets.update({"P4": 4*D + Q, "N4": 4*D - s})
                            children: dict[str, tuple[int, ...]] = {}
                            reasons: dict[str, str] = {}
                            for label, target in targets.items():
                                if not 0 < target <= E:
                                    reasons[label] = "target_outside_proper_mass_hull"
                                    probe.failed(reasons[label])
                                    continue
                                K, reason = decode(rho + 4*target, n, u, U, p3, probe)
                                if K is not None:
                                    if not any(K):
                                        reason = "empty_child"
                                    elif K == L or any(k > l for k, l in zip(K, L)):
                                        reason = "child_not_properly_contained"
                                    else:
                                        children[label] = K
                                        probe.counts["proper_children"] += 1
                                        reason = "proper_child"
                                reasons[label] = reason
                                if reason != "proper_child":
                                    probe.failed(reason)
                            diagnostic = dict(probe.frontier, z=z, R=R, q=q,
                                              parent=L, passed=len(children), reasons=reasons)
                            probe.diagnostics.append(diagnostic)
                            probe.diagnostics.sort(key=lambda x: -x["passed"])
                            probe.diagnostics = probe.diagnostics[:16]
                            if len(children) == len(targets):
                                w = dict(diagnostic, D=D, Q=Q, s=s, S=S, mu=mu, E=E,
                                         targets=targets, children=children)
                                return w
    return None


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    probe = Probe()
    witness = None
    status, error = "selected_family_exhausted", None
    try:
        witness = search(probe)
        if witness is not None:
            verify_witness(witness)
            probe.budget()
            probe.counts["witnesses"] += 1
            status = "exact_witness_found"
    except LimitReached as exc:
        status, error = "registered_cap", str(exc)
    except Exception as exc:
        status, error = "unexpected_error", f"{type(exc).__name__}: {exc}"
    result = dict(status=status, error=error, counts=probe.counts,
                  elapsed_seconds=time.monotonic() - probe.started,
                  frontier=probe.frontier, failures=probe.failures,
                  diagnostics=probe.diagnostics, witness=witness,
                  code_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                  scope="Restricted legal profile family only; no integer-cycle or asymptotic claim.")
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({k: result[k] for k in ("status", "error", "counts", "elapsed_seconds", "frontier", "code_sha256")}, indent=2))
    if error is not None:
        raise SystemExit(2)


if __name__ == "__main__":
    main()
