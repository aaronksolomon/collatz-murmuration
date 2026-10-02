#!/usr/bin/env python3
"""CR10 OTTR10 E1/R0 exact full-parent decoder and fixed-control validation.

Standard library only. No search, random inputs, network, or external data.
D1 is full reconstruction, not a local obstruction. This program does not
verify the complete actual survivor-rich model or arbitrary forcing proofs.
"""
from __future__ import annotations

import argparse
from dataclasses import dataclass, field
from functools import reduce
import hashlib
import json
from math import gcd
from pathlib import Path
import platform
import sys
from typing import Any


class LimitReached(RuntimeError):
    """A bounded implementation cannot decide this input within its contract."""


@dataclass
class Budget:
    cases: int = 0
    steps: int = 0
    parity_steps: int = 0
    active_input: dict[str, Any] = field(default_factory=dict)
    active_trace: list[int] = field(default_factory=list)

    def tick(self, amount: int = 1, *, parity: bool = False) -> None:
        self.steps += amount
        if parity:
            self.parity_steps += amount
        if self.steps > 10_000:
            raise LimitReached("validation step cap reached; result unknown")

    def case(self) -> None:
        self.cases += 1
        if self.cases > 32:
            raise LimitReached("case cap reached; result unknown")


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def canonical(value: Any) -> bytes:
    return json.dumps(value, sort_keys=True, separators=(",", ":")).encode("utf-8")


def digest(value: Any) -> str:
    return hashlib.sha256(canonical(value)).hexdigest()


