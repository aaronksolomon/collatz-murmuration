from math import isclose, log2
from pathlib import Path

from collatz.bridge_analysis import accelerated_integer_excursion
from tools.summarize_integer_return_quality import (
    discover_paths,
    quality_records,
)


def test_discover_paths_expands_markdown_files(tmp_path: Path) -> None:
    report = tmp_path / "report.md"
    other = tmp_path / "notes.txt"
    report.write_text("")
    other.write_text("")

    assert discover_paths((tmp_path,)) == (report,)


def test_quality_records_scores_saved_window(tmp_path: Path) -> None:
    seed = 19
    values, _ = accelerated_integer_excursion(seed, max_steps=6, stop_below=1)
    path = tmp_path / "report.md"
    path.write_text(
        "\n".join(
            (
                "seeds 1 min_separation 1 max_steps 6",
                "excursion rule: stop at the first step below 2**0",
                "| seed | pair | gap |",
                "|---:|---|---:|",
                f"| {seed} | {values[0]}:{values[5]} | 2 |",
            )
        )
    )

    (record,) = quality_records((path,))

    assert record.source == path
    assert record.window.saved.seed == seed
    assert isclose(record.return_bits, log2(17 / 2))
