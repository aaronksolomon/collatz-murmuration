"""Focused exact MCC experiments on small parent ideals in higher-carry rows.

All subsets of each selected parent are tested. The full row is NOT enumerated.
The detached collector streams each subset and accepted parent before proceeding.
"""

from __future__ import annotations

import csv
import hashlib
import json
import shlex
import subprocess
import sys
import time
from collections import defaultdict
from collections.abc import Callable, Iterator
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from math import gcd
from pathlib import Path
from random import Random
from typing import Any

from collatz.mcc import Ideal, Removal, Row, ideal_from_gaps
from collatz.mcc_paths import generators
from collatz.mcc_theory import seam_applicable


@dataclass(frozen=True)
class StudyConfig:
    n: int = 27
    u: int = 17
    seed: int = 0
    samples: int = 3
    cells: int = 7
    attempts: int = 100
    seconds: int = 60

    def validate(self) -> Row:
        if any(type(v) is not int for v in asdict(self).values()):
            raise ValueError("Study parameters must be integers")
        row = Row(self.n, self.u)
        if not 2 <= self.cells <= 9 or not 1 <= self.samples <= 8 or not 1 <= self.attempts <= 1000:
            raise ValueError("Require 2..9 cells, 1..8 random parents, and 1..1000 attempts")
        if row.u > 40 or self.cells > len(row.cells) or not 1 <= self.seconds <= 300:
            raise ValueError("Require u<=40, enough ambient cells, and 1..300 seconds")
        return row


@dataclass(frozen=True)
class ParentData:
    parent: Ideal
    label: str
    subsets: tuple[dict[str, Any], ...]
    nodes: tuple[dict[str, Any], ...]
    edges: tuple[dict[str, Any], ...]
    targets: tuple[dict[str, Any], ...]
    summary: dict[str, Any]


def _subset_rows(parent: Ideal) -> Iterator[dict[str, Any]]:
    """Every removed subset, including empty/full controls; integer masks are stable IDs."""
    cells = parent.cells
    full = (1 << len(cells)) - 1
    for mask in range(full + 1):
        removed = {c.gap for j, c in enumerate(cells) if mask & (1 << j)}
        retained = parent.gaps - removed
        missing = sorted(
            {
                g - step
                for g in retained
                for step in (parent.row.z, parent.row.u)
                if g - step in parent.gaps and g - step not in retained
            }
        )
        mass = sum(c.mass for c in cells if c.gap in removed)
        m, e = divmod(mass, parent.row.D)
        yield dict(
            mask=mask,
            gaps=sorted(removed),
            retained_gaps=sorted(retained),
            mass=mass,
            m=m,
            e=e,
            proper=mask not in (0, full),
            legal=not missing,
            missing_prerequisites=missing,
        )


def _graph_edges(
    parent: Ideal,
    nodes: list[dict[str, Any]],
    ideals: dict[int, Ideal],
    emit: Callable[[str, dict[str, Any]], None],
    tick: Callable[[], None],
) -> tuple[list[dict[str, Any]], dict[int, list[int]]]:
    edges = []
    outgoing = defaultdict(list)
    for a in nodes:
        threshold = parent.row.D - a["e"]
        for b in nodes:
            tick()
            if a["id"] == b["id"] or a["id"] & b["id"] != a["id"]:
                continue
            move = Removal(ideals[a["id"]], ideals[b["id"]])
            cover = len(move.gaps) == 1
            crossing = move.mass >= threshold and all(move.mass - w < threshold for w in generators(move))
            if not cover and not crossing:
                continue
            bound = None
            if crossing and move.corners >= 2:
                bound = (
                    b["m"] == a["m"] + 1
                    and (move.corners - 1) * b["e"] < threshold
                    and a["e"] + (move.corners - 1) * b["e"] + move.corners * (move.corners + 1) // 2 <= parent.row.D
                )
                if not bound:
                    raise ArithmeticError("OAC-R16 shifted-threshold bound failed")
            edge = dict(
                source=a["id"],
                target=b["id"],
                cover=cover,
                threshold=crossing,
                mass=move.mass,
                corners=move.corners,
                shifted_bound=bound,
            )
            edges.append(edge)
            emit("edges", edge)
            if crossing:
                outgoing[a["id"]].append(b["id"])
    return edges, outgoing


