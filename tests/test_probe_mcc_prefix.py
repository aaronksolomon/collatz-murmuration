"""Small fixed fixtures only; never execute the registered 14-parent panel."""

from __future__ import annotations

import csv
import json
from fractions import Fraction
from itertools import product
from pathlib import Path

import pytest

from collatz.mcc import Ideal, Row
from collatz.mcc_barrier import iter_subideals
from collatz.mcc_prefix import close_bits, corridor_counts, entrance, observation_tree, progression, rational_step
from collatz.mcc_theory import neutral_pair_control
from tools.probe_mcc_prefix import ModelError, SavedParent, run_probe, trace_trial


def jsonl(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text().splitlines()]


def child_record(parent: Ideal, child: Ideal, ordinal: int) -> dict:
    removed = parent.mass - child.mass
    proper = 0 < child.mass < parent.mass
    neutral = proper and removed % parent.row.D == 0
    return dict(
        parent_id=0,
        ordinal=ordinal,
        L=child.L,
        word=child.word,
        removed_mass=removed,
        proper=proper,
        neutral=neutral,
        contained=True,
        empty=child.mass == 0,
        unchanged=child == parent,
        carry=removed // parent.row.D if neutral else None,
    )


@pytest.fixture
def source(tmp_path: Path) -> tuple[Path, int]:
    """A fixed seven-child row used by the earlier collector tests."""
    parent = Ideal(Row(8, 5), (0, 0, 1, 1, 2, 0))
    children = [child_record(parent, child, i) for i, child in enumerate(iter_subideals(parent), 1)]
    maximum = parent.exposure // parent.row.D
    metadata = dict(
        event="selection",
        parent_id=0,
        n=8,
        u=5,
        L=parent.L,
        D=parent.row.D,
        rho=parent.rho,
        phase=parent.phase,
        E=parent.exposure,
        mass=parent.mass,
        word=parent.word,
        targets=maximum,
        label="fixed-test-parent",
    )
    completion = dict(event="completion", parent_id=0, status="complete", L=parent.L, child_ordinal=len(children))
    output = tmp_path / "source"
    output.mkdir()
    (output / "parents.jsonl").write_text("".join(json.dumps(r) + "\n" for r in [metadata, completion]))
    (output / "children.jsonl").write_text("".join(json.dumps(r) + "\n" for r in children))
    (output / "summary.json").write_text(json.dumps(dict(status="complete", parents_complete=1)))
    with (output / "targets.csv").open("w") as handle:
        writer = csv.DictWriter(handle, fieldnames=["parent_id", "m", "target", "hits", "witness"])
        writer.writeheader()
        for multiplier in range(1, maximum + 1):
            hits = [c for c in children if c["neutral"] and c["carry"] == multiplier]
            writer.writerow(
                dict(
                    parent_id=0,
                    m=multiplier,
                    target=multiplier * parent.row.D,
                    hits=len(hits),
                    witness=json.dumps(hits[0] if hits else None),
                )
            )
    return output, maximum


def test_corridor_dp_matches_independent_contained_profile_enumeration() -> None:
    parent = Ideal(Row(8, 5), (0, 0, 1, 1, 2, 0))
    words = [child.word for child in iter_subideals(parent)]
    counts = corridor_counts(parent, 8)
    for depth in range(9):
        assert sum(counts[depth].values()) == len({word[:depth] for word in words})
    assert sum(counts[8].values()) == 7


def test_prefix_entrance_is_independent_of_integer_trajectory() -> None:
    for bits in product("01", repeat=5):
        word = "".join(bits)
        value = Fraction(entrance(word))
        observed = ""
        for _ in range(5):
            bit, value = rational_step(value)
            observed += str(bit)
        assert observed == word


