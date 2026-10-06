"""Focused tests for the IA14.2 AR-0a boundary-lattice spike."""

from __future__ import annotations

import csv
import io
from collections import defaultdict
from pathlib import Path

import pytest

from tools.probe_ia14_hc0_reference import rho_by_definition
from tools.probe_ia142_ar0a import (
    DEFAULT_ROWS,
    Profile,
    RowSpec,
    carrier_key,
    constrained_completions,
    decode_numerator,
    mechanical_positions,
    one_positions,
    output_paths,
    parse_rows,
    run_probe,
)
from tools.probe_ut_charged_bridge import legal_bridges, rooted_numerator, word_from_bridge


def _profiles(row_text: str) -> tuple[RowSpec, list[Profile]]:
    spec = parse_rows(row_text)[0]
    profiles = []
    for index, bridge in enumerate(legal_bridges(spec.u, spec.z), start=1):
        word = word_from_bridge(bridge, u=spec.u, z=spec.z)
        profiles.append(
            Profile(
                index=index,
                bridge=bridge,
                word=word,
                positions=one_positions(word),
                support=tuple(t for t, height in enumerate(bridge[:-1]) if height > 0),
                numerator=rooted_numerator(bridge, u=spec.u, z=spec.z),
            )
        )
    return spec, profiles


def test_default_panel_is_exact_and_small() -> None:
    rows = parse_rows(DEFAULT_ROWS)
    assert [(row.n, row.u, row.z) for row in rows] == [
        (5, 3, 2),
        (7, 4, 3),
        (8, 5, 3),
        (9, 5, 4),
        (11, 6, 5),
    ]
    assert sum(row.expected_profiles for row in rows) == 70
    assert sum(row.n * row.u for row in rows) == 194


def test_bridge_positions_and_constraint_fibers_agree() -> None:
    spec, profiles = _profiles("9:5")
    mechanical = mechanical_positions(spec.u, spec.z)
    for profile in profiles:
        assert profile.positions == tuple(mechanical[t] - profile.bridge[t] for t in range(spec.u))

    maximum_fiber = 0
    for b in range(1, spec.n + 1):
        for c in range(1, spec.u + 1):
            grouped: dict[object, list[Profile]] = defaultdict(list)
            for profile in profiles:
                grouped[carrier_key(profile, b=b, c=c)].append(profile)
            maximum_fiber = max(maximum_fiber, *(len(fiber) for fiber in grouped.values()))
            for key, fiber in grouped.items():
                generated = set(constrained_completions(spec, key, b=b, c=c))
                assert generated == {profile.positions for profile in fiber}
    assert maximum_fiber > 1


def test_numerator_decoder_inverts_fixed_composition_rho() -> None:
    word = (1, 0, 1, 0, 1)
    numerator = rho_by_definition(word)
    assert decode_numerator(numerator, n=len(word), u=sum(word)) == word
    assert decode_numerator(1, n=len(word), u=sum(word)) is None


def test_tiny_probe_streams_complete_audit(tmp_path: Path) -> None:
    prefix = tmp_path / "ar0a"
    output = io.StringIO()
    state = run_probe(
        rows=parse_rows("5:3,7:4"),
        output_prefix=prefix,
        fiber_checkpoint_every=2,
        heartbeat_seconds=0.001,
        wall_seconds=30,
        session_name="test-ar0a",
        log_path=tmp_path / "ar0a.log",
        command="focused-test",
        out=output,
    )

    assert state["status"] == "complete"
    assert state["rows_completed"] == 2
    assert state["profiles"] == 7
    assert state["pairs"] == 43
    assert state["fibers"] > state["pairs"]
    assert state["lattice_pairs"] >= state["fibers"]
    assert state["target_hits"] == 0
    assert "[complete]" in output.getvalue()
    for path in output_paths(prefix).all_paths():
        assert path.exists()
    assert output_paths(prefix).failures.read_text(encoding="utf-8") == ""
    with output_paths(prefix).rows.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    assert [(row["n"], row["u"], row["status"]) for row in rows] == [
        ("5", "3", "complete"),
        ("7", "4", "complete"),
    ]


def test_probe_refuses_to_overwrite_outputs(tmp_path: Path) -> None:
    prefix = tmp_path / "ar0a"
    output_paths(prefix).profiles.touch()
    with pytest.raises(FileExistsError):
        run_probe(
            rows=parse_rows("5:3"),
            output_prefix=prefix,
            fiber_checkpoint_every=1,
            heartbeat_seconds=1,
            wall_seconds=30,
            session_name="test-ar0a",
            log_path=tmp_path / "ar0a.log",
            command="focused-test",
        )
