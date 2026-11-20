"""Run the single fixed inverse beam in JASPER4/02 preregistration B.

No command-line overrides, restart, alternate seed, or adaptive expansion.
All paths are relative to this file. Existing outputs prevent invocation.

At one odd depth, an exact state signature is (depth, used divisions, value).
Only identical signatures are merged; different clocks are never merged.
The lexicographically smaller exponent tuple represents a duplicate signature.
Beam ordering is: used divisions minus depth, exact distance of the projected
entrance from (F+B)/2, value, exponent tuple. It is a heuristic ordering.

Frontier hashes use SHA-256 of sorted-key, compact ASCII JSON. A completed
layer hashes its ordered input, all distinct admissible children in beam order,
retained beam, and discarded children. An interrupted expansion preserves the
input beam, the next unattempted edge, and every distinct child admitted so far.
The output's receipt_payload_sha256 hashes the receipt before that one field
is added; the stdout terminal record also gives the actual result-file hash.
"""

from __future__ import annotations

import hashlib
import json
import sys
import time
from dataclasses import dataclass
from datetime import datetime, timezone
from fractions import Fraction
from pathlib import Path
from typing import Any, BinaryIO


HERE = Path(__file__).resolve().parent
PROGRESS_PATH = HERE / "anchor-progress.jsonl"
RESULT_PATH = HERE / "anchor-result.json"
PREREG_PATH = HERE / "run.md"

ANCHOR = 2_237_467
F = 78_457_189_112
B = 78_533_882_356
M_A = 191_069
F_A = 8_601_188_876
PREFIX_STEPS = 405
PREFIX_ODDS = 246
TAIL_STEPS = 80
TAIL_ODDS = 60
FULL_STEPS = 485
FULL_ODDS = 306
EXPONENTS = tuple(range(1, 9))
BEAM_WIDTH = 64
EDGE_LIMIT = 150_000
SECONDS_LIMIT = 30.0
OUTPUT_LIMIT = 1 << 20
# Partition the fixed 1 MiB output allowance. Fixed-size progress records fit
# easily here; the rest is reserved for a complete terminal frontier/witness.
PROGRESS_ALLOWANCE = 1 << 16
RESULT_ALLOWANCE = OUTPUT_LIMIT - PROGRESS_ALLOWANCE
PROGRESS_INTERVAL = 16


def json_bytes(value: Any) -> bytes:
    return json.dumps(
        value, sort_keys=True, separators=(",", ":"), ensure_ascii=True
    ).encode("ascii")


def digest(value: Any) -> str:
    return hashlib.sha256(json_bytes(value)).hexdigest()


def rational(value: Fraction) -> dict[str, str]:
    return {
        "numerator": str(value.numerator),
        "denominator": str(value.denominator),
    }


@dataclass(frozen=True)
class Node:
    value: int
    used_divisions: int
    exponents: tuple[int, ...]

    @property
    def depth(self) -> int:
        return len(self.exponents)

    @property
    def signature(self) -> tuple[int, int, int]:
        return self.depth, self.used_divisions, self.value

    def record(self) -> dict[str, Any]:
        return {
            "depth": self.depth,
            "used_divisions": self.used_divisions,
            "value": str(self.value),
            "exponents_backward": list(self.exponents),
        }


def records(nodes: list[Node]) -> list[dict[str, Any]]:
    return [node.record() for node in nodes]


def node_list_hash(nodes: list[Node]) -> str:
    return digest(records(nodes))


class StopRun(Exception):
    def __init__(self, reason: str) -> None:
        super().__init__(reason)
        self.reason = reason
        self.partial_replay: dict[str, Any] | None = None


class Progress:
    def __init__(self, stream: BinaryIO) -> None:
        self.stream = stream
        self.byte_count = 0
        self.hasher = hashlib.sha256()

    def emit(self, record: dict[str, Any]) -> None:
        line = json_bytes(record) + b"\n"
        if self.byte_count + len(line) > PROGRESS_ALLOWANCE:
            raise StopRun("output_limit")
        self.stream.write(line)
        self.stream.flush()
        self.byte_count += len(line)
        self.hasher.update(line)
        print(line.decode("ascii").rstrip("\n"), flush=True)


