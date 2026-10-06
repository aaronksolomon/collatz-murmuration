"""Exact fixed-root check preregistered in MCC-pinned-head-01; no adaptive search."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import signal
import threading
import time
from collections.abc import Callable
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any

REPO = Path(__file__).resolve().parents[1]
PREREG = "docs/research/integer-admissibility/descent-completion/preregistrations/MCC-pinned-head-01.md"
ROOT_SOURCE = (
    "docs/research/integer-admissibility/shared-research/tractable-row-atlas/results/tra-head-closure-results.md"
)
FIELDS = ("root_index", "initial_root", "N", "before", "parity", "state", "A", "density")
ARTIFACTS = (
    "config.json",
    "transitions.csv",
    "transitions.jsonl",
    "roots.jsonl",
    "checkpoint.json",
    "checkpoint.json.tmp",
    "summary.json",
    "errors.jsonl",
)


@dataclass(frozen=True)
class Config:
    max_per_root: int = 4096
    max_total: int = 65536
    max_bits: int = 4096
    seconds: float = 30.0

    def validate(self) -> None:
        for key, limit in (("max_per_root", 4096), ("max_total", 65536), ("max_bits", 4096)):
            value = getattr(self, key)
            if type(value) is not int or not 1 <= value <= limit:
                raise ValueError(f"{key} must be an integer in [1, {limit}]")
        if isinstance(self.seconds, bool) or not math.isfinite(self.seconds) or not 0 < self.seconds <= 30:
            raise ValueError("seconds must be finite and in (0, 30]")


def pinned_roots() -> tuple[int, ...]:
    """Verify TRA-S116's arithmetic without iterating any trajectory."""
    base, remainder = divmod(7005 * 2**70 - 1568693, 7153)
    roots = tuple(base + i * 2**71 for i in range(16))
    if remainder or not 2 < base < 2**70 or len(set(roots)) != 16 or roots[-1] >= 2**75:
        raise ValueError("TRA-S116 root formula failed exact arithmetic checks")
    return roots


def physical_step(value: int) -> tuple[int, int]:
    if type(value) is not int or value <= 0:
        raise ValueError("physical state must be a positive integer")
    bit = value % 2
    return bit, (3 * value + 1) // 2 if bit else value // 2


def source_hashes(paths: tuple[str, ...] | None = None) -> dict[str, str]:
    paths = paths or ("tools/probe_mcc_pinned.py", "tests/test_probe_mcc_pinned.py", PREREG, ROOT_SOURCE)
    return {name: hashlib.sha256((REPO / name).read_bytes()).hexdigest() for name in paths}


def write_json(path: Path, value: Any) -> None:
    temporary = path.with_name(path.name + ".tmp")
    temporary.write_text(json.dumps(value, indent=2) + "\n")
    temporary.replace(path)


