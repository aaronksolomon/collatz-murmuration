#!/usr/bin/env python3
"""Bounded exact replay of CR10 PUMA10 P10-P13; no network or dependencies."""
from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction
import hashlib
import json
from math import gcd, isqrt, prod
from pathlib import Path
import platform
import resource
import sys
import time
from typing import Any

ROOTS = (7, 11, 19, 23, 31, 43, 47, 59, 71, 91, 107, 139, 155)
SCAFFOLDS = (
    ("F7-partition", ((1, 2), (1,), (1, 3))),
    ("P12-partition", ((1,), (1, 2), (1, 3))),
)
VISIT_CAP = 25_000
N_CAP = 1_000_000


def affine(exponents: tuple[int, ...]) -> tuple[int, int, int]:
    a, b, c = 1, 1, 0
    for exponent in exponents:
        if not 1 <= exponent <= 3:
            raise ValueError("Exponent outside this registered replay")
        a, b, c = 3 * a, b * (1 << exponent), 3 * c + b
    return a, b, c


def trace(x: int, exponents: tuple[int, ...]) -> tuple[int, ...] | None:
    if x <= 0 or x % 2 == 0 or x % 3 == 0:
        return None
    states = [x]
    for exponent in exponents:
        numerator = 3 * x + 1
        denominator = 1 << exponent
        if numerator % denominator:
            return None
        x = numerator // denominator
        if x <= 0 or x % 2 == 0 or x % 3 == 0:
            return None
        states.append(x)
    return tuple(states)


