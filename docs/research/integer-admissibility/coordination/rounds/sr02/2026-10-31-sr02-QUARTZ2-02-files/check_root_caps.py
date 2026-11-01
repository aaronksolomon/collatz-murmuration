#!/usr/bin/env python3
"""Fixed-domain SR02 scalar cap checker; DRAFT, not yet executed.

Execution requires the parent's published preregistration and explicit release.
This program has no native-word, root, orbit, or residue-candidate enumeration.
Its entire mathematical domain is the full pair (10456, 6597) and the ten
proper pairs (485 + 1054*i, 306 + 665*i), 0 <= i <= 9.

All arithmetic is integer or fractions.Fraction arithmetic.  In particular,
f_j = floor(j*log_2(3)) = bit_length(3**j) - 1, and
F_(a+1) = 3*F_a + 2**f_a, with F_0 = 0.  No floating logarithms are used.

The reviewed local-capacity premise is Delta = (F_A-rho)/3**A > L, where
L = ceil((N-44)/23)/12 on a proper first-hit block.  The full first-hit case
also uses SRNP-R5 and the reviewed component/level refinement, giving
L = 303/8.  Thus U = F_A - 3**A*L is a STRICT upper bound on rho.

For the SAME cycle, let the first block have (N,A), numerator P, and endpoint
y=m+d.  Its returning block has (M,B), numerator S.  With
D=2**(N+M)-3**(A+B), D_P=2**N-3**A, the exact identities are

    D*m = 3**B*P + 2**N*S,
    D*y = 3**A*S + 2**M*P,
    P = D_P*m + 2**N*d = D_P*y + 3**A*d.

Replacing P,S by their strict upper bounds and using d>=4 gives exactly the
four component bounds requested by the parent.  There is no intermediate
rounding of U, and no unweighted addition of differently normalized defects.

SRNP-R1/R2/R8 also supply m,c <= 960407, y <= 961387, 4 <= y-m <= 980,
and m,y,c == 7 or 11 (mod 12).  The assertion for y is licensed because the
actual returning block is itself first-hit, hence starts 11, and every cycle
state is prime to three.  Canonical orientation is c=y for i<=4 and c=m for
i>=5.  The full first-hit case has c=m.  Scalar upper envelopes do not certify
joint native attainment.  The i=0 branch is already excluded by SRNP-R4 and
is retained only as a diagnostic row; all proper targets have m>=68059.

Compact certificates hash each large exact integer or reduced Fraction.
Canonical hash inputs are ASCII decimal integer plus LF, or reduced
"numerator/denominator" plus LF.  Every strict rational cap K is checked by
the exact bracket K*den < num <= (K+1)*den.  Full-reference baseline F_u/D
is NONSTRICT and uses K*den <= num < (K+1)*den instead.

Registered final filename: check_root_caps.py.  Registered invocation:
    timeout 30s python -u check_root_caps.py > run.log 2>&1
It reads the hash-pinned inputs.json in the working directory, writes a new
receipt.json, and prints the readable table.  Internal limits are 512 MiB
of address space and a 30-second alarm.  It refuses to overwrite evidence.
Importing it does not run the calculation.  No execution by this preparer.
"""

from __future__ import annotations

import hashlib
import json
import resource
import signal
import sys
from fractions import Fraction
from pathlib import Path
from typing import Any


FULL_N = 10456
FULL_A = 6597
OLD_M_C_CAP = 960407
OLD_Y_CAP = 961387
PROPER_MINIMUM = 68059
MIN_GAP = 4
MAX_GAP = 980
NATIVE_RESIDUES = (7, 11)
RESIDUE_MODULUS = 12
MAX_CLOSURE_ROUNDS = 4
MEMORY_LIMIT_BYTES = 536870912
ALARM_SECONDS = 30
EXPECTED_INPUT_SHA256 = "274cab4c36a238dc75ab2a0cd096b8bf57381fa82932a003b68c63f5dbfe2c4d"

