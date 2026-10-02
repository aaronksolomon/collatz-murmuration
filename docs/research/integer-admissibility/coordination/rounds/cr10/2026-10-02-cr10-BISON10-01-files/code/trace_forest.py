#!/usr/bin/env python3
"""TF/R0 bounded arithmetic check. See ../run.md before executing.

Decimal values guide candidate placement only. Every reported trajectory,
ceiling, incidence and product comparison is checked using exact integers.
No network, optional packages, random sampling or background work is used.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import math
import platform
import sys
import time
from dataclasses import dataclass
from decimal import Decimal, ROUND_CEILING, ROUND_FLOOR, localcontext
from pathlib import Path


class LimitReached(RuntimeError):
    pass


@dataclass
class Budget:
    started: float
    candidates: int = 0
    nodes: int = 0
    max_candidates: int = 100_000
    max_nodes: int = 600_000
    wall_seconds: float = 40.0

    def check(self) -> None:
        if time.monotonic() - self.started >= self.wall_seconds:
            raise LimitReached("wall_seconds")

    def visit(self, nodes: int) -> None:
        self.check()
        if self.candidates + 1 > self.max_candidates:
            raise LimitReached("candidate_cap")
        if self.nodes + nodes > self.max_nodes:
            raise LimitReached("local_node_operation_cap")
        self.candidates += 1
        self.nodes += nodes


def write_json(path: Path, value: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n")
    temporary.replace(path)


def digest(values: list[int]) -> str:
    return hashlib.sha256((",".join(map(str, values))).encode("ascii")).hexdigest()


def make_row(n: int, u: int, budget: Budget) -> dict:
    z = n - u
    if not (0 < z < u and math.gcd(u, z) == 1):
        raise ValueError("invalid positive coprime row")
    twon, threeu = 1 << n, 3 ** u
    determinant = twon - threeu
    if determinant <= 1:
        raise ValueError("nonpositive or unit determinant")
    a = [((t + 1) * z) // u - (t * z) // u for t in range(u)]
    eligible = [t for t in range(1, u) if a[t - 1] == 1]
    heights = [0] * u
    for index, t in enumerate(eligible):
        if index % 2 == 0:
            heights[t] = 1
    gaps = [a[t] + heights[t] - heights[(t + 1) % u] for t in range(u)]
    if min(gaps) < 0 or sum(gaps) != z:
        raise AssertionError("illegal constructed height profile")
    exponents = [g + 1 for g in gaps]
    rho = mechanical = cumulative = 0
    for t, exponent in enumerate(exponents):
        if t % 256 == 0:
            budget.check()
        rho = 3 * rho + (1 << cumulative)
        mechanical = 3 * mechanical + (1 << ((n * t) // u))
        cumulative += exponent
    if cumulative != n:
        raise AssertionError("wrong total exponent")
    numerators = []
    p = rho
    for exponent in exponents:
        numerators.append(p)
        numerator = 3 * p + determinant
        denominator = 1 << exponent
        if numerator % denominator:
            raise AssertionError("rational phase recurrence failed")
        p = numerator // denominator
    if p != rho or any(p <= 0 or p % 2 == 0 or p % 3 == 0 for p in numerators):
        raise AssertionError("bad rational periodic profile")
    return dict(n=n, u=u, z=z, D=determinant, two=twon, three=threeu,
                L=heights, e=exponents, g=gaps, p=numerators, P=mechanical)


def cylinder(row: dict, t: int, k: int, beta: int = 1) -> tuple[int, int]:
    future = sum(row["e"][(t + j) % row["u"]] for j in range(k))
    modulus = (1 << (future + 1)) * 3 ** (k + beta)
    residue = (row["p"][t] * pow(row["D"], -1, modulus)) % modulus
    return residue, modulus


def local_trace(row: dict, t: int, x: int, k: int,
                budget: Budget) -> tuple[list[int] | None, str]:
    """Replay physical arithmetic; do not rely on CRT to accept a candidate."""
    budget.visit(2 * k + 1)
    u, exponents = row["u"], row["e"]
    forward = [x]
    for j in range(k):
        numerator = 3 * forward[-1] + 1
        divisor = 1 << exponents[(t + j) % u]
        if numerator % divisor:
            return None, "future_divisibility"
        forward.append(numerator // divisor)
    backward = []
    current = x
    for j in range(1, k + 1):
        numerator = (1 << exponents[(t - j) % u]) * current - 1
        if numerator % 3:
            return None, "past_divisibility"
        current = numerator // 3
        backward.append(current)
    nodes = list(reversed(backward)) + forward
    if any(v <= 0 for v in nodes):
        return None, "positivity"
    if any(v % 2 == 0 for v in nodes):
        return None, "exact_oddness"
    if any(v % 3 == 0 for v in nodes):
        return None, "three_free"
    return nodes, "pass"


def micro_checks(budget: Budget) -> list[dict]:
    results = []
    for n, u in [(8, 5), (65, 41), (485, 306)]:
        row = make_row(n, u, budget)
        checked = 0
        for k in (1, 2, 3):
            for t in range(u):
                residue, modulus = cylinder(row, t, k)
                x = residue + modulus * (1_000_000 // modulus + 1)
                nodes, why = local_trace(row, t, x, k, budget)
                if nodes is None:
                    raise AssertionError((n, u, t, k, why))
                checked += 1
        residue, modulus = cylinder(row, 0, 1)
        x = residue + modulus * (1_000_000 // modulus + 1)
        bad, why = local_trace(row, 0, x + 2, 1, budget)
        if bad is not None:
            raise AssertionError("deliberate parity error was accepted")
        results.append(dict(n=n, u=u, centered_candidates_passed=checked,
                            shifted_by_two_rejected=why,
                            cycle_ceiling_imposed=False))
    return results


def ceil_decimal(x: Decimal) -> int:
    return int(x.to_integral_value(rounding=ROUND_CEILING))


def floor_decimal(x: Decimal) -> int:
    return int(x.to_integral_value(rounding=ROUND_FLOOR))


def verify_forest(row: dict, anchors: list[int], root: int, k: int,
                  budget: Budget) -> dict:
    if len(anchors) != row["u"] or anchors[0] != root:
        raise AssertionError("incomplete or wrongly rooted forest")
    if len(set(anchors)) != len(anchors) or root * row["D"] >= row["P"]:
        raise AssertionError("anchor distinctness or root bound")
    seen: set[int] = set()
    minimum = None
    ceilings = [(((1 << (h + 1)) * row["two"] * root) - 1) // row["three"]
                for h in (0, 1)]
    for t, x in enumerate(anchors):
        nodes, why = local_trace(row, t, x, k, budget)
        if nodes is None:
            raise AssertionError(("independent replay", t, why))
        if len(set(nodes)) != len(nodes) or any(v in seen for v in nodes):
            raise AssertionError("local forest node collision")
        for j, v in enumerate(nodes, start=-k):
            if v > ceilings[row["L"][(t + j) % row["u"]]]:
                raise AssertionError("strict same-root phase ceiling")
        seen.update(nodes)
        minimum = min(nodes) if minimum is None else min(minimum, min(nodes))
    successors = [(3 * x + 1) // (1 << row["e"][t]) for t, x in enumerate(anchors)]
    centers = set(anchors)
    edges = sum(y in centers for y in successors)
    if edges:
        raise AssertionError("selected successor incidence not zero")
    budget.check()
    px, py = math.prod(anchors), math.prod(successors)
    sign = (py > px) - (py < px)
    budget.check()
    return dict(anchors=len(anchors), local_nodes=len(seen), minimum_node=minimum,
                root=root, root_below_mechanical=True, all_phase_ceilings_pass=True,
                exact_local_traces=True, all_nodes_three_free=True,
                selected_successor_edges=edges, total_gap=sum(row["g"]),
                product_cost_minus_demand_sign=sign, exact_product_equality=(sign == 0),
                anchors_sha256=digest(anchors),
                first_anchors=anchors[:6], last_anchors=anchors[-6:])


def build_forest(row: dict, root: int, centers: list[Decimal], width: Decimal,
                 side: str, k: int, budget: Budget, out: Path) -> tuple[dict, list[int]]:
    u = row["u"]
    seen: set[int] = set()
    anchors: list[int] = []
    rejected: dict[str, int] = {}
    ceilings = [(((1 << (h + 1)) * row["two"] * root) - 1) // row["three"]
                for h in (0, 1)]
    for t in range(u):
        residue, modulus = cylinder(row, t, k)
        if t == 0:
            lower = upper = root
        elif side == "minus":
            lower = ceil_decimal(centers[t] - width)
            upper = floor_decimal(centers[t] - width / 2)
        else:
            lower = ceil_decimal(centers[t] + width / 2)
            upper = floor_decimal(centers[t] + width)
        candidate = residue + ((lower - residue + modulus - 1) // modulus) * modulus
        accepted = False
        while candidate <= upper:
            nodes, why = local_trace(row, t, candidate, k, budget)
            if nodes is not None:
                if len(set(nodes)) != len(nodes) or any(v in seen for v in nodes):
                    why = "node_collision"
                elif any(v > ceilings[row["L"][(t + j) % u]]
                         for j, v in enumerate(nodes, start=-k)):
                    why = "phase_ceiling"
                else:
                    anchors.append(candidate)
                    seen.update(nodes)
                    accepted = True
                    break
            rejected[why] = rejected.get(why, 0) + 1
            candidate += modulus
        if not accepted:
            partial = dict(status="band_search_failed", side=side, phase=t,
                           accepted_anchors=len(anchors), lower=lower, upper=upper,
                           residue=residue, modulus=modulus, rejected=rejected,
                           candidates=budget.candidates, local_node_operations=budget.nodes,
                           partial_anchors_sha256=digest(anchors))
            write_json(out / (side + "-checkpoint.json"), partial)
            return partial, anchors
        if (t + 1) % 1024 == 0:
            write_json(out / (side + "-checkpoint.json"),
                       dict(status="working", side=side, accepted_anchors=t + 1,
                            candidates=budget.candidates, local_node_operations=budget.nodes,
                            partial_anchors_sha256=digest(anchors)))
    verified = verify_forest(row, anchors, root, k, budget)
    verified.update(status="complete", side=side, rejected=rejected)
    write_json(out / (side + "-checkpoint.json"), verified)
    return verified, anchors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    # The manifest authorizes one fixed panel, not arbitrary CLI sizes.
    budget = Budget(started=time.monotonic())
    report: dict = dict(object="TF/R0", run="R1", python=platform.python_version(),
                        status="working", decimal_precision=60, seed_policy="deterministic",
                        limits=dict(candidates=100_000, local_node_operations=600_000,
                                    wall_seconds=40, workers=1),
                        omitted=["exact product equality", "full-D parent-zero",
                                 "global window identification", "all R28 restrictions",
                                 "a declared external numerical basin floor"])
    full: dict = {}
    try:
        report["micro_checks"] = micro_checks(budget)
        write_json(args.output / "r1.json", report)
        n, u, k = 24727, 15601, 1
        row = make_row(n, u, budget)
        with localcontext() as ctx:
            ctx.prec = 60
            ell = (Decimal(row["two"]) / Decimal(row["three"])).ln()
            alpha = (Decimal(2).ln() / Decimal(u)).exp()
            powers = [Decimal(1)]
            for _ in range(1, u):
                powers.append(powers[-1] * alpha)
            c = [(1 << row["L"][t]) * powers[(t * row["z"]) % u] for t in range(u)]
            scale = sum((1 / v for v in c), Decimal(0)) / (3 * ell)
            residue, modulus = cylinder(row, 0, k)
            index = floor_decimal((scale - residue) / modulus + Decimal("0.5"))
            root = residue + modulus * index
            if root <= 0 or root * row["D"] >= row["P"]:
                raise AssertionError("root repair misses mechanical interval")
            centers = [root * v for v in c]
            width = Decimal(root) * (alpha - 1) / 7
            report["row"] = dict(n=n, u=u, z=row["z"], D_bit_length=row["D"].bit_length(),
                                 positive_heights=sum(row["L"]), height_cap=max(row["L"]),
                                 ell_display=str(ell), k=k, beta=1, root=root,
                                 root_modulus=modulus, root_residue=residue,
                                 nominal_band_width_display=str(width),
                                 parent_rule="L=1 at even-indexed eligible t; else 0",
                                 gap_word_sha256=digest(row["g"]))
            report["forests"] = []
            for side in ("minus", "plus"):
                result, anchors = build_forest(row, root, centers, width, side, k,
                                               budget, args.output)
                report["forests"].append(result)
                full[side] = anchors
                write_json(args.output / "r1.json", report)
                write_json(args.output / "full-anchors-local.json", full)
            complete = all(x["status"] == "complete" for x in report["forests"])
            report["same_root_strict_product_bracketing"] = bool(
                complete and report["forests"][0]["product_cost_minus_demand_sign"] == 1
                and report["forests"][1]["product_cost_minus_demand_sign"] == -1)
            report["status"] = "complete" if complete else "partial_band_failure"
    except LimitReached as error:
        report.update(status="cap_exhausted", stopping_limit=str(error))
    except Exception as error:
        report.update(status="error", error_type=type(error).__name__, error=str(error))
    finally:
        report["candidates"] = budget.candidates
        report["local_node_operations"] = budget.nodes
        report["elapsed_seconds"] = time.monotonic() - budget.started
        write_json(args.output / "r1.json", report)
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0 if report["status"] == "complete" else 2


if __name__ == "__main__":
    raise SystemExit(main())
