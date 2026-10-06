from __future__ import annotations

import io
import json
from pathlib import Path

from tools.probe_eis_overlap import (
    decode_word,
    input_paths,
    longest_cyclic_run,
    mask_components,
    offset_spectrum,
    output_paths,
    root_multipliers,
    rotate_mask,
    run_probe,
)
from tools.probe_eis_smallballs import RowSpec
from tools.probe_eis_smallballs import run_probe as run_smallball_probe
from tools.probe_xrs_attainable_defects import numerator


def test_root_multipliers_match_direct_rotations() -> None:
    word = "10100101"
    determinant = 2**len(word) - 3 ** word.count("1")
    bits = tuple(map(int, word))
    canonical = numerator(word) % determinant
    multipliers = root_multipliers(bits, determinant)
    actual = tuple(multiplier * canonical % determinant for multiplier in multipliers)
    direct = tuple(
        numerator(word[offset:] + word[:offset]) % determinant for offset in range(len(word))
    )
    assert actual == direct


def test_mask_topology_and_rotation() -> None:
    n = 7
    mask = (1 << 6) | 1 | (1 << 1) | (1 << 3)
    assert mask_components(mask, n) == 2
    assert longest_cyclic_run(mask, n) == 3
    assert rotate_mask(mask, n, n) == mask
    assert rotate_mask(1, 1, n) == 2


def test_offset_spectrum_reconstructs_pairs() -> None:
    n = 7
    mask = sum(1 << phase for phase in (0, 1, 3, 6))
    assert sum(offset_spectrum(mask, n)) == 6


def test_decode_word_preserves_declared_length() -> None:
    assert decode_word("95", 8) == (1, 0, 0, 1, 0, 1, 0, 1)


def test_tiny_overlap_probe_reconciles_predecessor(tmp_path: Path) -> None:
    predecessor = tmp_path / "smallball"
    predecessor_state = run_smallball_probe(
        rows=(RowSpec(5, 3, "discovery", "test"),),
        discovery_rows=1,
        output_prefix=predecessor,
        samples_per_row=12,
        label_count=4,
        checkpoint_every=3,
        heartbeat_seconds=0.001,
        seed=17,
        session_name="test-smallball",
        log_path=tmp_path / "smallball.log",
        command="test smallball",
        out=io.StringIO(),
    )
    assert predecessor_state["status"] == "complete"
    output = tmp_path / "overlap"
    state = run_probe(
        input_prefix=predecessor,
        output_prefix=output,
        topology_label_count=4,
        offset_label_count=2,
        checkpoint_every=3,
        heartbeat_seconds=0.001,
        session_name="test-overlap",
        log_path=tmp_path / "overlap.log",
        command="test overlap",
        expected_hashes=None,
        out=io.StringIO(),
    )
    assert state["status"] == "complete"
    assert state["profiles_processed"] == 12
    assert state["rooted_residues"] == 60
    for path in output_paths(output).all_paths():
        assert path.exists()
    row = json.loads(output_paths(output).rows.read_text().strip())
    for panel in row["panels"]:
        fixed = row["topology_stats"]["fixed"][panel][0]
        covariant = row["topology_stats"]["covariant"][panel][0]
        assert fixed["histogram"] == covariant["histogram"]


def test_probe_refuses_output_overwrite(tmp_path: Path) -> None:
    predecessor = tmp_path / "missing"
    output = tmp_path / "overlap"
    output_paths(output).profiles.touch()
    try:
        run_probe(
            input_prefix=predecessor,
            output_prefix=output,
            topology_label_count=2,
            offset_label_count=1,
            checkpoint_every=1,
            heartbeat_seconds=1,
            session_name="test",
            log_path=tmp_path / "test.log",
            command="test",
            expected_hashes=None,
        )
    except FileExistsError:
        pass
    else:
        raise AssertionError("probe overwrote an existing artifact")


def test_input_path_contract(tmp_path: Path) -> None:
    paths = input_paths(tmp_path / "source")
    assert paths.profiles.name == "source-profiles.csv"
    assert paths.labels.name == "source-labels.jsonl"
    assert paths.rows.name == "source-rows.jsonl"
