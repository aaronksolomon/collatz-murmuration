import csv
import hashlib
import json
from itertools import combinations
from pathlib import Path

import pytest

from tools.analyze_ctf_neutral_filter_hierarchy import (
    AGGREGATE_FIELDS,
    RECORD_FIELDS,
    InputPin,
    atom_filter_witness,
    build_cell_poset,
    classify_profile,
    filter_generator_indices,
    filter_mask_between,
    parse_profile,
    run_analyzer,
    superlevel_components,
)
from tools.probe_constrained_rho_floor_loss import mechanical_weights
from tools.probe_ctf_cap_towers import cap_residues


def _factorization(value: int) -> list[list[int]]:
    factors: list[list[int]] = []
    divisor = 2
    remaining = value
    while divisor * divisor <= remaining:
        exponent = 0
        while remaining % divisor == 0:
            remaining //= divisor
            exponent += 1
        if exponent:
            factors.append([divisor, exponent])
        divisor += 1
    if remaining > 1:
        factors.append([remaining, 1])
    return factors


def _collisions(values: list[int], modulus: int) -> list[list[int]]:
    return [
        [left, right, values[left] % modulus]
        for left, right in combinations(range(len(values)), 2)
        if values[left] % modulus == values[right] % modulus
    ]


def _source_row(
    *,
    n: int,
    u: int,
    modulus: int,
    ordinal: int,
    bridge: tuple[int, ...],
    minimal: bool = False,
) -> dict[str, object]:
    z = n - u
    denominator = (1 << n) - 3**u
    weights = mechanical_weights(u, z)
    caps = cap_residues(bridge, weights=weights, denominator=denominator)
    height = max(bridge)
    fixed = sum((1 << (z - level)) * weight for level, weight in zip(bridge[:-1], weights, strict=True)) % denominator
    projected = [value % modulus for value in caps[:-1]]
    normalized = [value * pow(2, -depth, modulus) % modulus for depth, value in enumerate(caps[:-1])]
    zeros = [depth for depth, value in enumerate(projected) if value == 0]
    row: dict[str, object] = {
        "schema_version": "ctf-conditioned-incidence-e1-v1",
        "scope": "test",
        "n": n,
        "u": u,
        "z": z,
        "denominator": denominator,
        "denominator_factorization": json.dumps(_factorization(denominator), separators=(",", ":")),
        "prime": "",
        "exponent": "",
        "modulus": modulus,
        "complementary_modulus": denominator // modulus,
        "input_ordinal": ordinal,
        "height": height,
        "bridge": json.dumps(bridge, separators=(",", ":")),
        "native_full_residue": caps[-1],
        "fixed_residue": fixed,
        "complementary_full_residue": fixed // modulus % (denominator // modulus),
        "proper_cap_count": len(caps) - 1,
        "proper_raw_cap_residues": json.dumps(projected, separators=(",", ":")),
        "proper_normalized_cap_residues": json.dumps(normalized, separators=(",", ":")),
        "proper_raw_zero_depths": json.dumps(zeros, separators=(",", ":")),
        "projected_c1_holds": int(bool(zeros)),
        "q_cap_primitive_counterexample": int(not zeros),
        "proper_raw_collision_pairs": json.dumps(_collisions(projected, modulus), separators=(",", ":")),
        "proper_normalized_collision_pairs": json.dumps(_collisions(normalized, modulus), separators=(",", ":")),
        "raw_proper_path_injective": int(not _collisions(projected, modulus)),
        "normalized_proper_path_injective": int(not _collisions(normalized, modulus)),
    }
    assert fixed % modulus == 0
    if minimal:
        row.update(
            ideal_rank=sum(bridge[:-1]),
            legal_predecessor_count=1,
            minimal_qzero=1,
        )
    return row


