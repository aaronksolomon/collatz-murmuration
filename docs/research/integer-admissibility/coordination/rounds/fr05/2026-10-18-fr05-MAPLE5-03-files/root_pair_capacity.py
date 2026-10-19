"""One TP.25 evaluation and its fixed-row VR corollary; see the prerecord.

Prepared only. Execution requires the separately published prerecord and
the lead's execution decision after independent semantic review.
Never imports or executes root_source_capacity.py. Never overwrites outputs.
"""

from __future__ import annotations

from fractions import Fraction
from functools import lru_cache
import hashlib
import json
from math import comb
import os
from pathlib import Path
import platform
import signal
import sys
import time
from typing import Any


U = 137528045312
Z = 80448749305
ROOT_BASE = 2**71
C0 = Fraction(23343 * 1036078, 5440000 * 2**20 * (2**40 + 1))
ALPHA0 = C0 * ROOT_BASE
EXPECTED_ALPHA0 = Fraction(106367497058991174844416, 11682311045130625)

# (selected length, Y numerator, Y denominator, gate numerator, gate denominator)
CASES = ((39, 3, 2, 5, 7), (40, 6, 5, 6, 7))
EXPECTED_STRATA = 940
MINIMUM_PROVED_SAVING = {39: Fraction(7, 1280), 40: Fraction(35, 5632)}
EXPECTED_BASELINES = {
    39: Fraction(2119222744900746685, 157174908928),
    40: Fraction(668989280491891193923, 61612564299776),
}

PROOF_BLOB = "c6b59f7585d7b2d728b26fc87c48a1281868181e"
PROOF_SHA256 = "252ba3493c35dbd4fb87e2546ead2d0e5771f4aec420678c281e8f2e22a4cf22"
PROOF_FILE = "m19-reviewed-input.txt"
PROOF_BYTES = 22203
ANALYTIC_REVIEW_FILE = "m19-analytic-review.txt"
ANALYTIC_REVIEW_BYTES = 24219
ANALYTIC_REVIEW_BLOB = "c584bb4a3474fd138bfee0d71d5a052575617955"
ANALYTIC_REVIEW_SHA256 = "19ff0ebb28a0c1c4dac9ef2c8f63db0c8e92b132208d83595888744d0db354e6"
VR_PROOF_FILE = "m19-variable-root-input.txt"
VR_PROOF_BYTES = 4699
VR_PROOF_BLOB = "2da0a651737a13620e7f77ea60f359c7e0c024ec"
VR_PROOF_SHA256 = "40cd82fadba13b242393ef3e548a19308acd3795cf31a99b8ec3d10835923ccb"
VR_REVIEW_FILE = "m19-variable-root-review.txt"
VR_REVIEW_BYTES = 7027
VR_REVIEW_BLOB = "144b9848ff139fd354e05681933576a865ad6deb"
VR_REVIEW_SHA256 = "f39f2cf44d49c930ced630e329fc94e72a358bf020e95585d39a12e1b5ca718d"
FR03_BLOB = "d8d37cefd34418db592c8c6b9101618cac0e3e46"
FR04_BLOB = "7a71a7c90c2973d10769afacb71fe3ffbb05c642"
COMPUTATION_CONTRACT_BLOB = "d95a5944314543143af72a29616a759eabf66018"
M17_PROOF_BLOB = "25d4e988a030725495f232bbf2b491c1df958cfc"
M17_REVIEW_BLOB = "0c08cba4eb5d26fc845caca50e50f998bf1376c7"
M17_JSON_BYTES = 87280
M17_JSON_BLOB = "f70ffd8dcf7878d1bdd29f88b849b16de425ada3"
M17_JSON_SHA256 = "74d3d0c5b82daae96afd078495cccf39485da0b1f928af161459243c62804348"
M17_SCRIPT_SHA256 = "1958f76b8012d48b6fe004a0b3b95fa0df37933640dadd44558e9b38a8c05a35"

MEMORY_BYTES = 256_000_000  # At most 256 MB, also below 256 MiB.
WALL_BUDGET_SECONDS = 15
WALL_ALARM_SECONDS = 14  # Leaves one second of the fixed budget for reporting.
CPU_SOFT_SECONDS = 14
CPU_HARD_SECONDS = 15
EVENT_FILE = "root_pair_capacity.events.jsonl"

STRATUM_COLUMNS = [
    "ell", "r", "h", "k", "tau", "q_cone", "q_minus", "q_plus",
    "F_minus", "F_plus", "C_minus", "C_plus", "b_n", "b_d",
    "gate", "branch", "A_weight_n", "A_weight_d", "P_weight_n", "P_weight_d",
    "J_weight_n", "J_weight_d", "used_weight_n", "used_weight_d",
    "saving_weight_n", "saving_weight_d",
]


