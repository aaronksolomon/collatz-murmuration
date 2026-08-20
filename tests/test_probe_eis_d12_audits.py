from __future__ import annotations

import csv
import hashlib
import io
import json
import math
from pathlib import Path

import pytest

from tools.probe_eis_collision_circuits import atlas_rows, iter_legal_bridges
from tools.probe_eis_d12_audits import (
    RowData,
    _mask,
    applicable_rewrites,
    closure_properties,
    ferrers_cells,
    mass_parameters,
    output_paths,
    refinement_rules,
    run_probe,
)
from tools.probe_ia11_endpoint_audit import COLLISION_FIELDS, flat_endpoint, ideal_from_bridge, inverse_knight_unit

PROFILE_FIELDS = (
    "n",
    "u",
    "z",
    "denominator",
    "profile_index",
    "bridge",
    "height",
    "ideal",
    "ideal_size",
    "flat_endpoint",
)


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _write_small_inputs(directory: Path, *, corrupt_endpoint: bool = False) -> tuple[Path, Path]:
    profiles = directory / "profiles.csv"
    collisions = directory / "collisions.csv"
    first = True
    with profiles.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=PROFILE_FIELDS)
        writer.writeheader()
        for u, z, denominator in atlas_rows(8):
            alpha = inverse_knight_unit(u, z, denominator)
            for ordinal, bridge in enumerate(iter_legal_bridges(u, z), start=1):
                ideal = ideal_from_bridge(u, z, bridge)
                endpoint = flat_endpoint(ideal, alpha=alpha, modulus=denominator)
                if corrupt_endpoint and first:
                    endpoint = (endpoint + 1) % denominator
                first = False
                writer.writerow(
                    {
                        "n": u + z,
                        "u": u,
                        "z": z,
                        "denominator": denominator,
                        "profile_index": ordinal,
                        "bridge": json.dumps(bridge, separators=(",", ":")),
                        "height": max(bridge),
                        "ideal": json.dumps(sorted(ideal), separators=(",", ":")),
                        "ideal_size": len(ideal),
                        "flat_endpoint": endpoint,
                    }
                )
    with collisions.open("w", newline="", encoding="utf-8") as handle:
        csv.DictWriter(handle, fieldnames=COLLISION_FIELDS).writeheader()
    return profiles, collisions


def test_mass_coordinate_and_known_refinement_rule() -> None:
    u, z = 13, 8
    n = u + z
    denominator = (1 << n) - 3**u
    cells = ferrers_cells(u, z)
    assert denominator == 502829
    assert cells[1] == (3, 8, 69984)
    assert sum(cells[gap][2] for gap in (22, 30, 33, 38, 46)) == cells[1][2]

    gaps = tuple(sorted(cells))
    gap_index = {gap: index for index, gap in enumerate(gaps)}
    row = RowData(
        n=n,
        u=u,
        z=z,
        denominator=denominator,
        alpha=inverse_knight_unit(u, z, denominator),
        gaps=gaps,
        cell_masses=tuple(cells[gap][2] for gap in gaps),
        ideals=(),
    )
    left_cells = {1, 2, 4, 7, 9, 10, 12, 15, 17, 18, 20, 23, 25, 28, 31, 36, 44}
    right_cells = {2, 4, 7, 9, 10, 12, 15, 17, 18, 20, 22, 23, 25, 28, 30, 31, 33, 36, 38, 44, 46}
    left_mask = _mask(left_cells, gap_index)
    right_mask = _mask(right_cells, gap_index)
    direct = [
        (rule, result) for rule, result in applicable_rewrites(right_mask, refinement_rules(row)) if result == left_mask
    ]
    assert len(direct) == 1
    assert (direct[0][0].p, direct[0][0].q, direct[0][0].k) == (3, 8, 4)

    kappa, target = mass_parameters(u, z, denominator, row.alpha)
    mass = sum(cells[gap][2] for gap in left_cells)
    endpoint = flat_endpoint(left_cells, alpha=row.alpha, modulus=denominator)
    assert endpoint == (1 + kappa * mass) % denominator
    assert (endpoint == 0) == (mass % denominator == target)


def test_closure_properties_separate_lattice_and_convex_failures() -> None:
    ambient = (0, 1, 2, 3)
    lattice_result, lattice_witnesses = closure_properties(ambient, {1, 2}, gaps=(1, 2))
    assert lattice_result["meet_closed"] is False
    assert lattice_result["join_closed"] is False
    assert lattice_result["order_convex"] is True
    assert {witness["predicate"] for witness in lattice_witnesses} == {"meet_closed", "join_closed"}

    convex_result, convex_witnesses = closure_properties(ambient, {0, 3}, gaps=(1, 2))
    assert convex_result["sublattice"] is True
    assert convex_result["order_convex"] is False
    assert convex_result["chain_convex"] is False
    assert convex_witnesses[0]["predicate"] == "order_and_chain_convex"


def test_run_probe_streams_all_stages_on_small_exact_panel(tmp_path: Path) -> None:
    profiles, collisions = _write_small_inputs(tmp_path)
    prefix = tmp_path / "d12"
    output = io.StringIO()
    metadata = run_probe(
        profiles_path=profiles,
        collisions_path=collisions,
        output_prefix=prefix,
        expected_profiles_sha256=_sha256(profiles),
        expected_collisions_sha256=_sha256(collisions),
        crt_max_n=8,
        component_u=3,
        component_z=2,
        checkpoint_every=1,
        component_checkpoint_every=1,
        heartbeat_seconds=0.001,
        session_name="test-d12",
        log_path=tmp_path / "d12.log",
        command="test command",
        out=output,
    )
    assert metadata["status"] == "complete"
    assert metadata["profile_rows_completed"] == 3
    assert metadata["profiles_augmented"] == 14
    assert metadata["mass_identity_failures"] == 0
    assert metadata["closure_records"] == 3
    assert metadata["distinct_components"] == 1
    assert metadata["alias_classes"] == 0
    assert metadata["minimal_nonfaces"] == 3
    assert "[complete]" in output.getvalue()
    for path in output_paths(prefix).all_paths():
        assert path.exists()


def test_failed_identity_leaves_durable_checkpoint(tmp_path: Path) -> None:
    profiles, collisions = _write_small_inputs(tmp_path, corrupt_endpoint=True)
    prefix = tmp_path / "failed"
    with pytest.raises(ArithmeticError, match="positive mass"):
        run_probe(
            profiles_path=profiles,
            collisions_path=collisions,
            output_prefix=prefix,
            expected_profiles_sha256=_sha256(profiles),
            expected_collisions_sha256=_sha256(collisions),
            crt_max_n=8,
            component_u=3,
            component_z=2,
            checkpoint_every=1,
            component_checkpoint_every=1,
            heartbeat_seconds=0.001,
            session_name="test-failed",
            log_path=tmp_path / "failed.log",
            command="test command",
            out=io.StringIO(),
        )
    checkpoint = json.loads(output_paths(prefix).checkpoint.read_text(encoding="utf-8"))
    assert checkpoint["status"] == "failed"
    assert checkpoint["mass_identity_failures"] == 1
    assert output_paths(prefix).masses.stat().st_size > 0


def test_rational_catalan_small_panel_size() -> None:
    assert sum(math.comb(u + z, u) // (u + z) for u, z, _ in atlas_rows(8)) == 14