REVIEWED_SOURCES = {
    "resume-local-capacity.md":
        "b95938d6265f7179731ac8537e63724d58f71fc1e08b5d1202a1144e96141110",
    "resume-defect-review.md":
        "3eead85ef3364f20f3921cc40c2ec7241d7004068938a6245bd2181321fec3d1",
}


def require(condition: bool, message: str) -> None:
    """Keep proof checks active even if the interpreter is run with -O."""
    if not condition:
        raise ArithmeticError(message)


def ceil_div(numerator: int, denominator: int) -> int:
    require(denominator > 0, "ceiling denominator must be positive")
    return -((-numerator) // denominator)


def integer_sha256(value: int) -> str:
    return hashlib.sha256((str(value) + "\n").encode("ascii")).hexdigest()


def fraction_sha256(value: Fraction) -> str:
    canonical = f"{value.numerator}/{value.denominator}\n"
    return hashlib.sha256(canonical.encode("ascii")).hexdigest()


def small_fraction(value: Fraction) -> dict[str, str]:
    """Only used for the small input defect floors, never for huge bounds."""
    return {
        "numerator": str(value.numerator),
        "denominator": str(value.denominator),
        "text": str(value),
    }


def native_floor(cap: int) -> int:
    """Largest integer <= cap in the two allowed classes; no root census."""
    return max(cap - ((cap - r) % RESIDUE_MODULUS) for r in NATIVE_RESIDUES)


def bound_receipt(value: Fraction, *, strict: bool) -> dict[str, Any]:
    num, den = value.numerator, value.denominator
    require(den > 0, "Fraction must have positive denominator")
    if strict:
        cap = (num - 1) // den
        bracket = cap * den < num <= (cap + 1) * den
        bracket_text = "K*den < num <= (K+1)*den"
    else:
        cap = num // den
        bracket = cap * den <= num < (cap + 1) * den
        bracket_text = "K*den <= num < (K+1)*den"
    require(bracket, "exact rational cap bracket failed")
    residue_cap = native_floor(cap)
    require(residue_cap <= cap, "residue ceiling exceeds integer cap")
    require(residue_cap % RESIDUE_MODULUS in NATIVE_RESIDUES,
            "residue ceiling is not native")
    return {
        "fraction_sha256": fraction_sha256(value),
        "strict": strict,
        "integer_cap": cap,
        "residue_cap": residue_cap,
        "exact_bracket": bracket_text,
        "exact_bracket_passed": bracket,
    }


def close_upper_caps(m_cap: int, y_cap: int, inputs: dict[str, Any]) -> dict[str, Any]:
    """Sound upper-bound propagation, at most four deterministic rounds.

    Each update uses only m<=y-4 and y<=m+980, then rounds downward to the
    allowed two residue classes.  It does not scan or assert the existence
    of an (m,y) pair.  This fixed width is much larger than the residue gaps,
    so any update driven by one endpoint cannot force a later adverse
    cascade; the fixed-round check below nevertheless certifies convergence.
    """
    m_cap, y_cap = native_floor(m_cap), native_floor(y_cap)
    initial = {"m": m_cap, "y": y_cap}
    rounds = []
    for number in range(1, inputs["maximum_propagation_rounds"] + 1):
        before = (m_cap, y_cap)
        m_cap = native_floor(min(m_cap, y_cap - inputs["minimum_gap"]))
        y_cap = native_floor(min(y_cap, m_cap + inputs["maximum_gap"]))
        rounds.append({"round": number, "m": m_cap, "y": y_cap})
        if (m_cap, y_cap) == before:
            require(m_cap <= y_cap - MIN_GAP, "lower gap cap not closed")
            require(y_cap <= m_cap + MAX_GAP, "upper gap cap not closed")
            return {
                "initial_native_caps": initial,
                "rounds": rounds,
                "converged": True,
                "m": m_cap,
                "y": y_cap,
            }
    raise ArithmeticError("cap propagation did not converge within four rounds")


def reference_snapshots(odd_counts: set[int]) -> dict[int, tuple[int, int]]:
    """Return (F_A,3**A) at precisely the eleven required odd counts."""
    require(min(odd_counts) > 0, "all fixed odd counts must be positive")
    power3, reference = 1, 0
    snapshots = {}
    for a in range(max(odd_counts)):
        f_a = power3.bit_length() - 1
        reference = 3 * reference + (1 << f_a)
        power3 *= 3
        if a + 1 in odd_counts:
            snapshots[a + 1] = (reference, power3)
    require(set(snapshots) == odd_counts, "reference snapshot domain mismatch")
    return snapshots


def make_block(n: int, a: int, reference: int, power3: int,
               defect_lower: Fraction, advanced_slot_lower: int,
               label: str) -> tuple[dict[str, Any], Fraction, int, int]:
    power2 = 1 << n
    determinant = power2 - power3
    require(determinant > 0, f"nonpositive determinant at {label}")
    require((1 << (n - 1)) < power3 < power2,
            f"N != ceil(A*log_2(3)) at {label}")
    upper = Fraction(reference) - power3 * defect_lower
    receipt = {
        "label": label,
        "N": n,
        "A": a,
        "advanced_slot_lower": advanced_slot_lower,
        "defect_lower": small_fraction(defect_lower),
        "defect_inequality": "Delta > defect_lower",
        "rho_inequality": "rho < U",
        "hashes": {
            "F_A_integer_sha256": integer_sha256(reference),
            "3_power_A_integer_sha256": integer_sha256(power3),
            "2_power_N_integer_sha256": integer_sha256(power2),
            "D_A_integer_sha256": integer_sha256(determinant),
            "U_fraction_sha256": fraction_sha256(upper),
        },
        "count_and_positive_determinant_checks_passed": True,
        "U_positive": upper > 0,
    }
    return receipt, upper, power2, determinant


def build_receipt(inputs: dict[str, Any], input_sha256: str) -> dict[str, Any]:
    pairs = [(row["N"], row["A"]) for row in inputs["proper"]]
    odd_counts = {a for _, a in pairs} | {FULL_A}
    require(len(odd_counts) == 11, "fixed domain must have eleven count pairs")
    snapshots = reference_snapshots(odd_counts)
    full_reference, full_power3 = snapshots[FULL_A]
    full_determinant = (1 << FULL_N) - full_power3
    require(full_determinant > 0, "full determinant must be positive")

    blocks, internals = [], []
    for i, (n, a) in enumerate(pairs):
        r_lower = ceil_div(n - inputs["defect_count_offset"],
                           inputs["defect_count_divisor"])
        require(r_lower > 0, "strict proper defect needs positive slot count")
        lower = Fraction(r_lower, inputs["defect_slot_denominator"])
        reference, power3 = snapshots[a]
        block, upper, power2, determinant = make_block(
            n, a, reference, power3, lower, r_lower, f"proper_{i}"
        )
        blocks.append(block)
        internals.append((upper, power2, power3, determinant))

    proper_rows = []
    for i, (n, a) in enumerate(pairs):
        j = 9 - i
        m_length, b = pairs[j]
        require(n + m_length == FULL_N and a + b == FULL_A,
                "proper complement does not reconstruct the fixed full row")
        u_p, two_n, three_a, d_p = internals[i]
        u_s, two_m, three_b, _ = internals[j]

        # These are strict because all combining coefficients are positive.
        component_values = {
            "same_cycle_m": (three_b * u_p + two_n * u_s) / full_determinant,
            "same_cycle_y": (three_a * u_s + two_m * u_p) / full_determinant,
            "gap4_m": (u_p - inputs["minimum_gap"] * two_n) / d_p,
            "gap4_y": (u_p - inputs["minimum_gap"] * three_a) / d_p,
        }
        components = {
            name: bound_receipt(value, strict=True)
            for name, value in component_values.items()
        }

        # The unpenalized paired envelope is a NONSTRICT comparison only.
        f_p, f_s = snapshots[a][0], snapshots[b][0]
        reference_pair = {
            "m": bound_receipt(Fraction(three_b * f_p + two_n * f_s,
                                        full_determinant), strict=False),
            "y": bound_receipt(Fraction(three_a * f_s + two_m * f_p,
                                        full_determinant), strict=False),
        }

        # Existing canonical cap also bounds y in the early c=y branches.
        early = i <= 4
        old_m = inputs["old_minimum_cap"]
        old_c = inputs["old_canonical_cap"]
        old_y = inputs["old_other_endpoint_cap"]
        old_y = min(old_y, old_c) if early else old_y
        baseline = close_upper_caps(old_m, old_y, inputs)
        reference_closed = close_upper_caps(
            min(old_m, reference_pair["m"]["integer_cap"]),
            min(old_y, reference_pair["y"]["integer_cap"]), inputs
        )
        initial_m = min(
            old_m,
            components["same_cycle_m"]["integer_cap"],
            components["gap4_m"]["integer_cap"],
        )
        initial_y = min(
            old_y,
            components["same_cycle_y"]["integer_cap"],
            components["gap4_y"]["integer_cap"],
        )
        combined = close_upper_caps(initial_m, initial_y, inputs)
        combined["c"] = combined["y"] if early else combined["m"]
        baseline["c"] = baseline["y"] if early else baseline["m"]
        reference_closed["c"] = (reference_closed["y"] if early else
                                  reference_closed["m"])
        require(combined["m"] <= combined["c"], "canonical cap ordering failed")
        require(combined["c"] <= OLD_M_C_CAP, "old canonical cap was not retained")
        require(all(combined[key] % RESIDUE_MODULUS in NATIVE_RESIDUES
                    for key in ("m", "y", "c")), "combined residue check failed")
        proper_rows.append({
            "i": i,
            "j": j,
            "N": n,
            "A": a,
            "M": m_length,
            "B": b,
            "canonical_orientation": "c=y" if early else "c=m",
            "prior_status": "already_excluded_SRNP-R4" if i == 0 else
                            "no_other_branch_exclusion_imported",
            "proper_minimum_lower": PROPER_MINIMUM,
            "baseline_from_old_caps_and_gap": baseline,
            "unpenalized_pair_nonstrict": reference_pair,
            "unpenalized_pair_closed_native": reference_closed,
            "components": components,
            "combined": combined,
            "minimum_interval_not_contradicted": combined["m"] >= PROPER_MINIMUM,
            "joint_native_attainment_certified": False,
        })

    full_r_lower = ceil_div(FULL_N - 23, 23)
    full_lower = Fraction(inputs["full"]["defect_numerator"],
                          inputs["full"]["defect_denominator"])
    require(Fraction(full_r_lower, 12) + Fraction(1, 24) == full_lower,
            "full-period reviewed defect constant mismatch")
    full_block, full_upper, _, check_d = make_block(
        FULL_N, FULL_A, full_reference, full_power3,
        full_lower, full_r_lower, "full"
    )
    require(check_d == full_determinant, "full determinant construction mismatch")
    blocks.append(full_block)
    full_baseline = bound_receipt(Fraction(full_reference, full_determinant),
                                 strict=False)
    full_new = bound_receipt(full_upper / full_determinant, strict=True)
    full_cap = native_floor(min(OLD_M_C_CAP, full_new["integer_cap"]))

    return {
        "schema": "sr02-fixed-root-cap-receipt-v1",
        "status": "exact scalar calculation; no native attainment certificate",
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "inputs_sha256": input_sha256,
        "reviewed_source_sha256": REVIEWED_SOURCES,
        "domain": {
            "full_pair": [FULL_N, FULL_A],
            "proper_pairs": [[n, a] for n, a in pairs],
            "proper_complement": "j=9-i",
            "native_words_roots_or_orbits_enumerated": 0,
        },
        "hash_encoding": {
            "integer": "SHA256 of ASCII decimal integer followed by LF",
            "fraction": "SHA256 of ASCII reduced numerator/denominator followed by LF",
        },
        "inherited_constraints": {
            "old_m_c_upper": OLD_M_C_CAP,
            "old_y_upper": OLD_Y_CAP,
            "proper_minimum_lower": PROPER_MINIMUM,
            "min_gap": MIN_GAP,
            "max_gap": MAX_GAP,
            "gap_multiple": 4,
            "modulus": RESIDUE_MODULUS,
            "residues_for_m_y_c": list(NATIVE_RESIDUES),
            "closure_round_limit": MAX_CLOSURE_ROUNDS,
        },
        "enforced_resources": {
            "RLIMIT_AS_bytes": MEMORY_LIMIT_BYTES,
            "alarm_seconds": ALARM_SECONDS,
        },
        "blocks": blocks,
        "proper": proper_rows,
        "full": {
            "N": FULL_N,
            "A": FULL_A,
            "canonical_orientation": "c=m",
            "old_global_upper": OLD_M_C_CAP,
            "generic_advanced_slot_lower_comparison_only": ceil_div(FULL_N - 44, 23),
            "strengthened_advanced_slot_lower": full_r_lower,
            "reference_baseline_nonstrict": full_baseline,
            "defect_bound_strict": full_new,
            "combined_native_m_c_upper": full_cap,
            "joint_native_attainment_certified": False,
        },
    }


def readable_table(receipt: dict[str, Any]) -> str:
    full = receipt["full"]
    base = full["reference_baseline_nonstrict"]
    new = full["defect_bound_strict"]
    lines = [
        "# SR02 fixed scalar root caps",
        "",
        "Exact integer/Fraction arithmetic on the eleven registered count pairs. "
        "All displayed caps are inclusive integer upper bounds. "
        "The component bounds themselves are strict rational inequalities.",
        "",
        "These are necessary upper envelopes, not jointly attained roots or "
        "native cycles. The i=0 row is already excluded by SRNP-R4.",
        "",
        "## Full first hit: c=m, (N,A)=(10456,6597)",
        "",
        "| Old global cap | Reference F_u/D integer cap | Reference native cap | "
        "Strict defect floor | New strict integer cap | New native cap |",
        "|---:|---:|---:|---:|---:|---:|",
        f"| {full['old_global_upper']} | {base['integer_cap']} | "
        f"{base['residue_cap']} | 303/8 | {new['integer_cap']} | "
        f"{full['combined_native_m_c_upper']} |",
        "",
        "The reference baseline is nonstrict; the new defect bound is strict. "
        "The full-period 303/8 premise is not applied to proper blocks.",
        "",
        "## Proper-block inputs",
        "",
        "| i | N | A | Complement j | Required advanced slots | Strict defect floor L_i |",
        "|---:|---:|---:|---:|---:|---:|",
    ]
    for i, block in enumerate(receipt["blocks"][:-1]):
        lines.append(
            f"| {i} | {block['N']} | {block['A']} | {9-i} | "
            f"{block['advanced_slot_lower']} | {block['defect_lower']['text']} |"
        )
    lines += [
        "",
        "## Proper component caps before residue and cross-endpoint propagation",
        "",
        "| i | Unpenalized pair m | Unpenalized pair y | New same-cycle m | "
        "New same-cycle y | First-block d>=4 m | First-block d>=4 y |",
        "|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for row in receipt["proper"]:
        comp = row["components"]
        unpenalized = row["unpenalized_pair_nonstrict"]
        lines.append(
            f"| {row['i']} | {unpenalized['m']['integer_cap']} | "
            f"{unpenalized['y']['integer_cap']} | {comp['same_cycle_m']['integer_cap']} | "
            f"{comp['same_cycle_y']['integer_cap']} | "
            f"{comp['gap4_m']['integer_cap']} | {comp['gap4_y']['integer_cap']} |"
        )
    lines += [
        "",
        "## Combined native caps",
        "",
        "The baseline uses the old caps, canonical orientation, native residues, "
        "and 4<=y-m<=980. New caps intersect the same premises with both component "
        "bounds and close those upper inequalities in at most four rounds. "
        "All m,y,c caps are 7 or 11 modulo 12, and m<=c is retained.",
        "",
        "| i | Canonical cut | Old closed m | Old closed y | Unpenalized pair c | "
        "New m | New y | New c | Scalar/prior status |",
        "|---:|:---:|---:|---:|---:|---:|---:|---:|:---|",
    ]
    for row in receipt["proper"]:
        baseline, combined = row["baseline_from_old_caps_and_gap"], row["combined"]
        reference_closed = row["unpenalized_pair_closed_native"]
        if row["i"] == 0:
            status = "Already excluded (SRNP-R4)"
        elif not row["minimum_interval_not_contradicted"]:
            status = "Cap contradicts proper m>=68059"
        else:
            status = "Upper envelope only"
        lines.append(
            f"| {row['i']} | {row['canonical_orientation']} | {baseline['m']} | "
            f"{baseline['y']} | {reference_closed['c']} | "
            f"{combined['m']} | {combined['y']} | "
            f"{combined['c']} | {status} |"
        )
    lines += [
        "",
        "The JSON receipt records exact rational bracket checks, residue-rounded "
        "component caps, closure rounds, and deterministic SHA256 certificates "
        "for every underlying bound and F/D input. Large fractions regenerate "
        "from the preserved fixed inputs and code; they are never converted to floats.",
        "",
        f"Script SHA256: `{receipt['script_sha256']}`.",
        f"Inputs SHA256: `{receipt['inputs_sha256']}`.",
        "",
    ]
    return "\n".join(lines)


def main() -> None:
    resource.setrlimit(resource.RLIMIT_AS, (MEMORY_LIMIT_BYTES, MEMORY_LIMIT_BYTES))
    signal.alarm(ALARM_SECONDS)
    require(len(sys.argv) == 1, "the registered program takes no command-line arguments")
    input_bytes = Path("inputs.json").read_bytes()
    input_digest = hashlib.sha256(input_bytes).hexdigest()
    require(input_digest == EXPECTED_INPUT_SHA256, "registered inputs.json hash mismatch")
    inputs = json.loads(input_bytes)
    require(inputs["schema"] == "quartz2-first-hit-root-caps-v1", "input schema mismatch")
    require(inputs["full"]["N"] == FULL_N and inputs["full"]["A"] == FULL_A,
            "full count pair changed")
    require(inputs["proper"] == [
        {"i": i, "N": 485 + 1054 * i, "A": 306 + 665 * i} for i in range(10)
    ], "proper fixed count list changed")
    require(inputs["allowed_residues_mod_12"] == list(NATIVE_RESIDUES),
            "registered residues changed")
    require(inputs["memory_limit_bytes"] == MEMORY_LIMIT_BYTES and
            inputs["alarm_seconds"] == ALARM_SECONDS, "resource limit mismatch")
    require(inputs["maximum_propagation_rounds"] == MAX_CLOSURE_ROUNDS,
            "propagation limit changed")
    output = Path("receipt.json")
    require(not output.exists(), "refusing to overwrite existing receipt.json")
    print(f"Beginning fixed eleven-pair scalar calculation; inputs SHA256 {input_digest}",
          flush=True)

    receipt = build_receipt(inputs, input_digest)
    table = readable_table(receipt)
    compact = json.dumps(receipt, sort_keys=True, separators=(",", ":")) + "\n"
    with output.open("x", encoding="utf-8", newline="\n") as handle:
        handle.write(compact)
    print(table, end="")
    signal.alarm(0)


if __name__ == "__main__":
    main()