class StopEvaluation(Exception):
    def __init__(self, kind: str, message: str, context: Any = None) -> None:
        super().__init__(message)
        self.kind = kind
        self.context = context


class EventLog:
    """Persist ten-stratum chunks; a partial file is not a completed certificate."""

    def __init__(self, stream: Any, started: float) -> None:
        self.stream = stream
        self.started = started
        self.sequence = 0
        self.persisted_rows = 0

    def emit(self, kind: str, **fields: Any) -> None:
        record = {
            "sequence": self.sequence + 1,
            "event": kind,
            "elapsed_wall_seconds": f"{time.monotonic() - self.started:.6f}",
            **fields,
        }
        self.stream.write((json.dumps(record, separators=(",", ":")) + "\n").encode("utf-8"))
        self.stream.flush()
        os.fsync(self.stream.fileno())
        self.sequence += 1


def require(condition: bool, kind: str, message: str, context: Any = None) -> None:
    if not condition:
        raise StopEvaluation(kind, message, context)


def rational(value: Fraction) -> dict[str, int | str]:
    return {
        "numerator": value.numerator,
        "denominator": value.denominator,
        "fraction": str(value),
    }


def pair(value: Fraction | None) -> list[int | None]:
    return [None, None] if value is None else [value.numerator, value.denominator]


def stored_rational(value: Any, label: str) -> Fraction:
    require(isinstance(value, dict), "invalid_input", "Malformed rational", label)
    n, d = value.get("numerator"), value.get("denominator")
    require(type(n) is int and type(d) is int and d > 0,
            "invalid_input", "Malformed rational integers", label)
    result = Fraction(n, d)
    require(value.get("fraction") == str(result), "invalid_input",
            "Stored rational text disagrees with integers", label)
    return result


def install_limits(started: float) -> Any:
    try:
        import resource
        resource.setrlimit(resource.RLIMIT_AS, (MEMORY_BYTES, MEMORY_BYTES))
        resource.setrlimit(resource.RLIMIT_CPU, (CPU_SOFT_SECONDS, CPU_HARD_SECONDS))

        def limit_signal(signum: int, _frame: Any) -> None:
            raise StopEvaluation("resource_limit", "Fixed resource limit reached", signum)

        signal.signal(signal.SIGALRM, limit_signal)
        signal.signal(signal.SIGXCPU, limit_signal)
        signal.setitimer(signal.ITIMER_REAL,
                         max(0.001, WALL_ALARM_SECONDS - (time.monotonic() - started)))
        return resource
    except (ImportError, AttributeError, OSError, ValueError) as exc:
        raise StopEvaluation("invalid_input", "Required fixed resource limits unavailable",
                             type(exc).__name__) from exc


def arm_report_deadline(started: float) -> None:
    """Do not disable the wall budget while serializing or flushing evidence."""
    if not hasattr(signal, "setitimer"):
        return

    def hard_wall_stop(_signum: int, _frame: Any) -> None:
        os.write(2, b"resource_limit: hard wall deadline; preserve checkpoints; no rerun\n")
        os._exit(124)

    signal.signal(signal.SIGALRM, hard_wall_stop)
    signal.setitimer(signal.ITIMER_REAL,
                     max(0.001, WALL_BUDGET_SECONDS - (time.monotonic() - started)))


def git_blob(raw: bytes) -> str:
    return hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()


def frozen_bytes(path: Path, size: int, sha256: str, blob: str) -> bytes:
    require(path.is_file() and path.stat().st_size == size,
            "invalid_input", "Missing or wrong-size frozen input", path.name)
    raw = path.read_bytes()
    require(hashlib.sha256(raw).hexdigest() == sha256 and git_blob(raw) == blob,
            "invalid_input", "Frozen input hash mismatch", path.name)
    return raw


