"""Tests for the two-phase join probe for APS unit-seam realizability.

The probe must:
1. Build a Phase A parity map correctly from all legal binary masks.
2. In Phase B, detect that q^snap(K) - T is in the parity map when a
   genuine witness (K, e, T) exists.
3. Stream witnesses to CSV and write correct output files.
4. Return UNSAT correctly when no witnesses exist.

The known witness for (u=17, z=10) is lift 59469:
  parent bridge L = (0,0,1,0,0,0,0,1,1,1,1,2,2,1,1,0,1,0,0)
  top set J = {11, 12}
  mismatch Delta_q = Rot^10(delta*) = (0,0,0,0,0,0,0,0,0,0,0,1,-2,1,0,1,0)

We verify this directly (without iterating all bridges) and also run the
full probe on the small row (u=8, z=5) which is expected to return UNSAT.
"""

from __future__ import annotations

import json
from argparse import Namespace
from pathlib import Path

from tools.analyze_aps_unit_seam_census import classify_mismatch
from tools.probe_aps_prescribed_unit_seam import primitive_seam_templates
from tools.probe_aps_quantizer_mismatch import child_snap_data, mismatch_record
from tools.probe_aps_snap_lift_collisions import inverse_top_pair, iter_legal_inverse_top_pairs
from tools.probe_aps_top_mask_parity_atlas import count_legal_binary_masks, parity_quantizer
from tools.probe_aps_unit_seam_two_phase_join import (
    WITNESS_FIELDS,
    _join_single_bridge,
    _nint,
    build_parity_map,
    run_probe,
    snap_residual_fast,
)
from tools.probe_aps_valuation_geometry import iter_legal_bridges
from tools.probe_oac_variational_bottom_shapes import (
    legal_gap_word,
    lower_mechanical_increments,
    row_denominator,
)

# ---------------------------------------------------------------------------
# Unit tests for helper functions
# ---------------------------------------------------------------------------


def test_nint_positive() -> None:
    assert _nint(7, 3) == 2
    assert _nint(8, 3) == 3
    assert _nint(9, 3) == 3


def test_nint_negative() -> None:
    assert _nint(-7, 3) == -2
    assert _nint(-8, 3) == -3


def test_nint_zero() -> None:
    assert _nint(0, 5) == 0
    assert _nint(1, 5) == 0
    assert _nint(3, 5) == 1


def test_snap_residual_fast_matches_known_witness() -> None:
    """q^snap for the known (17,10) lift-59469 child bridge is exactly recoverable."""
    u, z = 17, 10
    increments = lower_mechanical_increments(u, z)
    denominator = row_denominator(u, z)
    # Known parent bridge from compute return (length 18: 17 phases + terminal 0)
    parent = (0, 0, 1, 0, 0, 0, 0, 1, 1, 1, 1, 2, 2, 1, 1, 0, 1, 0)
    height = max(parent)  # 2
    child = tuple(min(parent[t], height - 1) for t in range(u))
    q_snap = snap_residual_fast(child, increments, denominator)
    mask = tuple(int(t in {11, 12}) for t in range(u))
    _alpha, _state, q_par = parity_quantizer(mask, increments, denominator)
    mismatch = tuple(q_snap[t] - q_par[t] for t in range(u))
    expected = tuple({11: 1, 12: -2, 13: 1, 15: 1}.get(t, 0) for t in range(u))
    assert mismatch == expected


def test_snap_residual_fast_matches_canonical_small_census() -> None:
    """The optimized join residual agrees with the canonical exact implementation."""
    u, z = 8, 5
    increments = lower_mechanical_increments(u, z)
    denominator = row_denominator(u, z)
    children = {child[:-1] for _parent, child, _top_set in iter_legal_inverse_top_pairs(u, z)}
    for child in children:
        _shadow, canonical, _gaps = child_snap_data(child, increments, denominator)
        assert snap_residual_fast(child, increments, denominator) == canonical