class Probe:
    def __init__(self, started: float) -> None:
        self.started = started
        self.counters = {
            "attempted_edges": 0,
            "admissible_edges": 0,
            "distinct_admissible_nodes": 0,
            "duplicate_signatures": 0,
            "beam_discarded": 0,
            "retained_nodes": 1,
            "candidate_replays": 0,
            "native_replay_steps": 0,
        }
        self.rejections = {
            "insufficient_remaining_time": 0,
            "nonintegral": 0,
            "nonpositive": 0,
            "nonodd": 0,
            "state_below_phase_a_floor": 0,
            "nonterminal_multiple_of_three": 0,
            "interval_upper_below_F": 0,
            "interval_lower_above_B": 0,
        }
        self.beam = [Node(ANCHOR, 0, ())]
        self.deepest_completed_layer = 0
        self.layers: list[dict[str, Any]] = []
        self.expansion: dict[str, Any] | None = None
        self.children: dict[tuple[int, int, int], Node] = {}
        self.in_flight_edge: dict[str, int] | None = None
        self.candidate: dict[str, Any] | None = None
        self.partial_replay: dict[str, Any] | None = None
        self.three_powers = [1]
        self.floor_powers = [1]
        self.floor_denominator_powers = [1]

    def elapsed(self) -> float:
        return time.monotonic() - self.started

    def check_limits(self) -> None:
        if self.elapsed() >= SECONDS_LIMIT:
            raise StopRun("time_limit")
        if self.counters["attempted_edges"] >= EDGE_LIMIT:
            raise StopRun("edge_limit")

    def initialize_powers(self) -> None:
        for _ in range(PREFIX_ODDS):
            self.check_limits()
            self.three_powers.append(self.three_powers[-1] * 3)
            self.floor_powers.append(self.floor_powers[-1] * M_A)
            self.floor_denominator_powers.append(
                self.floor_denominator_powers[-1] * (3 * M_A + 1)
            )

    def beam_key(self, node: Node) -> tuple[Any, ...]:
        a = PREFIX_STEPS - node.used_divisions
        b = PREFIX_ODDS - node.depth
        projected_numerator = node.value << a
        projected_denominator = self.three_powers[b]
        distance = Fraction(
            abs(2 * projected_numerator - (F + B) * projected_denominator),
            2 * projected_denominator,
        )
        return (
            node.used_divisions - node.depth,
            distance,
            node.value,
            node.exponents,
        )

    def reject(self, reason: str) -> None:
        self.rejections[reason] += 1

    def propose_edge(self, parent: Node, exponent: int) -> Node | None:
        depth = parent.depth + 1
        used = parent.used_divisions + exponent
        a = PREFIX_STEPS - used
        b = PREFIX_ODDS - depth
        if a < b or b < 0:
            self.reject("insufficient_remaining_time")
            return None

        numerator = (parent.value << exponent) - 1
        value, remainder = divmod(numerator, 3)
        if remainder:
            self.reject("nonintegral")
            return None
        if value <= 0:
            self.reject("nonpositive")
            return None
        if (value & 1) == 0:
            self.reject("nonodd")
            return None
        if value < M_A:
            self.reject("state_below_phase_a_floor")
            return None
        # A multiple of three is allowed at the last odd ancestor. Leading
        # even padding then supplies the remaining native clock.
        if b and value % 3 == 0:
            self.reject("nonterminal_multiple_of_three")
            return None

        # The only numerical completion bound is the preregistered uniform
        # Phase-A floor. No chronological-76 or other new bound is used.
        #
        # upper = 2**a * value / 3**b
        # lower = upper / A_A**b
        #       = 2**a * value * M_A**b / (3*M_A+1)**b.
        projected_numerator = value << a
        if projected_numerator < F * self.three_powers[b]:
            self.reject("interval_upper_below_F")
            return None
        if (
            projected_numerator * self.floor_powers[b]
            > B * self.floor_denominator_powers[b]
        ):
            self.reject("interval_lower_above_B")
            return None
        return Node(value, used, parent.exponents + (exponent,))

    def admit(self, node: Node) -> None:
        self.counters["admissible_edges"] += 1
        previous = self.children.get(node.signature)
        if previous is None:
            self.children[node.signature] = node
            self.counters["distinct_admissible_nodes"] += 1
            return
        self.counters["duplicate_signatures"] += 1
        if node.exponents < previous.exponents:
            self.children[node.signature] = node

    def complete_layer(self, depth: int) -> None:
        self.check_limits()
        input_hash = node_list_hash(self.beam)
        ordered = sorted(self.children.values(), key=self.beam_key)
        self.check_limits()
        retained = ordered[:BEAM_WIDTH]
        discarded = ordered[BEAM_WIDTH:]
        layer = {
            "depth": depth,
            "input_count": len(self.beam),
            "distinct_admissible_count": len(ordered),
            "retained_count": len(retained),
            "discarded_count": len(discarded),
            "input_beam_sha256": input_hash,
            "generated_frontier_sha256": node_list_hash(ordered),
            "retained_beam_sha256": node_list_hash(retained),
            "discarded_frontier_sha256": node_list_hash(discarded),
        }
        self.check_limits()
        self.layers.append(layer)
        self.counters["beam_discarded"] += len(discarded)
        self.counters["retained_nodes"] += len(retained)
        self.beam = retained
        self.deepest_completed_layer = depth
        self.children = {}
        self.expansion = None

    def progress_record(self) -> dict[str, Any]:
        return {
            "event": "completed_layer",
            "completed_layer": self.deepest_completed_layer,
            "elapsed_seconds": self.elapsed(),
            "beam_count": len(self.beam),
            "attempted_edges": self.counters["attempted_edges"],
            "beam_discarded": self.counters["beam_discarded"],
            "beam_sha256": node_list_hash(self.beam),
            "layer_ledger_sha256": digest(self.layers),
        }

    def run(self, progress: Progress) -> str:
        self.initialize_powers()
        for depth in range(1, PREFIX_ODDS + 1):
            self.check_limits()
            self.children = {}
            self.expansion = {
                "target_depth": depth,
                "next_parent_index": 0,
                "next_exponent": EXPONENTS[0],
            }
            for parent_index, parent in enumerate(self.beam):
                for exponent in EXPONENTS:
                    self.check_limits()
                    self.in_flight_edge = {
                        "parent_index": parent_index,
                        "exponent": exponent,
                    }
                    self.counters["attempted_edges"] += 1
                    child = self.propose_edge(parent, exponent)
                    if child is not None:
                        self.admit(child)
                    self.in_flight_edge = None
                    if exponent == EXPONENTS[-1]:
                        self.expansion["next_parent_index"] = parent_index + 1
                        self.expansion["next_exponent"] = EXPONENTS[0]
                    else:
                        self.expansion["next_parent_index"] = parent_index
                        self.expansion["next_exponent"] = exponent + 1

            self.complete_layer(depth)
            if depth % PROGRESS_INTERVAL == 0:
                self.check_limits()
                progress.emit(self.progress_record())
            if not self.beam:
                return "beam_exhausted"

        # The last layer's b=0 interval test is exactly the padded entrance
        # test. Replay the first retained candidate in the documented order.
        self.check_limits()
        self.counters["candidate_replays"] += 1
        self.candidate = self.replay_candidate(self.beam[0])
        if not all(self.candidate["checks"].values()):
            return "candidate_validation_failure"
        return "candidate_found"

    def replay_candidate(self, node: Node) -> dict[str, Any]:
        padding = PREFIX_STEPS - node.used_divisions
        start = node.value << padding
        expected_prefix = "0" * padding + "".join(
            "1" + "0" * (exponent - 1)
            for exponent in reversed(node.exponents)
        )
        states = [start]
        bits: list[str] = []
        odds = 0
        prefix_odds: int | None = None
        rho = 0
        correction = Fraction(1)
        value = start
        try:
            for index in range(FULL_STEPS):
                self.check_limits()
                bit = value & 1
                bits.append(str(bit))
                if bit:
                    correction *= Fraction(3 * value + 1, 3 * value)
                    rho = 3 * rho + (1 << index)
                    value = (3 * value + 1) // 2
                    odds += 1
                else:
                    value //= 2
                states.append(value)
                self.counters["native_replay_steps"] += 1
                if index + 1 == PREFIX_STEPS:
                    prefix_odds = odds
            self.check_limits()

            two_n = 1 << FULL_STEPS
            three_u = 3**FULL_ODDS
            d = two_n - three_u
            endpoint_rho = two_n * value - three_u * start
            closing_root = Fraction(rho, d)
            ratio = closing_root / start
            delta = abs(1 - ratio)
            delta_endpoint = Fraction(abs(value - start) * two_n, d * start)
            delta_guard = Fraction(two_n, 1024 * d)
            ratio_floor = 1 - delta_guard
            correction_endpoint = Fraction(two_n * value, (3**odds) * start)
            word = "".join(bits)
            checks = {
                "native_length_485": len(word) == FULL_STEPS,
                "native_odd_count_306": odds == FULL_ODDS,
                "all_486_states_above_two": all(state > 2 for state in states),
                "all_states_at_least_phase_a_floor": all(
                    state >= M_A for state in states
                ),
                "original_entrance_in_F_B": F <= start <= B,
                "seam_at_405_is_anchor": states[PREFIX_STEPS] == ANCHOR,
                "prefix_odd_count_246": prefix_odds == PREFIX_ODDS,
                "tail_odd_count_60": odds - int(prefix_odds or 0) == TAIL_ODDS,
                "endpoint_is_F": value == F,
                "reconstructed_native_prefix": word[:PREFIX_STEPS]
                == expected_prefix,
                "positive_row_denominator": d > 0,
                "positive_affine_numerator": rho > 0,
                "affine_recurrence_equals_endpoint_numerator": rho == endpoint_rho,
                "correction_product_equals_endpoint_ratio": correction
                == correction_endpoint,
                "root_ratio_matches_correction": ratio
                == Fraction(three_u, d) * (correction - 1),
                "alignment_identity": delta == delta_endpoint,
                "descending_or_closing": value <= start,
                "positive_root_ratio_at_most_one": 0 < ratio <= 1,
                "alignment_delta_at_most_certificate_guard": delta <= delta_guard,
                "root_ratio_at_least_certificate_boundary": ratio >= ratio_floor,
            }
            witness = {
                "status": "validated" if all(checks.values()) else "failed",
                "start": str(start),
                "endpoint": str(value),
                "seam_state": str(states[PREFIX_STEPS]),
                "steps": FULL_STEPS,
                "odd_inputs": odds,
                "prefix_odd_inputs": prefix_odds,
                "tail_odd_inputs": odds - int(prefix_odds or 0),
                "leading_even_padding": padding,
                "backward_node": node.record(),
                "word": word,
                "states": [str(state) for state in states],
                "minimum_state": str(min(states)),
                "maximum_state": str(max(states)),
                "affine_numerator": str(rho),
                "endpoint_affine_numerator": str(endpoint_rho),
                "row_denominator_D": str(d),
                "closing_root": rational(closing_root),
                "root_ratio": rational(ratio),
                "correction_product": rational(correction),
                "correction_endpoint": rational(correction_endpoint),
                "alignment_delta": rational(delta),
                "alignment_delta_endpoint": rational(delta_endpoint),
                "alignment_guard": rational(delta_guard),
                "root_ratio_boundary": rational(ratio_floor),
                "exact_closure": value == start,
                "checks": checks,
            }
            witness["states_sha256"] = digest(witness["states"])
            witness["word_sha256"] = hashlib.sha256(word.encode("ascii")).hexdigest()
            self.check_limits()
            return witness
        except StopRun as stopped:
            stopped.partial_replay = {
                "status": "interrupted",
                "start": str(start),
                "backward_node": node.record(),
                "leading_even_padding": padding,
                "steps_completed": len(bits),
                "odd_inputs_so_far": odds,
                "states": [str(state) for state in states],
                "word_so_far": "".join(bits),
                "affine_numerator_so_far": str(rho),
                "correction_so_far": rational(correction),
            }
            stopped.partial_replay["payload_sha256"] = digest(
                stopped.partial_replay
            )
            raise

    def frontier_record(self) -> dict[str, Any]:
        # This order does not perform further beam selection after a stop.
        partial = sorted(
            self.children.values(),
            key=lambda node: (node.used_divisions, node.value, node.exponents),
        )
        frontier = {
            "deepest_completed_layer": self.deepest_completed_layer,
            "completed_beam": records(self.beam),
            "completed_beam_sha256": node_list_hash(self.beam),
            "active_expansion": self.expansion,
            "in_flight_edge": self.in_flight_edge,
            "partial_children_order": "used_divisions,value,exponent_tuple",
            "partial_children": records(partial),
            "partial_children_sha256": node_list_hash(partial),
        }
        frontier["frontier_payload_sha256"] = digest(frontier)
        return frontier