@lru_cache(maxsize=None)
def inventory(length: int, budget: int) -> int:
    require(type(length) is int and length > 0 and type(budget) is int,
            "invalid_formula", "Invalid inventory argument", [length, budget])
    if budget < 0:
        return 0
    lower = max(1, -(-(length - budget) // 2))
    upper = (length + 1) // 2
    closed = sum(
        comb(min(budget, length - 2 * j + 1) + j - 1, j - 1)
        for j in range(lower, upper + 1)
    )
    # Independent grouping by prior surplus, not enumeration of exponent words.
    grouped = 0
    for j in range(1, upper + 1):
        preceding = j - 1
        for surplus in range(budget + 1):
            if 2 * preceding + surplus >= length:
                continue
            if max(surplus, length - 2 * j) > budget:
                continue
            if preceding == 0:
                grouped += int(surplus == 0)
            else:
                grouped += comb(surplus + preceding - 1, preceding - 1)
    require(closed == grouped, "invalid_formula", "Inventory formulas disagree",
            [length, budget, closed, grouped])
    return closed


def weight_line(value: Fraction) -> Fraction:
    require(0 < value < 1, "invalid_formula", "Phase threshold outside (0,1)")
    if value <= Fraction(1, 2):
        return 1 - Fraction(4, 7) * value
    return Fraction(13, 14) - Fraction(3, 7) * value


def read_baselines(here: Path) -> dict[int, Fraction]:
    path = here / "root_source_capacity.json"
    raw = frozen_bytes(path, M17_JSON_BYTES, M17_JSON_SHA256, M17_JSON_BLOB)
    try:
        payload = json.loads(raw)
    except (ValueError, UnicodeError) as exc:
        raise StopEvaluation("invalid_input", "Frozen M17 JSON cannot be parsed") from exc
    require(isinstance(payload, dict), "invalid_input", "M17 JSON root is not an object")
    require(payload.get("source_FR03_blob") == FR03_BLOB
            and payload.get("script_sha256") == M17_SCRIPT_SHA256,
            "invalid_input", "M17 provenance fields disagree")
    require(stored_rational(payload.get("c0"), "M17 c0") == C0
            and stored_rational(payload.get("baseline_c0_times_2^71"), "M17 alpha0") == ALPHA0,
            "invalid_input", "M17 source-lower constants disagree")
    source_rows = payload.get("rows")
    require(isinstance(source_rows, list), "invalid_input", "M17 rows are missing")
    found: dict[int, Fraction] = {}
    for row in source_rows:
        if not isinstance(row, dict):
            continue
        ell, band = row.get("selected_length"), row.get("root_band_J")
        if ell not in EXPECTED_BASELINES or band != 72:
            continue
        require(ell not in found, "invalid_input", "Duplicate M17 baseline row", ell)
        require(row.get("control_only") is False and row.get("direct_valid") is True
                and row.get("uniform_capture_failures") == [],
                "invalid_input", "M17 baseline is not a valid original-domain row", ell)
        value = stored_rational(row.get("B_direct"), f"M17 B({ell},72)")
        require(value == stored_rational(row.get("fixed72_B"), f"M17 fixed72({ell})")
                and value == EXPECTED_BASELINES[ell],
                "invalid_input", "M17 baseline fraction mismatch", ell)
        found[ell] = value
    require(set(found) == {39, 40}, "invalid_input", "Both frozen baselines are required")
    return found


def evaluate_case(config: tuple[int, int, int, int, int], baseline: Fraction,
                  rows: list[list[Any]], events: EventLog) -> dict[str, Any]:
    ell, yn, yd, gn, gd = config
    Y, gate_value = Fraction(yn, yd), Fraction(gn, gd)
    kappa = Y / (1 + Y)
    require(1 < Y < 2 and 0 < gate_value < 1, "invalid_formula", "Invalid fixed case")
    require(2**gn * yn**gd < (yn + yd)**gd, "invalid_formula",
            "Fixed rational gate certificate failed", ell)
    total_a = Fraction(0)
    total_p = Fraction(0)
    total_used = Fraction(0)
    gate_baseline = Fraction(0)
    gate_used = Fraction(0)
    branch_counts = {"joint": 0, "pair": 0, "baseline": 0, "tie": 0}
    initial_rows = len(rows)
    events.emit("case_start", selected_length=ell, Y=pair(Y), gate=pair(gate_value),
                kappa=pair(kappa), saved_M17_baseline=pair(baseline),
                checkpoint_status="partial numeric evidence; no final disposition")
    print(f"TP.25 start ell={ell}; Y={Y}; gate={gate_value}; exactly 470 strata", flush=True)
    for run in range(1, 48):
        chunk_start = len(rows)
        packet_length = run + ell
        count, residue = divmod(packet_length * Z, U)
        require(0 < packet_length < U and 0 < residue < U,
                "invalid_formula", "Invalid exact phase decomposition", [ell, run])
        tau = U - residue
        phase = Fraction(tau, U)
        b = weight_line(phase)
        gate = phase <= gate_value
        require(Fraction(1, 2) <= b <= 1, "invalid_formula", "Invalid phase line")
        if gate:
            require(b >= kappa, "invalid_formula", "Safe-gate coefficient is negative")
        cone = (3 * run + 29 - 2 * ell) // 5
        for height in range(10):
            context = [ell, run, height]
            low = min(cone, height + count - ell)
            high = min(cone, height + count + 1 - ell)
            hc, hf = height + 71, height + 72
            require(run < hc < hf, "invalid_capture", "Stop is not in the positive tail", context)
            if high >= 0:
                # E increases with Q; this tests all public viable 0 <= Q <= high.
                require(run + 2 * ell >= hf, "invalid_capture",
                        "Uniform actual fine capture failed at minimal surplus", context)
                require(2 * ell + 5 * high <= 3 * run + 29,
                        "invalid_formula", "Surplus cap violates the original cone", context)
            fm, fp = inventory(hf - run, low), inventory(hf - run, high)
            cm, cp = inventory(hc - run, low), inventory(hc - run, high)
            require(0 <= cm <= cp and 0 <= fm <= fp and cm <= fm and cp <= fp,
                    "invalid_formula", "Budget or precision nesting failed", context)
            a = b * fp + (1 - b) * fm
            p = kappa * fp + (1 - kappa) * cp
            joint = None
            if gate:
                joint = kappa * fp + (b - kappa) * cp + (1 - b) * cm
                require(0 <= joint <= a and joint <= p, "invalid_formula",
                        "Combined bound is not a valid refinement", context)
                used, branch = joint, "joint"
            elif p < a:
                used, branch = p, "pair"
            elif a < p:
                used, branch = a, "baseline"
            else:
                used, branch = a, "tie"
            require(0 <= used <= a, "invalid_formula", "Negative or increased upper", context)
            scale = Fraction(1, 2**height)
            aw, pw, uw = scale * a, scale * p, scale * used
            jw = None if joint is None else scale * joint
            saving = aw - uw
            total_a += aw
            total_p += pw
            total_used += uw
            if gate:
                gate_baseline += aw
                gate_used += uw
            branch_counts[branch] += 1
            rows.append([
                ell, run, height, count, tau, cone, low, high, fm, fp, cm, cp,
                b.numerator, b.denominator, int(gate), branch,
                *pair(aw), *pair(pw), *pair(jw), *pair(uw), *pair(saving),
            ])
        events.emit("strata_chunk", selected_length=ell, r=run,
                    first_global_stratum_index=chunk_start,
                    completed_stratum_count=len(rows),
                    partial_case_A=pair(total_a), partial_case_used=pair(total_used),
                    partial_case_saving=pair(total_a - total_used),
                    strata=rows[chunk_start:])
        events.persisted_rows = len(rows)
        if run % 10 == 0 or run == 47:
            print(f"TP.25 progress ell={ell}; r={run}/47; "
                  f"strata={len(rows)}/{EXPECTED_STRATA}; event chunk flushed", flush=True)
    require(len(rows) - initial_rows == 470, "invalid_formula", "Wrong case stratum count", ell)
    require(total_a == baseline, "invalid_formula", "M17 baseline A-sum integrity check failed",
            {"ell": ell, "calculated": str(total_a), "saved": str(baseline)})
    saving_total = total_a - total_used
    require(saving_total >= MINIMUM_PROVED_SAVING[ell], "invalid_formula",
            "The proved three-stratum saving was not recovered", ell)
    whole_upper = 1 + total_used
    threshold = whole_upper / C0
    excluded = whole_upper <= ALPHA0
    residual = (
        {"status": "empty_remaining_original_selected_class", "selected_length": ell}
        if excluded else
        {"status": "not_excluded_by_this_upper", "selected_length": ell,
         "necessary_strict_root_upper": rational(threshold),
         "existing_strict_root_slice_upper": rational(Y * ROOT_BASE),
         "effective_strict_root_upper": rational(min(threshold, Y * ROOT_BASE)),
         "physical_root_lower_inclusive": ROOT_BASE + 3,
         "all_original_root_head_and_genuine_gates_retained": True,
         "attained_survivor_asserted": False}
    )
    return {
        "selected_length": ell, "root_slice_Y": rational(Y),
        "safe_gate_tau_over_u": rational(gate_value), "kappa_ceiling": rational(kappa),
        "stratum_count": 470, "branch_counts": branch_counts,
        "M17_baseline_B": rational(total_a), "M17_baseline_integrity_equal": True,
        "pair_only_nonroot_upper": rational(total_p),
        "combined_nonroot_upper": rational(total_used),
        "whole_upper_with_one_root_charge": rational(whole_upper),
        "total_saving_from_M17": rational(saving_total),
        "proved_sparse_saving_control": rational(MINIMUM_PROVED_SAVING[ell]),
        "gate_baseline_weight": rational(gate_baseline),
        "gate_used_weight": rational(gate_used),
        "strict_root_threshold": rational(threshold),
        "threshold_over_2^71": rational(whole_upper / ALPHA0),
        "whole_upper_le_alpha0": excluded,
        "comparison_scope": "conditional on the independently accepted pinned TP proof",
        "residual": residual,
    }


def saved_branch_corollaries(rows: list[list[Any]], cases: list[dict[str, Any]],
                             events: EventLog) -> None:
    """Read only the existing 940 rows; never call N or choose another branch."""
    cache_before = inventory.cache_info()
    events.emit("coefficient_pass_start", completed_stratum_count=len(rows),
                rule="same frozen branches; A in an exact A=P tie; no inventory calls")
    column = {name: index for index, name in enumerate(STRATUM_COLUMNS)}
    for case in cases:
        ell = case["selected_length"]
        kappa = stored_rational(case["kappa_ceiling"], "coefficient kappa")
        a_total, d_total = Fraction(1), Fraction(0)  # Exactly one root charge.
        count = 0
        for row in rows:
            if row[column["ell"]] != ell:
                continue
            scale = Fraction(1, 2**row[column["h"]])
            fm, fp = row[column["F_minus"]], row[column["F_plus"]]
            cm, cp = row[column["C_minus"]], row[column["C_plus"]]
            b = Fraction(row[column["b_n"]], row[column["b_d"]])
            branch = row[column["branch"]]
            if branch in ("baseline", "tie"):
                # VR fixes a tie to A, even if another branch later gets smaller.
                a, d = scale * (b * fp + (1 - b) * fm), Fraction(0)
            elif branch == "pair":
                a, d = scale * cp, scale * (fp - cp)
            elif branch == "joint":
                a, d = scale * (b * cp + (1 - b) * cm), scale * (fp - cp)
            else:
                raise StopEvaluation("invalid_formula", "Unknown saved branch", [ell, branch])
            require(a >= 0 and d >= 0, "invalid_formula", "Negative affine coefficient", ell)
            used = Fraction(row[column["used_weight_n"]], row[column["used_weight_d"]])
            require(a + d * kappa == used, "invalid_formula",
                    "Saved-branch affine identity failed", [ell, row[column["r"]], row[column["h"]]])
            a_total += a
            d_total += d
            count += 1
        require(count == 470 and a_total >= 1 and d_total >= 0,
                "invalid_formula", "Coefficient pass changed the fixed domain", ell)
        reconstructed = a_total + d_total * kappa
        require(reconstructed == stored_rational(case["whole_upper_with_one_root_charge"], "U(Y)"),
                "invalid_formula", "Whole affine U(Y) identity failed", ell)
        left, right = 2 * a_total + d_total, 2 * ALPHA0
        affine_excluded = left <= right
        coefficients = {
            "y_squared": rational(ALPHA0),
            "y": rational(ALPHA0 - a_total - d_total),
            "constant": rational(-a_total),
        }
        fixed_excluded = case["whole_upper_le_alpha0"]
        case["fixed_branch_affine"] = {
            "a_including_one_root": rational(a_total), "d": rational(d_total),
            "reconstructed_U_at_Y": rational(reconstructed), "U_at_Y_identity_equal": True,
            "2a_plus_d": rational(left), "2alpha0": rational(right),
            "2a_plus_d_le_2alpha0": affine_excluded,
            "necessary_quadratic_coefficients": coefficients,
            "quadratic_condition": "alpha0*y^2+(alpha0-a-d)*y-a < 0; y=x/2^71",
            "row_count": count, "tie_policy": "A", "branch_reselection": False,
            "comparison_scope": "conditional on pinned VR.1-7; no root samples or root solving",
        }
        case["final_disposition"] = {
            "status": ("empty_remaining_original_selected_class"
                       if fixed_excluded or affine_excluded
                       else "not_excluded_by_either_preregistered_comparison"),
            "fixed_Y_comparison_fires": fixed_excluded,
            "affine_comparison_fires": affine_excluded,
            "all_original_root_head_and_genuine_gates_retained": True,
            "attained_survivor_asserted": False,
        }
        if not fixed_excluded and not affine_excluded:
            case["final_disposition"]["remaining_necessary_conditions"] = {
                "physical_root_lower_inclusive": ROOT_BASE + 3,
                "constant_strict_root_upper": case["residual"]["effective_strict_root_upper"],
                "quadratic_coefficients": coefficients,
                "quadratic_is_strictly_negative": True,
                "meaning": "necessary relaxed interval only; actual occupancy and realization are not asserted",
            }
        events.emit("coefficient_case_complete", selected_length=ell,
                    affine=case["fixed_branch_affine"], final_disposition=case["final_disposition"],
                    provisional_until_complete_event_and_exit_zero=True)
        print(f"TP.25 saved-row coefficients complete ell={ell}; no inventory calls", flush=True)
    require(inventory.cache_info() == cache_before, "invalid_formula",
            "Inventory was called during the saved-row coefficient pass")
    events.emit("coefficient_pass_complete", no_additional_inventory_calls=True,
                no_branch_reselection=True, completed_stratum_count=len(rows))


def encode_output(header: dict[str, Any], rows: list[list[Any]]) -> bytes:
    # Each stratum is exactly one compact JSON array on one line.
    prefix = json.dumps(header, indent=2)
    body = ",\n".join("    " + json.dumps(row, separators=(",", ":")) for row in rows)
    return (prefix[:-2] + ',\n  "strata": [\n' + body + "\n  ]\n}\n").encode("utf-8")


def readable(header: dict[str, Any], json_sha256: str) -> str:
    lines = [
        "Standalone TP.25 evaluation: selected39/Y3/2/gate5/7; selected40/Y6/5/gate6/7",
        "Status: " + header["status"],
        "Proof blob: " + PROOF_BLOB,
        "Variable-root corollary blob: " + VR_PROOF_BLOB,
        "Script SHA-256: " + header["script_sha256"],
        "M17 JSON input SHA-256: " + M17_JSON_SHA256,
        "New JSON SHA-256: " + json_sha256,
        "Progress/checkpoint file: " + EVENT_FILE,
        "Completed compact stratum arrays: " + str(header["completed_stratum_count"]),
        "Completion requires this JSON/TXT, the matching final event and exit 0.",
    ]
    if header["status"] != "completed_exact_formula_evaluation":
        lines.extend([
            "Failure: " + json.dumps(header["failure"], sort_keys=True),
            "No mathematical disposition. No repair, rerun or domain enlargement is authorized.",
        ])
    else:
        for case in header["cases"]:
            lines.extend([
                "",
                "Selected length " + str(case["selected_length"]),
                "Y = " + case["root_slice_Y"]["fraction"],
                "Gate tau/u <= " + case["safe_gate_tau_over_u"]["fraction"],
                "M17 baseline B = " + case["M17_baseline_B"]["fraction"],
                "Whole TP.25 upper = " + case["whole_upper_with_one_root_charge"]["fraction"],
                "Saving from M17 = " + case["total_saving_from_M17"]["fraction"],
                "alpha0 = " + header["alpha0"]["fraction"],
                "Upper <= alpha0: " + str(case["whole_upper_le_alpha0"]),
                "Necessary strict x upper = " + case["strict_root_threshold"]["fraction"],
                "Threshold / 2^71 = " + case["threshold_over_2^71"]["fraction"],
                "Branches: " + json.dumps(case["branch_counts"], sort_keys=True),
                "Fixed-Y disposition: " + case["residual"]["status"],
                "Frozen-branch a = " + case["fixed_branch_affine"]["a_including_one_root"]["fraction"],
                "Frozen-branch d = " + case["fixed_branch_affine"]["d"]["fraction"],
                "U(Y) = a+d*kappa_Y: " + str(case["fixed_branch_affine"]["U_at_Y_identity_equal"]),
                "2a+d = " + case["fixed_branch_affine"]["2a_plus_d"]["fraction"],
                "2alpha0 = " + case["fixed_branch_affine"]["2alpha0"]["fraction"],
                "2a+d <= 2alpha0: " + str(case["fixed_branch_affine"]["2a_plus_d_le_2alpha0"]),
                "Necessary quadratic coefficients [y^2,y,1] = " + ", ".join(
                    case["fixed_branch_affine"]["necessary_quadratic_coefficients"][key]["fraction"]
                    for key in ("y_squared", "y", "constant")),
                "Final disposition: " + case["final_disposition"]["status"],
                "All original licenses remain; no attained survivor is inferred from a nonfiring upper.",
            ])
        lines.extend([
            "",
            "All numerical decisions used exact integers and Fraction values.",
            "The JSON contains the schema and all 940 compact per-stratum branch/saving arrays.",
            "The affine pass reused those exact rows, chose A in ties, and made no inventory call.",
            "No further case, root sample, adaptive Y, or automatic follow-up evaluation was used.",
        ])
    lines.append("Runtime diagnostics: " + json.dumps(header["runtime"], sort_keys=True))
    return "\n".join(lines) + "\n"


def main() -> int:
    started = time.monotonic()
    here = Path(__file__).resolve().parent
    event_path = here / EVENT_FILE
    json_path, text_path = here / "root_pair_capacity.json", here / "root_pair_capacity.txt"
    output_paths = (event_path, json_path, text_path)
    if any(path.exists() for path in output_paths):
        print("invalid_input: output/checkpoint already exists; nothing overwritten; no rerun",
              file=sys.stderr, flush=True)
        return 2
    # Reserve the event and both final names before inventory work. Any partial
    # or interrupted invocation leaves these names reserved, without retry logic.
    streams: list[Any] = []
    try:
        for path in output_paths:
            streams.append(path.open("xb"))
    except OSError as exc:
        for stream in streams:
            stream.close()
        print("invalid_input: exclusive output reservation failed; preserve any reservation: "
              + type(exc).__name__, file=sys.stderr, flush=True)
        return 2
    event_stream, json_stream, text_stream = streams
    events = EventLog(event_stream, started)
    rows: list[list[Any]] = []
    case_results: list[dict[str, Any]] = []
    failure = None
    resource_module = None
    proof_inputs = (
        (PROOF_FILE, PROOF_BYTES, PROOF_SHA256, PROOF_BLOB),
        (ANALYTIC_REVIEW_FILE, ANALYTIC_REVIEW_BYTES, ANALYTIC_REVIEW_SHA256, ANALYTIC_REVIEW_BLOB),
        (VR_PROOF_FILE, VR_PROOF_BYTES, VR_PROOF_SHA256, VR_PROOF_BLOB),
        (VR_REVIEW_FILE, VR_REVIEW_BYTES, VR_REVIEW_SHA256, VR_REVIEW_BLOB),
    )
    header: dict[str, Any] = {
        "status": "not_completed",
        "semantic_status": "numeric certificate only; mathematical use requires the pinned TP and VR acceptances",
        "proof_candidate_blob": PROOF_BLOB, "proof_candidate_sha256": PROOF_SHA256,
        "analytic_review_blob": ANALYTIC_REVIEW_BLOB,
        "variable_root_candidate_blob": VR_PROOF_BLOB,
        "variable_root_review_blob": VR_REVIEW_BLOB,
        "FR03_blob": FR03_BLOB, "FR04_blob": FR04_BLOB,
        "computation_contract_blob": COMPUTATION_CONTRACT_BLOB,
        "M17_candidate_blob": M17_PROOF_BLOB, "M17_independent_receipt_blob": M17_REVIEW_BLOB,
        "M17_JSON_input_sha256": M17_JSON_SHA256,
        "frozen_input_manifest": [
            {"filename": name, "bytes": size, "sha256": sha, "git_blob": blob}
            for name, size, sha, blob in (*proof_inputs,
                ("root_source_capacity.json", M17_JSON_BYTES, M17_JSON_SHA256, M17_JSON_BLOB))
        ],
        "script_sha256": "unavailable", "script_git_blob": "unavailable",
        "python": platform.python_version(),
        "fixed_domain": {"cases": [list(c) for c in CASES], "runs": [1, 47],
                         "heights": [0, 9], "expected_strata": EXPECTED_STRATA},
        "case_tuple_columns": ["ell", "Y_n", "Y_d", "gate_n", "gate_d"],
        "limits": {"wall_budget_seconds": WALL_BUDGET_SECONDS, "wall_alarm_seconds": WALL_ALARM_SECONDS,
                   "cpu_soft_seconds": CPU_SOFT_SECONDS, "cpu_hard_seconds": CPU_HARD_SECONDS,
                   "address_space_bytes": MEMORY_BYTES, "allowed_invocations": 1},
        "c0": rational(C0), "alpha0": rational(ALPHA0),
        "progress_event_file": EVENT_FILE,
        "progress_policy": "exclusive file; flushed/fsynced start and ten-stratum chunks before further inventory",
        "completion_requires_final_matching_event_and_exit_zero": True,
        "stratum_columns": STRATUM_COLUMNS,
        "stratum_note": "A/P/J/used/saving pairs include the source-height factor 2^-h; J is null off gate",
        "branch_legend": {"joint": "safe-gate TP.21", "pair": "TP.12 smaller off gate",
                          "baseline": "M17 A smaller off gate", "tie": "A=P off gate; choose A"},
        "coefficient_pass": "fixed saved branches only; no inventory calls, root samples, solving or reoptimization",
    }
    try:
        script_raw = Path(__file__).read_bytes()
        header["script_sha256"] = hashlib.sha256(script_raw).hexdigest()
        header["script_git_blob"] = git_blob(script_raw)
        header["script_bytes"] = len(script_raw)
        events.emit("start", metadata=header,
                    checkpoint_status="invocation reserved; no inventory has run")
        print("TP.25 invocation reserved; start checkpoint flushed; only ell=39,40 and 940 strata",
              flush=True)
        require(len(sys.argv) == 1, "invalid_input", "No CLI parameters or domain changes are allowed")
        require(sys.version_info[:2] == (3, 12), "invalid_input", "Python 3.12 is required")
        resource_module = install_limits(started)
        require(ALPHA0 == EXPECTED_ALPHA0, "invalid_formula", "Source lower constant check failed")
        for name, size, sha, blob in proof_inputs:
            frozen_bytes(here / name, size, sha, blob)
            events.emit("input_verified", filename=name, bytes=size, sha256=sha, git_blob=blob)
        baselines = read_baselines(here)
        events.emit("baseline_input_verified", filename="root_source_capacity.json",
                    bytes=M17_JSON_BYTES, sha256=M17_JSON_SHA256, git_blob=M17_JSON_BLOB,
                    baselines={str(ell): pair(value) for ell, value in baselines.items()},
                    limits_installed=True, inventory_calls_so_far=0)
        print("TP.25 five frozen inputs verified; exact M17 rows 39/40 loaded; inventory begins",
              flush=True)
        for config in CASES:
            result = evaluate_case(config, baselines[config[0]], rows, events)
            case_results.append(result)
            events.emit("case_complete", case=result,
                        provisional_until_complete_event_and_exit_zero=True)
        require(len(rows) == EXPECTED_STRATA and len(case_results) == 2,
                "invalid_formula", "Fixed evaluation domain not completed")
        require(all(len(row) == len(STRATUM_COLUMNS) for row in rows),
                "invalid_formula", "Compact stratum schema length mismatch")
        saved_branch_corollaries(rows, case_results, events)
    except StopEvaluation as exc:
        failure = {"kind": exc.kind, "message": str(exc), "context": exc.context}
    except MemoryError:
        failure = {"kind": "resource_limit", "message": "Memory limit reached"}
    except (OSError, ValueError, TypeError, KeyError) as exc:
        failure = {"kind": "invalid_execution", "message": str(exc)[:1000],
                   "exception_type": type(exc).__name__}
    except Exception as exc:
        failure = {"kind": "invalid_execution", "message": str(exc)[:1000],
                   "exception_type": type(exc).__name__}
    finally:
        arm_report_deadline(started)
    if failure is not None:
        try:
            events.emit("failure", failure=failure, completed_stratum_count=len(rows),
                        persisted_stratum_count=events.persisted_rows,
                        uncheckpointed_first_index=events.persisted_rows,
                        uncheckpointed_strata=rows[events.persisted_rows:],
                        mathematical_disposition="none", automatic_rerun=False)
        except Exception as exc:
            failure = {"kind": "invalid_execution", "message": "Failure checkpoint could not be flushed",
                       "exception_type": type(exc).__name__, "original_failure": failure}
    header["status"] = "completed_exact_formula_evaluation" if failure is None else "failed_no_mathematical_disposition"
    header["completed_stratum_count"] = len(rows)
    header["cases"] = case_results if failure is None else []
    header["failure"] = failure
    header["persisted_stratum_count_before_final_output"] = events.persisted_rows
    header["event_sequence_before_final_output"] = events.sequence
    header["inventory_cache"] = inventory.cache_info()._asdict()
    header["runtime"] = {"elapsed_wall_seconds_before_report": f"{time.monotonic() - started:.6f}"}
    if resource_module is not None:
        usage = resource_module.getrusage(resource_module.RUSAGE_SELF)
        header["runtime"].update({"peak_rss_kib_linux": usage.ru_maxrss,
                                  "user_cpu_seconds": f"{usage.ru_utime:.6f}",
                                  "system_cpu_seconds": f"{usage.ru_stime:.6f}"})
    try:
        output_bytes = encode_output(header, rows)
        output_sha = hashlib.sha256(output_bytes).hexdigest()
        report = readable(header, output_sha)
        report_bytes = report.encode("utf-8")
        json_stream.write(output_bytes)
        json_stream.flush()
        os.fsync(json_stream.fileno())
        text_stream.write(report_bytes)
        text_stream.flush()
        os.fsync(text_stream.fileno())
        json_stream.close()
        text_stream.close()
        events.emit("complete" if failure is None else "failed_final_artifacts_written",
                    status=header["status"], completed_stratum_count=len(rows),
                    json_filename=json_path.name, json_bytes=len(output_bytes),
                    json_sha256=output_sha, json_git_blob=git_blob(output_bytes),
                    text_filename=text_path.name, text_bytes=len(report_bytes),
                    text_sha256=hashlib.sha256(report_bytes).hexdigest(),
                    text_git_blob=git_blob(report_bytes),
                    required_exit_code=0 if failure is None else 2,
                    mathematical_disposition="conditional exact certificate" if failure is None else "none")
        event_stream.close()
        print(report, end="", flush=True)
        if hasattr(signal, "setitimer"):
            signal.setitimer(signal.ITIMER_REAL, 0)
    except Exception as exc:
        for stream in streams:
            stream.close()
        print("invalid_execution: output write failed; preserve partial artifacts; no rerun: "
              + type(exc).__name__, file=sys.stderr, flush=True)
        return 2
    return 0 if failure is None else 2


if __name__ == "__main__":
    raise SystemExit(main())