def test_rational_progression_occupancy() -> None:
    root = Fraction(211, 13)
    for word in ("11000", "11001", "11110", "11111"):
        period, residue, predicted = progression(root, word, 11)
        actual = []
        for multiplier in range(1, 12):
            value = root + 4 * multiplier
            observed = ""
            for _ in range(5):
                bit, value = rational_step(value)
                observed += str(bit)
            if observed == word:
                actual.append(multiplier)
        assert actual == [m for m in range(1, 12) if m % period == residue]
        assert len(actual) == predicted


def test_unary_query_nodes_count_and_known_bits_do_not() -> None:
    tree = observation_tree(
        [
            dict(m=1, prefix="110001", accepted=False),
            dict(m=2, prefix="110000", accepted=False),
            dict(m=3, prefix="111", accepted=False),
        ]
    )
    assert (tree["C"], tree["R"], tree["d"]) == (4, 3, 6)
    assert [node["prefix"] for node in tree["nodes"]] == ["11", "110", "1100", "11000"]
    assert tree["nodes"][0]["multipliers"] == [1, 2, 3]
    assert len(tree["edges"]) == 6


def carry_fixture() -> SavedParent:
    parent, child = neutral_pair_control()
    record = child_record(parent, child, 1)
    return SavedParent(
        dict(parent_id=0), {}, parent, {child.word: record}, {5: dict(hits=1, target=5 * parent.row.D, witness=record)}
    )


def test_recorded_carry_five_has_exact_return_and_neutral_acceptance() -> None:
    saved = carry_fixture()
    steps = []
    trial = trace_trial(saved, 5, steps.append)
    assert trial["accepted"] and trial["acceptance_agrees"]
    assert trial["period_end"] == trial["start"]
    assert trial["affine"] == dict(
        actual=dict(numerator=0, denominator=1), predicted=dict(numerator=0, denominator=1), agrees=True
    )
    assert len(steps) == 30
    assert trial["prefix"][27:] == trial["prefix"][:3]


def test_missing_catalog_word_is_a_model_error() -> None:
    saved = carry_fixture()
    saved.children = {}
    with pytest.raises(ModelError, match="absent from the catalog") as error:
        trace_trial(saved, 5, lambda record: None)
    assert error.value.witness["start"]["denominator"] % 2 == 1
    assert len(error.value.witness["prefix"]) == 27


def test_affine_disagreement_preserves_witness(monkeypatch: pytest.MonkeyPatch) -> None:
    saved = carry_fixture()
    real = rational_step
    calls = 0

    def corrupt_last(value: Fraction) -> tuple[int, Fraction]:
        nonlocal calls
        calls += 1
        bit, after = real(value)
        return bit, after + 2 if calls == 27 else after

    monkeypatch.setattr("tools.probe_mcc_prefix.rational_step", corrupt_last)
    with pytest.raises(ModelError, match="affine identity") as error:
        trace_trial(saved, 5, lambda record: None)
    assert error.value.witness["affine"]["actual"] == dict(numerator=2, denominator=1)


def test_acceptance_mismatch_is_explicit() -> None:
    saved = carry_fixture()
    saved.targets[5]["hits"] = 0
    trial = trace_trial(saved, 5, lambda record: None)
    assert trial["accepted"] and not trial["acceptance_agrees"]


def test_complete_saved_fixture_audit(source: tuple[Path, int], tmp_path: Path) -> None:
    input_dir, maximum = source
    output = tmp_path / "run"
    summary = run_probe(input_dir, output, test_population=(1, maximum))
    assert summary["status"] == "complete", summary
    assert summary["trials_complete"] == maximum
    assert summary["parents_complete"] == 1
    trials = jsonl(output / "trials.jsonl")
    assert all(trial["acceptance_agrees"] for trial in trials)
    assert all(record["agrees"] for record in jsonl(output / "prefix_counts.jsonl"))
    assert summary["steps"] == len(jsonl(output / "steps.jsonl"))
    assert summary["parent_summaries"][0]["cost_agrees"]
    assert set(json.loads((output / "inputs.json").read_text())) == {
        "parents.jsonl",
        "children.jsonl",
        "targets.csv",
        "summary.json",
    }


