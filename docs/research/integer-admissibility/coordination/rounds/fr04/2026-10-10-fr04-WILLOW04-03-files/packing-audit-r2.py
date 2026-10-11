"""Bounded exact-constant audit of WILLOW04 Entry 6, prerecord 2.

This audits six residue cases and nineteen fixed comparisons. It does not
generate the proposed chain collection or test any common integer connector.
All output paths are exclusive-create; prior evidence is never overwritten.
"""

from __future__ import annotations

import json
import sys
from fractions import Fraction
from pathlib import Path
from typing import Any


def encode(value: Any) -> Any:
    if isinstance(value, Fraction):
        return {"numerator": value.numerator, "denominator": value.denominator}
    if isinstance(value, dict):
        return {str(key): encode(item) for key, item in value.items()}
    if isinstance(value, (tuple, list)):
        return [encode(item) for item in value]
    return value


def main() -> int:
    paths = [Path("packing-audit-r2.json"), Path("packing-audit-r2.stdout.jsonl")]
    if any(path.exists() for path in paths):
        raise FileExistsError("Packing audit evidence already exists; preserve it.")

    records: list[dict[str, Any]] = []
    status = "failed"
    failure: str | None = None
    with paths[1].open("x", encoding="utf-8") as stream:

        def emit(record: dict[str, Any]) -> None:
            line = json.dumps(encode(record), sort_keys=True)
            print(line, flush=True)
            stream.write(line + "\n")
            stream.flush()

        def check(name: str, condition: bool, **data: Any) -> None:
            record = {"name": name, "passed": bool(condition), **data}
            records.append(record)
            emit(record)
            if not condition:
                raise ArithmeticError(name)

        emit({"event": "start", "python": sys.version.split()[0],
              "scope": "six mod-9 rows and nineteen fixed comparisons"})
        try:
            n, u, z = 217976794617, 137528045312, 80448749305
            table = [(1, 2, 1), (4, 2, 2), (7, 4, 1),
                     (2, 3, 2), (5, 3, 1), (8, 5, 1)]
            for residue, expected_e, expected_v in table:
                y = residue if residue % 2 else residue + 9
                allowed = (2, 4, 6) if y % 3 == 1 else (3, 5, 7)
                chosen = next(e for e in allowed
                              if ((2**e * y - 1) // 3) % 3)
                v = (2**chosen * y - 1) // 3
                potential = 4 + int(y % 3 == 2) - int(v % 3 == 2)
                check(f"greedy_residue_{residue}",
                      chosen == expected_e and v % 3 == expected_v
                      and 2**chosen * y - 1 == 3 * v
                      and v % 2 == 1 and chosen <= potential,
                      residue=residue, exponent=chosen,
                      predecessor_mod3=v % 3, potential_upper=potential)

            lower, upper, stride = 666, u - 101, 300
            size = upper - lower + 1
            count_ceiling = (size + stride - 1) // stride
            eta = Fraction(8, 9) ** 11
            kappa = 9 * (1 - eta)
            mass_lower = Fraction(13 * (u - 766), 156000)
            threshold = Fraction(145893750, 17)
            clock_upper = 35 + Fraction(3, 16) + Fraction(18 * count_ceiling, 128)
            b_star = Fraction(21218888209, 10)

            check("row_identity", n == u + z, n=n, u=u, z=z)
            check("incoming_floor", 54*z // u == 31, value=54*z // u)
            check("stride_floor", stride*z // u == 175, value=stride*z // u)
            check("first_oldest_phase_U", 612*z // u == 357, value=612*z // u)
            check("head_endpoint_U", 35*z // u == 20, value=35*z // u)
            check("chain_count_ceiling", size == u - 766 and count_ceiling == 458426816,
                  source_count=size, chain_count_ceiling=count_ceiling)
            check("chain_geometric_mass", kappa > Fraction(13, 2),
                  kappa=kappa, lhs=18*8**11, rhs=5*9**11)
            check("designated_mass_above_F", mass_lower > threshold,
                  lower=mass_lower, threshold=threshold,
                  cleared_difference=13*17*(u-766)-145893750*156000)
            check("interchain_gap_excess", 175 + 43 - 217 >= 1, lower=175+43-217)
            check("head_gap_excess", 357 - 20 + 4 - 139 >= 0,
                  lower=357-20+4-139)
            check("interchain_gap_length", stride - 54 - 22 == 224,
                  value=stride-54-22)
            check("minimum_tail_length", u - (upper + 22) == 79,
                  value=u-(upper+22))
            check("full_clock_upper_exact", clock_upper == 64466306 + Fraction(3, 16),
                  value=clock_upper)
            check("full_clock_upper_rounded", clock_upper < 65000000,
                  exact_upper=clock_upper, rounded_upper=65000000)
            check("required_clock_lower", 3*b_star*Fraction(64, 65) > 6000000000,
                  lower_from_imported_delta_bound=3*b_star*Fraction(64, 65),
                  declared_lower=6000000000)
            check("clock_ratio", Fraction(65000000, 6000000000) == Fraction(13, 1200),
                  ratio=Fraction(13, 1200))
            check("induced_root_floor_failure", Fraction(13, 1200)*2**72 < 2**66,
                  strict_root_upper=Fraction(13, 1200)*2**72,
                  comparison=2**66)

            def valuation2(value: int) -> int:
                return (value & -value).bit_length() - 1

            y35 = 3623
            e35 = valuation2(3*y35 + 1)
            y36 = (3*y35 + 1) // 2**e35
            e36 = valuation2(3*y36 + 1)
            y37 = (3*y36 + 1) // 2**e36
            e37 = valuation2(3*y37 + 1)
            check("actual_three_letter_prefix", (e35, e36, e37) == (1, 1, 2),
                  exponents=(e35, e36, e37), representative=y35,
                  family_modulus=8192)
            wrong_value = (3*y37 + 1) // 2
            check("wrong_formal_edge_is_even", wrong_value % 2 == 0,
                  edge_phase=37, formal_exponent=1, actual_exponent=e37,
                  representative_even_value=wrong_value)
            if len(records) != 25:
                raise ArithmeticError("Unexpected check count")
            status = "passed"
        except Exception as error:
            failure = f"{type(error).__name__}: {error}"
            emit({"event": "failure", "message": failure})
        finally:
            result = {"status": status, "check_count": len(records),
                      "residue_case_count": 6, "fixed_comparison_count": 19,
                      "python": sys.version.split()[0], "failure": failure,
                      "records": records,
                      "limits": {"whole_chain_collection_generated": False,
                                 "integer_connectors_tested": False,
                                 "orbit_or_root_search": False}}
            with paths[0].open("x", encoding="utf-8") as summary:
                json.dump(encode(result), summary, indent=2, sort_keys=True)
                summary.write("\n")
            emit({"event": "finish", "status": status, "check_count": len(records)})
    return 0 if status == "passed" else 1


if __name__ == "__main__":
    raise SystemExit(main())
