from pathlib import Path

from collatz.bridge_analysis import accelerated_integer_excursion
from tools.rescore_integer_near_cycle_frontiers import (
    max_steps_from_text,
    parse_saved_records,
    replay_word,
    stop_below_from_text,
)


def test_stop_below_from_text_detects_power_floor() -> None:
    text = "excursion rule: stop at the first step below 2**30\n"

    assert stop_below_from_text(text) == 1 << 30
    assert stop_below_from_text("excursion rule: stop below seed\n") is None


def test_max_steps_from_text_defaults_when_absent() -> None:
    assert max_steps_from_text("seeds 10 min_separation 4 max_steps 12\n") == 12
    assert max_steps_from_text("no budget here") == 2000


def test_parse_saved_records_reads_seed_and_pair(tmp_path: Path) -> None:
    path = tmp_path / "report.md"
    path.write_text(
        "\n".join(
            (
                "excursion rule: stop at the first step below the seed",
                "seed=7 excursion_steps=4 returned_below_seed=True",
                "  pair indices=0:2 values=7:17 gap=10 relative=1.4",
            )
        )
    )

    (record,) = parse_saved_records(path)

    assert record.source == path
    assert record.seed == 7
    assert record.left_index == 0
    assert record.right_index == 2
    assert record.left_value == 7
    assert record.right_value == 17
    assert record.stop_below is None


def test_parse_saved_records_locates_table_pair(tmp_path: Path) -> None:
    seed = 7
    values, _ = accelerated_integer_excursion(seed, max_steps=4)
    path = tmp_path / "report.md"
    path.write_text(
        "\n".join(
            (
                "seeds 1 min_separation 1 max_steps 4",
                "excursion rule: stop at the first step below the seed",
                "| seed | pair | gap |",
                "|---:|---|---:|",
                f"| {seed} | {values[0]}:{values[2]} | 0 |",
            )
        )
    )

    (record,) = parse_saved_records(path)

    assert record.left_index == 0
    assert record.right_index == 2


def test_replay_word_reconstructs_parity_window(tmp_path: Path) -> None:
    seed = 7
    values, _ = accelerated_integer_excursion(seed, max_steps=4)
    path = tmp_path / "report.md"
    path.write_text(
        "\n".join(
            (
                "seed=7 excursion_steps=4 returned_below_seed=True",
                f"  pair indices=0:2 values={values[0]}:{values[2]} gap=0 relative=0",
            )
        )
    )
    (record,) = parse_saved_records(path)

    assert replay_word(record) == tuple(value & 1 for value in values[0:2])
