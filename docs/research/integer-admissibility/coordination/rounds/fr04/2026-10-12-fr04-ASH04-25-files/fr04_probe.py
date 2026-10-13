"""FR04 finite *odd-to-odd* trajectory and local reset recovery probe (candidate).

This is NOT a cycle finder, a proof of S129 head licensing, or an ARR selector.
Output retains observed facts and labels unobserved global predicates. Python 3.12.
"""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction
from hashlib import sha256, sha512
import json
from math import gcd
from pathlib import Path
import time
from typing import Any, Callable, Iterable

N = 217_976_794_617
U = 137_528_045_312
Z = 80_448_749_305
ROOT_LOW = (1 << 71) + 3
ROOT_HIGH = 1 << 75
MIN_STATE = 1 << 71
MAX_SEEDS = 2048
MAX_PER_SEED = 20_000
MAX_TOTAL = 2_000_000
MAX_WALL_SECONDS = 300


def odd_step(x: int) -> tuple[int, int]:
    """One exact accelerated *odd-to-odd* 3x+1 step, not (3x+1)/2."""
    if isinstance(x, bool) or not isinstance(x, int) or x < 1 or x % 2 != 1:
        raise ValueError("x must be a positive odd integer")
    numerator = 3 * x + 1
    exponent = (numerator & -numerator).bit_length() - 1
    y = numerator >> exponent
    if exponent < 1 or y < 1 or y % 2 != 1:
        raise ArithmeticError("odd successor was not positive and odd")
    return y, exponent


def canonical(s: int, b: int) -> tuple[int, int, int]:
    """Return (U_s,q_s,L_s) for the actual root-relative phase s."""
    if s < 0 or s > U or b < 0:
        raise ValueError("phase/B outside fixed row")
    q, residue = divmod(s * Z, U)
    return q, residue, s + q - b


def floor_matches(x: int, root: int, height: int) -> bool:
    """Exact floor(log2(x/root))=height, with no floating-point."""
    if height < 0 or x < 1 or root < 1:
        return False
    # Avoid enormous shifts for noncandidate input.
    if height + root.bit_length() > x.bit_length() + 2:
        return False
    return root << height <= x < root << (height + 1)


def affine_prefix(word: Iterable[int]) -> tuple[int, int, int]:
    """(odd steps k, total exponent E, numerator C), FR03-R1.1."""
    e_total = 0
    c = 0
    k = 0
    for e in word:
        if isinstance(e, bool) or not isinstance(e, int) or e < 1:
            raise ValueError("odd exponents must be positive integers")
        c = 3 * c + (1 << e_total)
        e_total += e
        k += 1
    return k, e_total, c


def odd_prefix_cylinder(word: tuple[int, ...]) -> tuple[int, int]:
    """Exact x mod 2^(E+1) for odd terminal after a fixed odd-exponent word.

    This is a necessary/finite path cylinder, NOT an S129 license.
    """
    k, e_total, c = affine_prefix(word)
    if k == 0:
        raise ValueError("empty head word")
    modulus = 1 << (e_total + 1)
    residue = ((1 << e_total) - c) * pow(3, -k, modulus) % modulus
    return residue, modulus


def validate_head_word(word: tuple[int, ...]) -> tuple[int, int]:
    k, total, _ = affine_prefix(word)
    if not 1 <= k <= 34 or word[0] != 1:
        raise ValueError("root prefix must begin e0=1 and cross34 by step34")
    if max(word) > 77:
        raise ValueError("75-bit root cannot realize such a large head exponent")
    if not sum(word[:-1]) < 34 <= total:
        raise ValueError("head word must record the first crossing of 34")
    return odd_prefix_cylinder(word)


def progression(lower: int, upper: int, residue: int, modulus: int) -> tuple[int, int]:
    """Return first progression member and exact count inside [lower,upper)."""
    if modulus < 1 or upper <= lower:
        raise ValueError("invalid interval/modulus")
    first = lower + ((residue - lower) % modulus)
    return first, 0 if first >= upper else 1 + (upper - 1 - first) // modulus


