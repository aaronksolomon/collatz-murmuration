#!/usr/bin/env python3
"""CR14 candidate: exact odd-to-odd prefix cylinders and integer continuation.

Python 3.12 standard library. Preparation only: the empirical pilot requires
separate Codex approval and an independent BIRCH04 source/selection review.
This module never assumes that an incomplete trajectory is a cyclic orbit.
"""

from __future__ import annotations

import argparse
import json
import os
import signal
import sys
import time
from dataclasses import dataclass
from hashlib import sha256
from pathlib import Path
from typing import Any, Iterable

STOP_REQUESTED = False


def request_stop(signum: int, frame: Any) -> None:
    global STOP_REQUESTED
    STOP_REQUESTED = True


MAX_WORD_STEPS = 4096
MAX_CYLINDER_BITS = 32768
MAX_PILOT_SEEDS = 2048
MAX_PILOT_TRANSITIONS = 2_000_000
MAX_PILOT_PER_SEED = 20_000
MAX_PILOT_WALL_SECONDS = 300


def checked_exponents(word: Iterable[int]) -> tuple[int, ...]:
    """Validate an explicit odd-to-odd exponent word (never binary parity bits)."""
    exponents = tuple(word)
    if not exponents or len(exponents) > MAX_WORD_STEPS:
        raise ValueError("expected 1..4096 explicit odd-step exponents")
    if any(type(e) is not int or e < 1 for e in exponents):
        raise ValueError("every odd-to-odd exponent must be a positive integer")
    if sum(exponents) + 1 > MAX_CYLINDER_BITS:
        raise ValueError("explicit word exceeds the approved cylinder bit ceiling")
    return exponents


def odd_successor(x: int) -> tuple[int, int]:
    """One odd-to-odd Collatz step, returning (actual 2-valuation, odd successor)."""
    if type(x) is not int or x <= 0 or x % 2 != 1:
        raise ValueError("odd-to-odd step requires a positive ordinary odd integer")
    numerator = 3 * x + 1
    exponent = (numerator & -numerator).bit_length() - 1
    return exponent, numerator >> exponent


@dataclass(frozen=True)
class OddCylinder:
    """A forced odd endpoint after a specified k-odd-step exponent prefix."""

    exponents: tuple[int, ...]
    exponent_sum: int
    rho: int
    coefficient: int
    modulus: int
    residue: int

    def matches(self, x: int) -> bool:
        return x > 0 and (x - self.residue) % self.modulus == 0

    def endpoint(self, x: int) -> int:
        if not self.matches(x):
            raise ValueError("root is outside the exact odd-endpoint cylinder")
        numerator = self.coefficient * x + self.rho
        y, rem = divmod(numerator, 1 << self.exponent_sum)
        if rem or y % 2 != 1:
            raise ArithmeticError("cylinder endpoint must be an odd integer")
        return y


def prefix_cylinder(word: Iterable[int]) -> OddCylinder:
    """Exact single class x0 mod 2^(sum(e)+1).

    Prefix affine map: 2^N*x_k=3^k*x_0+rho.
    Requiring the final x_k odd, with all intervening binary parity
    steps (1, 0^(e_i-1)), determines the unique full cylinder.
    """
    exponents = checked_exponents(word)
    rho, coefficient, denom = 0, 1, 1
    for exponent in exponents:
        rho = 3 * rho + denom
        coefficient *= 3
        denom <<= exponent
    modulus = denom << 1
    residue = ((denom - rho) * pow(coefficient, -1, modulus)) % modulus
    if residue % 2 != 1:
        raise ArithmeticError("odd prefix residue must itself be odd")
    return OddCylinder(exponents, sum(exponents), rho, coefficient, modulus, residue)


@dataclass(frozen=True)
class Intersection:
    lower: int
    upper: int
    first: int | None
    count: int


