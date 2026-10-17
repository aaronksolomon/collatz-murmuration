"""CPR1/23 repaired ASH04/35 E1 saved-return calibration.

Attributed source: ASH04/35 blob 8d27200bbe506c8c300db04cefdfc14d22d7ec7a.
Repairs: streamed durable output, bounded inputs and validated connector metadata.

Python 3.12 stdlib only. No source search, no whole-cycle certification.
Use the tracked CPR1/14 witnesses through --witnesses PATH. Author-side
tests may construct fixed tiny data. Empirical execution is Codex-owned.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path

U = 137_528_045_312
Z = 80_448_749_305
MIN_STATE = 1 << 71
ROOT_LO = MIN_STATE + 3
ROOT_HI = 1 << 75
MAX_STEPS = 2048
MAX_ROWS = 1_000_000
WITNESS_GIT_SHA = "c5e3bbc5a82c7084521b7fdcd2211f48fbfee98d"


def step(x: int) -> tuple[int, int]:
    if x <= 0 or x % 2 != 1:
        raise ValueError("positive odd required")
    n = 3 * x + 1
    e = (n & -n).bit_length() - 1
    return n >> e, e


def iterate(x: int, exponents: list[int], *, max_bits: int = 512) -> list[int]:
    if x.bit_length() > max_bits:
        raise ValueError("root state bit ceiling")
    states = [x]
    for j, e in enumerate(exponents):
        v, actual = step(states[-1])
        if v.bit_length() > max_bits:
            raise ValueError(f"state bit ceiling at {j + 1}")
        if actual != e:
            raise ValueError(f"wrong observed exponent at {j}: {e}/{actual}")
        states.append(v)
    return states


def cylinder(exponents: list[int], terminal_mod4: int | None = None) -> dict:
    """Affine odd-terminal native cylinder, or terminal reset modulo 4."""
    if terminal_mod4 not in (None, 1, 3):
        raise ValueError("invalid odd terminal marker")
    if not exponents or any(type(e) is not int or e < 1 for e in exponents):
        raise ValueError("nonempty positive odd-exponent word required")
    C = 0
    E = 0
    for e in exponents:
        C = 3 * C + (1 << E)
        E += e
    modulus = 1 << (E + (2 if terminal_mod4 is not None else 1))
    target = 3 if terminal_mod4 == 3 else 1
    residue = ((target << E) - C) * pow(pow(3, len(exponents), modulus), -1, modulus) % modulus
    return {
        "odd_steps": len(exponents),
        "physical_exponent": E,
        "affine_C": C,
        "D": (1 << E) - 3 ** len(exponents),
        "modulus": modulus,
        "source_residue": residue,
    }


def nearest(c: dict, low: int, high: int) -> dict:
    """Exact nearest native cylinder root in inclusive integer interval."""
    if low < 1 or low > high:
        raise ValueError("positive nonempty source interval required")
    a, m, C, D = c["source_residue"], c["modulus"], c["affine_C"], c["D"]
    lo = (low - a + m - 1) // m
    hi = (high - a) // m
    if lo > hi:
        return {"status": "EMPTY_WINDOW", "count": 0}
    # return=(C-D*x)/2**E, and x must have correct native source class.
    # nearest index to C/D in a+m*k, with D potentially negative.
    if D == 0:
        raise ValueError("degenerate nonpositive physical determinant")
    E = c["physical_exponent"]
    target_num = C - D * a
    target_den = D * m
    floor_idx = target_num // target_den
    choices = {lo, hi, max(lo, min(hi, floor_idx)), max(lo, min(hi, floor_idx + 1))}
    candidates = []
    for k in choices:
        x = a + m * k
        numerator = C - D * x
        if numerator % (1 << E):
            raise ValueError("cylinder did not divide")
        candidates.append((abs(numerator // (1 << E)), x, k, numerator // (1 << E)))
    error, x, k, signed = min(candidates)
    return {
        "status": "NONEMPTY",
        "count": hi - lo + 1,
        "min_abs_return": str(error),
        "best_source": str(x),
        "best_index": k,
        "signed_return": str(signed),
        "parity_floor": error == 2,
        "calibration_only": True,
    }


def canonical_prefix(root: int, states: list[int], exponents: list[int]) -> dict:
    B = 0
    first = None
    if root < ROOT_LO or root >= ROOT_HI or root % 2 == 0:
        first = {"phase": 0, "predicate": "root_necessary_band"}
    heights = [0]
    for t, e in enumerate(exponents):
        B += e
        h = t + 1 + ((t + 1) * Z) // U - B
        heights.append(h)
        x = states[t + 1]
        if first is None and (h < 0 or x < MIN_STATE or not ((1 << h) * root < x < (1 << (h + 1)) * root)):
            first = {"phase": t + 1, "predicate": "height_or_floor_or_minimum", "height": h, "state": str(x)}
    return {
        "first_necessary_failure": first,
        "height_range": [min(heights), max(heights)],
        "S129_license": "UNOBSERVED",
        "original_ARR_selection": "UNOBSERVED",
    }


def validate_observed_word(es: list[int], max_steps: int, segment_limit: int) -> None:
    if len(es) > max_steps or len(es) > 2048:
        raise ValueError("step ceiling")
    if any(type(e) is not int or e < 1 for e in es) or sum(es) > 4096:
        raise ValueError("exponent ceiling or invalid word")
    if not 0 <= segment_limit <= 2:
        raise ValueError("saved comparison supports at most two segments per root")


def analyze_witness(item: dict, *, segment_limit: int = 2, max_steps: int = 2048) -> dict:
    root = int(item["root"])
    es = item["exponents"]
    validate_observed_word(es, max_steps, segment_limit)
    states = iterate(root, es)
    core = canonical_prefix(root, states, es)
    # Deterministic, bounded, documented segments: source s, first next reset,
    # and next locally eligible equal-length source from saved witness record.
    segments = []
    for pair in item.get("same_length_positive_gaps", [])[:segment_limit]:
        a = int(pair["reset_phase"])
        b = int(pair["next_source_phase"])
        if not (0 <= a < b <= len(es)):
            raise ValueError("bad segment bounds")
        upstream = int(pair["source_phase"])
        if not 0 <= upstream <= a or pair["word"] != es[a:b] or int(pair["gap"]) != b - a:
            raise ValueError("saved connector metadata mismatch")
        word = es[a:b]
        start = states[a]
        end = states[b]
        C = cylinder(word, 3 if b < len(es) and es[b] == 1 else None)
        if start % C["modulus"] != C["source_residue"]:
            raise ValueError("actual integer not in exact cylinder")
        if list(map(int, pair["clock"])) != [C["affine_C"], 3 ** len(word)]:
            raise ValueError("saved connector clock mismatch")
        delta = end - start
        D = C["D"]
        E = C["physical_exponent"]
        if (C["affine_C"] - D * start) != delta * (1 << E):
            raise ValueError("affine return mismatch")
        # Inclusive physical source window exactly one observed numerical source:
        # a calibration that never optimizes or samples other roots.
        optimum = nearest(C, start, start)
        baseline = {"window": "observed_singleton", **optimum}
        # predeclared one-letter edits at index 0: e=1 ->2 or e>=2 ->1.
        # Rebuild actual successor from unchanged physical numeric source.
        changed = [(2 if word[0] == 1 else 1), *word[1:]]
        x = start
        observed_prefix = 0
        for e in changed:
            y, e_actual = step(x)
            if e_actual != e:
                break
            x = y
            observed_prefix += 1
        repair = {
            "edit_positions": [0],
            "new_first_exponent": changed[0],
            "retained_start_integer": str(start),
            "complete_modified_word_attained": observed_prefix == len(changed),
            "first_failed_index": None if observed_prefix == len(changed) else observed_prefix,
            "lawful_under_retained_actual_word": observed_prefix == len(changed),
            "new_return": str(x - start) if observed_prefix == len(changed) else "UNOBSERVED",
            "failure_reason": None if observed_prefix == len(changed) else "wrong_exact_odd_valuation",
        }
        segments.append(
            {
                "upstream_saved_source_phase": upstream,
                "segment_kind": "reset_to_next_source_connector",
                "saved_packet_label_status": "not independently certified as original ARR",
                "connector_metadata_validated": True,
                "start_phase": a,
                "end_phase": b,
                "odd_steps": b - a,
                "physical_exponent": E,
                "source": str(start),
                "end": str(end),
                "signed_return": str(delta),
                "abs_return": str(abs(delta)),
                "relative_return_num": str(delta),
                "relative_return_den": str(start),
                "fixed_point_num": str(C["affine_C"]),
                "fixed_point_den": str(D),
                "native_cylinder_modulus": str(C["modulus"]),
                "native_cylinder_residue": str(C["source_residue"]),
                "baseline": baseline,
                "fixed_one_letter_repair": repair,
                "FR04_R7_activation": {
                    "actual_attained_local_gap": "VERIFIED",
                    "licensed_root": "UNOBSERVED",
                    "original_selected_pair": "UNOBSERVED",
                    "global_matched_later_weight_upper": "UNOBSERVED",
                },
                "source_Git_witness": item["seed_id"],
            }
        )
    return {
        "seed_id": item["seed_id"],
        "root": str(root),
        "observed_steps": len(es),
        "first_failure": core["first_necessary_failure"],
        "canonical": core,
        "segments": segments,
        "sampling": "SAVED_BIASED_PREFIX_ONLY",
        "declared_pairs": len(item.get("same_length_positive_gaps", [])),
        "unscored_pairs": max(0, len(item.get("same_length_positive_gaps", [])) - segment_limit),
    }


def load_witnesses(path: Path) -> list[dict]:
    if path.stat().st_size > 2 * 1024 * 1024:
        raise ValueError("input byte ceiling")
    raw = path.read_bytes()
    gitsha = hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()
    if gitsha != WITNESS_GIT_SHA:
        raise ValueError("source Git blob does not match pinned witnesses")
    items = json.loads(raw)
    if not isinstance(items, list) or len(items) > 2048:
        raise ValueError("input root ceiling")
    return items


def atomic_status(path: Path, status: dict) -> None:
    temporary = path.with_suffix(".tmp")
    temporary.write_text(json.dumps(status, sort_keys=True, indent=2) + "\n")
    temporary.replace(path)


def stream_items(
    items: list[dict], output_dir: Path, *, max_seeds: int = 3, max_steps: int = 2048, analyzer=None
) -> dict:
    """Write each completed seed before beginning another; preserve failure status."""
    if not 1 <= max_seeds <= 2048 or not 1 <= max_steps <= 2048 or len(items) > 2048:
        raise ValueError("illegal bounds")
    analyzer = analyze_witness if analyzer is None else analyzer
    output_dir.mkdir(parents=True, exist_ok=True)
    status = {
        "status": "running",
        "completed_roots": 0,
        "attempted_roots": 0,
        "observed_steps": 0,
        "segments": 0,
        "unscored_pairs": 0,
        "output_bytes": 0,
        "unprocessed_roots": len(items),
        "scope": "saved calibration only",
    }
    status_path = output_dir / "status.json"
    with (output_dir / "results.jsonl").open("x", encoding="utf-8") as out:
        atomic_status(status_path, status)
        try:
            for item in items[:max_seeds]:
                status["attempted_roots"] += 1
                atomic_status(status_path, status)
                row = analyzer(item, max_steps=max_steps)
                raw = json.dumps(row, sort_keys=True) + "\n"
                if status["output_bytes"] + len(raw.encode()) > 2 * 1024 * 1024:
                    raise ValueError("output byte ceiling")
                out.write(raw)
                out.flush()
                os.fsync(out.fileno())
                status["completed_roots"] += 1
                status["unprocessed_roots"] -= 1
                status["observed_steps"] += row["observed_steps"]
                status["segments"] += len(row["segments"])
                status["unscored_pairs"] += row["unscored_pairs"]
                status["output_bytes"] += len(raw.encode())
                atomic_status(status_path, status)
                print(json.dumps(status, sort_keys=True), flush=True)
            status["status"] = "complete" if not status["unprocessed_roots"] else "partial: root cap"
        except BaseException as exc:
            status["status"] = "partial: failure or interruption"
            status["error"] = f"{type(exc).__name__}: {exc}"
            raise
        finally:
            atomic_status(status_path, status)
    return status


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--witnesses", type=Path, required=True)
    ap.add_argument("--output-dir", type=Path, required=True)
    ap.add_argument("--max-seeds", type=int, default=3)
    ap.add_argument("--max-steps", type=int, default=2048)
    args = ap.parse_args()
    result = stream_items(
        load_witnesses(args.witnesses), args.output_dir, max_seeds=args.max_seeds, max_steps=args.max_steps
    )
    print(json.dumps(result, sort_keys=True), flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
