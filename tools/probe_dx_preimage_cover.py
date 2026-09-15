"""Exact universal upward-word preimage covers in ternary coordinates."""

from __future__ import annotations

import argparse
import csv
import time
from dataclasses import asdict, dataclass
from fractions import Fraction
from pathlib import Path

from tools.probe_dx_family_lab import Stream
from tools.probe_dx_prefix_cover import cylinder_step, interval_count
from tools.probe_dx_survivor_tails import LARGE_ROW


@dataclass(frozen=True)
class PreimageMap:
    word: str
    weight: int
    entrance: int
    endpoint: int

    @property
    def depth(self) -> int:
        return len(self.word)

    def ancestor(self, target: int) -> int | None:
        modulus = 3**self.weight
        quotient, residual = divmod(target - self.endpoint, modulus)
        if residual or quotient < 0:
            return None
        value = self.entrance + (quotient << self.depth)
        if not 0 < value < target:
            raise ArithmeticError("preimage is not a positive strict decrease")
        return value


class TernaryCover:
    """Disjoint/nested cylinders, retaining real maps rather than synthetic terminals."""

    def __init__(self):
        self.root: dict = {}

    def insert(self, mapping: PreimageMap) -> bool:
        node = self.root
        residue = mapping.endpoint
        for _ in range(mapping.weight):
            if "map" in node:
                return False
            residue, digit = divmod(residue, 3)
            node = node.setdefault(digit, {})
        if "map" in node:
            return False
        node.clear()
        node["map"] = mapping
        return True

    def lookup(self, target: int) -> PreimageMap | None:
        node = self.root
        while "map" not in node:
            target, digit = divmod(target, 3)
            node = node.get(digit)
            if node is None:
                return None
        return node["map"]

    def maps(self) -> list[PreimageMap]:
        found = []
        pending = [self.root]
        while pending:
            node = pending.pop()
            if "map" in node:
                found.append(node["map"])
            else:
                pending.extend(node.values())
        return sorted(found, key=lambda m: (m.weight, m.endpoint, m.depth, m.word))

    def density(self) -> Fraction:
        return sum((Fraction(1, 3**m.weight) for m in self.maps()), Fraction())


def root_count(mapping: PreimageMap, upper: int) -> int:
    modulus = 3**mapping.weight
    residue = mapping.endpoint + modulus * (((3 - mapping.endpoint) * pow(modulus, -1, 4)) % 4)
    return interval_count(residue, 4 * modulus, 1, upper)


def children(mapping: PreimageMap) -> list[PreimageMap]:
    answer = []
    for bit in (0, 1):
        weight = mapping.weight + bit
        if 3**weight <= 1 << (mapping.depth + 1):
            continue
        r, e, q = cylinder_step(mapping.depth, mapping.entrance, mapping.endpoint, mapping.weight, bit)
        if not 0 < r < e < 3**q or e % 3 == 0:
            raise ArithmeticError("upward-map endpoint invariant failed")
        answer.append(PreimageMap(mapping.word + str(bit), q, r, e))
    return answer


def threshold_disagreement(n: int, u: int, horizon: int) -> int | None:
    for b in range(1, horizon + 1):
        q = (u * b + n - 1) // n
        if 3**q <= 1 << b:
            return b
    return None


def catalog(output: Stream, horizon: int = 24, state_cap: int = 500000, transitions_cap: int = 3000000) -> str:
    fields = ("depth", "parent_offset", "word", "weight", "entrance", "endpoint")
    cover = TernaryCover()
    parents = [PreimageMap("", 0, 0, 0)]
    transitions = 0
    status = "complete"
    with (
        (Path(output_path(output)) / "prefixes.csv").open("x", newline="") as prefixes,
        (Path(output_path(output)) / "antichains.csv").open("x", newline="") as antichains,
    ):
        writer = csv.DictWriter(prefixes, fieldnames=fields)
        saved = csv.DictWriter(antichains, fieldnames=("cutoff", "word", "weight", "entrance", "endpoint"))
        writer.writeheader()
        saved.writeheader()
        prefixes.flush()
        antichains.flush()
        for depth in range(1, horizon + 1):
            following = []
            processed = 0
            for parent in parents:
                if time.monotonic() - output.start >= 180 or transitions + 2 > transitions_cap:
                    status = "time_cap" if time.monotonic() - output.start >= 180 else "transition_cap"
                    break
                staged = children(parent)
                transitions += 2
                if len(following) + len(staged) > state_cap:
                    status = "state_cap"
                    break
                for child in staged:
                    following.append(child)
                    cover.insert(child)
                    writer.writerow(dict(depth=depth, parent_offset=processed, **asdict(child)))
                processed += 1
                if processed % 512 == 0:
                    prefixes.flush()
                    output.event(
                        "progress",
                        depth=depth,
                        processed_parents=processed,
                        total_parents=len(parents),
                        next_states=len(following),
                        transitions=transitions,
                    )
            prefixes.flush()
            active = cover.maps()
            measure = cover.density()
            for mapping in active:
                saved.writerow(dict(cutoff=depth, **asdict(mapping)))
            antichains.flush()
            output.emit(
                dict(
                    depth=depth,
                    status=status,
                    prefixes=len(following),
                    processed_parents=processed,
                    total_parents=len(parents),
                    transitions=transitions,
                    classes=len(active),
                    density=str(measure),
                    unit_covered=str(measure * Fraction(3, 2)),
                    unit_residual=str(1 - measure * Fraction(3, 2)),
                    envelope_count=sum(root_count(m, (1 << depth) - 1) for m in active),
                    large_envelope_count=sum(root_count(m, (1 << 75) - 1) for m in active),
                )
            )
            output.event(
                "depth_done",
                depth=depth,
                status=status,
                prefixes=len(following),
                classes=len(active),
                density=str(measure),
            )
            if status != "complete":
                break
            parents = following
        for n, u in ((5, 3), (100, 63), (997, 629), LARGE_ROW):
            output.event(
                "barrier_control", n=n, u=u, horizon=horizon, first_disagreement=threshold_disagreement(n, u, horizon)
            )
    return status


def output_path(output: Stream) -> str:
    return str(Path(output.data.name).parent)


def load_cover(path: Path, cutoff: int) -> TernaryCover:
    cover = TernaryCover()
    with path.open() as handle:
        for row in csv.DictReader(handle):
            if int(row["cutoff"]) == cutoff:
                cover.insert(PreimageMap(row["word"], int(row["weight"]), int(row["entrance"]), int(row["endpoint"])))
    if not cover.maps():
        raise ValueError("empty/missing catalog cutoff")
    return cover


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    output = Stream(args.output, {"schema": "dx-preimage-catalog-v1", "depth": 24, "seconds": 180})
    status = "complete"
    try:
        status = catalog(output)
    except BaseException:
        status = "failed"
        raise
    finally:
        output.close(status)


if __name__ == "__main__":
    main()
