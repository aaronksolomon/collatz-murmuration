"""Detached exact fixed-parent response-box audit (RR-R9/RR-R10)."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
import resource
import signal
import sys
import time
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PANEL = ((13, 8, 5, 99), (21, 13, 8, 9690), (27, 17, 10, 312455))
SOURCES = (
    (
        "working_data/endpoint-image-tractability/EIS-circuits-01-profiles.csv",
        "eb9c1fbf97eb94809402350a828f2137c43d7552ca732270f3bf838e756835d9",
        ((13, 8, 5), (21, 13, 8)),
    ),
    (
        "working_data/endpoint-image-tractability/IA14.2-ap2a-01-profiles.csv",
        "221a05bf6314590b58d1a2c71f8122c06fc9b67ac6bee86f5a633509075e8744",
        ((27, 17, 10),),
    ),
)
PRECISIONS = (0, 1, 2)


def require(condition: bool, context: object) -> None:
    if not condition:
        raise ArithmeticError(str(context))


def legal(bridge: tuple[int, ...], u: int, z: int) -> bool:
    return (
        len(bridge) == u + 1
        and bridge[0] == bridge[-1] == 0
        and min(bridge) >= 0
        and all(bridge[t + 1] <= bridge[t] + (t + 1) * z // u - t * z // u for t in range(u))
    )


def rho(bridge: tuple[int, ...], u: int, z: int) -> int:
    if not legal(bridge, u, z):
        raise ValueError("nonlegal bridge")
    return sum(2 ** (t + t * z // u - bridge[t]) * 3 ** (u - 1 - t) for t in range(u))


def below(child: tuple[int, ...], parent: tuple[int, ...]) -> bool:
    return all(a <= b for a, b in zip(child, parent, strict=True))


def apply_transfer(values: tuple[int, ...], parent: tuple[int, ...], u: int, z: int) -> tuple[int, ...]:
    return tuple(
        2 ** ((t + 1) * z // u - t * z // u + parent[t] - parent[t + 1] + 1) * values[(t + 1) % u] - 3 * values[t]
        for t in range(u)
    )


def response_numerators(parent: tuple[int, ...], child: tuple[int, ...], u: int, z: int) -> tuple[int, ...]:
    """Return D times the response, checked by cyclic transfer and root rho."""
    if not below(child, parent):
        raise ValueError("child is not contained")
    denominator = 2 ** (u + z) - 3**u
    if denominator <= 1:
        raise ValueError("requires D>1")
    first = rho(child, u, z) - rho(parent, u, z)
    values, current = [], first
    source = tuple(2 ** (parent[t] - child[t]) - 1 for t in range(u))
    for t in range(u):
        values.append(current)
        exponent = (t + 1) * z // u - t * z // u + parent[t] - parent[t + 1] + 1
        current, remainder = divmod(3 * current + denominator * source[t], 2**exponent)
        require(remainder == 0, ("response dyadic division", t))
    result = tuple(values)
    require(current == first, "response cyclic boundary")
    require(apply_transfer(result, parent, u, z) == tuple(denominator * x for x in source), "A N = D source")
    require(all(value >= 0 for value in result), "response positivity")
    require(all(value % denominator == 0 for value in result) == (first % denominator == 0), "endpoint integrality")
    return result


def truncated(parent: tuple[int, ...], child: tuple[int, ...], precision: int) -> tuple[int, ...]:
    return tuple(min(a - b, precision) for a, b in zip(parent, child, strict=True))


def progression_box(lower: int, upper: int, denominator: int, residue: int, modulus: int) -> tuple[int, int, int]:
    """Endpoints are integer numerators over positive denominator."""
    if denominator <= 0 or modulus <= 0 or lower > upper:
        raise ValueError("invalid interval")
    divisor = denominator * modulus
    first = -(-(lower - denominator * residue) // divisor)
    last = (upper - denominator * residue) // divisor
    return max(0, last - first + 1), residue + modulus * first, residue + modulus * last


def classify_box(  # noqa: C901
    parent: tuple[int, ...], lower_child: tuple[int, ...], upper_child: tuple[int, ...], u: int, z: int, precision: int
) -> dict[str, object]:
    """No endpoint labels or enumeration oracle enters this criterion."""
    if precision < 0 or not below(lower_child, upper_child) or not below(upper_child, parent):
        raise ValueError("invalid response interval")
    denominator, modulus = 2 ** (u + z) - 3**u, 2**precision
    require(
        truncated(parent, lower_child, precision) == truncated(parent, upper_child, precision), "nonconstant transcript"
    )
    low = response_numerators(parent, upper_child, u, z)
    high = response_numerators(parent, lower_child, u, z)
    inverse = pow(denominator, -1, modulus) if modulus > 1 else 0
    residues = tuple(value * inverse % modulus for value in low)
    require(residues == tuple(value * inverse % modulus for value in high), "response residue mismatch")
    boxes = [progression_box(a, b, denominator, r, modulus) for a, b, r in zip(low, high, residues, strict=True)]
    counts = [box[0] for box in boxes]
    output: dict[str, object] = {
        "lower_numerators": low,
        "upper_numerators": high,
        "residues": residues,
        "candidate_counts": counts,
        "empty_coordinates": [t for t, count in enumerate(counts) if not count],
        "decision": "unresolved",
        "candidate_response": None,
        "candidate_source": None,
        "candidate_child": None,
    }
    if 0 in counts:
        output["decision"] = "empty-coordinate"
        return output
    if any(count != 1 for count in counts):
        return output
    candidate = tuple(box[1] for box in boxes)
    powers = tuple(value + 1 for value in apply_transfer(candidate, parent, u, z))
    output.update(candidate_response=candidate, candidate_source=powers, decision="unique-reject")
    if any(value <= 0 or value & (value - 1) for value in powers):
        return output
    heights = tuple(value.bit_length() - 1 for value in powers) + (0,)
    child = tuple(a - b for a, b in zip(parent, heights, strict=True))
    if not legal(child, u, z) or not below(lower_child, child) or not below(child, upper_child):
        return output
    output.update(decision="unique-hit", candidate_child=child)
    require(
        response_numerators(parent, child, u, z) == tuple(denominator * value for value in candidate),
        "candidate replay",
    )
    return output


@dataclass(frozen=True)
class Profile:
    index: int
    bridge: tuple[int, ...]
    numerator: int
    flat_endpoint: int


@dataclass
class Group:
    count: int = 0
    lower: tuple[int, ...] = ()
    upper: tuple[int, ...] = ()
    first_index: int = 0
    neutral: int = 0
    proper_neutral: int = 0
    neutral_index: int = 0
    nonneutral_index: int = 0

    def accept(self, profile: Profile, parent: Profile, denominator: int) -> None:
        if not self.count:
            self.lower = self.upper = profile.bridge
            self.first_index = profile.index
        else:
            self.lower = tuple(map(min, self.lower, profile.bridge))
            self.upper = tuple(map(max, self.upper, profile.bridge))
        self.count += 1
        neutral = (profile.numerator - parent.numerator) % denominator == 0
        self.neutral += neutral
        self.proper_neutral += neutral and profile.index != parent.index
        if neutral and not self.neutral_index:
            self.neutral_index = profile.index
        if not neutral and not self.nonneutral_index:
            self.nonneutral_index = profile.index


@dataclass
class RowData:
    key: tuple[int, int, int]
    profiles: list[Profile] = field(default_factory=list)
    parent: Profile | None = None
    known_child: Profile | None = None
    collision_buckets: dict[int, list[Profile]] = field(default_factory=lambda: defaultdict(list))
    canonical_to_flat: dict[int, int] = field(default_factory=dict)
    flat_to_canonical: dict[int, int] = field(default_factory=dict)

    def accept(self, profile: Profile) -> bool:
        n, u, z = self.key
        denominator = 2**n - 3**u
        require(profile.index == len(self.profiles) + 1, (self.key, "profile ordering"))
        residue = profile.numerator % denominator
        require(
            self.canonical_to_flat.setdefault(residue, profile.flat_endpoint) == profile.flat_endpoint,
            "canonical/flat fiber map",
        )
        require(
            self.flat_to_canonical.setdefault(profile.flat_endpoint, residue) == residue, "flat/canonical fiber map"
        )
        require((residue == 0) == (profile.flat_endpoint == 0), "zero map")
        self.profiles.append(profile)
        if self.parent is not None:
            return False
        if n != 27:
            if profile.bridge == tuple(t * z // u for t in range(u)) + (0,):
                self.parent = profile
                return True
            return False
        for previous in self.collision_buckets[residue]:
            if below(previous.bridge, profile.bridge):
                self.parent, self.known_child = profile, previous
            elif below(profile.bridge, previous.bridge):
                self.parent, self.known_child = previous, profile
            else:
                continue
            require(self.parent.bridge != self.known_child.bridge, "strict comparable pair")
            self.collision_buckets.clear()
            return True
        self.collision_buckets[residue].append(profile)
        return False


class Run:
    def __init__(self, prefix: Path, wall_seconds: float) -> None:
        self.prefix, self.wall_seconds = prefix, wall_seconds
        self.start = self.last = time.monotonic()
        self.state: dict[str, object] = {
            "status": "running",
            "phase": "init",
            "scanned": 0,
            "accepted": 0,
            "classes": 0,
            "rows": 0,
            "argv": sys.argv,
            "wall_seconds": wall_seconds,
            "seed": None,
        }
        self.stopped = False
        self.paths = {
            name: prefix.with_name(f"{prefix.name}-{name}.{suffix}")
            for name, suffix in (
                ("sources", "jsonl"),
                ("parents", "jsonl"),
                ("profiles", "csv"),
                ("members", "csv"),
                ("classes", "csv"),
                ("witnesses", "jsonl"),
                ("rows", "jsonl"),
                ("events", "jsonl"),
                ("failures", "jsonl"),
                ("checkpoint", "json"),
                ("summary", "md"),
            )
        }
        if any(path.exists() for path in self.paths.values()):
            raise FileExistsError("output prefix already exists")
        prefix.parent.mkdir(parents=True, exist_ok=True)
        self.handles = {
            name: path.open("x", newline="")
            for name, path in self.paths.items()
            if name not in {"checkpoint", "summary"}
        }
        fields = {
            "profiles": ["n", "u", "z", "profile_index", "bridge", "rho", "flat_endpoint"],
            "members": ["n", "u", "z", "precision", "profile_index", "signature"],
            "classes": [
                "n",
                "u",
                "z",
                "kind",
                "precision",
                "signature",
                "population",
                "nonsingleton",
                "neutral",
                "proper_neutral",
                "decision",
                "candidate_counts",
                "lower_index",
                "upper_index",
            ],
        }
        self.writers = {
            name: csv.DictWriter(self.handles[name], fieldnames=columns) for name, columns in fields.items()
        }
        for writer in self.writers.values():
            writer.writeheader()
        for sig in (signal.SIGTERM, signal.SIGINT):
            signal.signal(sig, self.stop)
        self.tick(force=True)

    def stop(self, _signum: int, _frame: object) -> None:
        self.stopped = True

    def emit(self, name: str, record: object) -> None:
        self.handles[name].write(json.dumps(record, separators=(",", ":"), sort_keys=True) + "\n")

    def tick(self, *, force: bool = False) -> None:
        now = time.monotonic()
        if not force and now - self.last < 1.5:
            return
        self.last = now
        self.state["elapsed_seconds"] = round(now - self.start, 3)
        for handle in self.handles.values():
            handle.flush()
        rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss * (1 if sys.platform == "darwin" else 1024)
        output_bytes = sum(os.fstat(handle.fileno()).st_size for handle in self.handles.values())
        self.state.update(peak_rss_bytes=rss, output_bytes=output_bytes)
        self.emit("events", self.state)
        self.handles["events"].flush()
        for name, body in (
            ("checkpoint", json.dumps(self.state, indent=2, sort_keys=True) + "\n"),
            ("summary", self.summary()),
        ):
            path = self.paths[name]
            temporary = path.with_suffix(path.suffix + ".tmp")
            temporary.write_text(body)
            temporary.replace(path)
        print(json.dumps(self.state, sort_keys=True), flush=True)
        if self.state["status"] == "running" and (
            self.stopped or now - self.start > self.wall_seconds or rss > 4 * 1024**3 or output_bytes > 128 * 1024**2
        ):
            raise TimeoutError("signal/resource cap; streamed partial output preserved")

    def summary(self) -> str:
        links = "\n".join(f"- [{name}]({path.name})" for name, path in self.paths.items())
        return (
            "# TRA response-box operational manifest\n\n"
            f"Status: {self.state['status']}. State: `{json.dumps(self.state, sort_keys=True)}`.\n\n"
            "Domain: all canonical children of preregistered deterministic parents on "
            "(13,8,5), (21,13,8), (27,17,10); precisions 0,1,2; selected point controls at parent height.\n\n"
            "Selection: greatest parent for first two rows; first comparable same-canonical-endpoint "
            "pair encountered in increasing source profile order for length 27.\n\n"
            "Session: `tra_response_box`. Command: "
            "`screen -dmS tra_response_box /bin/zsh tools/run_tra_response_box.zsh`.\n\n"
            "Status check: `screen -ls`; inspect `TRA-response-box-01-checkpoint.json`. "
            "Log: [log](TRA-response-box-01.log).\n\n"
            "Caps: 300 seconds, 4 GiB RSS, 128 MiB output, 50,000 classified census classes. No random seed.\n\n"
            + links
            + "\n"
        )

    def pin(self, relative: str, expected: str) -> None:
        digest, size = hashlib.sha256(), 0
        self.state["phase"] = "hash:" + relative
        with (ROOT / relative).open("rb") as handle:
            for chunk in iter(lambda: handle.read(1 << 20), b""):
                digest.update(chunk)
                size += len(chunk)
                self.tick()
        actual = digest.hexdigest()
        self.emit("sources", {"path": relative, "expected_sha256": expected, "sha256": actual, "bytes": size})
        require(actual == expected, (relative, "hash mismatch", actual))
        self.tick(force=True)

    def load(self) -> dict[tuple[int, int, int], RowData]:
        data = {tuple(row[:3]): RowData(tuple(row[:3])) for row in PANEL}
        for relative, expected, selected in SOURCES:
            self.pin(relative, expected)
            self.state["phase"] = "load:" + relative
            with (ROOT / relative).open(newline="") as handle:
                for source in csv.DictReader(handle):
                    self.state["scanned"] += 1
                    key = tuple(int(source[name]) for name in ("n", "u", "z"))
                    if key in selected:
                        bridge = tuple(json.loads(source.get("bridge_json", source.get("bridge", ""))))
                        numerator = rho(bridge, key[1], key[2])
                        require("rho" not in source or int(source["rho"]) == numerator, (key, "source numerator"))
                        profile = Profile(int(source["profile_index"]), bridge, numerator, int(source["flat_endpoint"]))
                        require(int(source["denominator"]) == 2 ** key[0] - 3 ** key[1], (key, "D"))
                        selected_now = data[key].accept(profile)
                        self.writers["profiles"].writerow(
                            dict(
                                zip(
                                    ("n", "u", "z", "profile_index", "bridge", "rho", "flat_endpoint"),
                                    (*key, profile.index, json.dumps(bridge), numerator, profile.flat_endpoint),
                                    strict=True,
                                )
                            )
                        )
                        self.state["accepted"] += 1
                        if selected_now:
                            parent, child = data[key].parent, data[key].known_child
                            self.emit(
                                "parents",
                                {
                                    "row": key,
                                    "source": relative,
                                    "source_sha256": expected,
                                    "selection": "greatest" if key[0] != 27 else "first-comparable-source-pair",
                                    "parent_index": parent.index,
                                    "parent_bridge": parent.bridge,
                                    "parent_rho": parent.numerator,
                                    "parent_flat": parent.flat_endpoint,
                                    "known_child_index": child.index if child else None,
                                    "known_child_bridge": child.bridge if child else None,
                                },
                            )
                            self.tick(force=True)
                    if self.state["scanned"] % 1000 == 0:
                        self.tick(force=True)
            self.tick(force=True)
        for n, u, z, expected_count in PANEL:
            row = data[n, u, z]
            require(
                len(row.profiles) == expected_count and row.parent is not None, (row.key, "panel/parent incomplete")
            )
            if n == 27:
                require(row.known_child is not None, "missing proper-neutral control")
            row.canonical_to_flat.clear()
            row.flat_to_canonical.clear()
        return data

    def audit_class(
        self,
        row: RowData,
        group: Group,
        precision: int,
        signature: tuple[int, ...],
        kind: str,
        lookup: dict[tuple[int, ...], Profile],
    ) -> dict[str, object]:
        n, u, z = row.key
        parent = row.parent
        require(parent is not None, "missing parent")
        require(group.lower in lookup and group.upper in lookup, "unattained class extrema")
        result = classify_box(parent.bridge, group.lower, group.upper, u, z, precision)
        decision = result["decision"]
        if decision in {"empty-coordinate", "unique-reject"}:
            require(group.neutral == 0, (row.key, "FALSE REJECTION", precision, signature, result))
        if decision == "unique-hit":
            require(group.neutral == 1, (row.key, "unique ground truth mismatch"))
            require(
                tuple(result["candidate_child"]) == lookup[group.lower].bridge
                or tuple(result["candidate_child"]) in lookup,
                "candidate not enumerated",
            )
        record = {
            "n": n,
            "u": u,
            "z": z,
            "kind": kind,
            "precision": precision,
            "signature": json.dumps(signature),
            "population": group.count,
            "nonsingleton": int(group.count > 1),
            "neutral": group.neutral,
            "proper_neutral": group.proper_neutral,
            "decision": decision,
            "candidate_counts": json.dumps(result["candidate_counts"]),
            "lower_index": lookup[group.lower].index,
            "upper_index": lookup[group.upper].index,
        }
        self.writers["classes"].writerow(record)
        witness = {
            **record,
            "parent_index": parent.index,
            "parent_bridge": parent.bridge,
            "lower_child": group.lower,
            "upper_child": group.upper,
            "neutral_index": group.neutral_index,
            "nonneutral_index": group.nonneutral_index,
            **result,
        }
        self.emit("witnesses", witness)
        self.state["classes"] += kind == "census"
        self.tick(force=int(self.state["classes"]) % 100 == 0)
        return witness

    def row(self, row: RowData) -> None:  # noqa: C901
        n, u, z = row.key
        denominator, parent = 2**n - 3**u, row.parent
        require(parent is not None, "missing parent")
        self.state["phase"] = f"group:{n},{u},{z}"
        children = [profile for profile in row.profiles if below(profile.bridge, parent.bridge)]
        lookup = {profile.bridge: profile for profile in children}
        require(len(lookup) == len(children), "duplicate child bridge")
        groups: dict[tuple[int, tuple[int, ...]], Group] = {}
        for index, profile in enumerate(children):
            for precision in PRECISIONS:
                signature = truncated(parent.bridge, profile.bridge, precision)
                key = precision, signature
                if key not in groups:
                    if len(groups) + int(self.state["classes"]) >= 50000:
                        raise TimeoutError("50,000 class cap during grouping")
                    groups[key] = Group()
                groups[key].accept(profile, parent, denominator)
                self.writers["members"].writerow(
                    {
                        "n": n,
                        "u": u,
                        "z": z,
                        "precision": precision,
                        "profile_index": profile.index,
                        "signature": json.dumps(signature),
                    }
                )
            if index % 1000 == 0:
                self.state.update(grouped_children=index + 1, grouped_classes=len(groups))
                self.tick(force=True)
        self.tick(force=True)
        self.state["phase"] = f"classify:{n},{u},{z}"
        counts: Counter[str] = Counter()
        worst = None
        for (precision, signature), group in sorted(groups.items()):
            witness = self.audit_class(row, group, precision, signature, "census", lookup)
            counts[str(witness["decision"])] += 1
            if group.count > 1:
                counts["nonsingleton:" + str(witness["decision"])] += 1
            if witness["decision"] == "unresolved" and (
                worst is None or (precision, group.count) > (worst["precision"], worst["population"])
            ):
                worst = witness
        if worst is not None:
            self.emit("rows", {"row": row.key, "worst_survivor": worst})
        height = max(parent.bridge)
        nonneutral = next(profile for profile in children if (profile.numerator - parent.numerator) % denominator)
        controls = [parent, nonneutral] + ([row.known_child] if row.known_child else [])
        for profile in controls:
            group = Group()
            group.accept(profile, parent, denominator)
            witness = self.audit_class(
                row, group, height, truncated(parent.bridge, profile.bridge, height), "point-control", lookup
            )
            require(
                witness["decision"] == ("unique-hit" if group.neutral else "empty-coordinate"), "point control failure"
            )
        self.emit(
            "rows",
            {
                "row": row.key,
                "parent_index": parent.index,
                "parent_height": height,
                "children": len(children),
                "classes": len(groups),
                "decisions": dict(counts),
                "proper_neutral_children": sum(
                    (profile.numerator - parent.numerator) % denominator == 0 and profile.index != parent.index
                    for profile in children
                ),
                "status": "complete",
            },
        )
        self.state["rows"] += 1
        self.tick(force=True)

    def execute(self) -> int:
        try:
            data = self.load()
            for n, u, z, _expected in PANEL:
                self.row(data.pop((n, u, z)))
            self.state["status"] = "complete"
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
            self.tick(force=True)
            for handle in self.handles.values():
                handle.close()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prefix", type=Path, default=ROOT / "working_data/tractable-row-atlas/TRA-response-box-01")
    parser.add_argument("--wall-seconds", type=float, default=300)
    args = parser.parse_args()
    return Run(args.prefix, args.wall_seconds).execute()


if __name__ == "__main__":
    raise SystemExit(main())