class Recorder:
    """Flush each row; serialize checkpoint snapshots with a one-second heartbeat."""

    def __init__(
        self,
        output: Path,
        config: Config,
        roots: tuple[int, ...],
        *,
        toy: bool,
        domain: str | None = None,
        sources: tuple[str, ...] | None = None,
    ) -> None:
        output.mkdir(parents=True, exist_ok=True)
        for name in (*ARTIFACTS, "summary.json.tmp"):
            if (output / name).exists():
                raise FileExistsError(output / name)
        self.output = output
        self.started = time.monotonic()
        self.lock = threading.RLock()
        self.done = threading.Event()
        self.failure: BaseException | None = None
        self.state: dict[str, Any] = dict(
            status="running",
            transitions=0,
            current_root=None,
            root_summaries=[],
            config=asdict(config),
            source_hashes=source_hashes(sources),
            roots=roots,
            domain="toy_test_only" if toy else domain or "TRA-S116 fixed sixteen roots",
        )
        with (output / "config.json").open("x") as handle:
            json.dump(self.state, handle, indent=2)
            handle.write("\n")
        self.handles = {
            name: (output / name).open("x")
            for name in (
                "transitions.csv",
                "transitions.jsonl",
                "roots.jsonl",
                "errors.jsonl",
            )
        }
        self.csv = csv.DictWriter(self.handles["transitions.csv"], fieldnames=FIELDS)
        self.csv.writeheader()
        self.handles["transitions.csv"].flush()
        self.checkpoint(progress=True)
        self.thread = threading.Thread(target=self.heartbeat, daemon=True)
        self.thread.start()

    def emit(self, name: str, record: dict[str, Any]) -> None:
        handle = self.handles[name]
        handle.write(json.dumps(record) + "\n")
        handle.flush()

    def checkpoint(self, *, progress: bool = False) -> None:
        with self.lock:
            self.state["elapsed_seconds"] = time.monotonic() - self.started
            write_json(self.output / "checkpoint.json", self.state)
            if progress:
                root = self.state["current_root"]
                print(
                    f"[progress] elapsed={self.state['elapsed_seconds']:.3f}s "
                    f"transitions={self.state['transitions']} "
                    f"root={None if root is None else root['root_index']} "
                    f"N={None if root is None else root['N']} status={self.state['status']}",
                    flush=True,
                )

    def heartbeat(self) -> None:
        try:
            while not self.done.wait(1.0):
                self.checkpoint(progress=True)
        except BaseException as error:
            self.failure = error
            print(f"[checkpoint-error] {error!r}", flush=True)

    def accept(self, row: dict[str, int], current: dict[str, Any], reason: str | None) -> None:
        with self.lock:
            self.csv.writerow(row)
            self.handles["transitions.csv"].flush()
            self.emit("transitions.jsonl", row)
            current.update(state=row["state"], N=row["N"], A=row["A"], density=row["density"])
            current["prefix"] += str(row["parity"])
            current["max_state_bits"] = max(current["max_state_bits"], row["state"].bit_length())
            current["reason"] = reason
            self.state["transitions"] += 1
            self.state["current_root"] = current
            self.checkpoint()

    def finish_root(self, current: dict[str, Any]) -> None:
        with self.lock:
            current["certified"] = current["reason"] in {"density_witness", "state_one"}
            current["density_witness"] = current["N"] >= 1 and current["density"] <= 0
            current["state_one_witness"] = current["state"] == 1
            current["elapsed_seconds"] = time.monotonic() - current.pop("started")
            self.emit("roots.jsonl", current)
            self.state["root_summaries"].append(dict(current))
            self.checkpoint(progress=True)

    def close(self) -> None:
        self.done.set()
        self.thread.join(timeout=2)
        self.checkpoint(progress=True)
        write_json(self.output / "summary.json", self.state)
        for handle in self.handles.values():
            handle.close()


def global_stop(writer: Recorder, config: Config, cancel: threading.Event) -> str | None:
    if writer.failure is not None:
        raise RuntimeError("checkpoint writer failed") from writer.failure
    if cancel.is_set():
        return "interrupted"
    if writer.state["transitions"] >= config.max_total:
        return "total_transition_limit"
    if time.monotonic() - writer.started >= config.seconds:
        return "time_limit"
    return None


def next_record(current: dict[str, Any]) -> dict[str, int]:
    before = current["state"]
    parity, state = physical_step(before)
    if parity != before % 2 or 2 * state != (3 * before + 1 if parity else before):
        raise ValueError(f"physical recurrence disagreement: before={before}, parity={parity}, after={state}")
    length, odd_count = current["N"] + 1, current["A"] + parity
    return dict(
        root_index=current["root_index"],
        initial_root=current["initial_root"],
        N=length,
        before=before,
        parity=parity,
        state=state,
        A=odd_count,
        density=65 * odd_count - 41 * length,
    )


def terminal_reason(row: dict[str, int], seen: dict[int, int]) -> str | None:
    if row["state"] in seen and row["state"] != 1:
        return "repeated_nontrivial_cycle"
    if row["density"] <= 0:
        return "density_witness"
    if row["state"] == 1:
        return "state_one"
    return None


def trace_root(
    writer: Recorder,
    config: Config,
    cancel: threading.Event,
    current: dict[str, Any],
    callback: Callable[[dict[str, int]], None] | None,
) -> None:
    seen, states = {current["state"]: 0}, [current["state"]]
    if current["state"] == 1:
        current["reason"] = "state_one"
    while current["reason"] is None:
        stop = global_stop(writer, config, cancel)
        if stop or current["N"] >= config.max_per_root or current["state"].bit_length() > config.max_bits:
            current["reason"] = stop or (
                "root_transition_limit" if current["N"] >= config.max_per_root else "state_size_limit"
            )
            break
        row = next_record(current)
        if row["state"].bit_length() > config.max_bits:
            current.update(reason="state_size_limit", unaccepted_next_state_bits=row["state"].bit_length())
            break
        reason = terminal_reason(row, seen)
        if reason == "repeated_nontrivial_cycle":
            current["cycle_start"] = seen[row["state"]]
            current["cycle_states"] = states[seen[row["state"]] :] + [row["state"]]
        writer.accept(row, current, reason)
        seen[row["state"]] = row["N"]
        states.append(row["state"])
        if callback is not None:
            callback(row)


