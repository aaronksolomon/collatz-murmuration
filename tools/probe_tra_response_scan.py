"""Adversarial fixed-parent scan for failure of root response-box dominance."""

from __future__ import annotations

import csv
import hashlib
import json
import os
import resource
import signal
import sys
import time
from collections import Counter
from pathlib import Path

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from tools.probe_tra_response_box import (
    SOURCES,
    Group,
    Profile,
    RowData,
    below,
    classify_box,
    require,
    rho,
    truncated,
)

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "working_data/tractable-row-atlas"
PREFIX = "TRA-response-scan-01"
PANEL = ((13, 8, 5, 99), (21, 13, 8, 9690))
MAX_CLASSES = 50000


def adverse_prefixes(parent: tuple[int, ...], u: int, z: int) -> list[int]:
    return [t for t in range(1, u) if 3**t < 2 ** (t + t * z // u - parent[t])]


def select_parents(profiles: list[Profile], n: int, u: int, z: int) -> list[Profile]:
    ordered = sorted(profiles, key=lambda profile: profile.index)
    if n == 13:
        return ordered
    return [profile for profile in ordered if max(profile.bridge) > 0 and adverse_prefixes(profile.bridge, u, z)][:128]


def dominance_flags(counts: list[int]) -> tuple[bool, list[int]]:
    if not counts:
        raise ValueError("empty response dimension")
    narrowing = [t for t in range(1, len(counts)) if counts[t] < counts[0]]
    return counts[0] > 0 and any(count == 0 for count in counts[1:]), narrowing


def cell_weight_witness(
    parent: tuple[int, ...], lower: tuple[int, ...], upper: tuple[int, ...], u: int, z: int
) -> dict:
    """Direct Green-column cell expansion, independent of response propagation."""
    gaps = [(t + 1) * z // u - t * z // u + parent[t] - parent[t + 1] for t in range(u)]
    cells, low, high = [], [0] * u, [0] * u
    for ell in range(1, u):
        for h in range(1, parent[ell] + 1):
            weights = []
            for t in range(u):
                distance = (ell - t) % u
                arc_length = sum(gaps[(t + offset) % u] + 1 for offset in range(distance))
                weights.append(2 ** (arc_length + parent[ell] - h) * 3 ** (u - 1 - distance))
            label = u * z - (ell * z // u - h + 1) * u - (u - ell) * z
            cells.append({"temporal": ell, "height": h, "label": label, "weights": weights})
            for t, weight in enumerate(weights):
                low[t] += weight * (h > upper[ell])
                high[t] += weight * (h > lower[ell])
    return {"cells": cells, "lower_mass_numerators": low, "upper_mass_numerators": high}


class Scan:
    def __init__(self) -> None:
        self.start = self.last = time.monotonic()
        self.stopped = False
        self.state = {
            "status": "running",
            "phase": "init",
            "scanned": 0,
            "accepted_profiles": 0,
            "classes": 0,
            "parents_completed": 0,
            "selected_parents": 0,
            "narrowing_classes": 0,
            "nonroot_only_rejections": 0,
            "argv": sys.argv,
            "seed": None,
        }
        specs = {
            "profiles": ("csv", ["n", "u", "z", "profile_index", "bridge", "rho", "flat_endpoint"]),
            "classes": (
                "csv",
                [
                    "n",
                    "u",
                    "z",
                    "parent_index",
                    "precision",
                    "signature",
                    "population",
                    "neutral",
                    "proper_neutral",
                    "root_count",
                    "minimum_count",
                    "narrowing_coordinates",
                    "empty_coordinates",
                    "decision",
                ],
            ),
            "parents": ("jsonl", None),
            "sources": ("jsonl", None),
            "witnesses": ("jsonl", None),
            "rows": ("jsonl", None),
            "events": ("jsonl", None),
            "failures": ("jsonl", None),
            "checkpoint": ("json", None),
            "summary": ("md", None),
        }
        self.paths = {name: BASE / f"{PREFIX}-{name}.{suffix}" for name, (suffix, _) in specs.items()}
        if any(path.exists() for path in self.paths.values()):
            raise FileExistsError("scan prefix already exists")
        BASE.mkdir(parents=True, exist_ok=True)
        self.handles = {
            name: path.open("x", newline="")
            for name, path in self.paths.items()
            if name not in {"checkpoint", "summary"}
        }
        self.writers = {}
        for name, (_, fields) in specs.items():
            if fields:
                self.writers[name] = csv.DictWriter(self.handles[name], fieldnames=fields)
                self.writers[name].writeheader()
        self.first_narrowing = False
        self.worst_survivor = None
        for sig in (signal.SIGINT, signal.SIGTERM):
            signal.signal(sig, self.stop)
        self.tick(force=True)

    def stop(self, _signum: int, _frame: object) -> None:
        self.stopped = True

    def emit(self, name: str, record: object) -> None:
        self.handles[name].write(json.dumps(record, sort_keys=True, separators=(",", ":")) + "\n")

    def summary(self) -> str:
        return (
            "# TRA response dominance scan manifest\n\n"
            f"State: `{json.dumps(self.state, sort_keys=True)}`.\n\n"
            "Panel: all99 parents of(13,8,5), then first128 nonzero source-order parents of(21,13,8) "
            "having a prefix with3^t<2^{j_t(L)}; all children, precisions0,1,2. No sampling seed.\n\n"
            "Session: `tra_response_scan`. Command: "
            "`screen -dmS tra_response_scan /bin/zsh tools/run_tra_response_scan.zsh`.\n\n"
            "Caps:60seconds,1GiB RSS,64MiB output,50,000 classes. "
            "Status:`screen -ls` and checkpoint. [Log](TRA-response-scan-01.log).\n\n"
            + "\n".join(f"- [{name}]({path.name})" for name, path in self.paths.items())
            + "\n"
        )

    def tick(self, *, force: bool = False) -> None:
        now = time.monotonic()
        if not force and now - self.last < 1.5:
            return
        self.last = now
        for handle in self.handles.values():
            handle.flush()
        rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss * (1 if sys.platform == "darwin" else 1024)
        size = sum(os.fstat(handle.fileno()).st_size for handle in self.handles.values())
        self.state.update(elapsed_seconds=round(now - self.start, 3), peak_rss_bytes=rss, output_bytes=size)
        self.emit("events", self.state)
        self.handles["events"].flush()
        for name, body in (
            ("checkpoint", json.dumps(self.state, indent=2, sort_keys=True) + "\n"),
            ("summary", self.summary()),
        ):
            temporary = self.paths[name].with_suffix(".tmp")
            temporary.write_text(body)
            temporary.replace(self.paths[name])
        print(json.dumps(self.state, sort_keys=True), flush=True)
        if self.state["status"] == "running" and (
            self.stopped or now - self.start > 60 or rss > 1024**3 or size > 64 * 1024**2
        ):
            raise TimeoutError("signal/resource cap")

    def load(self) -> dict[tuple[int, int, int], RowData]:
        relative, expected, _selected = SOURCES[0]
        path, digest, size = ROOT / relative, hashlib.sha256(), 0
        self.state["phase"] = "source-hash"
        with path.open("rb") as handle:
            for chunk in iter(lambda: handle.read(1 << 20), b""):
                digest.update(chunk)
                size += len(chunk)
                self.tick()
        self.emit(
            "sources", {"path": relative, "expected_sha256": expected, "sha256": digest.hexdigest(), "bytes": size}
        )
        require(digest.hexdigest() == expected, "source hash mismatch")
        data = {tuple(key[:3]): RowData(tuple(key[:3])) for key in PANEL}
        self.state["phase"] = "load"
        with path.open(newline="") as handle:
            for source in csv.DictReader(handle):
                self.state["scanned"] += 1
                key = tuple(int(source[name]) for name in ("n", "u", "z"))
                if key in data:
                    bridge = tuple(json.loads(source["bridge"]))
                    numerator = rho(bridge, key[1], key[2])
                    profile = Profile(int(source["profile_index"]), bridge, numerator, int(source["flat_endpoint"]))
                    require(int(source["denominator"]) == 2 ** key[0] - 3 ** key[1], "source denominator")
                    data[key].accept(profile)
                    self.writers["profiles"].writerow(
                        dict(
                            zip(
                                ("n", "u", "z", "profile_index", "bridge", "rho", "flat_endpoint"),
                                (*key, profile.index, json.dumps(bridge), numerator, profile.flat_endpoint),
                                strict=True,
                            )
                        )
                    )
                    self.state["accepted_profiles"] += 1
                if self.state["scanned"] % 1000 == 0:
                    self.tick(force=True)
        for n, u, z, expected_count in PANEL:
            require(len(data[n, u, z].profiles) == expected_count, ((n, u, z), "population mismatch"))
        return data

    def selected(self, data: dict[tuple[int, int, int], RowData]) -> list[tuple[RowData, Profile]]:
        selected = []
        self.state["phase"] = "parent-selection"
        for n, u, z, _count in PANEL:
            row = data[n, u, z]
            parents = select_parents(row.profiles, n, u, z)
            for parent in parents:
                self.emit(
                    "parents",
                    {
                        "row": row.key,
                        "profile_index": parent.index,
                        "bridge": parent.bridge,
                        "height": max(parent.bridge),
                        "adverse_prefixes": adverse_prefixes(parent.bridge, u, z),
                        "selection": "all-parents" if n == 13 else "first128-adverse-prefix",
                        "status": "selected",
                    },
                )
                selected.append((row, parent))
                self.tick()
        self.state["selected_parents"] = len(selected)
        self.tick(force=True)
        return selected

    def parent(self, row: RowData, parent: Profile) -> bool:  # noqa: C901
        n, u, z = row.key
        denominator = 2**n - 3**u
        self.state.update(phase="group", row=row.key, parent_index=parent.index, grouped_children=0)
        children = []
        for index, profile in enumerate(row.profiles):
            if below(profile.bridge, parent.bridge):
                children.append(profile)
            if index % 500 == 0:
                self.state.update(scanned_child_candidates=index + 1, grouped_children=len(children))
                self.tick()
        lookup = {profile.bridge: profile for profile in children}
        require(len(lookup) == len(children), "duplicate child bridge")
        counters = Counter()
        for precision in (0, 1, 2):
            groups: dict[tuple[int, ...], Group] = {}
            for index, child in enumerate(children):
                signature = truncated(parent.bridge, child.bridge, precision)
                groups.setdefault(signature, Group()).accept(child, parent, denominator)
                if index % 500 == 0:
                    self.state.update(precision=precision, grouped_children=index + 1, grouped_classes=len(groups))
                    self.tick(force=True)
            self.state.update(phase="classify", precision=precision)
            require(sum(group.count for group in groups.values()) == len(children), "group population partition")
            for signature, group in sorted(groups.items()):
                if self.state["classes"] >= MAX_CLASSES:
                    raise TimeoutError("50,000 class cap")
                require(group.lower in lookup and group.upper in lookup, "unattained interval endpoints")
                result = classify_box(parent.bridge, group.lower, group.upper, u, z, precision)
                counts = result["candidate_counts"]
                primary, narrowing = dominance_flags(counts)
                if result["decision"] in {"empty-coordinate", "unique-reject"}:
                    require(
                        group.neutral == 0,
                        {
                            "error": "FALSE REJECTION",
                            "parent": parent.bridge,
                            "lower": group.lower,
                            "upper": group.upper,
                            "result": result,
                        },
                    )
                if result["decision"] == "unique-hit":
                    require(
                        group.neutral == 1 and tuple(result["candidate_child"]) in lookup, "unique candidate mismatch"
                    )
                record = {
                    "n": n,
                    "u": u,
                    "z": z,
                    "parent_index": parent.index,
                    "precision": precision,
                    "signature": json.dumps(signature),
                    "population": group.count,
                    "neutral": group.neutral,
                    "proper_neutral": group.proper_neutral,
                    "root_count": counts[0],
                    "minimum_count": min(counts),
                    "narrowing_coordinates": json.dumps(narrowing),
                    "empty_coordinates": json.dumps(result["empty_coordinates"]),
                    "decision": result["decision"],
                }
                self.writers["classes"].writerow(record)
                witness = {
                    **record,
                    "parent_bridge": parent.bridge,
                    "lower_child": group.lower,
                    "upper_child": group.upper,
                    "lower_index": lookup[group.lower].index,
                    "upper_index": lookup[group.upper].index,
                    "neutral_index": group.neutral_index,
                    **result,
                }
                if primary or narrowing and not self.first_narrowing:
                    weighted = cell_weight_witness(parent.bridge, group.lower, group.upper, u, z)
                    require(
                        weighted["lower_mass_numerators"] == list(result["lower_numerators"]), "lower cell-mass replay"
                    )
                    require(
                        weighted["upper_mass_numerators"] == list(result["upper_numerators"]), "upper cell-mass replay"
                    )
                    witness["cell_weight_witness"] = weighted
                    witness["selected_witness"] = "nonroot-only-rejection" if primary else "first-count-narrowing"
                    self.first_narrowing = True
                self.emit("witnesses", witness)
                self.state["classes"] += 1
                self.state["narrowing_classes"] += bool(narrowing)
                counters[result["decision"]] += 1
                if result["decision"] == "unresolved" and group.count > 1:
                    if self.worst_survivor is None or (precision, group.count) > (
                        self.worst_survivor["precision"],
                        self.worst_survivor["population"],
                    ):
                        self.worst_survivor = witness
                if primary:
                    self.state.update(status="counterexample", nonroot_only_rejections=1)
                    self.emit("rows", {"terminal": "verified-nonroot-only-rejection", "witness": witness})
                    self.tick(force=True)
                    return True
                self.tick(force=self.state["classes"] % 100 == 0)
        self.state["parents_completed"] += 1
        self.emit(
            "rows",
            {
                "row": row.key,
                "parent_index": parent.index,
                "children": len(children),
                "decisions": dict(counters),
                "status": "complete",
            },
        )
        self.tick(force=True)
        return False

    def run(self) -> int:
        try:
            for row, parent in self.selected(self.load()):
                if self.parent(row, parent):
                    return 0
            self.state["status"] = "complete-no-nonroot-rejection"
            return 0
        except TimeoutError as error:
            self.state.update(status="partial-resource", error=str(error))
            self.emit("failures", self.state)
            return 2
        except Exception as error:
            self.state.update(status="invalid", error=repr(error))
            self.emit("failures", self.state)
            raise
        finally:
            if self.worst_survivor is not None:
                self.emit("rows", {"worst_survivor": self.worst_survivor})
            self.tick(force=True)
            for handle in self.handles.values():
                handle.close()


if __name__ == "__main__":
    raise SystemExit(Scan().run())