Q23_ATOM = (0, 0, 1, 2, 0, 0, 1, 0)
Q23_PARENT = (0, 0, 1, 2, 2, 3, 1, 0)
Q7_ATOM = (0, 0, 0, 0, 0, 1, 0, 0, 0)
Q7_CAP = (0, 0, 0, 0, 1, 2, 0, 1, 0)


def _rows() -> tuple[list[dict[str, object]], list[dict[str, object]]]:
    zeros = [
        _source_row(n=12, u=7, modulus=23, ordinal=50, bridge=Q23_ATOM),
        _source_row(n=12, u=7, modulus=23, ordinal=73, bridge=Q23_PARENT),
        _source_row(n=13, u=8, modulus=7, ordinal=78, bridge=Q7_ATOM),
        _source_row(n=13, u=8, modulus=7, ordinal=91, bridge=Q7_CAP),
    ]
    atoms = [
        _source_row(n=12, u=7, modulus=23, ordinal=50, bridge=Q23_ATOM, minimal=True),
        _source_row(n=13, u=8, modulus=7, ordinal=78, bridge=Q7_ATOM, minimal=True),
    ]
    return zeros, atoms


def _write_rows(path: Path, rows: list[dict[str, object]]) -> None:
    with path.open("x", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=tuple(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def _pin(label: str, path: Path, records: int) -> InputPin:
    return InputPin(label, path, hashlib.sha256(path.read_bytes()).hexdigest(), records)


def _csv_rows(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def test_gap_filter_between_q23_atom_and_parent_has_exact_generators() -> None:
    row = _source_row(n=12, u=7, modulus=23, ordinal=73, bridge=Q23_PARENT)
    profile = parse_profile({key: str(value) for key, value in row.items()}, source_label="test")
    poset = build_cell_poset(profile)
    mask = filter_mask_between(profile, Q23_ATOM, poset)
    generators = filter_generator_indices(poset, mask)
    witness = atom_filter_witness(profile, poset, (Q23_ATOM,))

    assert profile.descent_rank == profile.flat_one_defects + profile.strict_drop_roots
    assert profile.superlevel_component_counts == (1, 1, 1)
    assert witness is not None
    assert witness.subprofile == Q23_ATOM
    assert witness.mask == mask
    assert witness.generator_indices == generators
    assert witness.residue == 0
    assert witness.removed_cells == 5


def test_hierarchy_prioritizes_cap_then_exact_bounded_then_atoms() -> None:
    zeros, atoms = _rows()
    parsed_atoms: dict[tuple[int, int, int], list[tuple[int, ...]]] = {}
    for row in atoms:
        profile = parse_profile({key: str(value) for key, value in row.items()}, source_label="atoms")
        parsed_atoms.setdefault(profile.panel, []).append(profile.bridge)
    by_bridge = {}
    for row in zeros:
        profile = parse_profile({key: str(value) for key, value in row.items()}, source_label="zeros")
        by_bridge[profile.bridge] = classify_profile(
            profile,
            atoms=parsed_atoms[profile.panel],
            max_generators=2,
        )

    assert by_bridge[Q7_CAP].classification == "cap_ribbon"
    assert by_bridge[Q7_CAP].witness is not None
    assert by_bridge[Q7_CAP].witness.cap_depth == 1
    q7_cap_profile = parse_profile(
        {key: str(value) for key, value in zeros[-1].items()},
        source_label="zeros",
    )
    assert superlevel_components(q7_cap_profile, 1) == ((4, 5), (7,))
    assert by_bridge[Q23_ATOM].classification == "atomic_no_strict_neutral_filter"
    assert by_bridge[Q7_ATOM].classification == "atomic_no_strict_neutral_filter"
    assert by_bridge[Q23_PARENT].classification == "upper_filter_k2"
    assert by_bridge[Q23_PARENT].arbitrary_exists
    assert by_bridge[Q23_PARENT].exact_minimum == 2
    assert by_bridge[Q23_PARENT].bounded_candidates == {1: 9, 2: 19}


def test_small_run_streams_exact_outputs_and_refuses_overwrite(tmp_path: Path) -> None:
    zeros, atoms = _rows()
    zero_path = tmp_path / "zeros.csv"
    atom_path = tmp_path / "atoms.csv"
    _write_rows(zero_path, zeros)
    _write_rows(atom_path, atoms)
    prefix = tmp_path / "hierarchy"
    metadata = run_analyzer(
        zero_pins=(_pin("zeros", zero_path, len(zeros)),),
        minimal_pin=_pin("atoms", atom_path, len(atoms)),
        output_prefix=prefix,
        max_filter_generators=2,
        expected_unique_profiles=len(zeros),
        checkpoint_every=1,
        progress_seconds=1.0,
        session_name="test-filter-hierarchy",
        log_path=tmp_path / "hierarchy.log",
        command="test filter hierarchy",
    )

    assert metadata["status"] == "complete"
    assert metadata["include_component_unions"] is True
    assert metadata["analyzer_source"] == {
        "path": str(Path("tools/analyze_ctf_neutral_filter_hierarchy.py").resolve()),
        "sha256": hashlib.sha256(Path("tools/analyze_ctf_neutral_filter_hierarchy.py").read_bytes()).hexdigest(),
    }
    assert metadata["unique_profiles_classified"] == 4
    assert metadata["cap_ribbon_profiles"] == 1
    assert metadata["atomic_profiles"] == 2
    records = _csv_rows(prefix.with_name(prefix.name + "_records.csv"))
    aggregates = _csv_rows(prefix.with_name(prefix.name + "_panel_aggregates.csv"))
    assert len(records) == 4 and tuple(records[0]) == RECORD_FIELDS
    assert aggregates and tuple(aggregates[0]) == AGGREGATE_FIELDS
    assert {row["classification"] for row in records} >= {
        "cap_ribbon",
        "atomic_no_strict_neutral_filter",
    }
    checkpoint = json.loads(prefix.with_name(prefix.name + "_checkpoint.json").read_text(encoding="utf-8"))
    assert checkpoint["status"] == "complete"
    assert checkpoint["atoms_seen"] == 2
    summary = prefix.with_name(prefix.name + "_summary.md").read_text(encoding="utf-8")
    assert "proper-quotient controls only" in summary
    assert prefix.with_name(prefix.name + "_failures.jsonl").read_text(encoding="utf-8") == ""

    with pytest.raises(FileExistsError, match="refusing to overwrite"):
        run_analyzer(
            zero_pins=(_pin("zeros", zero_path, len(zeros)),),
            minimal_pin=_pin("atoms", atom_path, len(atoms)),
            output_prefix=prefix,
            max_filter_generators=2,
            expected_unique_profiles=len(zeros),
            checkpoint_every=1,
            progress_seconds=1.0,
            session_name="test-filter-hierarchy",
            log_path=tmp_path / "hierarchy.log",
            command="test duplicate",
        )


def test_hash_mismatch_stops_before_creating_outputs(tmp_path: Path) -> None:
    zeros, atoms = _rows()
    zero_path = tmp_path / "zeros.csv"
    atom_path = tmp_path / "atoms.csv"
    _write_rows(zero_path, zeros)
    _write_rows(atom_path, atoms)
    prefix = tmp_path / "bad_hash"
    with pytest.raises(ValueError, match="SHA-256 mismatch"):
        run_analyzer(
            zero_pins=(InputPin("zeros", zero_path, "0" * 64, len(zeros)),),
            minimal_pin=_pin("atoms", atom_path, len(atoms)),
            output_prefix=prefix,
            max_filter_generators=2,
            expected_unique_profiles=len(zeros),
            checkpoint_every=1,
            progress_seconds=1.0,
            session_name="test-filter-hierarchy",
            log_path=tmp_path / "hierarchy.log",
            command="test bad hash",
        )
    assert not prefix.with_name(prefix.name + "_metadata.json").exists()