def test_interruption_flushes_last_step(source: tuple[Path, int], tmp_path: Path) -> None:
    input_dir, maximum = source
    output = tmp_path / "interrupted"

    def interrupt(stream: str, record: dict) -> None:
        if stream == "steps" and record["length"] == 3:
            assert len(jsonl(output / "steps.jsonl")) == 3
            raise KeyboardInterrupt

    summary = run_probe(input_dir, output, test_population=(1, maximum), callback=interrupt)
    assert summary["status"] == "partial"
    assert summary["steps"] == summary["last_step"] == 3
    assert summary["parents_complete"] == 0
    assert json.loads((output / "checkpoint.json").read_text())["steps"] == 3


@pytest.mark.parametrize("name", ["steps.jsonl", "trees.jsonl", "inputs.json", "summary.json"])
def test_prior_artifact_refused(source: tuple[Path, int], tmp_path: Path, name: str) -> None:
    input_dir, maximum = source
    output = tmp_path / "prior"
    output.mkdir()
    (output / name).write_text("original")
    with pytest.raises(FileExistsError):
        run_probe(input_dir, output, test_population=(1, maximum))
    assert (output / name).read_text() == "original"


def test_missing_source_child_is_rejected(source: tuple[Path, int], tmp_path: Path) -> None:
    input_dir, maximum = source
    path = input_dir / "children.jsonl"
    path.write_text("\n".join(path.read_text().splitlines()[:-1]) + "\n")
    summary = run_probe(input_dir, tmp_path / "incomplete", test_population=(1, maximum))
    assert summary["status"] == "model_error"
    assert "child count" in summary["reason"]


def test_production_population_is_fixed(source: tuple[Path, int], tmp_path: Path) -> None:
    summary = run_probe(source[0], tmp_path / "wrong-population")
    assert summary["status"] == "model_error"
    assert "specified complete population" in summary["reason"]


def test_time_limit_leaves_durable_partial_population(source: tuple[Path, int], tmp_path: Path) -> None:
    input_dir, maximum = source
    output = tmp_path / "limited"
    summary = run_probe(input_dir, output, seconds=1e-9, test_population=(1, maximum))
    assert summary["status"] == "partial"
    assert summary["reason"] == "time_limit"
    assert summary["trials_unprocessed"] == maximum
    assert (output / "inputs.json").exists()
    assert json.loads((output / "summary.json").read_text())["parents_uncompleted"] == 1


def test_acceptance_disagreement_halts_interpretation(
    source: tuple[Path, int], tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    input_dir, maximum = source
    output = tmp_path / "mismatch"

    def disagree(saved: SavedParent, multiplier: int, on_step: object) -> dict:
        record = trace_trial(saved, multiplier, on_step)
        record["acceptance_agrees"] = False
        return record

    monkeypatch.setattr("tools.probe_mcc_prefix.trace_trial", disagree)
    summary = run_probe(input_dir, output, test_population=(1, maximum))
    assert summary["status"] == "model_error"
    assert summary["parents_complete"] == 0
    assert summary["trials_complete"] == 1
    assert "neutral attainment disagree" in jsonl(output / "errors.jsonl")[0]["message"]
    assert not jsonl(output / "trials.jsonl")[0]["acceptance_agrees"]


@pytest.mark.parametrize("seconds", [0, -1, 61, float("nan")])
def test_resource_ceiling(seconds: float, tmp_path: Path) -> None:
    with pytest.raises(ValueError, match="seconds"):
        run_probe(tmp_path, tmp_path / "invalid", seconds=seconds)


def test_odd_denominator_and_close_bits() -> None:
    with pytest.raises(ValueError, match="odd denominator"):
        rational_step(Fraction(1, 2))
    assert close_bits(17) == 3
    assert close_bits(3) == 1
