"""Fixed CR10 gate audit; exact finite domain is registered in run.md."""

from __future__ import annotations

import hashlib
import itertools
import json
import math
import sys
from fractions import Fraction
from pathlib import Path


def subsets(weights: list[int]) -> list[tuple[int, tuple[int, ...]]]:
    return [(sum(w * bit for w, bit in zip(weights, bits)), bits)
            for bits in itertools.product((0, 1), repeat=len(weights))]


def valuation3(value: int) -> int:
    power = 0
    while value % 3 == 0:
        value //= 3
        power += 1
    return power


def decode(target: int, weights: list[int]) -> tuple[int, ...] | None:
    """Decode distinct ternary valuations, including gaps and final remainder."""
    if target < 0:
        return None
    bits = [0] * len(weights)
    for index in sorted(range(len(weights)), key=lambda i: valuation3(weights[i])):
        weight = weights[index]
        divisor = 3 ** valuation3(weight)
        if target % divisor:
            return None
        digit = (target // divisor) % 3
        unit = (weight // divisor) % 3
        if digit == unit:
            bits[index] = 1
            target -= weight
        elif digit:
            return None
    return tuple(bits) if target == 0 else None


def check(condition: bool, message: str) -> None:
    if not condition:
        raise ArithmeticError(message)


def main(output: Path) -> None:
    count = 0
    with output.open("w") as stream:
        def emit(record: dict) -> None:
            stream.write(json.dumps(record) + "\n")
            stream.flush()
            print(json.dumps(record), flush=True)

        emit({"event": "start", "source_sha256": hashlib.sha256(
            Path(__file__).read_bytes()).hexdigest(), "python": sys.version})
        # Abstract arithmetic controls, deliberately not claims of legal parents.
        cases = 0
        successes = 0
        sharp = None
        for G, H in ((8, 9), (16, 27), (32, 81)):
            D = 7 * G * H + 1
            J = min(G, H) - 1
            fine = [G * H, 6 * G * H, 36 * G * H]
            for left_size, right_size in ((1, 1), (2, 1), (1, 2), (2, 2)):
                left = [H * 2**i for i in range(left_size)]
                right = [G * 3**i for i in range(right_size)]
                for base in (0, 1, D, G * H - 1):
                    cases += 1
                    brute = []
                    gated = []
                    for lp, lb in subsets(left):
                        for rq, rb in subsets(right):
                            da = ((base + lp) * pow(D, -1, G)) % G
                            db = ((base + rq) * pow(D, -1, H)) % H
                            if da == db and 1 <= da <= J:
                                fb = decode(da * D - base - lp - rq, fine)
                                if fb is not None:
                                    gated.append((da, lb, rb, fb))
                            for fs, fb in subsets(fine):
                                count += 1
                                mass = base + lp + rq + fs
                                if mass % D == 0 and 1 <= mass // D <= J:
                                    brute.append((mass // D, lb, rb, fb))
                    check(sorted(brute) == sorted(gated), "gate/exhaustion mismatch")
                    check(len(brute) <= min(2**left_size, 2**right_size),
                          "injective boundary bound")
                    successes += len(brute)
                    if len(brute) == 2 and sharp is None:
                        sharp = {"G": G, "H": H, "D": D, "J": J,
                                 "base": base, "left": left, "right": right,
                                 "fine": fine, "solutions": brute}
        # Decoder must reject gaps/final residual, including targets above width.
        decoder_cases = 0
        for weights in ([2, 12, 72], [4, 54, 324], [8, 18, 162]):
            truth = {value: bits for value, bits in subsets(list(weights))}
            for target in range(-1, sum(weights) + 10):
                count += 1
                decoder_cases += 1
                check(decode(target, list(weights)) == truth.get(target),
                      "ternary decode/exhaustion mismatch")
        emit({"event": "gate_complete", "cases": cases,
              "decoder_cases": decoder_cases, "neutral_vertices": successes,
              "two_vertex_fixture": sharp, "count": count})
        # FP/R1's specified head alone, not a sampled local-lemma construction.
        for n, u in ((13, 8), (27, 17), (46, 29), (214, 135), (382, 241)):
            count += 1
            D = 2**n - 3**u
            check(D > 1 and math.gcd(n, u) == 1, "registered row domain")
            m = [n * t // u for t in range(u)]
            a = [(n-u)*(t+1)//u - (n-u)*t//u for t in range(u)]
            rho0 = sum(2**m[t] * 3**(u-1-t) for t in range(u))
            M = Fraction(rho0, D)
            candidates = [t for t in range(2, u)
                          if a[t-1] == 1 and 2**(m[t]-1) > M]
            if not candidates:
                emit({"event": "prefix", "n": n, "u": u,
                      "status": "head_not_available", "count": count})
                continue
            t0 = candidates[0]
            j0 = m[t0] - 1
            positions = set(m)
            prefix = ''.join('1' if i in positions else '0' for i in range(j0))
            odd_positions = [i for i, bit in enumerate(prefix) if bit == '1']
            v = len(odd_positions)
            numerator = sum(2**i * 3**(v-1-k)
                            for k, i in enumerate(odd_positions))
            modulus = 2**j0
            residue = (-numerator * pow(3**v, -1, modulus)) % modulus
            x = residue if 0 < residue <= M else None
            record = {"event": "prefix", "n": n, "u": u, "t0": t0,
                      "j0": j0, "M_num": M.numerator, "M_den": M.denominator,
                      "residue": residue, "integer_candidate": x, "count": count}
            if x is not None:
                y = x
                actual = ''
                for _ in range(j0):
                    count += 1
                    actual += str(y % 2)
                    y = (3*y+1)//2 if y % 2 else y//2
                check(actual == prefix, "prefix residue is not realized")
                # At j0 FP sets the first displaced one; mechanical has zero.
                record['next_bit'] = y % 2
                record['first_displaced_one_passes'] = y % 2 == 1
                record['status'] = 'candidate_present'
            else:
                record['status'] = 'empty_integer_window'
            emit(record)
        check(count < 100000, "registered work cap")
        emit({"event": "complete", "count": count, "status": "passed",
              "scope": "Fixed algebra and prefix controls; no asymptotic FP realization."})


if __name__ == "__main__":
    main(Path(sys.argv[1]))
