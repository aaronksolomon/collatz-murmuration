#!/usr/bin/env python3
"""Independent exact TC/TP4 audit and translated mechanical-prefix checks.

No TIGR2 executable code is imported. All local coefficients are rebuilt from
mechanical floors. This file uses only the Python standard library.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import platform
import time
import traceback
from dataclasses import dataclass
from datetime import datetime, timezone
from fractions import Fraction
from math import gcd
from pathlib import Path

N, U = 24727, 15601
X = 1 << 30
PERIOD = 3 << 20
LIMIT = 1_500_000


def sha_json(value: object) -> str:
    raw = json.dumps(value, separators=(",", ":")).encode()
    return hashlib.sha256(raw).hexdigest()


def sha_int(value: int) -> str:
    return hashlib.sha256(value.to_bytes((value.bit_length() + 7) // 8, "big")).hexdigest()


def val2(value: int) -> int:
    if value <= 0:
        raise ValueError("valuation argument must be positive")
    return (value & -value).bit_length() - 1


def ceil_div(a: int, b: int) -> int:
    return -((-a) // b)


@dataclass(frozen=True)
class Corridor:
    p: int
    q: int
    P: int
    Q: int
    constants: tuple[int, ...]
    a_first: int
    a_next: int
    a_pre: int

    def first(self, r: int) -> int:
        return 3 + self.a_first - val2(9 * r + 5)

    def next_height(self, r: int) -> int:
        return 3 + self.a_next - val2(9 * r + 5)

    def advance(self, r: int) -> int | None:
        """Exact TC outer interval, with simultaneous first/last supports."""
        if r <= 0 or r % 4 != 3 or r % 3 == 0:
            return None
        f = self.first(r)
        if f not in (0, 1):
            return None
        lo_k, hi_k = (1, 1) if f == 0 else (2, len(self.constants))
        low = self.P * r + self.constants[hi_k - 1]
        high = self.P * r + self.constants[lo_k - 1]
        s = ceil_div(low, self.Q)
        s += (3 - s) % 4
        if self.Q * s > high:
            return None
        hs = [h for h in (0, 1)
              if ((1 << (1 + self.a_pre + h)) * s) % 9 in (4, 7)]
        if len(hs) > 1:
            raise AssertionError("predecessor supports were not unique")
        if not hs or self.next_height(s) not in (0, 1):
            return None
        if hs[0] == 1:
            lo_k = max(lo_k, len(self.constants))
        else:
            hi_k = min(hi_k, len(self.constants) - 1)
        if lo_k > hi_k:
            return None
        demand = self.Q * s - self.P * r
        return s if self.constants[hi_k - 1] <= demand <= self.constants[lo_k - 1] else None


def build() -> tuple[list[int], list[int], list[int], list[Corridor]]:
    m = [j * N // U for j in range(44)]
    a = [m[j + 1] - m[j] - 1 for j in range(43)]
    rises = [next(t for t in (8 * j + 1, 8 * j + 2) if a[t] == 1)
             for j in range(6)]
    corridors = []
    for p, q in zip(rises, rises[1:]):
        cs = []
        for K in range(1, q - p):
            c = sum((1 << (m[i] - m[p])) * 3 ** (q - 1 - i)
                    * (1 if p < i <= p + K else 2) for i in range(p, q))
            cs.append(c)
        item = Corridor(p, q, 2 * 3 ** (q - p), 1 << (m[q] - m[p] + 1),
                        tuple(cs), a[p + 1], a[q + 1], a[q - 1])
        if not all(cs[k] > cs[k + 1] for k in range(len(cs) - 1)):
            raise AssertionError("nonmonotone exact constants")
        if not cs[1] - cs[-1] < 2 * item.Q:
            raise AssertionError("endpoint uniqueness bound failed")
        corridors.append(item)
    return m, a, rises, corridors


def fractional_endpoint(r: int, K: int, c: Corridor, a: list[int]) -> Fraction:
    state = Fraction(r)
    for i in range(c.p, c.q):
        source = Fraction(1, 2) if c.p < i <= c.p + K else Fraction(1)
        state = (3 * state + source) / (1 << (1 + a[i]))
    return state


def reference_advance(r: int, c: Corridor, a: list[int]) -> int | None:
    """Separate direct Fraction/local-profile oracle, not the integer formula."""
    if r <= 0 or r % 4 != 3 or r % 3 == 0:
        return None
    f = 3 + c.a_first - val2(9 * r + 5)
    ks = [K for K in range(1, c.q - c.p) if int(K >= 2) == f]
    if not ks:
        return None
    endpoints = {K: fractional_endpoint(r, K, c, a) for K in ks}
    lower, upper = min(endpoints.values()), max(endpoints.values())
    accepted = []
    for s in range(ceil_div(lower.numerator, lower.denominator), upper.numerator // upper.denominator + 1):
        if s <= 0 or s % 4 != 3:
            continue
        f_next = 3 + c.a_next - val2(9 * s + 5)
        if f_next not in (0, 1):
            continue
        permitted = []
        for K, end in endpoints.items():
            height = int(K == c.q - c.p - 1)
            exponent = 1 + c.a_pre + height
            predecessor = Fraction((1 << exponent) * s - 1, 3)
            if (predecessor.denominator == 1 and predecessor > 0
                    and predecessor.numerator % 2 == 1 and predecessor.numerator % 3 != 0):
                permitted.append(end)
        if permitted and min(permitted) <= s <= max(permitted):
            accepted.append(s)
    if len(accepted) > 1:
        raise AssertionError("multiple accepted reference endpoints")
    return accepted[0] if accepted else None


def numerator(n: int, u: int, intercept: int = 0) -> int:
    if not 0 <= intercept < u:
        raise ValueError("intercept outside phase grid")
    acc, p3 = 0, 3 ** (u - 1)
    for j in range(u):
        acc += p3 << ((j * n + intercept) // u)
        p3 //= 3
    return acc


def main(out: Path) -> None:
    start = time.monotonic()
    output: dict[str, object] = {
        "status": "running", "started_utc": datetime.now(timezone.utc).isoformat(),
        "python": platform.python_version(),
        "code_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "root_ceiling": X, "transition_limit": LIMIT,
    }
    out.parent.mkdir(parents=True, exist_ok=True)
    checkpoint = out.with_suffix(".jsonl")
    checkpoint.write_text("")

    def record(phase: str, **kwargs: object) -> None:
        with checkpoint.open("a") as f:
            f.write(json.dumps({"phase": phase, **kwargs}, separators=(",", ":")) + "\n")

    visits = 0
    try:
        m, a, rises, corridors = build()
        output["mechanical_floors"] = m
        output["mechanical_increments"] = a
        output["rise_positions"] = rises
        output["coefficient_tables"] = [c.__dict__ for c in corridors]
        direct_cases = 0
        for c in corridors:
            for K in range(1, c.q - c.p):
                for r in (1, 7, 23, 415):
                    assert fractional_endpoint(r, K, c, a) == Fraction(c.P * r + c.constants[K - 1], c.Q)
                    direct_cases += 1
        shift = 3 ** rises[1] * PERIOD // (1 << m[rises[1]])
        assert 3 ** rises[1] * PERIOD == shift * (1 << m[rises[1]])
        assert shift % 288 == 0
        passed = []
        first_inputs = 0
        samples = 0
        for x in range(7, PERIOD, 8):
            if x % 3 == 0:
                continue
            first_inputs += 1
            r = (3 * x + 1) // 2
            y = corridors[0].advance(r)
            visits += 1
            if first_inputs % 263 == 0 and samples < 1000:
                assert reference_advance(r, corridors[0], a) == y
                translated = corridors[0].advance((3 * (x + PERIOD) + 1) // 2)
                assert translated == (None if y is None else y + shift)
                samples += 1
            if y is not None:
                passed.append((x, y))
        assert first_inputs == 262144
        assert len(passed) == 2952
        record("first_period", period=PERIOD, shift=shift, inputs=first_inputs,
               survivors=len(passed), sha256=sha_json(passed))
        counts = [0] * 5
        late: list[dict[str, object]] = []
        for x0, y0 in passed:
            for k in range((X - x0) // PERIOD + 1):
                x = x0 + k * PERIOD
                state = y0 + k * shift
                counts[0] += 1
                trace = [(3 * x + 1) // 2, state]
                for stage in range(1, 5):
                    visits += 1
                    if visits > LIMIT:
                        raise RuntimeError("registered transition cap exceeded")
                    nxt = corridors[stage].advance(state)
                    if nxt is None:
                        if stage == 4:
                            late.append({"root": x, "rise_states": trace, "rejected_at": 5})
                        break
                    state = nxt
                    trace.append(state)
                    counts[stage] += 1
                else:
                    late.append({"root": x, "rise_states": trace, "survived": True})
        output["first_period"] = {"period": PERIOD, "endpoint_shift": shift,
                                  "inputs": first_inputs, "survivors": len(passed), "sha256": sha_json(passed)}
        output["stage_counts"] = counts
        output["last_stage_inputs"] = sorted(late, key=lambda v: v["root"])
        record("bounded_root_cover", counts=counts, visits=visits, final_inputs=output["last_stage_inputs"])
        assert counts == [1007616, 10848, 214, 5, 0]
        # Additional independent direct checks on the actual last-stage inputs.
        for item in late:
            trace = item["rise_states"]
            for j, c in enumerate(corridors):
                expected = trace[j + 1] if j + 1 < len(trace) else None
                assert reference_advance(trace[j], c, a) == expected
                samples += 1
        assert samples <= 2000
        output["direct_profile_identities"] = direct_cases
        output["fraction_reference_cases"] = samples

        # Exact admissible (slope, phase) domain for the entire 43-step word.
        pairs = [(i, j) for i in range(44) for j in range(i + 1, 44)]
        low = max(Fraction(m[j] - m[i] - 1, j - i) for i, j in pairs)
        high = min(Fraction(m[j] - m[i] + 1, j - i) for i, j in pairs)
        low_pairs = [[i, j] for i, j in pairs if Fraction(m[j] - m[i] - 1, j - i) == low]
        high_pairs = [[i, j] for i, j in pairs if Fraction(m[j] - m[i] + 1, j - i) == high]
        phase_lo = max(m[j] * U - j * N for j in range(44))
        phase_hi = min((m[j] + 1) * U - j * N for j in range(44))
        assert 0 <= phase_lo < phase_hi <= U
        assert (1 << 84) < 3 ** 53
        assert Fraction(65) - 41 * Fraction(N, U) < Fraction(1, 53)
        D = (1 << N) - 3 ** U
        rho0 = numerator(N, U)
        rhomax = numerator(N, U, phase_hi - 1)
        assert gcd(N, U) == 1 and D > 1 and U * D <= 3 ** U
        assert rho0 // D == 206178386
        bases = [b for b in range(8) if (rhomax << b) < (X + 1) * D]
        output["phase_domain"] = {
            "pair_comparisons": len(pairs), "slope_lower_open": str(low), "slope_upper_open": str(high),
            "lower_active_pairs": low_pairs, "upper_active_pairs": high_pairs,
            "row_phase_numerators": [phase_lo, phase_hi - 1], "row_mechanical_positions": phase_hi - phase_lo,
        }
        output["row_control"] = {
            "n": N, "u": U, "D_bits": D.bit_length(), "D_sha256": sha_int(D),
            "mechanical_rho_sha256": sha_int(rho0), "maximum_phase_rho_sha256": sha_int(rhomax),
            "mechanical_root_floor": rho0 // D, "matching_phase_root_floor_max": rhomax // D,
            "allowed_uniform_base_heights": bases,
            "base_two_bound_floor": (4 * rhomax) // D,
            "base_three_bound_floor": (8 * rhomax) // D,
            "sg3_delta_bound": True,
        }
        record("phase_and_row", phase_domain=output["phase_domain"], row=output["row_control"])
        rows = 0
        local_checks = 0
        for u in range(2, 15):
            for z in range(1, u):
                n = u + z
                d = (1 << n) - 3 ** u
                if gcd(n, u) != 1 or d <= 1 or rows >= 50:
                    continue
                rows += 1
                values = [Fraction(numerator(n, u, (s * n) % u), d) for s in range(u)]
                for s, value in enumerate(values):
                    inc = (s + 1) * n // u - s * n // u
                    assert (1 << inc) * values[(s + 1) % u] - 3 * value == 1
                    assert value < 2 * values[0]
                    residue = s * n % u
                    # Exact powered check of K_s < 2^(residue/u) (1+delta) K_0.
                    left = (value.numerator * values[0].denominator * 3 ** u) ** u
                    right = (values[0].numerator * value.denominator * (1 << n)) ** u * (1 << residue)
                    assert left < right
                    local_checks += 1
        output["small_row_checks"] = {"rows": rows, "cyclic_phase_checks": local_checks}
        output["transition_checks"] = visits
        output["status"] = "passed"
        record("completed", transition_checks=visits, small_rows=rows, cyclic_phase_checks=local_checks)
    except Exception as exc:
        output["status"] = "failed"
        output["transition_checks"] = visits
        output["error"] = repr(exc)
        output["traceback"] = traceback.format_exc()
        raise
    finally:
        output["finished_utc"] = datetime.now(timezone.utc).isoformat()
        output["elapsed_seconds"] = round(time.monotonic() - start, 6)
        out.write_text(json.dumps(output, indent=2) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    main(args.out)
