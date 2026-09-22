"""Stream the preregistered prefix audit of a saved complete child catalog."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import signal
import sys
import threading
import time
from collections import Counter
from collections.abc import Callable
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path
from typing import Any

from collatz.mcc import Ideal, Row, contained
from collatz.mcc_prefix import close_bits, corridor_counts, early_bottoms, observation_tree, progression, rational_step

PREREG = Path("docs/research/integer-admissibility/descent-completion/preregistrations/MCC-prefix-cover-01.md")
INPUT_FILES = ("parents.jsonl", "children.jsonl", "targets.csv", "summary.json")
STREAMS = ("parents", "trials", "steps", "prefix_counts", "trees", "errors")


class ModelError(ArithmeticError):
    def __init__(self, message: str, **witness: Any) -> None:
        super().__init__(message)
        self.witness = dict(message=message, **witness)


class ProbeStop(Exception):
    """A resource or interruption disposition preserving accepted records."""


def fraction(value: Fraction | int) -> dict[str, int]:
    value = Fraction(value)
    return dict(numerator=value.numerator, denominator=value.denominator)


def atomic_json(path: Path, value: Any) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(value, sort_keys=True) + "\n")
    temporary.replace(path)


def file_hash(path: Path) -> str:
    with path.open("rb") as handle:
        return hashlib.file_digest(handle, "sha256").hexdigest()


class Writer:
    def __init__(self, output: Path, config: dict, callback: Callable | None = None) -> None:
        output.mkdir(parents=True, exist_ok=True)
        reserved = ["config.json", "inputs.json", "checkpoint.json", "summary.json"]
        reserved.extend(f"{stream}.jsonl" for stream in STREAMS)
        if any((output / name).exists() for name in reserved):
            raise FileExistsError("Refusing to overwrite prior prefix artifacts")
        self.output, self.config, self.callback = output, config, callback
        self.started = time.monotonic()
        self.lock = threading.RLock()
        self.stop = threading.Event()
        self.handles: dict[str, Any] = {}
        self.state = dict(
            status="running",
            phase="input_audit",
            parents_complete=0,
            trials_complete=0,
            steps=0,
            accepted=0,
            rejected=0,
            catalog_rows=0,
            last_parent=None,
            last_trial=None,
            last_step=None,
            parent_summaries=[],
            seed=None,
        )
        with (output / "config.json").open("x") as handle:
            json.dump(config, handle, indent=2)
        self.checkpoint()
        self.thread = threading.Thread(target=self.heartbeat, daemon=True)
        self.thread.start()

    def heartbeat(self) -> None:
        while not self.stop.wait(0.5):
            self.checkpoint()

    def checkpoint(self) -> None:
        with self.lock:
            self.state["elapsed_seconds"] = time.monotonic() - self.started
            atomic_json(self.output / "checkpoint.json", self.state)
            print(
                f"[progress] phase={self.state['phase']} parents={self.state['parents_complete']} "
                f"trials={self.state['trials_complete']} steps={self.state['steps']} "
                f"catalog_rows={self.state['catalog_rows']} elapsed={self.state['elapsed_seconds']:.2f}s",
                flush=True,
            )

    def check_time(self) -> None:
        if time.monotonic() - self.started >= self.config["seconds"]:
            raise ProbeStop("time_limit")

    def emit(self, stream: str, record: dict) -> None:
        if stream != "errors":
            self.check_time()
        with self.lock:
            if stream not in self.handles:
                self.handles[stream] = (self.output / f"{stream}.jsonl").open("x")
            self.handles[stream].write(json.dumps(record, sort_keys=True) + "\n")
            self.handles[stream].flush()
            if stream == "steps":
                self.state.update(
                    steps=self.state["steps"] + 1,
                    last_parent=record["parent_id"],
                    last_trial=record["m"],
                    last_step=record["length"],
                )
            elif stream == "trials":
                self.state["trials_complete"] += 1
                self.state["accepted" if record["accepted"] else "rejected"] += 1
        if self.callback is not None:
            self.callback(stream, record)

    def step(self, record: dict) -> None:
        if self.state["steps"] >= 5010:
            raise ProbeStop("step_limit")
        self.emit("steps", record)
        if record["length"] >= 3:
            self.emit(
                "trees",
                dict(
                    event="edge_observation",
                    parent_id=record["parent_id"],
                    m=record["m"],
                    source=record["prefix"][:-1],
                    target=record["prefix"],
                    bit=record["bit"],
                ),
            )

    def finish(self, status: str, reason: str) -> dict:
        self.stop.set()
        self.thread.join()
        with self.lock:
            self.state.update(status=status, reason=reason)
            self.state["parents_uncompleted"] = self.config["expected_parents"] - self.state["parents_complete"]
            self.state["trials_unprocessed"] = self.config["expected_trials"] - self.state["trials_complete"]
            self.checkpoint()
            atomic_json(self.output / "summary.json", self.state)
            for handle in self.handles.values():
                handle.close()
        return dict(self.state)


@dataclass
class SavedParent:
    metadata: dict
    completion: dict
    parent: Ideal
    children: dict[str, dict]
    targets: dict[int, dict]


def load_population(input_dir: Path, writer: Writer, expected: tuple[int, int]) -> list[SavedParent]:
    source_summary = json.loads((input_dir / "summary.json").read_text())
    if source_summary["status"] != "complete" or source_summary["parents_complete"] != expected[0]:
        raise ModelError("Source panel is not the specified complete population")
    with (input_dir / "parents.jsonl").open() as handle:
        records = [json.loads(line) for line in handle]
    selected = {r["parent_id"]: r for r in records if r["event"] == "selection" and not r.get("duplicate")}
    completed = [r for r in records if r["event"] == "completion" and r["status"] == "complete"]
    population = {}
    for record in completed:
        parent_id = record["parent_id"]
        metadata = selected[parent_id]
        parent = Ideal(Row(metadata["n"], metadata["u"]), tuple(metadata["L"]))
        if parent_id in population or parent.phase == 0 or metadata["L"] != record["L"]:
            raise ModelError("Duplicate, zero-phase, or inconsistent source parent", parent_id=parent_id)
        exact = dict(
            D=parent.row.D,
            rho=parent.rho,
            phase=parent.phase,
            E=parent.exposure,
            mass=parent.mass,
            word=parent.word,
            targets=parent.exposure // parent.row.D,
        )
        if any(metadata[key] != value for key, value in exact.items()):
            raise ModelError("Source parent metadata disagrees", parent_id=parent_id, recomputed=exact)
        population[parent_id] = SavedParent(metadata, record, parent, {}, {})
    if len(population) != expected[0]:
        raise ModelError("Wrong number of completed source parents")
    with (input_dir / "targets.csv").open() as handle:
        for record in csv.DictReader(handle):
            parent_id, multiplier = int(record["parent_id"]), int(record["m"])
            if parent_id not in population or multiplier in population[parent_id].targets:
                raise ModelError("Unexpected or duplicate source target", record=record)
            population[parent_id].targets[multiplier] = dict(
                hits=int(record["hits"]), target=int(record["target"]), witness=json.loads(record["witness"])
            )
    _load_children(input_dir / "children.jsonl", population, writer)
    _validate_catalog(population, expected)
    return [population[parent_id] for parent_id in sorted(population)]


def _load_children(path: Path, population: dict[int, SavedParent], writer: Writer) -> None:
    with path.open() as handle:
        for line in handle:
            writer.check_time()
            record = json.loads(line)
            parent_id, word = record["parent_id"], record["word"]
            if parent_id not in population:
                raise ModelError("Child belongs to an unregistered parent", parent_id=parent_id)
            saved = population[parent_id]
            if word in saved.children or record["ordinal"] != len(saved.children) + 1 or not record["contained"]:
                raise ModelError("Incomplete or duplicate child catalog", parent_id=parent_id, record=record)
            saved.children[word] = record
            writer.state["catalog_rows"] += 1


def _validate_catalog(population: dict[int, SavedParent], expected: tuple[int, int]) -> None:
    if sum(len(saved.targets) for saved in population.values()) != expected[1]:
        raise ModelError("Wrong source target population")
    for parent_id, saved in population.items():
        maximum = saved.parent.exposure // saved.parent.row.D
        if maximum < 1 or set(saved.targets) != set(range(1, maximum + 1)):
            raise ModelError("Source target interval is incomplete", parent_id=parent_id)
        if len(saved.children) != saved.completion["child_ordinal"]:
            raise ModelError("Source child count disagrees with completion", parent_id=parent_id)
        neutral = Counter(r["carry"] for r in saved.children.values() if r["neutral"])
        for multiplier, target in saved.targets.items():
            if target["target"] != multiplier * saved.parent.row.D or target["hits"] != neutral[multiplier]:
                raise ModelError("Target and child catalog disagree", parent_id=parent_id, m=multiplier)


def audit_period(saved: SavedParent, multiplier: int, prefix: str, start: Fraction, end: Fraction) -> tuple[dict, dict]:
    parent, parent_id = saved.parent, saved.metadata["parent_id"]
    child = saved.children.get(prefix)
    if child is None:
        raise ModelError(
            "A corridor-admitted full word is absent from the catalog",
            parent_id=parent_id,
            m=multiplier,
            prefix=prefix,
            start=fraction(start),
            end=fraction(end),
        )
    ideal = Ideal(parent.row, tuple(child["L"]))
    if ideal.word != prefix or not contained(ideal, parent) or parent.mass - ideal.mass != child["removed_mass"]:
        raise ModelError("Matched child metadata disagrees", parent_id=parent_id, m=multiplier, child=child)
    actual = end - start
    predicted = Fraction(4 * (child["removed_mass"] - multiplier * parent.row.D), 2**parent.row.n)
    affine = dict(actual=fraction(actual), predicted=fraction(predicted), agrees=actual == predicted)
    if actual != predicted:
        raise ModelError(
            "First-period affine identity disagrees",
            parent_id=parent_id,
            m=multiplier,
            child=child,
            affine=affine,
            start=fraction(start),
            end=fraction(end),
        )
    return child, affine


def trace_trial(saved: SavedParent, multiplier: int, on_step: Callable[[dict], None]) -> dict:
    parent, parent_id = saved.parent, saved.metadata["parent_id"]
    n, u, divisor = parent.row.n, parent.row.u, parent.row.D
    start = parent.root + 4 * multiplier
    value, prefix, ones, parent_ones = start, "", 0, 0
    child, affine, period_end = None, None, None
    failure = None
    for length in range(1, n + close_bits(u) + 1):
        before = value
        bit, value = rational_step(value)
        prefix += str(bit)
        ones += bit
        lower = upper = None
        if length <= n:
            parent_ones += int(parent.word[length - 1])
            lower, upper = (length * u + n - 1) // n, parent_ones
            if not lower <= ones <= upper:
                failure = "prefix_lower" if ones < lower else "prefix_upper"
        elif bit != int(prefix[length - n - 1]):
            failure = "return_parity"
        on_step(
            dict(
                parent_id=parent_id,
                m=multiplier,
                length=length,
                prefix=prefix,
                bit=bit,
                before=fraction(before),
                after=fraction(value),
                ones=ones,
                lower=lower,
                upper=upper,
                failure=failure,
            )
        )
        if length <= 2 and bit != 1:
            raise ModelError("Mandatory initial 11 failed", parent_id=parent_id, m=multiplier, prefix=prefix)
        if failure:
            break
        if length == n:
            child, affine = audit_period(saved, multiplier, prefix, start, value)
            period_end = fraction(value)
    accepted = failure is None
    target = saved.targets[multiplier]
    neutral = target["hits"] > 0
    child_neutral = bool(
        child and child["proper"] and child["neutral"] and child["removed_mass"] == multiplier * divisor
    )
    return dict(
        parent_id=parent_id,
        m=multiplier,
        start=fraction(start),
        end=fraction(value),
        period_end=period_end,
        prefix=prefix,
        depth=len(prefix),
        failure=failure,
        accepted=accepted,
        child=child,
        affine=affine,
        neutral_attained=neutral,
        child_neutral=child_neutral,
        acceptance_agrees=accepted == neutral and (not accepted or child_neutral),
        target=target,
    )


def audit_prefixes(saved: SavedParent, trials: list[dict], writer: Writer) -> int:
    parent = saved.parent
    maximum = len(saved.targets)
    depth = maximum.bit_length() + 1
    counts = corridor_counts(parent, depth)
    total = 0
    for length in range(2, depth + 1):
        prefixes = sorted({word[:length] for word in saved.children})
        actual = Counter(trial["prefix"][:length] for trial in trials if len(trial["prefix"]) >= length)
        n_prefixes = sum(counts[length].values())
        occupancy = []
        for prefix in prefixes:
            period, residue, predicted = progression(parent.root, prefix, maximum)
            occupancy.append(
                dict(prefix=prefix, residue=residue, period=period, actual=actual[prefix], predicted=predicted)
            )
        early = early_bottoms(parent, length)
        admitted = sum(item["actual"] for item in occupancy)
        period = 2 ** (length - 2)
        lower, upper = n_prefixes * (maximum // period), n_prefixes * ((maximum + period - 1) // period)
        agrees = (
            n_prefixes == len(prefixes)
            and n_prefixes >= 2**early
            and lower <= admitted <= upper
            and all(item["actual"] == item["predicted"] and item["actual"] >= 1 for item in occupancy)
        )
        record = dict(
            parent_id=saved.metadata["parent_id"],
            b=length,
            N_b=n_prefixes,
            dp_states=counts[length],
            catalog_count=len(prefixes),
            occupancy=occupancy,
            admitted=admitted,
            progression_lower=lower,
            progression_upper=upper,
            EarlyBot_b=early,
            agrees=agrees,
        )
        writer.emit("prefix_counts", record)
        if not agrees:
            raise ModelError("Prefix DP, catalog, or occupancy bound disagrees", **record)
        total += n_prefixes
    return total


def process_parent(saved: SavedParent, writer: Writer) -> None:
    parent_id, parent = saved.metadata["parent_id"], saved.parent
    maximum = len(saved.targets)
    b0, r = maximum.bit_length() + 1, maximum.bit_length()
    j_star = min(t + parent.row.U[t] - parent.L[t] for t in range(parent.row.u) if parent.L[t] > 0)
    if not 1 <= maximum < 2 ** (parent.row.n - 2) or parent.row.n + close_bits(parent.row.u) > 30:
        raise ModelError("Parent exceeds the preregistered observation domain", parent_id=parent_id)
    writer.state.update(phase="trajectories", last_parent=parent_id, last_trial=None, last_step=None)
    writer.emit(
        "parents",
        dict(
            saved.metadata,
            event="start",
            b0=b0,
            r=r,
            j_star=j_star,
            b_star=close_bits(parent.row.u),
            source_children=len(saved.children),
        ),
    )
    trials = []
    for multiplier in range(1, maximum + 1):
        trial = trace_trial(saved, multiplier, writer.step)
        writer.emit("trials", trial)
        trials.append(trial)
        if not trial["acceptance_agrees"]:
            raise ModelError("Rational acceptance and exact neutral attainment disagree", **trial)
        writer.checkpoint()
    total = audit_prefixes(saved, trials, writer)
    tree = observation_tree(trials)
    for kind in ("nodes", "edges", "leaves"):
        for record in tree.pop(kind):
            writer.emit(
                "trees",
                dict(event={"nodes": "node", "edges": "edge", "leaves": "leaf"}[kind], parent_id=parent_id, **record),
            )
    rejecting = tree["accepting_leaves"] == 0
    cost_agrees = tree["C"] >= total >= r and ((tree["C"] == r) == (j_star > b0)) if rejecting else None
    record = dict(
        parent_id=parent_id,
        label=saved.metadata["label"],
        **tree,
        r=r,
        b0=b0,
        j_star=j_star,
        sum_N_b=total,
        rejecting_cover=rejecting,
        cost_agrees=cost_agrees,
        trials=maximum,
        accepted=sum(trial["accepted"] for trial in trials),
    )
    writer.emit("trees", dict(event="summary", **record))
    if rejecting and not cost_agrees:
        raise ModelError("Audited rejection-tree cost disagrees", **record)
    writer.emit("parents", dict(event="completion", status="complete", **record))
    writer.state["parents_complete"] += 1
    writer.state["parent_summaries"].append(record)
    writer.checkpoint()


def run_probe(
    input_dir: Path,
    output: Path,
    seconds: float = 60.0,
    *,
    test_population: tuple[int, int] | None = None,
    callback: Callable | None = None,
) -> dict:
    if not 0 < seconds <= 60:
        raise ValueError("seconds must lie in (0,60]")
    expected = test_population or (14, 167)
    source_files = [Path(__file__), Path("collatz/mcc_prefix.py"), Path("collatz/mcc.py"), PREREG]
    config = dict(
        input=str(input_dir.resolve()),
        output=str(output.resolve()),
        seconds=seconds,
        expected_parents=expected[0],
        expected_trials=expected[1],
        max_steps=5010,
        max_trial_bits=30,
        heartbeat_seconds=0.5,
        test_override=test_population is not None,
        argv=sys.argv,
        source_hashes={str(path): file_hash(path) for path in source_files},
    )
    writer = Writer(output, config, callback)
    status, reason = "complete", ""
    try:
        inputs = {name: file_hash(input_dir / name) for name in INPUT_FILES}
        atomic_json(output / "inputs.json", inputs)
        population = load_population(input_dir, writer, expected)
        if test_population is None and any((item.parent.row.n, item.parent.row.u) != (27, 17) for item in population):
            raise ModelError("Production input is restricted to the recorded (27,17) row")
        for saved in population:
            process_parent(saved, writer)
    except (KeyboardInterrupt, ProbeStop) as exc:
        status, reason = "partial", str(exc) or "interrupted"
    except ModelError as exc:
        writer.emit("errors", exc.witness)
        status, reason = "model_error", str(exc)
    except Exception as exc:
        status, reason = "error", f"{type(exc).__name__}: {exc}"
        writer.emit("errors", dict(message=reason))
    return writer.finish(status, reason)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--seconds", type=float, default=60)
    args = parser.parse_args()

    def interrupted(signum: int, _frame: Any) -> None:
        raise KeyboardInterrupt(f"signal {signum}")

    def timed_out(_signum: int, _frame: Any) -> None:
        raise ProbeStop("time_limit")

    signal.signal(signal.SIGINT, interrupted)
    signal.signal(signal.SIGTERM, interrupted)
    signal.signal(signal.SIGALRM, timed_out)
    signal.setitimer(signal.ITIMER_REAL, args.seconds)
    try:
        result = run_probe(args.input, args.output, args.seconds)
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
    raise SystemExit(0 if result["status"] == "complete" else 2)


if __name__ == "__main__":
    main()