def parameters() -> dict[str, Any]:
    return {
        "anchor": str(ANCHOR),
        "endpoint_F": str(F),
        "entrance_upper_B": str(B),
        "entrance_interval_inclusive": [str(F), str(B)],
        "prefix_steps": PREFIX_STEPS,
        "prefix_odd_inputs": PREFIX_ODDS,
        "tail_steps": TAIL_STEPS,
        "tail_odd_inputs": TAIL_ODDS,
        "full_steps": FULL_STEPS,
        "full_odd_inputs": FULL_ODDS,
        "exponents": list(EXPONENTS),
        "beam_width": BEAM_WIDTH,
        "attempted_edge_limit": EDGE_LIMIT,
        "attempted_edge_definition": "Every proposed exponent, including rejections",
        "seconds_limit": SECONDS_LIMIT,
        "retained_output_bytes_limit": OUTPUT_LIMIT,
        "progress_bytes_allowance": PROGRESS_ALLOWANCE,
        "result_bytes_allowance": RESULT_ALLOWANCE,
        "progress_every_completed_layers": PROGRESS_INTERVAL,
        "phase_a_floor_M": str(M_A),
        "phase_a_recovery_maximum_F": str(F_A),
        "bound": "[2**a*v*M_A**b/(3*M_A+1)**b,2**a*v/3**b]",
        "state_signature": ["depth", "used_divisions", "value"],
        "beam_order": [
            "used_divisions-depth",
            "exact_distance_of_projected_entrance_from_(F+B)/2",
            "value",
            "exponent_tuple",
        ],
        "final_multiple_of_three_allowed": True,
        "leading_even_padding_allowed": True,
        "discarded_beam_states_and_exponents_above_eight": "unsearched",
        "scope": "One fixed heuristic; no full-tree or full-population exclusion",
    }