def test_phase_a_map_covers_all_masks_for_small_row() -> None:
    """Phase A visits every legal binary mask exactly once (count check)."""
    u, z = 8, 5
    increments = lower_mechanical_increments(u, z)
    denominator = row_denominator(u, z)
    parity_map, scanned = build_parity_map(
        u,
        z,
        increments=increments,
        denominator=denominator,
        heartbeat_seconds=1000.0,
        out=None,
    )
    expected = count_legal_binary_masks(u, z)
    assert scanned == expected
    # Map has at most as many entries as masks (possibly fewer due to collisions)
    assert len(parity_map) <= scanned
    assert len(parity_map) >= 1
    # Every stored mask must be a binary tuple of length u
    for q_par, entries in parity_map.items():
        assert len(q_par) == u
        for mask, parity_J in entries:
            assert len(mask) == u
            assert all(v in (0, 1) for v in mask)
            assert parity_J == tuple(t for t in range(u) if mask[t])
    assert sum(len(entries) for entries in parity_map.values()) == scanned


def test_phase_a_reports_durable_progress() -> None:
    u, z = 8, 5
    increments = lower_mechanical_increments(u, z)
    denominator = row_denominator(u, z)
    updates: list[tuple[int, int, float]] = []
    parity_map, scanned = build_parity_map(
        u,
        z,
        increments=increments,
        denominator=denominator,
        heartbeat_seconds=0.0,
        out=None,
        progress=lambda masks, distinct, elapsed: updates.append((masks, distinct, elapsed)),
    )
    assert updates
    assert updates[-1][0] == scanned
    assert updates[-1][1] == len(parity_map)


def test_known_witness_detected_directly() -> None:
    """The known (17,10) lift-59469 witness is found by _join_single_bridge."""
    u, z = 17, 10
    n = u + z
    increments = lower_mechanical_increments(u, z)
    denominator = row_denominator(u, z)
    templates = primitive_seam_templates(u)
    # Build parity map
    parity_map, _scanned = build_parity_map(
        u,
        z,
        increments=increments,
        denominator=denominator,
        heartbeat_seconds=1000.0,
        out=None,
    )
    # Known parent bridge (length 18: indices 0..17, last = terminal 0)
    parent = (0, 0, 1, 0, 0, 0, 0, 1, 1, 1, 1, 2, 2, 1, 1, 0, 1, 0)
    witnesses = _join_single_bridge(
        parent,
        u=u,
        increments=increments,
        denominator=denominator,
        templates=templates,
        parity_map=parity_map,
        child_enumeration_index=59469,
        witness_index=0,
        n=n,
        z=z,
    )
    assert len(witnesses) >= 1, "known witness must be found"
    w = witnesses[0]
    # Verify the mismatch is a rotation of delta* with sign +1
    mismatch = tuple(json.loads(str(w["mismatch"])))
    assert len(mismatch) == u
    nonzero = [(t, mismatch[t]) for t in range(u) if mismatch[t] != 0]
    assert len(nonzero) == 4, f"unit seam template has exactly 4 nonzero positions, got {nonzero}"
    values = sorted(v for _, v in nonzero)
    assert values == [-2, 1, 1, 1], f"template coefficient set wrong: {values}"
    # Verify the record fields are complete
    assert w["template_rotation"] in range(u)
    assert w["template_sign"] in (1, -1)
    assert json.loads(str(w["top_set"])) == [11, 12]
    assert json.loads(str(w["parity_J"])) == [11, 12]
    assert int(w["template_zero_run"]) == u - 5
    candidate_parent = tuple(json.loads(str(w["parent_bridge"])))
    legal_gap_word(candidate_parent, increments)
    rebuilt_child, rebuilt_top_set = inverse_top_pair(candidate_parent)
    assert rebuilt_child[:-1] == tuple(json.loads(str(w["child_bridge"])))
    assert rebuilt_top_set == (11, 12)