def hash_rank(label: str, modulus: int) -> int:
    """Uniform hash-to-range by rejection; no modulo bias or random global state."""
    if modulus < 1:
        raise ValueError("empty population")
    if modulus == 1:
        return 0
    size = max(64, ((modulus.bit_length() + 7) // 8))
    space = 1 << (8 * size)
    cutoff = space - space % modulus
    counter = 0
    while True:
        parts = []
        index = 0
        while len(parts) * 64 < size:
            parts.append(sha512(f"{label}|{counter}|{index}".encode()).digest())
            index += 1
        value = int.from_bytes(b"".join(parts)[:size], "big")
        if value < cutoff:
            return value % modulus
        counter += 1


@dataclass(frozen=True)
class Stratum:
    name: str
    lower: int
    upper: int
    head_word: tuple[int, ...]
    authority: str
    provenance: dict[str, str]
    residue: int
    modulus: int
    first: int
    count: int


def parse_stratum(raw: dict[str, Any], *, development: bool) -> Stratum:
    name = str(raw["id"])
    lower, upper = int(raw["lower"]), int(raw["upper"])
    if lower < ROOT_LOW or upper > ROOT_HIGH or lower >= upper:
        raise ValueError(f"{name}: numerical root range not within FR04 necessary envelope")
    word = tuple(int(e) for e in raw["head_exponents"])
    residue, modulus = validate_head_word(word)
    authority = str(raw["authority"])
    if authority == "source_claimed_S129":
        provenance = dict(raw.get("provenance", {}))
        for field in ("source_path", "git_blob", "class_id", "license_hypotheses"):
            if not provenance.get(field):
                raise ValueError(f"{name}: missing license evidence {field}")
        # Source license is an EXTERNAL CLAIM, never certified by this program.
    elif authority == "necessary_only_development" and development:
        provenance = dict(raw.get("provenance", {}))
    else:
        raise ValueError(f"{name}: nonlicensed stratum requires explicit --development")
    first, count = progression(lower, upper, residue, modulus)
    return Stratum(name, lower, upper, word, authority, provenance, residue, modulus,
                   first, count)


def validate_config(raw: dict[str, Any], *, development: bool = False) -> tuple[dict[str, Any], list[Stratum]]:
    if raw.get("schema") != "fr04_probe_config_v1":
        raise ValueError("schema must be fr04_probe_config_v1")
    cfg = dict(raw)
    defaults = {"max_seeds": 128, "max_odd_steps_per_seed": 1024,
                "max_total_odd_steps": 100_000, "max_wall_seconds": 300,
                "max_bits": 256, "recovery_steps": 256, "chunk_steps": 64,
                "stop_on_root_gate_failure": True, "sampling_salt": "fixed-v1"}
    for key, value in defaults.items():
        cfg.setdefault(key, value)
    for key, ceiling in (("max_seeds", MAX_SEEDS), ("max_odd_steps_per_seed", MAX_PER_SEED),
                         ("max_total_odd_steps", MAX_TOTAL), ("max_wall_seconds", MAX_WALL_SECONDS)):
        value = cfg[key]
        if isinstance(value, bool) or not isinstance(value, int) or not 1 <= value <= ceiling:
            raise ValueError(f"{key} must be 1..{ceiling}")
    if isinstance(cfg["max_bits"], bool) or not isinstance(cfg["max_bits"], int) or not 76 <= cfg["max_bits"] <= 4096:
        raise ValueError("max_bits must be 76..4096")
    if isinstance(cfg["recovery_steps"], bool) or not isinstance(cfg["recovery_steps"], int) or not 1 <= cfg["recovery_steps"] <= 4096:
        raise ValueError("recovery_steps must be 1..4096")
    if isinstance(cfg["chunk_steps"], bool) or not isinstance(cfg["chunk_steps"], int) or not 1 <= cfg["chunk_steps"] <= 1024:
        raise ValueError("chunk_steps must be 1..1024")
    if not isinstance(cfg["stop_on_root_gate_failure"], bool):
        raise ValueError("stop_on_root_gate_failure must be bool")
    if not cfg.get("run_id") or not cfg.get("sampling_salt"):
        raise ValueError("run_id and sampling_salt required")
    strata = [parse_stratum(row, development=development) for row in cfg.get("strata", [])]
    if len(set(s.name for s in strata)) != len(strata):
        raise ValueError("duplicate stratum id")
    return cfg, strata


def feasibility(cfg: dict[str, Any], strata: list[Stratum]) -> dict[str, Any]:
    good = [s for s in strata if s.count > 0]
    if not good:
        status = "blocked_no_nonempty_head_class"
    elif all(s.authority == "source_claimed_S129" for s in good):
        status = "ready_external_license_claim_unverified"
    elif all(s.authority == "necessary_only_development" for s in good):
        status = "ready_unlicensed_development"
    else:
        status = "ready_mixed_external_claim_and_unlicensed_development"
    return {"status": status, "strata": [{"id": s.name, "authority": s.authority,
              "interval": [str(s.lower), str(s.upper)], "class_id": s.provenance.get("class_id"),
              "head_crossing": len(s.head_word), "modulus": str(s.modulus),
              "residue": str(s.residue), "candidate_count": str(s.count)} for s in strata],
            "horizon_access": {"full_cycle_u": False, "original_ARR_mass": False,
              "GNP6_s_ge_80000": cfg["max_odd_steps_per_seed"] >= 80_000,
              "CB10_s_ge_8000000": cfg["max_odd_steps_per_seed"] >= 8_000_000},
            "license_verified_by_code": False,
            "sampling_bias": "equal-stratum deterministic sample, not uniform over full root interval"}


def stratum_seed(stratum: Stratum, local_index: int, salt: str) -> int:
    if stratum.count == 0:
        raise ValueError("empty stratum")
    # Deterministic full-period affine permutation of residue-class ranks.
    offset = hash_rank(f"offset|{salt}|{stratum.name}", stratum.count)
    stride = 1 if stratum.count == 1 else 1 + hash_rank(f"stride|{salt}|{stratum.name}", stratum.count - 1)
    while gcd(stride, stratum.count) != 1:
        stride = stride % stratum.count + 1
    rank = (offset + local_index * stride) % stratum.count
    return stratum.first + rank * stratum.modulus


@dataclass
class Trace:
    root: int
    states: list[int]
    exponents: list[int]
    prefix_sums: list[int]
    gates: list[bool]
    first_failure: dict[str, Any] | None
    head_index: int | None
    reason: str


def state_gates(root: int, s: int, x: int, b: int, *, min_required: bool) -> tuple[str, ...]:
    _, _, height = canonical(s, b)
    bad = []
    if s == 0 and root % 4 != 3:
        bad.append("root_e0_not_1_possible")
    if height < 0:
        bad.append("negative_height")
    if not floor_matches(x, root, height):
        bad.append("physical_floor")
    if min_required and x < MIN_STATE:
        bad.append("minimum_state")
    return tuple(bad)


def trace_seed(root: int, *, max_steps: int, max_bits: int, stop_on_failure: bool,
               min_required: bool = True,
               chunk: Callable[[int, int, tuple[int, ...], int], None] | None = None,
               chunk_steps: int = 64) -> Trace:
    if root < 1 or root % 2 != 1:
        raise ValueError("seed must be positive odd")
    if not 1 <= chunk_steps <= 1024:
        raise ValueError("invalid chunk_steps")
    states = [root]
    exps: list[int] = []
    sums = [0]
    first_failure = None
    initial_bad = state_gates(root, 0, root, 0, min_required=min_required)
    gates = [not initial_bad]
    if initial_bad:
        first_failure = {"phase": 0, "reasons": list(initial_bad)}
        if stop_on_failure:
            return Trace(root, states, exps, sums, gates, first_failure, None, "root_gate_failure")
    head_index = None
    seen = {root}
    chunk_start, chunk_before_b, block = 0, 0, []
    reason = "horizon_censored"
    for _ in range(max_steps):
        x = states[-1]
        y, e = odd_step(x)
        exps.append(e)
        block.append(e)
        sums.append(sums[-1] + e)
        states.append(y)
        s = len(exps)
        if head_index is None and sums[-1] >= 34:
            head_index = s
        bad = state_gates(root, s, y, sums[-1], min_required=min_required)
        if s == 1 and exps[0] != 1:
            bad += ("root_first_exponent_not_1",)
        valid = gates[-1] and not bad
        gates.append(valid)
        if bad and first_failure is None:
            first_failure = {"phase": s, "reasons": list(bad)}
        if len(block) >= chunk_steps or s == max_steps:
            if chunk is not None:
                chunk(chunk_start, states[chunk_start], tuple(block), chunk_before_b)
            chunk_start, chunk_before_b, block = s, sums[-1], []
        if y.bit_length() > max_bits:
            reason = "bit_limit"
        elif y in seen:
            reason = "repeat_observed"
        elif bad and stop_on_failure:
            reason = "root_gate_failure"
        if reason != "horizon_censored":
            break
        seen.add(y)
    if block and chunk is not None:
        chunk(chunk_start, states[chunk_start], tuple(block), chunk_before_b)
    return Trace(root, states, exps, sums, gates, first_failure, head_index, reason)


def packets(trace: Trace) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    e, states, b = trace.exponents, trace.states, trace.prefix_sums
    completed: list[dict[str, Any]] = []
    censored: list[dict[str, Any]] = []
    for s in range(1, len(e)):
        if e[s] != 1 or e[s - 1] < 2:
            continue  # Must observe the preceding positive reset marker.
        t = s
        while t < len(e) and e[t] == 1:
            t += 1
        r = t - s
        v = t
        while v < len(e) and e[v] >= 2:
            v += 1
        ell = v - t
        if ell == 0:
            if v == len(e):
                censored.append({"source_phase": s, "observed_exponents": e[s:v],
                                 "reason": "positive_run_not_started_at_horizon"})
            continue
        if v >= len(e):  # No observed *next* reset exponent-one marker.
            censored.append({"source_phase": s, "observed_exponents": e[s:v],
                             "reason": "next_reset_marker_not_observed"})
            continue
        q = sum(j - 2 for j in e[t:v])
        E = b[v] - b[s]
        uval, phase, h = canonical(s, b[s])
        y, x = states[v], states[s]
        R = v - s
        ceil_num = 3**R * (x + 1)
        predicted_y = 2 * ((ceil_num + (1 << (E + 1)) - 1) // (1 << (E + 1))) - 1
        if predicted_y != y:
            raise ArithmeticError("observed complete word failed reset map identity")
        incoming = e[s - 54:s] if s >= 54 else None
        Cminus = sum(j - 1 for j in incoming) if incoming is not None else None
        head_gamma = (sum(j - 1 for j in e[trace.head_index:s-54])
                      if trace.head_index is not None and s >= trace.head_index + 54 else None)
        shape = 1 <= r <= 47 and 1 <= ell <= 44 and q >= 0 and 2*ell+5*q <= 3*r+29
        eligible = shape and 0 <= h <= 9 and trace.gates[v] and incoming is not None
        completed.append({"source_phase": s, "source_integer": str(x),
                          "source_B": b[s], "source_U": uval, "source_q": phase,
                          "source_height": h, "start_marker_observed": True,
                          "next_reset_phase": v, "next_reset_integer": str(y),
                          "r": r, "ell": ell, "Q": q, "R": R, "G": ell+q,
                          "E": E, "outgoing_exponents": e[s:v],
                          "incoming54": incoming, "Cminus": Cminus,
                          "head_Gamma": head_gamma,
                          "outgoing_captured_necessary": h >= 0 and E >= h + 75,
                          "local_shape_necessary": shape,
                          "candidate_prefix_gates_pass": trace.gates[v],
                          "local_observed_eligible": eligible,
                          "original_ARR_selection": "unobserved_global",
                          "canonical_weight": {"factor": "Lambda^-1", "pow2": b[s],
                                               "pow3_denominator": s}})
    return completed, censored


def relative_clock(exponents: list[int], start: int, end: int) -> Fraction:
    """(P_end-P_start)/(1/A_start), exact on a short observed interval."""
    if not 0 <= start <= end <= len(exponents):
        raise ValueError("invalid interval")
    factor = Fraction(1, 1)
    total = Fraction(0, 1)
    for e in exponents[start:end]:
        total += factor / 3
        factor *= Fraction(1 << e, 3)
    return total


def recovery_records(trace: Trace, all_packets: list[dict[str, Any]],
                     *, window: int) -> list[dict[str, Any]]:
    records = []
    eligible_packets = [p for p in all_packets if p["local_shape_necessary"]]
    # Local grammar is a weak observable; strong hypothetical-prefix eligibility
    # is a *separate* label. Never relabel post-failure packets as ARR-selected.
    for p in eligible_packets:
        v = p["next_reset_phase"]
        nxt = next((q for q in eligible_packets if v <= q["source_phase"] <= v + window), None)
        if nxt is None:
            status = ("none_in_fully_classified_window"
                      if len(trace.exponents) >= v + window + 92
                      else "right_censored_next_complete_packet")
            records.append({"source_phase": p["source_phase"], "image_phase": v,
                            "status": status, "observed_window_end": min(len(trace.exponents),v+window)})
            continue
        t = nxt["source_phase"]
        hpath = [canonical(j, trace.prefix_sums[j])[2] for j in range(v,t+1)]
        delta = relative_clock(trace.exponents, v, t)
        records.append({"source_phase": p["source_phase"], "image_phase": v,
                        "status": ("observed_prefix_consistent_recovery"
                                   if p["candidate_prefix_gates_pass"] and nxt["candidate_prefix_gates_pass"]
                                   else "observed_relaxed_recovery"),
                        "next_source_phase": t,
                        "next_source_integer": nxt["source_integer"],
                        "elapsed_odd_steps": t-v,
                        "intervening_surplus": sum(e-1 for e in trace.exponents[v:t]),
                        "height_min": min(hpath), "height_max": max(hpath),
                        "prefix_gates_pass": trace.gates[t],
                        "relative_clock": {"numerator": str(delta.numerator),
                                           "denominator": str(delta.denominator),
                                           "multiply_by": f"2^B_{v}/3^{v}"},
                        "recovery_predicates": "observed_local_only_not_ARR_selected"})
    return records


def encode(event: dict[str, Any]) -> str:
    return json.dumps(event, sort_keys=True, separators=(",", ":")) + "\n"


def run_probe(raw_config: dict[str, Any], output: Path, *, resume: bool = False,
              development: bool = False) -> dict[str, Any]:
    """Run a bounded prepared probe; this call is for later Codex-authorized use.

    Caller must not interpret externally claimed S129 licenses as source-verified.
    Partial step chunks are preserved; unfinished attempt is restarted on --resume.
    """
    cfg, strata = validate_config(raw_config, development=development)
    feasible = feasibility(cfg, strata)
    config_hash = sha256(json.dumps(raw_config, sort_keys=True).encode()).hexdigest()
    if output.exists() and not resume:
        raise FileExistsError("output exists; pass --resume to preserve and continue")
    finished: set[int] = set()
    previous_total = 0
    prior_mode: bool | None = None
    epochs: dict[int, int] = {}
    if resume and output.exists():
        for line in output.read_text().splitlines():
            event = json.loads(line)
            if event.get("config_hash") and event["config_hash"] != config_hash:
                raise ValueError("cannot resume with changed config")
            if event.get("type") == "run_session":
                if prior_mode is None:
                    prior_mode = event["development"]
                elif prior_mode != event["development"]:
                    raise ValueError("inconsistent historic development modes")
            if event.get("type") == "chunk":
                previous_total += len(event["exponents"])
            if event.get("type") in ("seed_end", "seed_rejected"):
                finished.add(event["attempt"])
            if event.get("type") == "seed_begin":
                ix = event["attempt"]
                epochs[ix] = max(epochs.get(ix, -1),event["epoch"])
    if prior_mode is not None and prior_mode != development:
        raise ValueError("cannot change development flag during resume")
    output.parent.mkdir(parents=True, exist_ok=True)
    started = time.monotonic()
    total_steps = previous_total
    passed = 0
    done = 0
    rejected = 0
    seen: set[int] = set()
    by_stratum = {s.name: {"attempted": 0, "rejected": 0, "completed": 0,
                            "root_prefix_gate_survivors": 0, "local_shape_packets": 0,
                            "packet_source_with_incoming54": 0}
                  for s in strata}
    first_failures: dict[str, int] = {}
    available = [s for s in strata if s.count]
    with output.open("a", encoding="utf-8") as handle:
        def emit(ev: dict[str, Any]) -> None:
            handle.write(encode(ev))
            handle.flush()
        emit({"type": "run_session", "run_id": cfg["run_id"], "config_hash": config_hash,
              "resume": resume, "development": development, "feasibility": feasible,
              "execution_scope": "bounded_probe_not_cycle_search"})
        if not available:
            emit({"type": "run_blocked", "reason": feasible["status"], "completed": 0})
            return {"blocked": feasible["status"], "steps": total_steps}
        assigned = {s.name:0 for s in available}
        for ix in range(cfg["max_seeds"]):
            s = available[ix % len(available)]
            local_ix = assigned[s.name]
            assigned[s.name] += 1
            seed = stratum_seed(s, local_ix, cfg["sampling_salt"])
            if ix in finished:
                seen.add(seed)
                continue
            if time.monotonic()-started >= cfg["max_wall_seconds"] or total_steps >= cfg["max_total_odd_steps"]:
                emit({"type": "run_partial", "reason": "wall_or_total_step_cap", "next_attempt": ix,
                      "total_observed_steps_including_restarts": total_steps})
                break
            epoch = epochs.get(ix, -1)+1
            by_stratum[s.name]["attempted"] += 1
            if seed in seen:
                rejected += 1
                by_stratum[s.name]["rejected"] += 1
                emit({"type":"seed_rejected", "attempt":ix, "reason":"duplicate_cross_stratum",
                      "stratum":s.name, "seed":str(seed)})
                continue
            seen.add(seed)
            emit({"type":"seed_begin", "attempt":ix, "epoch":epoch, "stratum":s.name,
                  "authority":s.authority, "seed":str(seed), "head_word":s.head_word,
                  "config_hash":config_hash})
            def chunk_cb(start_phase: int, start_x: int, exps: tuple[int,...], start_b: int) -> None:
                nonlocal total_steps
                total_steps += len(exps)
                emit({"type":"chunk", "attempt":ix, "epoch":epoch,
                      "start_phase":start_phase, "start_integer":str(start_x),
                      "start_B":start_b, "exponents":exps})
            trace = trace_seed(seed, max_steps=min(cfg["max_odd_steps_per_seed"],
                                                   cfg["max_total_odd_steps"]-total_steps),
                               max_bits=cfg["max_bits"], stop_on_failure=cfg["stop_on_root_gate_failure"],
                               chunk=chunk_cb, chunk_steps=cfg["chunk_steps"])
            actual_word = tuple(trace.exponents[:len(s.head_word)])
            head_status = ("not_observed_truncated" if len(actual_word) < len(s.head_word)
                           else "observed_match" if actual_word == s.head_word
                           else "observed_mismatch")
            records, censored = packets(trace)
            for p in records:
                emit({"type":"packet", "attempt":ix, "epoch":epoch, **p})
            for partial in censored:
                emit({"type": "packet_censored", "attempt": ix, "epoch": epoch, **partial})
            for event in recovery_records(trace, records, window=cfg["recovery_steps"]):
                emit({"type":"recovery", "attempt":ix, "epoch":epoch, **event})
            emit({"type":"seed_end", "attempt":ix, "epoch":epoch,
                  "steps":len(trace.exponents), "head_word_status":head_status,
                  "head_index":trace.head_index, "reason":trace.reason,
                  "first_gate_failure":trace.first_failure,
                  "complete_packets":len(records), "packet_censored":len(censored),
                  "local_shape_packets":sum(p["local_shape_necessary"] for p in records),
                  "original_selection_status":"not_observed_global",
                  "s129_license_verified_by_code":False})
            done += 1
            by_stratum[s.name]["completed"] += 1
            by_stratum[s.name]["local_shape_packets"] += sum(p["local_shape_necessary"] for p in records)
            by_stratum[s.name]["packet_source_with_incoming54"] += sum(p["incoming54"] is not None for p in records)
            if trace.first_failure is None:
                passed += 1
                by_stratum[s.name]["root_prefix_gate_survivors"] += 1
            else:
                for reason in trace.first_failure["reasons"]:
                    first_failures[reason] = first_failures.get(reason, 0) + 1
        emit({"type":"session_end", "completed_in_this_session":done,
              "rejected_in_this_session":rejected,
              "prefix_gate_survivors_in_this_session":passed,
              "total_steps_including_restarts":total_steps,
              "by_stratum_this_session":by_stratum, "first_failures_this_session":first_failures,
              "is_global_cycle_complete":False})
    return {"completed":done,"steps":total_steps,"rejected":rejected}


def main() -> int:
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--config",type=Path,required=True)
    ap.add_argument("--output",type=Path)
    ap.add_argument("--dry-run",action="store_true")
    ap.add_argument("--resume",action="store_true")
    ap.add_argument("--development",action="store_true",
                    help="permit NECESSARY-ONLY labeled strata, for correctness fixtures")
    args=ap.parse_args()
    raw=json.loads(args.config.read_text())
    config,strata=validate_config(raw,development=args.development)
    if args.dry_run:
        print(json.dumps(feasibility(config,strata),indent=2,sort_keys=True))
        return 0
    if args.output is None:
        ap.error("--output is required unless --dry-run")
    result=run_probe(raw,args.output,resume=args.resume,development=args.development)
    print(json.dumps(result,sort_keys=True))
    return 2 if "blocked" in result else 0


if __name__=="__main__":
    raise SystemExit(main())
