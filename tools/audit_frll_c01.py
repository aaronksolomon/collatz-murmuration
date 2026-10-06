#!/usr/bin/env python3
"""Independently replay the minimal FRLL-C0/C1 return certificate."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
from itertools import pairwise
from pathlib import Path
from typing import Sequence

ROW = (21, 13, 8, 502_829)
EXPECTED_COUNTS = {
    "vertices": 9_690,
    "candidate_transfers": 50_388,
    "edges": 41_546,
    "collision_queries": 4,
    "reachable_queries": 1,
}


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def direct_rho_profile(gaps: tuple[int, ...]) -> tuple[int, ...]:
    """Evaluate every rooted numerator directly from the defining sum."""
    size = len(gaps)
    values: list[int] = []
    for root in range(size):
        prefix = 0
        value = 0
        for offset in range(size):
            if offset:
                prefix += gaps[(root + offset - 1) % size]
            value += 2 ** (offset + prefix) * 3 ** (size - 1 - offset)
        values.append(value)
    return tuple(values)


def canonical_rotation(values: tuple[int, ...]) -> tuple[int, ...]:
    return min(values[index:] + values[:index] for index in range(len(values)))


def transferred(values: tuple[int, ...], donor: int) -> tuple[int, ...]:
    if values[donor] <= 0:
        raise ValueError("donor has no gap mass")
    result = list(values)
    result[donor] -= 1
    result[(donor - 1) % len(values)] += 1
    return tuple(result)


def frobenius_coordinate(label: int, *, u: int, z: int) -> tuple[int, int]:
    """Recover the canonical positive-gap coordinate of one cell label."""
    for b_value in range(1, u):
        shifted = label + b_value * z
        if shifted % u:
            continue
        a_value = z - shifted // u
        if 1 <= a_value < z and a_value * u + b_value * z < u * z:
            return a_value, b_value
    raise ArithmeticError(f"gap label {label} has no Frobenius coordinate")


def positive_cell_mass(label: int, *, u: int, z: int) -> int:
    """Evaluate the EIS normalized positive mass directly."""
    a_value, b_value = frobenius_coordinate(label, u=u, z=z)
    exponent = u + a_value - b_value - 3
    if exponent < 0:
        raise ArithmeticError("cell mass has a negative dyadic exponent")
    return 2**exponent * 3 ** (b_value - 1)


def positive_mass(cells: frozenset[int], *, u: int, z: int) -> int:
    return sum(positive_cell_mass(cell, u=u, z=z) for cell in cells)


def _load_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def audit(prefix: Path) -> dict[str, object]:  # noqa: C901
    checkpoint_path = prefix.with_name(prefix.name + "-checkpoint.json")
    vertices_path = prefix.with_name(prefix.name + "-vertices.csv")
    edges_path = prefix.with_name(prefix.name + "-edges.csv")
    ranks_path = prefix.with_name(prefix.name + "-ranks.csv")
    depths_path = prefix.with_name(prefix.name + "-depths.csv")
    pairs_path = prefix.with_name(prefix.name + "-pairs.csv")
    witnesses_path = prefix.with_name(prefix.name + "-witnesses.jsonl")
    checkpoint = json.loads(checkpoint_path.read_text(encoding="utf-8"))
    if checkpoint["status"] != "complete" or tuple(checkpoint["row"]) != ROW:
        raise ArithmeticError("run checkpoint is not the complete pinned row")
    observed_counts = {
        "vertices": int(checkpoint["profiles_accepted"]),
        "candidate_transfers": int(checkpoint["candidate_transfers"]),
        "edges": int(checkpoint["improving_edges"]),
        "collision_queries": int(checkpoint["collision_queries"]),
        "reachable_queries": int(checkpoint["reachable_queries"]),
    }
    if observed_counts != EXPECTED_COUNTS:
        raise ArithmeticError("run counts changed")
    output_paths = {
        "vertices": vertices_path,
        "edges": edges_path,
        "ranks": ranks_path,
        "depths": depths_path,
        "pairs": pairs_path,
    }
    output_hashes = {name: sha256_file(path) for name, path in output_paths.items()}
    if output_hashes != checkpoint["graph_hashes"]:
        raise ArithmeticError("run output hash mismatch")

    vertex_rows = _load_csv(vertices_path)
    rank_rows = _load_csv(ranks_path)
    pair_rows = _load_csv(pairs_path)
    edge_rows = _load_csv(edges_path)
    witnesses = [json.loads(line) for line in witnesses_path.read_text(encoding="utf-8").splitlines()]
    if len(vertex_rows) != EXPECTED_COUNTS["vertices"] or len(rank_rows) != len(vertex_rows):
        raise ArithmeticError("vertex or rank population changed")
    if len(edge_rows) != EXPECTED_COUNTS["edges"] or len(pair_rows) != 4 or len(witnesses) != 1:
        raise ArithmeticError("edge, pair, or witness population changed")

    vertices = {int(row["profile_index"]): row for row in vertex_rows}
    ranks = {int(row["profile_index"]): row for row in rank_rows}
    edge_pairs = {
        (int(row["source_profile_index"]), int(row["target_profile_index"])) for row in edge_rows
    }
    witness = witnesses[0]
    path = tuple(int(value) for value in witness["path_profile_indices"])
    if len(path) != 16 or path[0] != 902 or path[-1] != 5900:
        raise ArithmeticError("minimal return path changed")
    for (source_index, target_index), ledger in zip(pairwise(path), witness["edge_ledger"], strict=True):
        if (source_index, target_index) not in edge_pairs:
            raise ArithmeticError("witness path edge is absent from the complete graph")
        source = vertices[source_index]
        target = vertices[target_index]
        source_gaps = tuple(json.loads(source["necklace"]))
        target_gaps = tuple(json.loads(target["necklace"]))
        donor = int(ledger["donor"])
        if canonical_rotation(transferred(source_gaps, donor)) != target_gaps:
            raise ArithmeticError("witness donor does not reconstruct its target")
        source_profile = direct_rho_profile(source_gaps)
        target_profile = direct_rho_profile(target_gaps)
        if min(target_profile) <= min(source_profile):
            raise ArithmeticError("witness edge does not increase rho_min")
        if int(source["rho_min"]) != min(source_profile) or int(target["rho_min"]) != min(target_profile):
            raise ArithmeticError("stored rho_min disagrees with direct evaluation")

    source = vertices[path[0]]
    target = vertices[path[-1]]
    source_rho = int(source["rho_canonical"])
    target_rho = int(target["rho_canonical"])
    modulus = ROW[3]
    if source_rho % modulus != target_rho % modulus:
        raise ArithmeticError("return endpoints are not equal modulo D")
    if target_rho - source_rho != 4 * modulus:
        raise ArithmeticError("return lift is not the recorded four-D wrap")
    source_ideal = frozenset(json.loads(source["ideal"]))
    target_ideal = frozenset(json.loads(target["ideal"]))
    if source_ideal <= target_ideal or target_ideal <= source_ideal:
        raise ArithmeticError("return endpoint ideals are not incomparable")
    if int(ranks[path[0]]["depth_rll"]) - int(ranks[path[-1]]["depth_rll"]) != len(path) - 1:
        raise ArithmeticError("return path no longer saturates the depth difference")

    deleted_cells: list[int] = []
    path_relations: list[str] = []
    for source_index, target_index in pairwise(path):
        source_set = frozenset(json.loads(vertices[source_index]["ideal"]))
        target_set = frozenset(json.loads(vertices[target_index]["ideal"]))
        if target_set < source_set:
            removed = source_set - target_set
            if len(removed) != 1:
                raise ArithmeticError("nested path edge is not a singleton deletion")
            deleted_cells.append(next(iter(removed)))
            path_relations.append("singleton_deletion")
        elif source_set <= target_set or target_set <= source_set:
            raise ArithmeticError("nonstrict path ideal relation is not classified")
        else:
            path_relations.append("incomparable")
    if path_relations != ["singleton_deletion"] * 14 + ["incomparable"]:
        raise ArithmeticError("path is not a fourteen-deletion spine plus one terminal flip")

    penultimate_set = frozenset(json.loads(vertices[path[-2]]["ideal"]))
    terminal_set = frozenset(json.loads(vertices[path[-1]]["ideal"]))
    terminal_positive = penultimate_set - terminal_set
    terminal_negative = terminal_set - penultimate_set
    deletion_set = frozenset(deleted_cells)
    deletion_mass = positive_mass(deletion_set, u=ROW[1], z=ROW[2])
    terminal_positive_mass = positive_mass(terminal_positive, u=ROW[1], z=ROW[2])
    terminal_negative_mass = positive_mass(terminal_negative, u=ROW[1], z=ROW[2])
    if deletion_mass + terminal_positive_mass - terminal_negative_mass != modulus:
        raise ArithmeticError("path mass cocycle does not equal D")

    collision_components: list[dict[str, object]] = []
    for left_index, right_index in ((902, 5900), (1919, 6376)):
        left_set = frozenset(json.loads(vertices[left_index]["ideal"]))
        right_set = frozenset(json.loads(vertices[right_index]["ideal"]))
        positive = left_set - right_set
        negative = right_set - left_set
        positive_value = positive_mass(positive, u=ROW[1], z=ROW[2])
        negative_value = positive_mass(negative, u=ROW[1], z=ROW[2])
        if positive_value - negative_value != modulus:
            raise ArithmeticError("collision component mass difference is not D")
        collision_components.append(
            {
                "pair": (left_index, right_index),
                "intersection": tuple(sorted(left_set & right_set)),
                "positive_cells": tuple(sorted(positive)),
                "negative_cells": tuple(sorted(negative)),
                "positive_mass": positive_value,
                "negative_mass": negative_value,
            }
        )
    first_positive = frozenset(collision_components[0]["positive_cells"])
    second_positive = frozenset(collision_components[1]["positive_cells"])
    removed_refinement = first_positive - second_positive
    added_refinement = second_positive - first_positive
    if removed_refinement != frozenset({1}) or added_refinement != frozenset({22, 30, 33, 38, 46}):
        raise ArithmeticError("collision-circuit refinement support changed")
    refinement_mass = positive_mass(removed_refinement, u=ROW[1], z=ROW[2])
    if refinement_mass != positive_mass(added_refinement, u=ROW[1], z=ROW[2]):
        raise ArithmeticError("five-for-one refinement lost exact mass equality")
    if collision_components[0]["negative_cells"] != collision_components[1]["negative_cells"]:
        raise ArithmeticError("collision circuits no longer share their negative component")

    return {
        "status": "pass",
        "row": ROW,
        "counts": observed_counts,
        "output_hashes": output_hashes,
        "return_pair": (path[0], path[-1]),
        "path_length": len(path) - 1,
        "rho_source": source_rho,
        "rho_target": target_rho,
        "rho_difference": target_rho - source_rho,
        "rho_difference_over_d": (target_rho - source_rho) // modulus,
        "common_end_residue": source_rho % modulus,
        "common_flat_endpoint": int(source["flat_endpoint"]),
        "source_depth": int(ranks[path[0]]["depth_rll"]),
        "target_depth": int(ranks[path[-1]]["depth_rll"]),
        "ideal_relation": "incomparable",
        "cocycle_classification": {
            "path_relations": path_relations,
            "deleted_cells_in_order": tuple(deleted_cells),
            "deletion_mass": deletion_mass,
            "terminal_positive_cells": tuple(sorted(terminal_positive)),
            "terminal_positive_mass": terminal_positive_mass,
            "terminal_negative_cells": tuple(sorted(terminal_negative)),
            "terminal_negative_mass": terminal_negative_mass,
            "terminal_signed_mass": terminal_positive_mass - terminal_negative_mass,
            "collision_components": collision_components,
            "refinement_removed": tuple(sorted(removed_refinement)),
            "refinement_added": tuple(sorted(added_refinement)),
            "refinement_mass": refinement_mass,
        },
        "checks": {
            "direct_rho": True,
            "all_path_edges_present": True,
            "all_path_edges_improving": True,
            "endpoint_return": True,
            "four_d_wrap": True,
            "depth_saturation": True,
            "fourteen_deletion_spine": True,
            "terminal_incomparable_flip": True,
            "mass_cocycle_equals_d": True,
            "shared_negative_component": True,
            "five_for_one_refinement": True,
        },
    }


def parse_args(argv: Sequence[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prefix", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    return parser.parse_args(argv)


def main(argv: Sequence[str] | None = None) -> int:
    args = parse_args(argv)
    result = audit(args.prefix)
    if args.output.exists():
        raise FileExistsError(f"refusing to overwrite existing audit: {args.output}")
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"[audit-pass] output={args.output}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