def test_incompatible_parity_join_is_rejected() -> None:
    """Regression: the former join emitted an illegal (9,7) SAT witness."""
    u, z = 9, 7
    increments = lower_mechanical_increments(u, z)
    denominator = row_denominator(u, z)
    parity_map, _scanned = build_parity_map(
        u,
        z,
        increments=increments,
        denominator=denominator,
        heartbeat_seconds=1000.0,
        out=None,
    )
    parent = next(parent for index, parent in enumerate(iter_legal_bridges(u, z), start=1) if index == 352)
    witnesses = _join_single_bridge(
        parent,
        u=u,
        increments=increments,
        denominator=denominator,
        templates=primitive_seam_templates(u),
        parity_map=parity_map,
        child_enumeration_index=352,
        witness_index=0,
        n=u + z,
        z=z,
    )
    assert all(json.loads(str(witness["parity_J"])) != [4, 5] for witness in witnesses)
    for witness in witnesses:
        candidate_parent = tuple(json.loads(str(witness["parent_bridge"])))
        legal_gap_word(candidate_parent, increments)
        rebuilt_child, rebuilt_top_set = inverse_top_pair(candidate_parent)
        assert rebuilt_child[:-1] == tuple(json.loads(str(witness["child_bridge"])))
        assert rebuilt_top_set == tuple(json.loads(str(witness["parity_J"])))


def test_probe_runs_and_produces_output_files(tmp_path: Path) -> None:
    """Full probe on (8,5) completes without error and writes expected files."""
    u, z = 8, 5
    direct_hits = 0
    parity_cache = {}
    for index, (parent, child, top_set) in enumerate(iter_legal_inverse_top_pairs(u, z), start=1):
        record = mismatch_record(
            parent,
            child,
            top_set,
            u=u,
            z=z,
            denominator=row_denominator(u, z),
            lift_index=index,
            parity_cache=parity_cache,
        )
        mismatch = tuple(json.loads(str(record["quantizer_mismatch"])))
        direct_hits += int(classify_mismatch(mismatch) is not None)
    prefix = tmp_path / "join_test"
    args = Namespace(
        row=(8, 5),
        checkpoint_interval=10,
        heartbeat_seconds=1000.0,
        output_prefix=prefix,
        session_name="pytest",
    )
    counters = run_probe(args, out=None)
    for suffix in ("witnesses.csv", "events.jsonl", "checkpoint.json", "summary.md"):
        assert Path(f"{prefix}_{suffix}").exists(), f"missing {suffix}"
    assert direct_hits == 0
    assert counters["outcome"] == "unsat"
    assert counters["witnesses"] == direct_hits
    assert counters["bridges"] == 98


def test_probe_witness_csv_has_correct_columns(tmp_path: Path) -> None:
    """Witnesses CSV contains all expected columns even when UNSAT."""
    import csv

    prefix = tmp_path / "cols_test"
    args = Namespace(
        row=(8, 5),
        checkpoint_interval=1000,
        heartbeat_seconds=1000.0,
        output_prefix=prefix,
        session_name="",
    )
    run_probe(args, out=None)
    witnesses_path = Path(f"{prefix}_witnesses.csv")
    with witnesses_path.open(newline="", encoding="utf-8") as fh:
        reader = csv.DictReader(fh)
        assert set(reader.fieldnames or []) == set(WITNESS_FIELDS)


def test_checkpoint_records_correct_status(tmp_path: Path) -> None:
    """Checkpoint JSON reports 'completed' status after the probe finishes."""
    prefix = tmp_path / "ckpt_test"
    args = Namespace(
        row=(8, 5),
        checkpoint_interval=1000,
        heartbeat_seconds=1000.0,
        output_prefix=prefix,
        session_name="",
    )
    run_probe(args, out=None)
    ckpt = json.loads(Path(f"{prefix}_checkpoint.json").read_text(encoding="utf-8"))
    assert ckpt["status"] == "completed"
    assert ckpt["counters"]["outcome"] in ("sat", "unsat")
