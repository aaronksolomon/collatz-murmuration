"""Preregistered exact MC300 strip counts and short rational certificates.

No roots, source integers, calendars, or trajectories are enumerated.
The direct summations are restricted to the twenty listed helper examples.
"""

from __future__ import annotations

import json
import math
import sys
from fractions import Fraction
from pathlib import Path
from typing import Any


def portable(value: Any) -> Any:
    if isinstance(value, Fraction):
        return {"numerator": str(value.numerator), "denominator": str(value.denominator)}
    if isinstance(value, int) and abs(value) >= 2**53:
        return str(value)
    if isinstance(value, dict):
        return {key: portable(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [portable(item) for item in value]
    return value


def main() -> int:
    paths = {name: Path(name) for name in (
        "clock-strip-audit.json", "clock-strip-audit.stdout.jsonl",
        "clock-strip-certificate.json")}
    if any(path.exists() for path in paths.values()):
        raise FileExistsError("Preserve existing clock-strip evidence")
    records: list[dict[str, Any]] = []
    certificates: list[dict[str, Any]] = []
    large_steps = 0
    direct_summands = 0
    status, error_text = "failed", None

    with paths["clock-strip-audit.stdout.jsonl"].open("x", encoding="utf-8") as stream:

        def emit(record: dict[str, Any]) -> None:
            line = json.dumps(portable(record), sort_keys=True)
            print(line, flush=True)
            stream.write(line + "\n")
            stream.flush()

        def check(name: str, condition: bool, **data: Any) -> None:
            record = {"name": name, "passed": bool(condition), **data}
            records.append(record)
            emit(record)
            if not condition:
                raise ArithmeticError(name)

        def step() -> None:
            nonlocal large_steps
            large_steps += 1
            if large_steps > 4000:
                raise RuntimeError("Preregistered Euclidean step budget exceeded")

        def floor_sum(n: int, m: int, a: int, b: int,
                      trace: list[dict[str, Any]] | None = None) -> int:
            if n < 0 or m <= 0:
                raise ValueError("Need n>=0 and m>0")
            total = 0
            while True:
                if trace is not None:
                    step()
                before = [n, m, a, b]
                qa, a = divmod(a, m)
                qb, b = divmod(b, m)
                added = qa*n*(n-1)//2 + qb*n
                total += added
                y = a*n + b
                record = {"input": before, "quotients": [qa, qb],
                          "normalized": [a, b], "added": added,
                          "total": total, "y": y}
                if y < m:
                    record["terminal"] = True
                    if trace is not None:
                        trace.append(record)
                    return total
                next_state = [y//m, a, m, y % m]
                record["next"] = next_state
                if trace is not None:
                    trace.append(record)
                n, m, a, b = next_state

        def first_convergent(num: int, den: int, lower: int) -> dict[str, Any]:
            p0, p1, q0, q1 = 0, 1, 1, 0
            sequence: list[dict[str, Any]] = []
            numerator, denominator = num, den
            while denominator:
                step()
                quotient, remainder = divmod(numerator, denominator)
                p0, p1 = p1, quotient*p1+p0
                q0, q1 = q1, quotient*q1+q0
                sequence.append({"partial_quotient": quotient, "p": p1, "q": q1})
                if q1 >= lower:
                    return {"p": p1, "q": q1, "sequence": sequence}
                numerator, denominator = denominator, remainder
            raise ArithmeticError("No convergent reached the preregistered lower denominator")

        emit({"event": "start", "python": sys.version.split()[0],
              "scope": "MC300: two fixed strip counts, two fixed rational certificates"})
        try:
            examples = [
                (0, 7, 3, -5), (1, 1, 37, -9), (1, 19, 31, -65),
                (2, 7, 3, 0), (3, 5, 2, 1), (4, 7, 3, 1),
                (11, 13, 0, 9), (17, 9, -5, -17), (31, 16, 47, -43),
                (41, 65537, 1048579, 65535), (27, 23, -29, 73),
                (29, 2, 5, -101)]
            for index, (n, m, a, b) in enumerate(examples):
                direct_summands += n
                direct = sum((a*j+b)//m for j in range(n))
                actual = floor_sum(n, m, a, b)
                check(f"floor_sum_example_{index}", actual == direct,
                      arguments=[n, m, a, b], direct=direct, euclidean=actual)

            strip_examples = [
                (11, 16, 4, -5, 1), (17, 32, 20, -99, 2),
                (19, 64, 12, 3, 4), (23, 128, 24, -301, 8),
                (29, 16, 1, 0, 4), (31, 32, 7, 19, 16),
                (37, 64, 65, -101, 2), (41, 128, 256, 127, 1)]
            for index, (n, d, a, b, h) in enumerate(strip_examples):
                direct_summands += n
                direct = sum((a*j+b) % d > d-h for j in range(n))
                actual = floor_sum(n, d, a, b+h-1)-floor_sum(n, d, a, b)
                check(f"strict_strip_example_{index}", actual == direct,
                      arguments=[n, d, a, b, h], direct=direct, euclidean=actual)
            if direct_summands >= 2000:
                raise RuntimeError("Direct-summand budget exceeded")

            source_modulus = 2**35
            ratio_numerator = 3**300
            lower_k, upper_k = 2**43+1, 2**45
            size = upper_k-lower_k+1
            coefficient = source_modulus*ratio_numerator
            result_rows: list[dict[str, Any]] = []
            for exponent in (475, 476):
                power = 2**exponent
                denominator = source_modulus*power
                offset = 5*(power-ratio_numerator)
                intercept = coefficient*lower_k+offset
                strip_width = denominator//2**22
                traces: list[list[dict[str, Any]]] = [[], []]
                upper_sum = floor_sum(size, denominator, coefficient,
                                      intercept+strip_width-1, traces[0])
                lower_sum = floor_sum(size, denominator, coefficient, intercept, traces[1])
                count = upper_sum-lower_sum
                check(f"strip_count_range_{exponent}", 0 <= count <= size, count=count)

                approx = first_convergent(ratio_numerator, power, 2**27)
                p, q = approx["p"], approx["q"]
                residual = abs(ratio_numerator*q-power*p)
                approx_ok = (math.gcd(p, q) == 1 and 2**27 <= q <= 2**40
                             and residual*q < power)
                blocks = (size+q-1)//q
                hits = q//2**22+3
                block_upper = blocks*hits
                row = {"exponent": exponent, "strip_count": count,
                       "p": p, "q": q, "approximation_verified": approx_ok,
                       "block_count": blocks, "hits_per_block_upper": hits,
                       "translated_grid_upper": block_upper,
                       "universal_strip_upper": 7143427}
                result_rows.append(row)
                certificates.append({**row, "source_modulus": source_modulus,
                                     "ratio_numerator": ratio_numerator,
                                     "ratio_denominator": power,
                                     "lower_k": lower_k, "upper_k": upper_k,
                                     "interval_size": size,
                                     "floor_sums": {"upper": upper_sum, "lower": lower_sum,
                                                    "upper_trace": traces[0], "lower_trace": traces[1]},
                                     "coefficient": coefficient, "offset": offset,
                                     "intercept": intercept, "strip_width": strip_width,
                                     "approximation": {**approx, "residual": residual,
                                                       "residual_times_q": residual*q}})
                # A nonfiring approximation is recorded, not replaced or tuned.
                emit({"event": "ratio_complete", **row})
                if approx_ok:
                    check(f"grid_bound_{exponent}", count <= block_upper < 7143427,
                          count=count, grid_upper=block_upper)

            total = sum(row["strip_count"] for row in result_rows)
            all_approx = all(row["approximation_verified"] for row in result_rows)
            exact_n_upper = 2**27+total
            exact_mass_upper = Fraction(7*exact_n_upper, 128)
            coarse_n_upper = 2**27+2*7143427
            coarse_mass_upper = Fraction(7*coarse_n_upper, 128)
            threshold = Fraction(145893750, 17)
            kappa = 9*(1-Fraction(8, 9)**11)
            check("geometric_factor_upper", kappa < 7, kappa=kappa)
            check("universal_calendar_constant", coarse_n_upper == 148504582,
                  value=coarse_n_upper)
            check("universal_mass_constant", coarse_mass_upper == Fraction(519766037, 64),
                  value=coarse_mass_upper)
            check("universal_mass_margin", threshold-coarse_mass_upper == Fraction(501177371, 1088),
                  value=threshold-coarse_mass_upper)
            conclusions = {"strip_counts": result_rows, "strip_sum": total,
                           "exact_calendar_upper": exact_n_upper,
                           "exact_mass_upper": exact_mass_upper,
                           "exact_below_F": exact_mass_upper < threshold,
                           "approximation_route_verified": all_approx,
                           "coarse_calendar_upper": coarse_n_upper,
                           "coarse_mass_upper": coarse_mass_upper,
                           "coarse_below_F": all_approx and coarse_mass_upper < threshold}
            emit({"event": "conclusion", **conclusions})
            status = "passed"
        except Exception as error:
            error_text = f"{type(error).__name__}: {error}"
            emit({"event": "failure", "message": error_text})
        finally:
            summary = {"status": status, "error": error_text,
                       "python": sys.version.split()[0], "checks": records,
                       "large_euclidean_steps": large_steps,
                       "direct_summands": direct_summands,
                       "conclusions": locals().get("conclusions"),
                       "scope": "fixed nonwrapping consecutive stride300, h7, (1,2)^11, first root octave"}
            with paths["clock-strip-audit.json"].open("x", encoding="utf-8") as out:
                json.dump(portable(summary), out, indent=2, sort_keys=True)
                out.write("\n")
            with paths["clock-strip-certificate.json"].open("x", encoding="utf-8") as out:
                json.dump(portable({"status": status, "certificates": certificates}),
                          out, indent=2, sort_keys=True)
                out.write("\n")
            emit({"event": "finish", "status": status, "large_euclidean_steps": large_steps,
                  "direct_summands": direct_summands})
    return 0 if status == "passed" else 1


if __name__ == "__main__":
    raise SystemExit(main())