class Replay:
    def __init__(self, output: Path) -> None:
        self.output = output
        self.started = time.process_time()
        self.counts: Counter[str] = Counter()
        self.visits = 0
        self.current: Any = None
        self.report: dict[str, Any] = {
            "run": "PUMA10-OD-1", "status": "working",
            "python": sys.version, "platform": platform.platform(),
            "code_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            "visit_cap": VISIT_CAP, "N_cap": N_CAP,
            "primary_scope": "Two fixed n=8,u=5 scaffolds; not full CBR/AOP witnesses",
            "cases": [], "named_controls": {},
        }

    def tick(self, label: str) -> None:
        self.visits += 1
        self.counts[label] += 1
        if self.visits > VISIT_CAP:
            raise RuntimeError("Registered aggregate visit cap exhausted")

    def save(self) -> None:
        self.report.update(visits=self.visits, counters=dict(self.counts),
                           current_case=self.current,
                           cpu_seconds=time.process_time() - self.started)
        self.output.parent.mkdir(parents=True, exist_ok=True)
        temporary = self.output.with_suffix(".tmp")
        temporary.write_text(json.dumps(self.report, indent=2) + "\n", encoding="utf-8")
        temporary.replace(self.output)

    def divisors(self, value: int) -> list[int]:
        if not 1 <= value <= N_CAP:
            raise ValueError("Divisor input exceeds registered numeric domain")
        result: list[int] = []
        for trial in range(1, isqrt(value) + 1):
            self.tick("trial_divisor")
            if value % trial == 0:
                result.append(trial)
                if trial * trial != value:
                    result.append(value // trial)
        return sorted(result)

    def case(self, name: str, blocks: tuple[tuple[int, ...], ...], root: int,
             auxiliary: bool = False) -> None:
        self.current = {"scaffold": name, "root": root}
        self.tick("root_case")
        exponents = sum(blocks, ())
        u, n = len(exponents), sum(exponents)
        a, b, rho = affine(exponents)
        determinant = b - a
        positions, position = [], 0
        for exponent in exponents:
            positions.append(position)
            position += exponent
        heights = [n * index // u - pos for index, pos in enumerate(positions)]
        primary_domain = gcd(n, u) == 1 and 0 < n - u < u and determinant > 1
        assert all(height >= 0 for height in heights)
        if not auxiliary:
            assert primary_domain
        record: dict[str, Any] = {
            "name": name, "root": root, "n": n, "u": u,
            "D": determinant, "rho": rho, "heights": heights,
            "auxiliary_outside_primary_strip": auxiliary,
            "integer_candidates": [], "first_congruence_only_examples": [],
        }
        self.report["cases"].append(record)
        first = trace(root, blocks[0])
        if first is None:
            record["baseline"] = "root fails prescribed actual first block"
            self.counts["failed_first_block_baselines"] += 1
            self.save()
            return
        (a1, b1, c1), (a2, b2, c2), (a3, b3, c3) = map(affine, blocks)
        successor = first[-1]
        g = gcd(root, successor)
        p, q = successor // g, root // g
        h, number = q * b2 * b3 - p * a2 * a3, p * q * c2 * c3
        record.update(S=successor, g=g, P=p, Q=q, h=h, N=number)
        assert gcd(p, q) == 1 and gcd(h, 6 * p * q) == 1
        if h <= 0:
            record["baseline"] = "positive-product gate h>0 fails"
            self.counts["h_gate_rejections"] += 1
            self.save()
            return
        if number > N_CAP:
            record["baseline"] = "unresolved: N cap; no expanded run"
            self.counts["skipped_N_cap"] += 1
            self.save()
            return
        record["baseline"] = "eligible algebraic fixed-root input"
        c23 = a3 * c2 + b2 * c3
        threshold = max(p * c3, q * c2, g, c23)
        record.update(C23=c23, P13_threshold=threshold)
        for d in self.divisors(number):
            self.current = {"scaffold": name, "root": root, "d": d}
            self.tick("decoded_divisor")
            e = number // d
            xn, yn = b2 * d + p * a3 * c2, a2 * d + q * b3 * c2
            zn, tn = b3 * e + p * a2 * c3, a3 * e + q * b2 * c3
            first_ok, second_ok = xn % h == 0, zn % h == 0
            if first_ok:
                assert zn % (h // gcd(h, c2)) == 0
                if gcd(h, c2) == 1:
                    assert second_ok
            if second_ok:
                assert xn % (h // gcd(h, c3)) == 0
            if first_ok and not second_ok:
                self.counts["first_integrality_only"] += 1
                if len(record["first_congruence_only_examples"]) < 4:
                    record["first_congruence_only_examples"].append({
                        "d": d, "e": e, "x": xn // h, "y": yn // h,
                        "z": str(Fraction(zn, h)), "t": str(Fraction(tn, h)),
                    })
            if name == "P12-partition" and root == 7 and d == 25:
                assert first_ok and not second_ok
                assert (Fraction(xn, h), Fraction(yn, h), Fraction(zn, h),
                        Fraction(tn, h)) == (139, 157, Fraction(1727, 5), Fraction(973, 5))
                assert trace(139, blocks[1]) == (139, 209, 157)
                self.report["named_controls"]["P12_residual_required"] = True
            if not (first_ok and second_ok):
                continue
            self.counts["integer_endpoint_pairs"] += 1
            x, y, z, t = xn // h, yn // h, zn // h, tn // h
            second, third = trace(x, blocks[1]), trace(z, blocks[2])
            assert second is not None and third is not None
            assert second[-1] == y and third[-1] == t
            sources = first[:-1] + second[:-1] + third[:-1]
            images = first[1:] + second[1:] + third[1:]
            assert len(sources) == u and prod(images) == prod(sources)
            assert successor * y * t == root * x * z
            closed = (successor == x and y == z and t == root)
            passed_depths: list[int] = []
            for depth in range(1, u):
                self.tick("incoming_comparison")
                modulus = 3 ** depth
                root_ok = (determinant * root - rho) % modulus == 0
                class_ok = (d - p * c3) % modulus == 0
                label = rho * pow(determinant, -1, modulus) % modulus
                labels = []
                for exponent in exponents:
                    labels.append(label)
                    label = (3 * label + 1) * pow(1 << exponent, -1, modulus) % modulus
                assert label == labels[0]
                all_incoming = all((state - expected) % modulus == 0
                                   for state, expected in zip(sources, labels))
                assert all_incoming == (root_ok and class_ok)
                if class_ok:
                    assert (e - q * c2) % modulus == 0
                if all_incoming:
                    passed_depths.append(depth)
                    self.counts["all_phase_incoming_passes"] += 1
                    if 2 * modulus >= threshold:
                        assert closed
                        self.counts["P13_antecedent_met_aux" if auxiliary else
                                    "P13_antecedent_met_primary"] += 1
                if all_incoming and not closed:
                    self.counts["nonclosed_incoming_pairs"] += 1
            candidate = {"d": d, "e": e, "endpoints": [x, y, z, t],
                         "incoming_depths": passed_depths, "all_seams_closed": closed,
                         "source_injective": len(set(sources)) == u,
                         "image_injective": len(set(images)) == u,
                         "first_moment_defect": sum(images) - sum(sources)}
            record["integer_candidates"].append(candidate)
            if name == "F7-partition" and root == 11 and d == 65:
                assert (x, y, z, t) == (247, 371, 371, 209)
                assert passed_depths == [1, 2] and not closed
                self.report["named_controls"]["FALC_exact_witness"] = candidate
        self.save()

    def micro(self) -> None:
        values = [x for x in range(1, 26) if x % 2 and x % 3]
        for a in values:
            for b in values:
                self.current = {"micro_a": a, "micro_b": b}
                for d in self.divisors(a * b):
                    e = a * b // d
                    for depth in (1, 2, 3):
                        self.tick("complementary_factor_comparison")
                        modulus = 2 * 3 ** depth
                        if (d - a) % modulus == 0:
                            assert (e - b) % modulus == 0
                            self.counts["micro_congruent_pairs"] += 1
                            if modulus >= max(a, b):
                                assert (d, e) == (a, b)
                                self.counts["micro_threshold_firings"] += 1
                            elif d != a:
                                self.counts["micro_nontrivial_aliases"] += 1
        a, b, d, e, modulus = 7, 1, 1, 7, 6
        assert d * e == a * b and (d - a) % modulus == (e - b) % modulus == 0
        assert modulus == max(a, b) - 1 and d != a
        self.report["named_controls"]["factor_lemma_max_minus_one_fails"] = [a, b, d, e, modulus]
        self.save()


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    resource.setrlimit(resource.RLIMIT_CPU, (10, 10))
    resource.setrlimit(resource.RLIMIT_AS, (256 * 1024 * 1024, 256 * 1024 * 1024))
    replay = Replay(args.output)
    try:
        for name, blocks in SCAFFOLDS:
            for root in ROOTS:
                replay.case(name, blocks, root)
        replay.case("auxiliary-repeated-trivial-cycle", ((2,), (2,), (2,)), 1, True)
        replay.micro()
        assert replay.report["named_controls"].get("P12_residual_required")
        assert replay.report["named_controls"].get("FALC_exact_witness")
        replay.report["status"] = "completed"
        replay.report["stop_reason"] = "All registered fixed inputs and auxiliary lemma cases exhausted"
    except Exception as exc:
        replay.report["status"] = "failed_or_incomplete"
        replay.report["error"] = repr(exc)
        replay.save()
        raise
    replay.save()
    print(json.dumps({"status": replay.report["status"], "visits": replay.visits,
                      "counters": dict(replay.counts)}, indent=2))


if __name__ == "__main__":
    main()
