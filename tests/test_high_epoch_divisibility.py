import json

from collatz.cycles import cycle_denominator, cyclic_numerator
from collatz.high_epoch_math import denominator_data, near_critical_odd_steps
from collatz.rho_modular import RhoModContext, cyclic_numerator_from_positions, rho_divisibility_record
from collatz.word_streams import balanced_positions, positions_to_word, sample_positions
from tools.probe_high_epoch_divisibility import stream_probe


class Args:
    epoch = None
    length = 12
    odd_steps = 7
    multiplier = 3
    family = ["balanced", "uniform_fixed_row", "discrepancy_band", "run_defect", "integer_suffix"]
    samples = 1
    seed = 17
    exchanges = 2
    exchange_radius = 3
    defect_size = 3
    band_width = 5
    suffix_length = 6
    precision_bits = 128
    include_full_rho = True
    full_rho_max_length = 100
    heartbeat_seconds = 0.001
    checkpoint_records = 1
    max_seconds = None
    record_mode = "full"
    output_prefix = None


def test_balanced_positions_expand_to_fixed_row_word() -> None:
    positions = balanced_positions(12, 7)
    word = positions_to_word(positions, length=12)

    assert len(positions) == 7
    assert sum(word) == 7
    assert positions == tuple(index for index, bit in enumerate(word) if bit)


def test_position_stream_rho_matches_tuple_word_numerator() -> None:
    sample = sample_positions(
        family="exchange_shell",
        length=14,
        odd_steps=8,
        seed=202,
        exchanges=3,
    )
    word = positions_to_word(sample.positions, length=14)

    assert int(cyclic_numerator_from_positions(sample.positions, odd_steps=8)) == cyclic_numerator(word)


def test_target_sampler_families_preserve_fixed_row() -> None:
    families = [
        "balanced",
        "uniform_fixed_row",
        "exchange_shell",
        "discrepancy_band",
        "run_defect",
        "integer_suffix",
    ]

    for index, family in enumerate(families):
        sample = sample_positions(
            family=family,
            length=40,
            odd_steps=25,
            seed=100 + index,
            exchanges=3,
            defect_size=4,
            band_width=8,
            suffix_length=12,
        )
        assert len(sample.positions) == 25
        assert len(set(sample.positions)) == 25
        assert sample.positions == tuple(sorted(sample.positions))
        assert min(sample.positions, default=0) >= 0
        assert max(sample.positions, default=0) < 40


def test_rho_divisibility_record_matches_existing_denominator_gcd() -> None:
    positions = balanced_positions(10, 6)
    word = positions_to_word(positions, length=10)
    denominator = cycle_denominator(word)
    record = rho_divisibility_record(
        positions,
        length=10,
        odd_steps=6,
        denominator=denominator,
        include_full_rho=True,
    )

    assert int(record.full_rho) == cyclic_numerator(word)
    assert int(record.rho_mod_denominator) == cyclic_numerator(word) % abs(denominator)


def test_reusable_rho_context_matches_one_shot_modular_engine() -> None:
    sample = sample_positions(
        family="discrepancy_band",
        length=30,
        odd_steps=19,
        seed=33,
        defect_size=5,
        band_width=7,
    )
    denominator = abs(cycle_denominator(positions_to_word(sample.positions, length=30)))
    context = RhoModContext(odd_steps=19, modulus=denominator)
    one_shot = rho_divisibility_record(
        sample.positions,
        length=30,
        odd_steps=19,
        denominator=denominator,
    )
    reused = rho_divisibility_record(
        sample.positions,
        length=30,
        odd_steps=19,
        denominator=denominator,
        context=context,
    )

    assert reused.rho_mod_denominator == one_shot.rho_mod_denominator
    assert reused.gcd_value == one_shot.gcd_value


def test_near_critical_odd_steps_returns_positive_denominator() -> None:
    odd_steps = near_critical_odd_steps(100)
    data = denominator_data(100, odd_steps)

    assert data.sign == 1
    assert denominator_data(100, odd_steps + 1).sign <= 0


def test_stream_probe_writes_replayable_jsonl(tmp_path) -> None:
    args = Args()
    args.output_prefix = tmp_path / "high_epoch_test"

    stream_probe(args)

    jsonl_paths = [
        path for path in tmp_path.glob("high_epoch_test_*.jsonl") if ".aggregate." not in path.name
    ]
    aggregate_paths = list(tmp_path.glob("high_epoch_test_*.aggregate.jsonl"))
    checkpoint_paths = list(tmp_path.glob("high_epoch_test_*.checkpoint.json"))
    assert len(jsonl_paths) == 1
    assert len(aggregate_paths) == 1
    assert len(checkpoint_paths) == 1

    rows = [json.loads(line) for line in jsonl_paths[0].read_text().splitlines()]
    assert len(rows) == 5
    assert {row["sampler"]["family"] for row in rows} == {
        "balanced",
        "uniform_fixed_row",
        "discrepancy_band",
        "run_defect",
        "integer_suffix",
    }
    assert all(row["rho_status"] == "full_and_modular" for row in rows)

    checkpoint = json.loads(checkpoint_paths[0].read_text())
    assert checkpoint["records_scanned"] == 5
    assert checkpoint["rows_written"] == 5
    aggregate_rows = [json.loads(line) for line in aggregate_paths[0].read_text().splitlines()]
    assert aggregate_rows[-1]["records_scanned"] == 5
    assert set(aggregate_rows[-1]["families"]) == {
        "balanced",
        "uniform_fixed_row",
        "discrepancy_band",
        "run_defect",
        "integer_suffix",
    }
