"""Stream the registered rational endpoint panel; never launch detached jobs."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import signal
import sys
import threading
import time
from collections import Counter
from collections.abc import Callable, Sequence
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any

from collatz.mcc import Ideal, Row
from collatz.mcc_endpoints import ModelError, complete_graph, endpoint_edges, fraction, orbit_records, trace_trial
from collatz.mcc_prefix import corridor_counts, progression
from collatz.mcc_theory import cap_certificate, cap_ideal, neutral_pair_control

PREREG = Path("docs/research/integer-admissibility/descent-completion/preregistrations/MCC-endpoint-01.md")
STREAMS = ("parents", "orbits", "landings", "trials", "edges", "collisions", "cycles", "paths", "cylinders", "errors")
CSV_FIELDS = (
    "parent_id",
    "m",
    "classification",
    "failure",
    "first_bad",
    "depth",
    "prefix",
    "matched",
    "endpoint_multiplier",
    "fixed",
    "defect",
    "child_class",
    "R",
    "start",
    "period_end",
    "capacity",
)


@dataclass(frozen=True)
class Config:
    max_trials_per_parent: int = 4096
    max_trials: int = 20_000
    max_steps: int = 1_500_000
    seconds: float = 180.0

    def validate(self) -> None:
        for value, ceiling in (
            (self.max_trials_per_parent, 4096),
            (self.max_trials, 20_000),
            (self.max_steps, 1_500_000),
        ):
            if type(value) is not int or not 1 <= value <= ceiling:
                raise ValueError("Resource limits must be positive integers within registered ceilings")
        if not math.isfinite(self.seconds) or not 0 < self.seconds <= 180:
            raise ValueError("seconds must lie in (0,180]")


@dataclass(frozen=True)
class ParentSpec:
    label: str
    parent: Ideal
    control: bool = False
    c: int | None = None


class ProbeStop(Exception):
    """A partial disposition retaining all completed trials and current bits."""


def file_hash(path: Path) -> str:
    with path.open("rb") as handle:
        return hashlib.file_digest(handle, "sha256").hexdigest()


def atomic_json(path: Path, value: Any) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(value, sort_keys=True) + "\n")
    temporary.replace(path)


def load_panel(input_dir: Path) -> tuple[ParentSpec, ...]:
    expected_parent, expected_child = neutral_pair_control()
    expected = (expected_parent, expected_child, cap_ideal(Row(27, 17), 2))
    labels = ("carry5-parent", "carry5-child", "certified-cap-2")
    records = [json.loads(line) for line in (input_dir / "parents.jsonl").read_text().splitlines()]
    selected = [record for record in records if record["event"] == "selection" and record["label"] in labels]
    if len(selected) != 3 or not cap_certificate(Row(27, 17), 2):
        raise ModelError("The three registered source controls are missing or duplicated")
    panel = []
    for label, ideal in zip(labels, expected, strict=True):
        source = next(record for record in selected if record["label"] == label)
        if (source["n"], source["u"], tuple(source["L"]), source["rho"], source["phase"]) != (
            ideal.row.n,
            ideal.row.u,
            ideal.L,
            ideal.rho,
            ideal.phase,
        ):
            raise ModelError("Recorded control profile or numerator disagrees", label=label, source=source)
        panel.append(ParentSpec(label, ideal, control=True))
    for n, u in ((46, 29), (65, 41)):
        row = Row(n, u)
        for c in range(4):
            parent = Ideal(row, tuple(max(height - c, 0) for height in row.U[:-1]) + (0,))
            panel.append(ParentSpec(f"row-{n}-{u}-c{c}", parent, c=c))
    return tuple(panel)


class Writer:
    def __init__(
        self,
        output: Path,
        config: dict[str, Any],
        callback: Callable | None = None,
        cancellation: threading.Event | None = None,
    ) -> None:
        reserved = ["config.json", "inputs.json", "checkpoint.json", "summary.json", "trials.csv"]
        reserved.extend(f"{name}.jsonl" for name in STREAMS)
        reserved.extend(("checkpoint.json.tmp", "summary.json.tmp", "inputs.json.tmp"))
        output.mkdir(parents=True, exist_ok=True)
        if any((output / name).exists() for name in reserved):
            raise FileExistsError("Refusing to overwrite endpoint artifacts")
        self.output, self.config, self.callback = output, config, callback
        self.cancellation = cancellation
        self.started = time.monotonic()
        self.lock, self.stop = threading.RLock(), threading.Event()
        self.handles: dict[str, Any] = {}
        self.state: dict[str, Any] = dict(
            status="running",
            phase="preflight",
            parents_complete=0,
            parents_partial=0,
            parents_started=0,
            trials=0,
            steps=0,
            orbit_steps=0,
            current_parent=None,
            current_trial=None,
            parent_summaries=[],
        )
        with (output / "config.json").open("x") as handle:
            json.dump(config, handle, indent=2)
        self.csv_handle = (output / "trials.csv").open("x", newline="")
        self.csv = csv.DictWriter(self.csv_handle, fieldnames=CSV_FIELDS)
        self.csv.writeheader()
        self.csv_handle.flush()
        self.checkpoint()
        self.thread = threading.Thread(target=self.heartbeat, daemon=True)
        self.thread.start()

    def update(self, **values: Any) -> None:
        with self.lock:
            self.state.update(values)

    def check_budget(self, *, next_trial: bool = False, next_step: bool = False) -> None:
        if self.cancellation is not None and self.cancellation.is_set():
            raise ProbeStop("interrupted")
        if time.monotonic() - self.started >= self.config["seconds"]:
            raise ProbeStop("time_limit")
        if next_trial and self.state["trials"] >= self.config["max_trials"]:
            raise ProbeStop("total_trial_limit")
        if next_step and self.state["steps"] + self.state["orbit_steps"] >= self.config["max_steps"]:
            raise ProbeStop("step_limit")

    def heartbeat(self) -> None:
        while not self.stop.wait(1):
            self.checkpoint()

    def checkpoint(self) -> None:
        with self.lock:
            self.state["elapsed_seconds"] = time.monotonic() - self.started
            self.state["physical_steps"] = self.state["steps"] + self.state["orbit_steps"]
            atomic_json(self.output / "checkpoint.json", self.state)
            print(
                f"[progress] phase={self.state['phase']} complete={self.state['parents_complete']} "
                f"partial={self.state['parents_partial']} trials={self.state['trials']} "
                f"steps={self.state['steps']} elapsed={self.state['elapsed_seconds']:.2f}s",
                flush=True,
            )

    def emit(self, stream: str, record: dict[str, Any]) -> None:
        self._write(stream, record)
        if self.callback is not None:
            self.callback(stream, record)

    def _write(self, stream: str, record: dict[str, Any]) -> None:
        with self.lock:
            if stream not in self.handles:
                self.handles[stream] = (self.output / f"{stream}.jsonl").open("x")
            self.handles[stream].write(json.dumps(record, sort_keys=True) + "\n")
            self.handles[stream].flush()

    def step(self, record: dict[str, Any]) -> None:
        with self.lock:
            self.state.update(steps=self.state["steps"] + 1, current_trial=record)

    def accept_trial(self, record: dict[str, Any], trials: dict[int, dict[str, Any]]) -> None:
        child = record["child"]
        row = {key: record.get(key) for key in CSV_FIELDS}
        row.update(child_class=_child_class(child), R=child["R"] if child else None)
        for key in ("start", "period_end", "capacity"):
            row[key] = json.dumps(row[key], sort_keys=True)
        with self.lock:
            self.csv.writerow(row)
            self.csv_handle.flush()
            self._write("trials", record)
            self.state.update(trials=self.state["trials"] + 1, current_trial=record)
            parent = self.state["current_parent"]
            self.state["current_parent"] = dict(parent, trials_complete=parent.get("trials_complete", 0) + 1)
            trials[record["m"]] = record
        if self.callback is not None:
            self.callback("trials", record)

    def finish(self, status: str, reason: str, expected_parents: int) -> dict[str, Any]:
        self.stop.set()
        self.thread.join()
        self._unfinished_parent(status, reason)
        with self.lock:
            self.state.update(
                status=status,
                reason=reason,
                phase="finished",
                parents_unstarted=expected_parents - self.state["parents_started"],
            )
            self.checkpoint()
            atomic_json(self.output / "summary.json", self.state)
            for handle in self.handles.values():
                handle.close()
            self.csv_handle.close()
        return dict(self.state)

    def _unfinished_parent(self, status: str, reason: str) -> None:
        """Preserve interruptions during preflight or graph finalization too."""
        parent = self.state["current_parent"]
        finished = {item["parent_id"] for item in self.state["parent_summaries"]}
        if parent is None or parent["parent_id"] in finished:
            return
        count = parent.get("trials_complete", 0)
        summary = dict(
            event="completion",
            parent_id=parent["parent_id"],
            label=parent["label"],
            status="partial" if status == "partial" else status,
            reason=reason,
            M=parent["M"],
            trials=count,
            analysis_complete=False,
            untested_interval=[count + 1, parent["M"]] if count < parent["M"] else None,
            cycles=None,
            collision_fibers=None,
            max_indegree=None,
        )
        self.state["parents_partial"] += 1
        self.state["parent_summaries"].append(summary)
        self.emit("parents", summary)


def _child_class(child: dict | None) -> str | None:
    if child is None:
        return None
    if child["empty"]:
        return "empty"
    return "unchanged" if child["unchanged"] else "proper"


def preflight(spec: ParentSpec, parent_id: int, writer: Writer) -> list[dict[str, int]]:
    parent, row = spec.parent, spec.parent.row
    maximum = parent.exposure // row.D
    record = dict(
        event="preflight",
        parent_id=parent_id,
        label=spec.label,
        control=spec.control,
        c=spec.c,
        n=row.n,
        u=row.u,
        z=row.z,
        D=row.D,
        L=parent.L,
        word=parent.word,
        legal=True,
        rho=parent.rho,
        phase=parent.phase,
        root=fraction(parent.root),
        S=parent.mass,
        E=parent.exposure,
        M=maximum,
        S_below_quantum=parent.mass < 2**row.n,
        E_below_quantum=parent.exposure < 2**row.n,
        cap_certificate=cap_certificate(row, spec.c) if spec.c is not None else None,
    )
    writer.update(current_parent=record, current_trial=None, parents_started=writer.state["parents_started"] + 1)
    writer.emit("parents", record)
    if parent.phase == 0:
        raise ModelError("Unexpected full-zero parent; independent audit required", parent=record)
    if writer.state["steps"] + writer.state["orbit_steps"] + row.n > writer.config["max_steps"]:
        raise ProbeStop("step_limit")
    orbit, landings = orbit_records(parent)
    writer.update(orbit_steps=writer.state["orbit_steps"] + row.n)
    for item in orbit:
        writer.check_budget()
        writer.emit("orbits", dict(parent_id=parent_id, **item))
    writer.emit("landings", dict(parent_id=parent_id, slots=landings, structurally_empty=not landings))
    return landings


def control_check(spec: ParentSpec, trial: dict[str, Any]) -> None:
    if not spec.control:
        return
    expected = "fixed_match" if spec.label == "carry5-parent" and trial["m"] == 5 else "first_word_failure"
    if trial["classification"] != expected:
        raise ModelError("Recorded control outcome disagrees", label=spec.label, expected=expected, trial=trial)
    if expected == "fixed_match":
        _, child = neutral_pair_control()
        if tuple(trial["child"]["L"]) != child.L:
            raise ModelError("Carry-5 control reconstructed another child", trial=trial)


def cylinder_payload(parent: Ideal, trials: dict[int, dict[str, Any]]) -> dict[str, Any]:
    if not trials:
        return dict(depth=None, prefixes=[], legal_capacity=None)
    depths = [
        min(parent.row.n, trial["first_bad"] - 1 if trial["first_bad"] else trial["depth"]) for trial in trials.values()
    ]
    depth = max(depths)
    prefixes = sorted(
        {trial["prefix"][:depth] for trial, reached in zip(trials.values(), depths, strict=True) if reached >= depth}
    )
    occupancy = []
    for prefix in prefixes:
        period, residue, capacity = progression(parent.root, prefix, parent.exposure // parent.row.D)
        observed = [m for m, trial in trials.items() if trial["prefix"].startswith(prefix)]
        occupancy.append(dict(prefix=prefix, period=period, residue=residue, capacity=capacity, observed=observed))
    return dict(depth=depth, prefixes=occupancy, legal_capacity=sum(corridor_counts(parent, depth)[depth].values()))


def finalize_parent(
    spec: ParentSpec,
    parent_id: int,
    trials: dict[int, dict[str, Any]],
    landings: list[dict[str, int]],
    writer: Writer,
    reason: str,
) -> None:
    maximum = spec.parent.exposure // spec.parent.row.D
    complete = len(trials) == maximum
    writer.check_budget()
    edges = endpoint_edges(spec.parent, trials, landings, complete=complete)
    for edge in edges:
        writer.check_budget()
        writer.emit("edges", dict(parent_id=parent_id, **edge))
    graph = complete_graph(edges, trials, check_budget=writer.check_budget) if complete else None
    if graph is not None:
        for key in ("collisions", "cycles", "paths"):
            for item in graph[key]:
                writer.check_budget()
                writer.emit(key, dict(parent_id=parent_id, **({"multipliers": item} if key == "cycles" else item)))
    writer.check_budget()
    writer.emit("cylinders", dict(parent_id=parent_id, complete=complete, **cylinder_payload(spec.parent, trials)))
    counts = dict(Counter(trial["classification"] for trial in trials.values()))
    summary = dict(
        event="completion",
        parent_id=parent_id,
        label=spec.label,
        status="complete" if complete else "partial",
        reason="" if complete else reason,
        M=maximum,
        trials=len(trials),
        counts=counts,
        edges=len(edges),
        untested_interval=[len(trials) + 1, maximum] if not complete else None,
        collision_fibers=len(graph["collisions"]) if graph is not None else None,
        cycles=graph["cycles"] if graph is not None else None,
        max_indegree=graph["max_indegree"] if graph is not None else None,
        landing_slots=len(landings),
        observed_landings=sum(edge["landing"] for edge in edges),
    )
    with writer.lock:
        writer.state["parents_complete" if complete else "parents_partial"] += 1
        writer.state["parent_summaries"].append(summary)
    writer.emit("parents", summary)
    writer.checkpoint()


def process_parent(spec: ParentSpec, parent_id: int, writer: Writer) -> None:
    writer.check_budget()
    landings = preflight(spec, parent_id, writer)
    trials: dict[int, dict[str, Any]] = {}
    reason = "parent_trial_limit"
    pending: BaseException | None = None
    try:
        _trace_parent(spec, parent_id, trials, writer)
    except (ProbeStop, KeyboardInterrupt) as exc:
        reason = str(exc) or "interrupted"
        pending = exc
        writer.emit(
            "trials",
            dict(
                event="partial_trial"
                if writer.state["current_trial"] is not None and writer.state["current_trial"].get("event") != "trial"
                else "stop_checkpoint",
                parent_id=parent_id,
                current=writer.state["current_trial"],
                reason=reason,
            ),
        )
    finalize_parent(spec, parent_id, trials, landings, writer, reason)
    if pending is not None:
        raise pending


def _trace_parent(spec: ParentSpec, parent_id: int, trials: dict[int, dict], writer: Writer) -> None:
    maximum = spec.parent.exposure // spec.parent.row.D
    writer.update(phase="trajectories")
    for multiplier in range(1, min(maximum, writer.config["max_trials_per_parent"]) + 1):
        writer.check_budget(next_trial=True)
        writer.update(current_trial=dict(m=multiplier, parent_id=parent_id, prefix="", depth=0))
        trial = trace_trial(
            spec.parent, multiplier, before_step=lambda: writer.check_budget(next_step=True), on_step=writer.step
        )
        trial.update(event="trial", parent_id=parent_id)
        writer.accept_trial(trial, trials)
        control_check(spec, trial)


def run_probe(
    input_dir: Path,
    output: Path,
    config: Config = Config(),
    *,
    test_panel: Sequence[ParentSpec] | None = None,
    callback: Callable | None = None,
    cancellation: threading.Event | None = None,
) -> dict[str, Any]:
    config.validate()
    sources = (
        Path(__file__),
        Path("collatz/mcc_endpoints.py"),
        Path("collatz/mcc_prefix.py"),
        Path("collatz/mcc.py"),
        Path("collatz/mcc_theory.py"),
        PREREG,
    )
    settings = dict(
        asdict(config),
        input=str(input_dir.resolve()),
        output=str(output.resolve()),
        test_override=test_panel is not None,
        argv=sys.argv,
        heartbeat_seconds=1,
        source_hashes={str(path): file_hash(path) for path in sources},
    )
    writer = Writer(output, settings, callback, cancellation)
    status, reason, expected = "complete", "", len(test_panel) if test_panel is not None else 11
    try:
        if test_panel is None:
            atomic_json(output / "inputs.json", {"parents.jsonl": file_hash(input_dir / "parents.jsonl")})
        panel = tuple(test_panel) if test_panel is not None else load_panel(input_dir)
        for parent_id, spec in enumerate(panel):
            process_parent(spec, parent_id, writer)
        if writer.state["parents_partial"]:
            status, reason = "partial", "parent_trial_limit"
    except (ProbeStop, KeyboardInterrupt) as exc:
        status, reason = "partial", str(exc) or "interrupted"
    except ModelError as exc:
        status, reason = "model_error", str(exc)
        writer.emit("errors", exc.witness)
    except Exception as exc:
        status, reason = "error", f"{type(exc).__name__}: {exc}"
        writer.emit("errors", dict(message=reason))
    return writer.finish(status, reason, expected)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--max-trials-per-parent", type=int, default=4096)
    parser.add_argument("--max-trials", type=int, default=20_000)
    parser.add_argument("--max-steps", type=int, default=1_500_000)
    parser.add_argument("--seconds", type=float, default=180.0)
    args = parser.parse_args()
    cancellation = threading.Event()
    for signum in (signal.SIGINT, signal.SIGTERM, signal.SIGHUP):
        signal.signal(signum, lambda *_: cancellation.set())
    result = run_probe(
        args.input,
        args.output,
        Config(args.max_trials_per_parent, args.max_trials, args.max_steps, args.seconds),
        cancellation=cancellation,
    )
    print(json.dumps(result, sort_keys=True), flush=True)
    raise SystemExit(0 if result["status"] == "complete" else 2 if result["status"] == "partial" else 1)


if __name__ == "__main__":
    main()