def main() -> int:
    started = time.monotonic()
    if len(sys.argv) != 1:
        raise SystemExit("This fixed preregistered probe accepts no arguments.")
    existing = [
        path.name
        for path in (PROGRESS_PATH, RESULT_PATH)
        if path.exists() or path.is_symlink()
    ]
    if existing:
        raise SystemExit(
            "Refusing to run: existing output(s) " + ", ".join(existing)
        )
    if not PREREG_PATH.is_file():
        raise SystemExit("Missing preregistration run.md; nothing was run.")

    source_hashes = {
        "probe_anchor.py": hashlib.sha256(
            Path(__file__).resolve().read_bytes()
        ).hexdigest(),
        "run.md": hashlib.sha256(PREREG_PATH.read_bytes()).hexdigest(),
    }
    fixed_parameters = parameters()
    parameter_hash = digest(fixed_parameters)
    probe = Probe(started)
    started_utc = datetime.now(timezone.utc).isoformat()
    termination = "internal_error"
    error: dict[str, str] | None = None
    stop_elapsed = 0.0

    # Exclusive creation is also the durable no-rerun marker for an interrupted
    # process. Nothing ever truncates or overwrites either output.
    with PROGRESS_PATH.open("xb") as stream:
        progress = Progress(stream)
        try:
            if not (
                PREFIX_STEPS + TAIL_STEPS == FULL_STEPS
                and PREFIX_ODDS + TAIL_ODDS == FULL_ODDS
                and F_A < F <= B
                and ANCHOR >= M_A
            ):
                raise ValueError("Fixed preregistration parameters are inconsistent.")
            progress.emit(
                {
                    "event": "start",
                    "started_utc": started_utc,
                    "parameters_sha256": parameter_hash,
                    "source_sha256": source_hashes,
                    "beam_width": BEAM_WIDTH,
                    "attempted_edge_limit": EDGE_LIMIT,
                    "seconds_limit": SECONDS_LIMIT,
                }
            )
            termination = probe.run(progress)
        except StopRun as stopped:
            termination = stopped.reason
            probe.partial_replay = stopped.partial_replay
        except (KeyboardInterrupt, SystemExit) as interrupted:
            termination = "interrupted"
            error = {
                "type": type(interrupted).__name__,
                "message": str(interrupted)[:512],
            }
        except Exception as unexpected:
            termination = "internal_error"
            error = {
                "type": type(unexpected).__name__,
                "message": str(unexpected)[:512],
            }
        finally:
            stop_elapsed = probe.elapsed()

        # Search/replay work has stopped. Serialize and preserve its exact state;
        # this receipt-writing phase does not resume the beam or its replay.
        frontier = probe.frontier_record()
        layer_ledger_hash = digest(probe.layers)
        terminal = {
            "event": "terminal",
            "termination_reason": termination,
            "deepest_completed_layer": probe.deepest_completed_layer,
            "elapsed_search_seconds": stop_elapsed,
            "attempted_edges": probe.counters["attempted_edges"],
            "frontier_sha256": frontier["frontier_payload_sha256"],
            "layer_ledger_sha256": layer_ledger_hash,
            "candidate_found": termination == "candidate_found",
        }
        terminal_progress_written = True
        try:
            progress.emit(terminal)
        except StopRun:
            terminal_progress_written = False
            termination = "output_limit"
            terminal["termination_reason"] = termination
            terminal["candidate_found"] = False

        receipt = {
            "schema": "JASPER4-02-anchor-probe-v1",
            "started_utc": started_utc,
            "termination": terminal,
            "termination_sha256": digest(terminal),
            "terminal_progress_written": terminal_progress_written,
            "parameters": fixed_parameters,
            "parameters_sha256": parameter_hash,
            "source_sha256": source_hashes,
            "counters": probe.counters,
            "rejections": probe.rejections,
            "deepest_completed_layer": probe.deepest_completed_layer,
            "final_beam": records(probe.beam),
            "frontier": frontier,
            "layer_frontiers": probe.layers,
            "layer_frontiers_sha256": layer_ledger_hash,
            "candidate": probe.candidate,
            "candidate_sha256": digest(probe.candidate)
            if probe.candidate is not None
            else None,
            "partial_candidate_replay": probe.partial_replay,
            "error": error,
            "progress": {
                "filename": PROGRESS_PATH.name,
                "bytes": progress.byte_count,
                "sha256": progress.hasher.hexdigest(),
            },
            "scientific_scope": (
                "A negative result concerns only this fixed beam and exponent cap. "
                "A candidate requires independent verification before attainment."
            ),
        }
        receipt["receipt_payload_sha256"] = digest(receipt)
        output = json_bytes(receipt) + b"\n"
        # With at most 64 parents, 256 integral children, 246 short hash-ledger
        # rows, and one 486-state replay, the fixed payload fits this allowance.
        # Check nevertheless and fail closed rather than exceed the output cap.
        if len(output) > RESULT_ALLOWANCE:
            raise RuntimeError(
                "Terminal receipt exceeds its reserved output allowance; "
                "existing progress is preserved and rerun remains blocked."
            )
        if progress.byte_count + len(output) > OUTPUT_LIMIT:
            raise RuntimeError("Aggregate retained-output cap would be exceeded.")
        with RESULT_PATH.open("xb") as result_stream:
            result_stream.write(output)
            result_stream.flush()
        print(
            json_bytes(
                {
                    "event": "receipt_saved",
                    "termination_reason": termination,
                    "result": RESULT_PATH.name,
                    "result_bytes": len(output),
                    "result_file_sha256": hashlib.sha256(output).hexdigest(),
                    "progress_file_sha256": progress.hasher.hexdigest(),
                    "retained_output_bytes": progress.byte_count + len(output),
                }
            ).decode("ascii"),
            flush=True,
        )

    return 1 if termination in {
        "internal_error", "candidate_validation_failure", "interrupted"
    } else 0


if __name__ == "__main__":
    raise SystemExit(main())