def intersect_cylinder(cylinder: OddCylinder, lower: int, upper: int) -> Intersection:
    """Count and locate all roots in the closed interval; no enumeration."""
    if type(lower) is not int or type(upper) is not int or lower <= 0 or upper < lower:
        raise ValueError("root interval must be positive, integer, and ordered")
    m, r = cylinder.modulus, cylinder.residue
    first = r + ((lower - r + m - 1) // m) * m
    if first > upper:
        return Intersection(lower, upper, None, 0)
    return Intersection(lower, upper, first, (upper - first) // m + 1)


@dataclass(frozen=True)
class WordGeometry:
    exponents: tuple[int, ...]
    u: int
    n: int
    determinant: int
    heights: tuple[int, ...]
    legal_rooted: bool
    rho: int
    mechanical_rho: int | None

    @property
    def physical_caps_licensed(self) -> bool:
        return self.legal_rooted and self.determinant > 0 and self.mechanical_rho is not None

    def cap_numerator(self, phase: int) -> int:
        if not self.physical_caps_licensed or not 0 <= phase < self.u:
            raise ValueError("not a licensed original-phase physical cap")
        if self.mechanical_rho is None:
            raise ValueError("physical numerator unavailable")
        return (1 << (self.heights[phase] + 1)) * self.mechanical_rho


def word_geometry(word: Iterable[int]) -> WordGeometry:
    exponents = checked_exponents(word)
    u, n = len(exponents), sum(exponents)
    d = (1 << n) - pow(3, u)
    running = 0
    heights = [0]
    for i, e in enumerate(exponents, start=1):
        running += e
        heights.append((i * n) // u - running)
    legal = heights[-1] == 0 and min(heights) >= 0
    mech = sum((1 << ((t * n) // u)) * pow(3, u - 1 - t) for t in range(u)) if legal and d > 0 else None
    full = prefix_cylinder(exponents)
    return WordGeometry(exponents, u, n, d, tuple(heights), legal, full.rho, mech)


def parse_integer(value: Any, name: str) -> int:
    if type(value) is int:
        return value
    if isinstance(value, str) and value:
        try:
            return int(value, 0) if value.startswith(("0x", "0X")) else int(value, 10)
        except ValueError as exc:
            raise ValueError(f"{name} is not an integer") from exc
    raise ValueError(f"{name} must be an integer or a decimal/hex integer string")


def exact_hex(x: int) -> str:
    """All potentially large or signed integer evidence uses lossless hex strings."""
    return hex(x)


def validate_config(config: dict[str, Any]) -> dict[str, Any]:  # noqa: C901 - explicit input gates
    """Return validated and normalized configuration without invented source gates."""
    if config.get("schema_version") != 1:
        raise ValueError("schema_version must be 1")
    if config.get("root_phase") != 0:
        raise ValueError("only a declared original root/cut at phase zero is supported")
    scope = config.get("word_source_scope")
    if scope not in ("finite_control", "explicit_source_word"):
        raise ValueError("word_source_scope must be finite_control or explicit_source_word")
    word = checked_exponents(config["word_exponents"])
    prefix = parse_integer(config["protected_prefix_steps"], "protected_prefix_steps")
    if not 1 <= prefix <= len(word):
        raise ValueError("prefix must contain 1..len(word) complete odd steps")
    interval = config["seed_interval"]
    lo = parse_integer(interval["low"], "seed_interval.low")
    hi = parse_integer(interval["high"], "seed_interval.high")
    if lo <= 0 or hi < lo:
        raise ValueError("invalid positive root interval")
    if hi.bit_length() > 4096:
        raise ValueError("root interval bit size exceeds code-preparation ceiling")
    limits = config["limits"]
    seeds = parse_integer(limits["max_seeds"], "max_seeds")
    total = parse_integer(limits["max_total_odd_steps"], "max_total_odd_steps")
    per = parse_integer(limits["max_odd_steps_per_seed"], "max_odd_steps_per_seed")
    wall = parse_integer(limits["max_wall_seconds"], "max_wall_seconds")
    state_bits = parse_integer(limits["max_state_bits"], "max_state_bits")
    if not 1 <= seeds <= MAX_PILOT_SEEDS:
        raise ValueError("max_seeds must be in the first-pilot ceiling 1..2048")
    if not 1 <= total <= MAX_PILOT_TRANSITIONS:
        raise ValueError("total odd transitions exceed first-pilot ceiling")
    if not 1 <= per <= MAX_PILOT_PER_SEED:
        raise ValueError("per-seed odd transitions exceed first-pilot ceiling")
    if per < prefix or total < prefix:
        raise ValueError("time ceilings must permit at least one full protected prefix")
    if not 1 <= wall <= MAX_PILOT_WALL_SECONDS:
        raise ValueError("wall seconds exceed first-pilot ceiling")
    if not 1 <= state_bits <= 32768:
        raise ValueError("max_state_bits must be within 1..32768")
    if config.get("seed_selection") != "all_or_report_infeasible":
        raise ValueError("no automatic biased subsampling in the pilot")
    if config.get("trace_policy") not in ("full", "events"):
        raise ValueError("trace_policy must be full or events")
    if not isinstance(config.get("case_id"), str) or not config["case_id"]:
        raise ValueError("case_id is required")
    if not isinstance(config.get("source_revision"), str) or not config["source_revision"]:
        raise ValueError("source_revision must pin the actual original word/control")
    if config.get("require_root_cap") not in (True, False):
        raise ValueError("require_root_cap must be boolean")
    floor = config.get("minimum_odd_state")
    if floor is not None:
        floor = parse_integer(floor, "minimum_odd_state")
        if floor < 1:
            raise ValueError("minimum_odd_state must be positive")
    reference = config.get("assigned_comparison_states")
    if reference is not None:
        if scope != "finite_control":
            raise ValueError("assigned comparison states are finite-control labels, not a source cycle")
        if not isinstance(reference, list) or len(reference) != len(word):
            raise ValueError("comparison states must match the full word length")
        ref = tuple(parse_integer(x, "comparison_state") for x in reference)
        if any(x <= 0 or x % 2 != 1 for x in ref):
            raise ValueError("assigned comparison values must be positive odd integers")
    else:
        ref = None
    return {
        "case_id": config["case_id"],
        "source_revision": config["source_revision"],
        "scope": scope,
        "word": word,
        "prefix_steps": prefix,
        "lower": lo,
        "upper": hi,
        "max_seeds": seeds,
        "max_total_steps": total,
        "per_seed_steps": per,
        "wall_seconds": wall,
        "max_state_bits": state_bits,
        "require_root_cap": config["require_root_cap"],
        "minimum_odd_state": floor,
        "reference": ref,
        "trace_policy": config["trace_policy"],
    }


def feasibility(config: dict[str, Any]) -> dict[str, Any]:
    """Exact cylinder intersection and conditional root filters, without stepping."""
    v = validate_config(config)
    geo = word_geometry(v["word"])
    cylinder = prefix_cylinder(v["word"][: v["prefix_steps"]])
    raw = intersect_cylinder(cylinder, v["lower"], v["upper"])
    lo, hi = v["lower"], v["upper"]
    notes: list[str] = []
    if v["scope"] == "explicit_source_word" and not geo.physical_caps_licensed:
        notes.append("explicit CR original source must be canonically rooted, legal and positive D")
        return {
            "status": "unlicensed_source_word",
            "raw_count": raw.count,
            "count": 0,
            "cylinder": cylinder,
            "geometry": geo,
            "notes": notes,
            "lower": lo,
            "upper": hi,
            "first": None,
            "values": (),
        }
    if v["require_root_cap"]:
        if not geo.physical_caps_licensed:
            notes.append("requested root cap is not licensed by legal positive-D word")
            return {
                "status": "unlicensed_root_cap",
                "raw_count": raw.count,
                "count": 0,
                "cylinder": cylinder,
                "geometry": geo,
                "notes": notes,
                "lower": lo,
                "upper": hi,
                "first": None,
                "values": (),
            }
        # x*D < mechanical_rho, exact strict cap at root.
        if geo.mechanical_rho is None:
            raise ArithmeticError("licensed root cap numerator unavailable")
        hi = min(hi, (geo.mechanical_rho - 1) // geo.determinant)
        notes.append("strict canonical root cap intersected; not automatic for finite path")
    if v["minimum_odd_state"] is not None:
        lo = max(lo, v["minimum_odd_state"])
        notes.append("hypothetical genuine-cycle minimum-state floor intersected")
    if hi < lo:
        count, first = 0, None
    else:
        filtered = intersect_cylinder(cylinder, lo, hi)
        count, first = filtered.count, filtered.first
    status = "empty" if count == 0 else "too_many_exact_cylinder_seeds" if count > v["max_seeds"] else "ready"
    values = () if status != "ready" or first is None else tuple(first + j * cylinder.modulus for j in range(count))
    return {
        "status": status,
        "raw_count": raw.count,
        "count": count,
        "cylinder": cylinder,
        "geometry": geo,
        "notes": notes,
        "lower": lo,
        "upper": hi,
        "first": first,
        "values": values,
    }


def observed_affine(root: int, exponents: Iterable[int]) -> dict[str, int]:
    """Replay actual integer odd transitions and certify exact endpoint residual."""
    if root <= 0 or root % 2 != 1:
        raise ValueError("root must be positive odd")
    x, n, rho, k = root, 0, 0, 0
    for e in exponents:
        actual_e, y = odd_successor(x)
        if actual_e != e:
            raise ValueError("recorded exponent disagrees with integer replay")
        rho = 3 * rho + (1 << n)
        n += e
        k += 1
        x = y
    lhs = (1 << n) * (x - root)
    d = (1 << n) - pow(3, k)
    rhs = rho - d * root
    if lhs != rhs:
        raise ArithmeticError("observed affine defect identity failed")
    return {"steps": k, "exponent_sum": n, "endpoint": x, "rho": rho, "D_observed": d, "lhs": lhs, "rhs": rhs}


def reference_inventory(word: tuple[int, ...], states: tuple[int, ...] | None) -> dict[str, Any] | None:
    if states is None:
        return None
    true_edges, false_edges, outgoing_types = [], [], []
    for i, value in enumerate(states):
        e, y = odd_successor(value)
        outgoing_types.append(e == word[i])
        if y == states[(i + 1) % len(states)]:
            true_edges.append(i)
        else:
            false_edges.append(i)
    return {
        "comparison_kind": "assigned_finite_noncycle_vector",
        "types_match": all(outgoing_types),
        "true_edge_phases": true_edges,
        "false_edge_phases": false_edges,
    }


class Journal:
    """Append-only JSONL plus per-seed atomic summaries; keeps partial observations."""

    def __init__(self, root: Path, flush_every: int = 128) -> None:
        self.root = root
        root.mkdir(parents=True, exist_ok=False)
        self.events = (root / "events.jsonl").open("x", encoding="utf-8")
        self.seeds = (root / "seeds.jsonl").open("x", encoding="utf-8")
        self.pending = 0
        self.flush_every = flush_every

    def log(self, row: dict[str, Any], *, seed_summary: bool = False, force: bool = False) -> None:
        stream = self.seeds if seed_summary else self.events
        stream.write(json.dumps(row, separators=(",", ":"), sort_keys=True) + "\n")
        self.pending += 1
        if force or self.pending >= self.flush_every:
            self.flush()

    def flush(self) -> None:
        for stream in (self.events, self.seeds):
            stream.flush()
            os.fsync(stream.fileno())
        self.pending = 0

    def summary(self, record: dict[str, Any]) -> None:
        tmp = self.root / "summary.json.tmp"
        final = self.root / "summary.json"
        with tmp.open("w", encoding="utf-8") as stream:
            stream.write(json.dumps(record, indent=2, sort_keys=True) + "\n")
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(tmp, final)

    def close(self) -> None:
        self.flush()
        self.events.close()
        self.seeds.close()


def _reset_packet(e_seen: list[int], first: int, end: int, word_length: int) -> dict[str, Any]:
    chunk = e_seen[first:end]
    run = 0
    while run < len(chunk) and chunk[run] == 1:
        run += 1
    tail = chunk[run:]
    return {
        "event": "complete_reset_packet",
        "start_odd_step": first,
        "end_odd_step": end,
        "source_phase": first % word_length,
        "phase_source_scope": "original" if first < word_length else "repeated_template_only",
        "observed_exponents": chunk,
        "one_run": run,
        "tail_length": len(tail),
        "tail_surplus_Q": sum(e - 2 for e in tail),
        "incoming54": e_seen[first - 54 : first] if first >= 54 else None,
        "incoming54_status": "fully_observed" if first >= 54 else "unobserved_no_cyclic_wrap",
        "original_ARR_selection": None,
    }


def trace_seed(  # noqa: C901 - single ordered trace state machine
    root: int,
    *,
    v: dict[str, Any],
    geometry: WordGeometry,
    journal: Journal,
    budget: dict[str, int],
    started_at: float,
) -> dict[str, Any]:
    word, u = v["word"], geometry.u
    x, k, N, rho = root, 0, 0, 0
    e_seen: list[int] = []
    seen: dict[int, int] = {root: 0}
    first_wrong: dict[str, Any] | None = None
    first_state_departure: int | None = None
    landings = 0
    first_landing: dict[str, Any] | None = None
    first_floor_exit: dict[str, Any] | None = None
    first_cap_exit: dict[str, Any] | None = None
    first_height_exit: dict[str, Any] | None = None
    observed_repeat: dict[str, Any] | None = None
    last_reset_start: int | None = None
    exponent_matches_after_departure = 0
    exponent_mismatches = 0
    expected_match_run = 0
    longest_match_run = 0
    status = "per_seed_horizon"
    journal.log({"event": "seed_start", "root": exact_hex(root), "prefix_steps": v["prefix_steps"]}, force=True)
    while k < v["per_seed_steps"]:
        if STOP_REQUESTED:
            status = "partial_interrupted"
            break
        if budget["remaining"] <= 0:
            status = "global_transition_budget"
            break
        if time.monotonic() - started_at >= v["wall_seconds"]:
            status = "wall_limit_partial"
            break
        if x.bit_length() > v["max_state_bits"]:
            status = "state_bit_limit_partial"
            journal.log(
                {
                    "event": "state_bit_exit",
                    "root": exact_hex(root),
                    "step": k,
                    "value": exact_hex(x),
                    "bits": x.bit_length(),
                }
            )
            break
        if v["minimum_odd_state"] is not None and x < v["minimum_odd_state"] and first_floor_exit is None:
            first_floor_exit = {"step": k, "value": exact_hex(x)}
            journal.log(
                {
                    "event": "observed_floor_exit",
                    "root": exact_hex(root),
                    **first_floor_exit,
                    "scope": "cycle_necessary_only",
                }
            )
        if geometry.physical_caps_licensed and k < u:
            capnum = geometry.cap_numerator(k)
            if x * geometry.determinant >= capnum and first_cap_exit is None:
                first_cap_exit = {
                    "step": k,
                    "value": exact_hex(x),
                    "cap_numerator": exact_hex(capnum),
                    "cap_denominator": exact_hex(geometry.determinant),
                }
                journal.log(
                    {
                        "event": "original_phase_cap_exit",
                        "root": exact_hex(root),
                        **first_cap_exit,
                        "scope": "cycle_necessary_only",
                    }
                )
        if v["reference"] is not None:
            ref = v["reference"][k % u]
            if x != ref and first_state_departure is None:
                first_state_departure = k
                journal.log(
                    {
                        "event": "assigned_state_departure",
                        "root": exact_hex(root),
                        "step": k,
                        "observed_state": exact_hex(x),
                        "assigned_state": exact_hex(ref),
                        "phase_scope": "original" if k < u else "repeated_template_diagnostic",
                    }
                )
            if first_state_departure is not None and k > first_state_departure and x == ref:
                landings += 1
                if first_landing is None:
                    first_landing = {"step": k, "state": exact_hex(x), "phase": k % u}
                journal.log(
                    {
                        "event": "same_phase_assigned_state_landing",
                        "root": exact_hex(root),
                        "step": k,
                        "state": exact_hex(x),
                        "phase": k % u,
                        "comparison_kind": "assigned_finite_noncycle_vector",
                        "cycle_claim": False,
                    }
                )
        expected = word[k % u]
        actual, y = odd_successor(x)
        if k < v["prefix_steps"] and actual != expected:
            raise ArithmeticError("actual exponent failed mathematically exact seed cylinder")
        if actual != expected:
            exponent_mismatches += 1
            expected_match_run = 0
            if first_wrong is None:
                first_wrong = {
                    "step": k,
                    "expected": expected,
                    "actual": actual,
                    "state": exact_hex(x),
                    "successor": exact_hex(y),
                    "phase": k % u,
                    "source_scope": "original" if k < u else "repeated_template_diagnostic",
                }
                journal.log({"event": "first_wrong_exponent", "root": exact_hex(root), **first_wrong})
        else:
            expected_match_run += 1
            longest_match_run = max(longest_match_run, expected_match_run)
            if first_wrong is not None:
                exponent_matches_after_departure += 1
        rho = 3 * rho + (1 << N)
        N += actual
        k += 1
        budget["remaining"] -= 1
        e_seen.append(actual)
        budget["observed"] = budget.get("observed", 0) + 1
        if v["trace_policy"] == "full":
            journal.log(
                {
                    "event": "odd_transition",
                    "root": exact_hex(root),
                    "source_step": k - 1,
                    "source_state": exact_hex(x),
                    "observed_exponent": actual,
                    "successor": exact_hex(y),
                    "declared_exponent": expected,
                    "phase": (k - 1) % u,
                }
            )
        # An observed height is only a conditional rooted-cycle diagnostic in first word.
        if k <= u:
            h_actual = (k * geometry.n) // u - N
            if h_actual < 0 and first_height_exit is None:
                first_height_exit = {"step": k, "height": h_actual}
                journal.log(
                    {
                        "event": "rooted_height_exit",
                        "root": exact_hex(root),
                        **first_height_exit,
                        "scope": "conditional_rooted_cycle_only",
                    }
                )
        if len(e_seen) >= 2 and e_seen[-2] >= 2 and e_seen[-1] == 1:
            begin = len(e_seen) - 1
            if last_reset_start is not None:
                packet = _reset_packet(e_seen, last_reset_start, begin, u)
                journal.log({"root": exact_hex(root), **packet})
            last_reset_start = begin
        if y in seen:
            observed_repeat = {
                "state": exact_hex(y),
                "first_step": seen[y],
                "repeat_step": k,
                "period_odd_steps": k - seen[y],
            }
            journal.log(
                {
                    "event": "exact_observed_state_repeat",
                    "root": exact_hex(root),
                    **observed_repeat,
                    "not_automatically_original_word_cycle": True,
                }
            )
            status = "actual_state_repeat"
        if k % 64 == 0:
            journal.log(
                {
                    "event": "checkpoint",
                    "root": exact_hex(root),
                    "step": k,
                    "state": exact_hex(y),
                    "observed_exponent_sum": N,
                    "rho_observed": exact_hex(rho),
                    "remaining_global": budget["remaining"],
                },
                force=True,
            )
            print(
                json.dumps(
                    {"progress_root": exact_hex(root), "observed_odd_steps": k, "remaining_budget": budget["remaining"]}
                ),
                flush=True,
            )
        if observed_repeat is None:
            seen[y] = k
        x = y
        if observed_repeat is not None:
            break
        if x.bit_length() > v["max_state_bits"]:
            status = "state_bit_limit_partial"
            journal.log(
                {
                    "event": "state_bit_exit",
                    "root": exact_hex(root),
                    "step": k,
                    "value": exact_hex(x),
                    "bits": x.bit_length(),
                },
                force=True,
            )
            break
    if last_reset_start is not None:
        journal.log(
            {
                "event": "open_reset_packet_uncompleted",
                "root": exact_hex(root),
                "start_odd_step": last_reset_start,
                "observed_until": k,
                "incoming54": e_seen[last_reset_start - 54 : last_reset_start] if last_reset_start >= 54 else None,
            }
        )
    d_obs = (1 << N) - pow(3, k)
    identity_lhs = (1 << N) * (x - root)
    identity_rhs = rho - d_obs * root
    if identity_lhs != identity_rhs:
        raise ArithmeticError("observed integer affine displacement identity failed")
    record = {
        "root": exact_hex(root),
        "status": status,
        "observed_odd_steps": k,
        "observed_exponent_sum": N,
        "terminal_state": exact_hex(x),
        "rho_observed": exact_hex(rho),
        "D_observed": exact_hex(d_obs),
        "endpoint_displacement_lhs": exact_hex(identity_lhs),
        "endpoint_displacement_rhs": exact_hex(identity_rhs),
        "observed_endpoint_equals_root": x == root,
        "full_word_endpoint_inferred": False,
        "first_wrong_exponent": first_wrong,
        "first_assigned_state_departure_step": first_state_departure,
        "first_same_phase_assigned_landing": first_landing,
        "assigned_state_landing_count": landings,
        "observed_state_repeat": observed_repeat,
        "first_floor_exit": first_floor_exit,
        "first_original_cap_exit": first_cap_exit,
        "first_rooted_height_exit": first_height_exit,
        "exponent_mismatches": exponent_mismatches,
        "later_exponent_matches": exponent_matches_after_departure,
        "longest_exponent_match_run": longest_match_run,
        "source_word_length": u,
    }
    journal.log({"event": "seed_end", **record}, force=True)
    journal.log(record, seed_summary=True, force=True)
    return record


def run_probe(config_path: Path, output_dir: Path) -> dict[str, Any]:
    """Run only a separately authorized reviewed configuration; append evidence."""
    raw_bytes = config_path.read_bytes()
    config = json.loads(raw_bytes)
    if not isinstance(config, dict):
        raise ValueError("top-level configuration must be an object")
    v = validate_config(config)
    check = feasibility(config)
    geo = check["geometry"]
    cylinder = check["cylinder"]
    meta = {
        "schema_version": 1,
        "case_id": v["case_id"],
        "source_revision": v["source_revision"],
        "word_source_scope": v["scope"],
        "root_phase": 0,
        "python_version": sys.version.split()[0],
        "code_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
        "config_sha256": sha256(raw_bytes).hexdigest(),
        "candidate_not_canonical": True,
        "no_FR04_ARR_membership_claim": True,
        "odd_step_clock_not_binary_step_clock": True,
        "word_odd_steps": geo.u,
        "word_exponent_sum": geo.n,
        "word_D": exact_hex(geo.determinant),
        "word_rooted_legal": geo.legal_rooted,
        "root_caps_conditionally_licensed": geo.physical_caps_licensed,
        "template_rho": exact_hex(geo.rho),
        "cylinder_prefix_steps": v["prefix_steps"],
        "cylinder_modulus": exact_hex(cylinder.modulus),
        "cylinder_residue": exact_hex(cylinder.residue),
        "original_interval": {"low": exact_hex(v["lower"]), "high": exact_hex(v["upper"])},
        "intersected_interval": {"low": exact_hex(check["lower"]), "high": exact_hex(check["upper"])},
        "raw_exact_cylinder_count": check["raw_count"],
        "filtered_exact_count": check["count"],
        "feasibility_status": check["status"],
        "feasibility_notes": check["notes"],
        "comparison_validation": reference_inventory(geo.exponents, v["reference"]),
        "source_type_warning": "finite path is not a genuine original cycle",
        "declared_limits": {
            "max_seeds": v["max_seeds"],
            "max_total_odd_steps": v["max_total_steps"],
            "max_odd_steps_per_seed": v["per_seed_steps"],
            "max_wall_seconds": v["wall_seconds"],
            "max_state_bits": v["max_state_bits"],
        },
    }
    started_at = time.monotonic()
    journal = Journal(output_dir)
    summary: dict[str, Any] = {
        **meta,
        "status": "running",
        "seeds_started": 0,
        "seeds_finished": 0,
        "total_odd_steps": 0,
        "first_wrong_count": 0,
        "landing_count": 0,
        "floor_exit_count": 0,
        "cap_exit_count": 0,
    }
    journal.summary(summary)
    budget = {"remaining": v["max_total_steps"], "observed": 0}
    try:
        journal.log({"event": "run_start", **meta}, force=True)
        if check["status"] != "ready":
            summary["status"] = "feasibility_" + check["status"]
            journal.log(
                {
                    "event": "infeasible_stratum",
                    "status": check["status"],
                    "count": check["count"],
                    "notes": check["notes"],
                },
                force=True,
            )
        else:
            for root in check["values"]:
                if budget["remaining"] <= 0 or time.monotonic() - started_at >= v["wall_seconds"]:
                    summary["status"] = "partial_global_budget_or_wall"
                    break
                summary["seeds_started"] += 1
                result = trace_seed(root, v=v, geometry=geo, journal=journal, budget=budget, started_at=started_at)
                summary["seeds_finished"] += 1
                summary["total_odd_steps"] += result["observed_odd_steps"]
                summary["first_wrong_count"] += int(result["first_wrong_exponent"] is not None)
                summary["landing_count"] += result["assigned_state_landing_count"]
                summary["floor_exit_count"] += int(result["first_floor_exit"] is not None)
                summary["cap_exit_count"] += int(result["first_original_cap_exit"] is not None)
                journal.summary(summary)
                if result["status"] in (
                    "wall_limit_partial",
                    "global_transition_budget",
                    "state_bit_limit_partial",
                    "partial_interrupted",
                ):
                    summary["status"] = "partial_" + result["status"]
                    break
            else:
                summary["status"] = "completed_finite_declared_seed_set"
            if summary["status"] == "running":
                summary["status"] = "partial_global_budget_or_wall"
    except KeyboardInterrupt:
        summary["status"] = "partial_interrupted"
        journal.log({"event": "interrupted", "status": "partial_interrupted"}, force=True)
    except Exception as exc:
        summary["status"] = "partial_failed"
        summary["failure_type"] = type(exc).__name__
        summary["failure_message"] = str(exc)
        journal.log({"event": "failed", "type": type(exc).__name__, "message": str(exc)}, force=True)
        raise
    finally:
        journal.flush()
        if v["trace_policy"] == "full":
            with (output_dir / "events.jsonl").open(encoding="utf-8") as persisted:
                summary["total_odd_steps"] = sum(
                    json.loads(line).get("event") == "odd_transition" for line in persisted
                )
        else:
            summary["total_odd_steps"] = budget["observed"]
        summary["remaining_odd_transition_budget"] = budget["remaining"]
        journal.log(
            {
                "event": "run_end",
                "status": summary["status"],
                "seeds_finished": summary["seeds_finished"],
                "total_odd_steps": summary["total_odd_steps"],
            },
            force=True,
        )
        journal.summary(summary)
        journal.close()
    print(json.dumps({"status": summary["status"], "total_odd_steps": summary["total_odd_steps"]}), flush=True)
    return summary


def main(argv: list[str] | None = None) -> int:
    signal.signal(signal.SIGINT, request_stop)
    signal.signal(signal.SIGTERM, request_stop)
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--config",
        required=True,
        type=Path,
        help="reviewed explicit word/root/limits JSON (pilot needs Codex authorization)",
    )
    parser.add_argument("--out", required=True, type=Path, help="new output directory; existing paths are refused")
    args = parser.parse_args(argv)
    result = run_probe(args.config, args.out)
    print(
        json.dumps(
            {
                "status": result["status"],
                "case_id": result["case_id"],
                "seeds_finished": result["seeds_finished"],
                "total_odd_steps": result["total_odd_steps"],
            },
            sort_keys=True,
        ),
        flush=True,
    )
    return 0 if result["status"].startswith(("completed", "feasibility_")) else 2


if __name__ == "__main__":
    raise SystemExit(main())