def run_probe(
    output: Path,
    config: Config = Config(),
    *,
    test_roots: tuple[int, ...] | None = None,
    registered_roots: tuple[int, ...] | None = None,
    domain: str | None = None,
    sources: tuple[str, ...] | None = None,
    cancel: threading.Event | None = None,
    callback: Callable[[dict[str, int]], None] | None = None,
) -> dict[str, Any]:
    config.validate()
    if test_roots is not None and registered_roots is not None:
        raise ValueError("test_roots and registered_roots are mutually exclusive")
    roots = test_roots if test_roots is not None else registered_roots or pinned_roots()
    if not roots or any(type(root) is not int or root <= 0 for root in roots):
        raise ValueError("roots must be positive integers")
    cancel = cancel if cancel is not None else threading.Event()
    writer = Recorder(
        output,
        config,
        roots,
        toy=test_roots is not None,
        domain=domain,
        sources=sources,
    )
    try:
        process_roots(writer, config, roots, cancel, callback)
    except (Exception, KeyboardInterrupt) as error:
        writer.state.update(
            status="model_audit" if isinstance(error, Exception) else "partial",
            reason="model_error" if isinstance(error, Exception) else "interrupted",
        )
        writer.emit("errors.jsonl", dict(error=repr(error), current_root=writer.state["current_root"]))
        current = writer.state["current_root"]
        if current is not None and "started" in current:
            current["reason"] = current["reason"] or writer.state["reason"]
            writer.finish_root(current)
    finally:
        summaries = writer.state["root_summaries"]
        writer.state["certified_root_indices"] = [root["root_index"] for root in summaries if root["certified"]]
        writer.state["unresolved_root_indices"] = [root["root_index"] for root in summaries if not root["certified"]]
        writer.state["unstarted_root_indices"] = list(range(len(summaries), len(roots)))
        writer.close()
    return writer.state


def process_roots(
    writer: Recorder,
    config: Config,
    roots: tuple[int, ...],
    cancel: threading.Event,
    callback: Callable[[dict[str, int]], None] | None,
) -> None:
    for index, root in enumerate(roots):
        stop = global_stop(writer, config, cancel)
        if stop:
            writer.state.update(status="partial", reason=stop)
            return
        current = dict(
            root_index=index,
            initial_root=root,
            state=root,
            N=0,
            A=0,
            density=0,
            prefix="",
            reason=None,
            max_state_bits=root.bit_length(),
            started=time.monotonic(),
        )
        with writer.lock:
            writer.state["current_root"] = current
            writer.checkpoint(progress=True)
        trace_root(writer, config, cancel, current, callback)
        writer.finish_root(current)
        if current["reason"] == "repeated_nontrivial_cycle":
            writer.state.update(status="model_audit", reason=current["reason"])
            return
    complete = all(root["certified"] for root in writer.state["root_summaries"])
    writer.state.update(
        status="complete" if complete else "partial", reason="all_roots_certified" if complete else "unresolved_roots"
    )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--max-per-root", type=int, default=4096)
    parser.add_argument("--max-total", type=int, default=65536)
    parser.add_argument("--max-bits", type=int, default=4096)
    parser.add_argument("--seconds", type=float, default=30)
    args = parser.parse_args()
    cancel = threading.Event()
    for signum in (signal.SIGINT, signal.SIGTERM, signal.SIGHUP):
        signal.signal(signum, lambda _signum, _frame: cancel.set())
    result = run_probe(
        args.output, Config(args.max_per_root, args.max_total, args.max_bits, args.seconds), cancel=cancel
    )
    print(
        json.dumps({key: result[key] for key in ("status", "reason", "transitions", "certified_root_indices")}),
        flush=True,
    )
    return 0 if result["status"] == "complete" else (2 if result["status"] == "model_audit" else 1)


if __name__ == "__main__":
    raise SystemExit(main())