@dataclass(frozen=True)
class Row:
    n: int
    u: int

    def __post_init__(self) -> None:
        require(type(self.n) is int and type(self.u) is int, "row requires integers")
        if self.n > 27 or self.u > 17:
            raise LimitReached("R0 executable supports n<=27, u<=17 only")
        require(0 < self.z < self.u, "row requires 0<z<u")
        require(gcd(self.u, self.z) == 1, "row must be coprime")
        require(self.D > 1, "row requires D>1")

    @property
    def z(self) -> int:
        return self.n - self.u

    @property
    def D(self) -> int:
        return (1 << self.n) - 3**self.u

    def floors(self) -> tuple[int, ...]:
        return tuple(t * self.z // self.u for t in range(self.u + 1))

    def json(self) -> dict[str, int]:
        return {"n": self.n, "u": self.u, "z": self.z, "D": self.D}


def legal(row: Row, L: tuple[int, ...], budget: Budget) -> None:
    require(len(L) == row.u + 1, "profile length mismatch")
    require(all(type(h) is int and h >= 0 for h in L), "invalid profile height")
    require(L[0] == L[-1] == 0, "root endpoints must be zero")
    U = row.floors()
    for t in range(row.u):
        budget.tick()
        require(L[t + 1] <= L[t] + U[t + 1] - U[t], "illegal bridge increment")
    if sum(L) > 80:
        raise LimitReached("R0 executable supports <=80 cells per profile")


def rho(row: Row, L: tuple[int, ...], budget: Budget) -> int:
    legal(row, L, budget)
    U = row.floors()
    return sum((1 << (t + U[t] - L[t])) * 3**(row.u - 1 - t)
               for t in range(row.u))


def cells(row: Row, L: tuple[int, ...], budget: Budget) -> dict[tuple[int, int], int]:
    legal(row, L, budget)
    U = row.floors()
    answer: dict[tuple[int, int], int] = {}
    for t in range(1, row.u):
        for h in range(1, L[t] + 1):
            budget.tick()
            a, b = U[t] - h + 1, row.u - t
            A = row.u + a - b - 3
            require(0 < a < row.z and 0 < b < row.u, "cell outside coordinate range")
            require(a * row.u + b * row.z < row.u * row.z, "cell outside triangle")
            require(A >= 0, "negative binary exponent")
            require((a, b) not in answer, "duplicate cell")
            answer[a, b] = (1 << A) * 3**(b - 1)
    return answer


def parent_digest(row: Row, L: tuple[int, ...]) -> str:
    return digest({"row": row.json(), "L": list(L)})


def decode_numerator(row: Row, N0: int, budget: Budget) -> dict[str, Any]:
    require(type(N0) is int, "numerator must be an integer")
    result: dict[str, Any] = {
        "N0": N0, "denominator": row.D, "full_reconstruction": True,
        "observation_cost_n_bits": row.n,
    }
    if N0 <= 0:
        return {**result, "status": "target_miss", "reason": "nonpositive_numerator"}
    N = N0
    trace = [N]
    budget.active_trace = trace
    bits: list[int] = []
    for _ in range(row.n):
        budget.tick(parity=True)
        bit = N & 1
        numerator = 3 * N + row.D if bit else N
        require(numerator % 2 == 0, "decoder arithmetic invariant")
        N = numerator // 2
        bits.append(bit)
        trace.append(N)
    v = sum(bits)
    result.update({"bits": "".join(map(str, bits)), "trace": trace,
                   "odd_count": v, "closed": N == N0, "Nn": N})
    if v != row.u or N != N0:
        failures = []
        if v != row.u:
            failures.append("odd_count_mismatch")
        if N != N0:
            failures.append("n_step_nonclosure")
        return {**result, "status": "target_miss", "reason": failures[0],
                "failed_conditions": failures}
    U = row.floors()
    ones = [i for i, bit in enumerate(bits) if bit]
    K = tuple(t + U[t] - ones[t] for t in range(row.u)) + (0,)
    result["K"] = list(K)
    try:
        legal(row, K, budget)
    except ValueError as exc:
        return {**result, "status": "target_miss", "reason": "decoded_profile_illegal",
                "detail": str(exc)}
    require(rho(row, K, budget) == N0, "decoded numerator mismatch")
    return {**result, "status": "decoded_legal_profile"}


def decode_filter(row: Row, L: tuple[int, ...], W: int, budget: Budget) -> dict[str, Any]:
    budget.active_input = {"mode": "filter", "row": row.json(), "L": list(L), "W": W}
    budget.active_trace = []
    require(type(W) is int, "target mass requires an integer")
    weights = cells(row, L, budget)
    mass = sum(weights.values())
    R = rho(row, L, budget)
    base: dict[str, Any] = {
        "model": "G-calibration", "row": row.json(), "L": list(L), "W": W,
        "parent_digest": parent_digest(row, L), "parent_mass": mass,
        "parent_rho": R, "parent_zero": R % row.D == 0,
        "omitted": ["actual_survivor_population", "minimality", "actual_returns", "shared_R64_core"],
    }
    if W < 0 or W > mass:
        return {**base, "status": "target_miss", "reason": "mass_outside_parent_capacity"}
    decoded = decode_numerator(row, R + 4 * W, budget)
    answer = {**base, **decoded}
    if decoded["status"] != "decoded_legal_profile":
        return answer
    K = tuple(decoded["K"])
    if any(k > l for k, l in zip(K, L)):
        return {**answer, "status": "target_miss", "reason": "decoded_child_not_contained"}
    child_cells = cells(row, K, budget)
    require(set(child_cells) <= set(weights), "cell containment disagrees with profile containment")
    removed = set(weights) - set(child_cells)
    direct_mass = sum(weights[x] for x in removed)
    require(direct_mass == W, "direct removed-cell mass disagrees with target")
    return {**answer, "status": "attained_filter", "direct_removed_mass": direct_mass,
            "removed_cells_ab": [list(x) for x in sorted(removed)]}


def decode_ambient_mass(row: Row, Y: int, budget: Budget) -> dict[str, Any]:
    budget.active_input = {"mode": "ambient_ideal", "row": row.json(), "Y": Y}
    budget.active_trace = []
    require(type(Y) is int and Y >= 0, "ideal mass requires a nonnegative integer")
    mechanical = (0,) * (row.u + 1)
    R0 = rho(row, mechanical, budget)
    out = decode_numerator(row, R0 - 4 * Y, budget)
    out.update({"model": "ambient_ideal_mass", "row": row.json(), "target_Y": Y,
                "rho_mechanical": R0, "scope": "full_exact_mass_fiber_on_this_row"})
    if out["status"] == "decoded_legal_profile":
        K = tuple(out["K"])
        require(sum(cells(row, K, budget).values()) == Y, "ambient direct mass mismatch")
        out["status"] = "attained_ideal"
    return out


def verify_bundle(row: Row, L: tuple[int, ...], items: list[dict[str, Any]],
                  budget: Budget) -> list[dict[str, Any]]:
    require(1 <= len(items) <= 5, "bundle requires one to five targets")
    legal(row, L, budget)
    key = parent_digest(row, L)
    answer = []
    for item in items:
        require(item["parent_digest"] == key, "shared-parent digest mismatch")
        decoded = decode_filter(row, L, item["W"], budget)
        require(decoded["status"] == "attained_filter", "claimed target is not attained")
        require(decoded["K"] == item["K"], "supplied child disagrees with unique decoder")
        answer.append(decoded)
    return answer


def low_subset(weights: tuple[int, ...], target: int, budget: Budget) -> list[int]:
    """Triangular binary inverse, no subset enumeration; v2(weights[j])=j."""
    require(0 < len(weights) <= 64, "low decoder depth invalid")
    residual = target
    selected = []
    for j, weight in enumerate(weights):
        budget.tick()
        require(weight > 0 and (weight & -weight) == 1 << j, "nontriangular low weights")
        require(residual % (1 << j) == 0, "low decoder lost lower bits")
        if (residual // (1 << j)) % 2:
            selected.append(j)
            residual -= weight
    require(residual % (1 << len(weights)) == 0, "low subset residue mismatch")
    return selected


def run(budget: Budget, records: list[dict[str, Any]]) -> dict[str, Any]:

    def add(name: str, detail: Any) -> None:
        budget.case()
        records.append({"name": name, "validation": "passed", "detail": detail})
        if budget.cases % 4 == 0:
            print(json.dumps({"checkpoint_cases": budget.cases, "steps": budget.steps,
                              "parity_steps": budget.parity_steps, "failures": 0}), flush=True)

    def rejects(name: str, function: Any) -> None:
        try:
            function()
        except ValueError as exc:
            add(name, {"rejected_invalid_claim": str(exc)})
        else:
            raise AssertionError(f"invalid-claim control unexpectedly accepted: {name}")

    r13, r27 = Row(13, 8), Row(27, 17)
    bottom = (0, 0, 1, 1, 2, 2, 2, 3, 0)
    parent = (0, 0, 1, 0, 1, 1, 1, 2, 2, 2, 2, 1, 2, 2, 3, 2, 3, 0)
    child = (0, 0, 0, 0, 0, 0, 1, 1, 0, 1, 1, 1, 2, 2, 2, 2, 2, 0)
    for name, row, L in (("bottom", r13, bottom), ("carry_parent", r27, parent),
                         ("carry_child", r27, child)):
        wc = cells(row, L, budget)
        for tag, K in (("identity", L), ("empty", (0,) * (row.u + 1)),
                       ("erosion1", tuple(max(h - 1, 0) for h in L)),
                       ("erosion2", tuple(max(h - 2, 0) for h in L))):
            kc = cells(row, K, budget)
            require(set(kc) <= set(wc), "fixture containment failure")
            W = sum(wc[c] for c in set(wc) - set(kc))
            out = decode_filter(row, L, W, budget)
            require(out["status"] == "attained_filter" and out["K"] == list(K),
                    "occupied exact target not recovered")
            add(name + ":" + tag, out)

    W5 = sum(cells(r27, parent, budget).values()) - sum(cells(r27, child, budget).values())
    out = decode_filter(r27, parent, W5, budget)
    require(W5 == 5 * r27.D and out["K"] == list(child), "carry-five fixture failure")
    require(not out["parent_zero"] and rho(r27, child, budget) % r27.D != 0,
            "nonzero-phase calibration mislabeled")
    add("carry_five_exact_pair", out)

    miss = decode_filter(r13, bottom, r13.D, budget)
    require(miss["status"] == "target_miss", "OAC-R24 control contradicted")
    add("OAC_R24_full_parent_miss", miss)
    c13 = decode_ambient_mass(r27, 16_517_899, budget)
    c13["credit"] = "full_reconstruction_prior; not a new endpoint obstruction"
    c13["candidate_integer_root"] = c13["N0"] // r27.D if c13["N0"] % r27.D == 0 else None
    add("C13_full_ambient_fiber", c13)

    rejects("invalid_noncoprime_row", lambda: Row(12, 8))
    bad = list(bottom)
    bad[1] = 1
    rejects("invalid_profile", lambda: legal(r13, tuple(bad), budget))
    for label, W in (("negative_target", -1),
                     ("over_capacity_target", sum(cells(r13, bottom, budget).values()) + 1)):
        got = decode_filter(r13, bottom, W, budget)
        require(got["status"] == "target_miss", "capacity control accepted")
        add(label, got)
    good_item = {"parent_digest": parent_digest(r27, parent), "W": W5, "K": list(child)}
    bad_child = {**good_item, "K": list(parent)}
    rejects("wrong_supplied_child", lambda: verify_bundle(r27, parent, [bad_child], budget))
    bad_parent = {**good_item, "parent_digest": parent_digest(r27, child)}
    rejects("cross_parent_forgery", lambda: verify_bundle(r27, parent, [bad_parent], budget))

    optional = (4_251_528, 3_779_136, 5_038_848, 4_478_976, 3_981_312, 5_308_416, 4_718_592)
    g = reduce(gcd, optional)
    base, target = 8_977_273, 16_517_899
    budget.tick(len(optional))
    require(g == 72 and (target - base) % g == 66, "C13 gcd control fails")
    require(base < target < base + sum(optional), "C13 bracketing fails")
    require(target % 2 == 1 and target % 3 == 1, "C13 endpoint control fails")
    add("C13_selected_cube_inherited_arithmetic", {
        "optional_weights": optional, "base": base, "maximum": base + sum(optional),
        "target": target, "gcd": g, "increment_mod_gcd": (target - base) % g,
        "scope": "selected_128_profile_cube_only", "subsets_enumerated": 0,
    })
    weights = (243, 162, 108, 216, 144, 96, 192)
    for q, expected, mass in ((30, [5, 6], 288), (222, [5], 96), (1342, [], 0)):
        plus = low_subset(weights, -(2 * 6561 + 704), budget)
        minus = low_subset(weights, -(6561 * (q + 2) + 704), budget)
        require(plus == [1, 2, 4, 5] and minus == expected, "H1 low-pin control fails")
        require(sum(weights[i] for i in minus) == mass, "H1 low mass fails")
        add(f"H1_low_pins_q{q}", {"weights": weights, "plus_indices": plus,
                                     "minus_indices": minus, "minus_mass": mass,
                                     "scope": "binary arithmetic of supplied seven-cell carrier"})
    # Coefficients are normalized by 3^(u-12), not a fictitious row with u=12.
    required = {(2, 5): 96 * 81, (3, 6): 192 * 81, (5, 11): 2048 * 9, (6, 14): 16384}
    total, cap = sum(required.values()), 704 * 81
    budget.tick(len(required))
    require(total == 58144 and cap == 57024 and total > cap, "R64 mass control fails")
    add("R64_inherited_forced_union", {
        "cells_aA": [[*k, v] for k, v in sorted(required.items())],
        "normalization": "3^(u-12)", "required": total, "strict_cap": cap,
        "ratio": [total, cap], "credit": "inherited_RR_R64_not_new",
    })

    return {
        "schema": "cr10.e1.r0.validation.v1", "agent": "OTTR10", "result": "passed",
        "implementation": "full-target arithmetic kernel and fixed controls only",
        "implementation_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "model": "E1/R0", "cases": budget.cases, "steps": budget.steps,
        "parity_steps": budget.parity_steps, "failures": 0, "search_nodes": 0,
        "limits": {"cases": 32, "steps": 10000, "n": 27, "u": 17, "cells": 80},
        "environment": {"python": platform.python_version(), "platform": platform.platform()},
        "source_blobs": {
            "RR": "d56e171dc1788e932a5736aa3511ebf79c2a56c6",
            "OAC": "2505a435d34b795ee9d2544b58984310c9e73e14",
            "fixtures": "884b8ef7bce022fb164205ee8b12777e6e95e92f",
            "C13": "7b422ba2e75ff9d0b03897e571a28a59481356ce",
            "HERON10": "9207e854aaa8313a1a7041e655909592e297b89a",
            "preregistered_run": "08b49ed6ca91bf169c77e7395e81ec80535c61c1",
            "E1_R0": "747f08bfa7f4ecb5aa70d3f1c50bb228af647e38",
        },
        "records": records,
        "not_verified": ["all_partial_parent_completions", "full_A_hypotheses", "C_interface",
                         "core_forcing", "new_scale_pressure", "central_run"],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    budget = Budget()
    records: list[dict[str, Any]] = []
    try:
        data = run(budget, records)
    except (ValueError, AssertionError, LimitReached) as exc:
        data = {"schema": "cr10.e1.r0.validation.v1", "result": "unknown_or_failure",
                "error_type": type(exc).__name__, "error": str(exc),
                "cases": budget.cases, "steps": budget.steps,
                "parity_steps": budget.parity_steps, "completed_records": records,
                "active_input": budget.active_input, "active_trace": budget.active_trace}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    temp = args.output.with_suffix(args.output.suffix + ".tmp")
    temp.write_text(json.dumps(data, sort_keys=True, separators=(",", ":")) + "\n", encoding="utf-8")
    temp.replace(args.output)
    print(json.dumps({"result": data["result"], "cases": data.get("cases"),
                      "steps": data.get("steps"), "parity_steps": data.get("parity_steps"),
                      "output_sha256": hashlib.sha256(args.output.read_bytes()).hexdigest()}), flush=True)
    return 0 if data["result"] == "passed" else 1


if __name__ == "__main__":
    sys.exit(main())