def analyze_parent(
    parent: Ideal,
    label: str,
    *,
    emit: Callable[[str, dict[str, Any]], None] | None = None,
    tick: Callable[[], None] | None = None,
) -> ParentData:
    """Exact subset / legal-filter comparison; callbacks stream durable evidence."""
    if len(parent.cells) > 9:
        raise ValueError("Focused analysis is bounded to at most 9 parent cells")
    emit = emit or (lambda stream, record: None)
    tick = tick or (lambda: None)
    subsets = []
    nodes = []
    ideals = {}
    for record in _subset_rows(parent):
        subsets.append(record)
        emit("subsets", record)
        if record["legal"] and record["retained_gaps"]:
            child = ideal_from_gaps(parent.row, record["retained_gaps"])
            ideals[record["mask"]] = child
            nodes.append(
                dict(
                    id=record["mask"],
                    word=child.word,
                    retained_gaps=record["retained_gaps"],
                    removed_cells=len(record["gaps"]),
                    mass=record["mass"],
                    m=record["m"],
                    e=record["e"],
                    phase=child.phase,
                    neutral=record["proper"] and record["e"] == 0,
                )
            )
        tick()
    nodes.sort(key=lambda node: (node["removed_cells"], node["id"]))
    edges, outgoing = _graph_edges(parent, nodes, ideals, emit, tick)
    reachable = {0}
    for node in nodes:
        if node["id"] in reachable:
            reachable.update(outgoing[node["id"]])
    for node in nodes:
        node["threshold_reachable"] = node["id"] in reachable
        node["threshold_terminal"] = node["id"] in reachable and not outgoing[node["id"]]
        if node["neutral"] and not node["threshold_reachable"]:
            raise ArithmeticError("Existing neutral target lacks its OAC-R16 decomposition")
        emit("nodes", node)
    proper = [s for s in subsets if s["proper"]]
    legal = [s for s in proper if s["legal"]]
    targets = []
    mass_gcd = gcd(*(c.mass for c in parent.cells))
    for m in range(1, parent.exposure // parent.row.D + 1):
        target = m * parent.row.D
        arbitrary_hits = [s for s in proper if s["mass"] == target]
        legal_hits = [s for s in arbitrary_hits if s["legal"]]
        nearest = min(proper, key=lambda s: (abs(s["mass"] - target), s["mask"]))
        nearest_legal = min(legal, key=lambda s: (abs(s["mass"] - target), s["mask"]))
        admitted = not seam_applicable(parent.row) or m % 8 != 1
        gcd_compatible = target % mass_gcd == 0
        branch = (
            (
                "legal realization"
                if legal_hits
                else "order obstruction"
                if arbitrary_hits
                else "subset arithmetic obstruction"
            )
            if admitted
            else "excluded by seam"
        )
        if admitted and not gcd_compatible:
            branch = "excluded by subset gcd"
        record = dict(
            m=m,
            target_mass=target,
            capacity_seam_admitted=admitted,
            subset_gcd=mass_gcd,
            gcd_compatible=gcd_compatible,
            live_target=admitted and gcd_compatible,
            arbitrary_hits=len(arbitrary_hits),
            legal_hits=len(legal_hits),
            nearest_subset_mask=nearest["mask"],
            subset_signed_error=nearest["mass"] - target,
            nearest_legal_mask=nearest_legal["mask"],
            legal_signed_error=nearest_legal["mass"] - target,
            branch=branch,
        )
        targets.append(record)
        emit("targets", record)
    summary = dict(
        example=label,
        word=parent.word,
        L=list(parent.L),
        cells=len(parent.cells),
        phase=parent.phase,
        full_zero=parent.phase == 0,
        exposed=parent.exposed,
        E=parent.exposure,
        max_carry=parent.exposure // parent.row.D,
        subsets=len(subsets),
        descendants=len(nodes) - 1,
        admitted_targets=sum(t["capacity_seam_admitted"] for t in targets),
        subset_gcd=mass_gcd,
        live_targets=sum(t["live_target"] for t in targets),
        legal_realizations=sum(t["capacity_seam_admitted"] and t["legal_hits"] > 0 for t in targets),
        order_obstructions=sum(t["branch"] == "order obstruction" for t in targets),
        subset_obstructions=sum(t["branch"] == "subset arithmetic obstruction" for t in targets),
        threshold_reachable=len(reachable) - 1,
        neutral_children=sum(node["neutral"] for node in nodes),
        threshold_terminals=sum(node["threshold_terminal"] for node in nodes),
    )
    emit("parents", summary)
    return ParentData(parent, label, tuple(subsets), tuple(nodes), tuple(edges), tuple(targets), summary)


def _hashes() -> dict[str, str]:
    return {
        name: hashlib.sha256(Path(__file__).with_name(name).read_bytes()).hexdigest()
        for name in ("mcc.py", "mcc_paths.py", "mcc_theory.py", "mcc_experiments.py")
    }


def prepare_study(repo: Path, config: StudyConfig) -> Path:
    row = config.validate()
    name = "mcc-focus-" + datetime.now(timezone.utc).strftime("%Y%m%d-%H%M%S-%f")
    output = repo.resolve() / "working_data/descent-completion/mcc" / name
    output.mkdir(parents=True)
    prereg = repo.resolve() / "docs/research/integer-admissibility/descent-completion/preregistrations" / (name + ".md")
    prereg.parent.mkdir(parents=True, exist_ok=True)
    prereg.write_text(f"""# Focused carry-realization study

Configuration: `{json.dumps(asdict(config), sort_keys=True)}`. D={row.D}.

Question: among positive carries within E(I), after excluding m=1 mod 8 when
OAC-R13's strip applies, which targets are attained by arbitrary proper cell
subsets, and which by legal upper filters leaving a nonempty ideal?
Record the further necessary test gcd(cell masses) | mD. Passing capacity, seam
and this gcd is called a live target, not complete arithmetic admission.

One deterministic control uses the heaviest available minimal cells (up to the
configured size). Random parents grow from the empty ideal by uniformly choosing
an available legal cell at each step. Accept distinct parents of the configured
size with E>=2D, an internal order relation, and at least one carry surviving
capacity, seam and the gcd of all cell masses. This is NOT uniform ideal sampling.
Stop at the configured accepted count or attempt ceiling; preserve all attempts.
Enumerate every subset of each accepted parent; compare every pair of its legal
nonempty descendants for cover and shifted-threshold edges. Seed and all shapes
are preserved. At most 2^cells subsets and 4^cells comparisons per parent.
No extrapolation to the full row or to full-zero parents; parent phases are recorded.
OAC-R16 reachability of existing neutral targets and its bounds are invariants,
not research findings. Arbitrary first defects are not promised a return.

| Branch discriminator | Durable payload | Disposition |
|---|---|---|
| Legal target | Exact filters and edges | Finite witness; MCC only at exposed zero origin |
| Exact subset, no legal target | Subset, missing prerequisites, spectrum | Order obstruction: inspect dependencies |
| No exact subset | Spectrum and nearest signed errors | Subset obstruction; order alone is not the cause |
| Subset gcd excludes target | Cell-mass gcd and target | Known divisibility control |
| No admitted target | Exposure and seam scope | Non-firing; no higher-carry inference |
| Selection exhaustion | All attempts and acceptance flags | Underpowered; report achieved domain |
| Interruption | Streamed records and checkpoint | Partial; absence only for completed parents |

Output: `{output}`. CSV rows flush on write; progress/checkpoints at most two
seconds between bounded operations. screen session `{name}`; script `{output / "launch.zsh"}`;
log `{output / "run.log"}`. Status: `cat {output / "checkpoint.json"}`.
Sources: OAC-R13, R16, R20–R21; TRA-S120–S123. No new proof route is selected.
""")
    package = dict(
        config=asdict(config),
        output=str(output),
        preregistration=str(prereg),
        preregistration_hash=hashlib.sha256(prereg.read_bytes()).hexdigest(),
        hashes=_hashes(),
        config_hash=hashlib.sha256(json.dumps(asdict(config), sort_keys=True).encode()).hexdigest(),
        session=name,
    )
    path = output / "config.json"
    path.write_text(json.dumps(package, indent=2) + "\n")
    command = [sys.executable, "-u", "-m", "collatz.mcc_experiments", "--config", str(path)]
    (output / "launch.zsh").write_text(
        f"#!/bin/zsh\nset -eu\ncd {shlex.quote(str(repo.resolve()))}\n"
        f"exec {shlex.join(command)} >> {shlex.quote(str(output / 'run.log'))} 2>&1\n"
    )
    (output / "manifest.md").write_text(
        f"# Focused MCC study\n\nPrepared. [Configuration](config.json).\n\n"
        f"Preregistration: [{prereg.name}]({prereg}).\n\n"
        f"Session: `{name}`. Command: `{shlex.join(command)}`.\n"
    )
    return path


def _sample_parents(
    row: Row,
    config: StudyConfig,
    control: Ideal,
    state: dict[str, Any],
    emit: Callable[[str, dict[str, Any]], None],
    analyze: Callable[[Ideal, str], None],
) -> None:
    seen = {control.L}
    ambient_gaps = {c.gap for c in row.cells}
    random = Random(config.seed)
    for attempt in range(config.attempts):
        if state["accepted"] >= config.samples:
            break
        gaps = set()
        for _ in range(config.cells):
            choices = [
                c.gap
                for c in row.cells
                if c.gap not in gaps
                and all(c.gap - step not in ambient_gaps or c.gap - step in gaps for step in (row.z, row.u))
            ]
            gaps.add(random.choice(choices))
        parent = ideal_from_gaps(row, gaps)
        mass_gcd = gcd(*(c.mass for c in parent.cells))
        live = any(
            m * row.D % mass_gcd == 0 and (not seam_applicable(row) or m % 8 != 1)
            for m in range(2, parent.exposure // row.D + 1)
        )
        qualified = parent.exposure >= 2 * row.D and live and any(a in gaps and b in gaps for a, b in row.edges)
        accepted = qualified and parent.L not in seen
        state["attempts"] += 1
        emit(
            "attempts",
            dict(
                attempt=attempt,
                L=list(parent.L),
                E=parent.exposure,
                subset_gcd=mass_gcd,
                live_target=live,
                qualified=qualified,
                accepted=accepted,
            ),
        )
        if accepted:
            seen.add(parent.L)
            state["accepted"] += 1
            analyze(parent, f"Random legal-growth parent {state['accepted']}")


def _append_csv(output: Path, stream: str, record: dict[str, Any], handles: dict, writers: dict) -> None:
    values = record
    values = {k: json.dumps(v) if isinstance(v, (tuple, list)) else v for k, v in values.items()}
    if stream not in writers:
        handles[stream] = (output / (stream + ".csv")).open("x", newline="")
        writers[stream] = csv.DictWriter(handles[stream], fieldnames=list(values))
        writers[stream].writeheader()
    writers[stream].writerow(values)
    handles[stream].flush()


def _verified_package(path: Path) -> tuple[dict[str, Any], StudyConfig, Row]:
    package = json.loads(path.read_text())
    config = StudyConfig(**package["config"])
    row = config.validate()
    if (
        package["config_hash"] != hashlib.sha256(json.dumps(asdict(config), sort_keys=True).encode()).hexdigest()
        or package["hashes"] != _hashes()
        or hashlib.sha256(Path(package["preregistration"]).read_bytes()).hexdigest() != package["preregistration_hash"]
    ):
        raise ValueError("Sources changed after preparation; prepare a new study")
    return package, config, row


def run_study(path: Path) -> None:
    package, config, row = _verified_package(path)
    output = Path(package["output"])
    with (output / "started.json").open("x") as handle:
        json.dump(dict(config=asdict(config)), handle)
    started = time.monotonic()
    last = 0.0
    state = dict(status="running", attempts=0, accepted=0, parents_complete=0, subsets=0, edges=0)
    handles = {}
    writers = {}
    current = -1

    def report() -> None:
        state["elapsed"] = round(time.monotonic() - started, 3)
        tmp = output / "checkpoint.tmp"
        tmp.write_text(json.dumps(state) + "\n")
        tmp.replace(output / "checkpoint.json")
        print(json.dumps(state), flush=True)

    def tick() -> None:
        nonlocal last
        elapsed = time.monotonic() - started
        if elapsed - last >= 1:
            report()
            last = elapsed
        if elapsed > config.seconds:
            raise TimeoutError("Study time budget reached")

    def emit(stream: str, record: dict) -> None:
        _append_csv(output, stream, dict(parent_id=-1 if stream == "attempts" else current, **record), handles, writers)
        if stream in ("subsets", "edges"):
            state[stream] += 1
        tick()

    def analyze(parent: Ideal, label: str) -> None:
        nonlocal current
        current += 1
        emit("selected", dict(label=label, L=list(parent.L), word=parent.word, phase=parent.phase))
        analyze_parent(parent, label, emit=emit, tick=tick)
        state["parents_complete"] += 1
        report()

    try:
        report()
        ambient = Ideal(row, row.U[:-1] + (0,))
        bottoms = sorted(ambient.bottoms, key=lambda c: (-c.mass, c.gap))[: config.cells]
        control = ideal_from_gaps(row, [c.gap for c in bottoms])
        analyze(control, "Heaviest-bottom antichain control")
        _sample_parents(row, config, control, state, emit, analyze)
        state["status"] = "complete"
        state["selection_complete"] = state["accepted"] == config.samples
    except BaseException as error:
        state.update(status="partial", error=f"{type(error).__name__}: {error}")
        raise
    finally:
        for handle in handles.values():
            handle.close()
        report()
        with (output / "manifest.md").open("a") as handle:
            handle.write(
                f"\nStatus/counters: `{json.dumps(state)}`.\n\n"
                + ", ".join(f"[{name}.csv]({name}.csv)" for name in writers)
                + ". [Checkpoint](checkpoint.json), [log](run.log), [launch](launch.zsh).\n\n"
                "Only completed-parent summaries establish finite absence. Unpromoted probe outcome.\n"
            )


def collect_study(repo: Path, config: StudyConfig, *, rerun: bool = False) -> Path:
    """Single cell: reuse matching completed data or launch detached and wait visibly."""
    config.validate()
    root = repo / "working_data/descent-completion/mcc"
    if not rerun:
        for path in sorted(root.glob("mcc-focus-*/config.json"), reverse=True):
            package = json.loads(path.read_text())
            check = path.parent / "checkpoint.json"
            if (
                package["config"] == asdict(config)
                and package["hashes"] == _hashes()
                and check.exists()
                and json.loads(check.read_text())["status"] == "complete"
            ):
                print(f"Using saved study: {path.parent}", flush=True)
                return path.parent
    path = prepare_study(repo, config)
    session = json.loads(path.read_text())["session"]
    subprocess.run(["screen", "-dmS", session, "/bin/zsh", str(path.parent / "launch.zsh")], check=True)
    print(f"Detached study: {session}\nData: {path.parent}", flush=True)
    deadline = time.monotonic() + config.seconds + 15
    while time.monotonic() < deadline:
        checkpoint = path.parent / "checkpoint.json"
        if checkpoint.exists():
            state = json.loads(checkpoint.read_text())
            print(
                f"{state['status']}: {state['parents_complete']} completed parents; "
                f"{state['subsets']} subsets; {state['edges']} recorded edges",
                flush=True,
            )
            if state["status"] == "complete":
                return path.parent
            if state["status"] == "partial":
                raise RuntimeError(f"Partial study: {state.get('error')}; data preserved at {path.parent}")
        else:
            print("Waiting for detached collector…", flush=True)
        time.sleep(2)
    raise TimeoutError(f"Stopped waiting. Inspect session {session}, log and checkpoint in {path.parent}")


@dataclass(frozen=True)
class StudyData:
    directory: Path
    config: StudyConfig
    parents: tuple[ParentData, ...]
    status: dict[str, Any]


def _read_csv(path: Path) -> list[dict[str, Any]]:
    if not path.exists():
        return []
    with path.open() as handle:
        rows = list(csv.DictReader(handle))
    for record in rows:
        for key, value in record.items():
            if value in ("True", "False"):
                record[key] = value == "True"
            elif value == "":
                record[key] = None
            elif key not in ("word", "example", "label", "branch"):
                try:
                    record[key] = json.loads(value)
                except ValueError:
                    pass
    return rows


def read_study(directory: Path) -> StudyData:
    """Load recorded data only; plotting never regenerates a probe."""
    package = json.loads((directory / "config.json").read_text())
    config = StudyConfig(**package["config"])
    row = config.validate()
    state = json.loads((directory / "checkpoint.json").read_text())
    if state["status"] != "complete":
        raise ValueError("Use completed studies for comparative plots; partial CSVs remain available")

    streams = {
        name: _read_csv(directory / (name + ".csv")) for name in ("parents", "nodes", "edges", "targets", "subsets")
    }
    parents = []
    for summary in streams["parents"]:
        index = summary["parent_id"]
        records = {name: tuple(r for r in values if r["parent_id"] == index) for name, values in streams.items()}
        parent = Ideal(row, tuple(summary["L"]))
        if parent.word != summary["word"] or len(records["subsets"]) != 2 ** len(parent.cells):
            raise ValueError("Recorded parent/subset data are incomplete or inconsistent")
        parents.append(
            ParentData(
                parent,
                summary["example"],
                records["subsets"],
                records["nodes"],
                records["edges"],
                records["targets"],
                summary,
            )
        )
    if len(parents) != state["parents_complete"]:
        raise ValueError("Completed-parent summaries are missing")
    return StudyData(directory, config, tuple(parents), state)


if __name__ == "__main__":
    import argparse
    import signal

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", required=True, type=Path)
    args = parser.parse_args()

    def interrupted(signum: int, frame: object) -> None:
        raise KeyboardInterrupt(f"Signal {signum}")

    signal.signal(signal.SIGTERM, interrupted)
    run_study(args.config)
