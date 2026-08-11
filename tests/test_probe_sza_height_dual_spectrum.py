import csv
import io

from tools.probe_constrained_rho_floor_loss import mechanical_weights
from tools.probe_oac_variational_bottom_shapes import lower_mechanical_increments
from tools.probe_sza_height_dual_spectrum import (
    dual_data,
    longest_dual_corridor,
    run_probe,
    selected_frequencies,
)
from tools.probe_sza_legal_spectrum import run_probe as run_spectrum_probe


def test_frequency_selection_is_preregistered_union() -> None:
    rows = [{"frequency": str(k), "magnitude": str(10 - k), "target_real": str(k - 5)} for k in range(10)]
    selected = selected_frequencies(rows, count=2)
    assert selected[1] == ("magnitude", "target_negative")
    assert selected[9] == ("target_positive",)


def test_dual_word_and_corridor_factorization() -> None:
    increments = lower_mechanical_increments(4, 3)
    residuals, dual = dual_data(1, weights=mechanical_weights(4, 3), increments=increments, denominator=47)
    assert all(isinstance(value, int) for value in dual)
    start, length, seam = longest_dual_corridor(residuals, dual, increments)
    assert length >= 0
    assert (start, seam) == (None, None) if length == 0 else start is not None


def test_probe_verifies_r8_pairing_on_small_exact_row(tmp_path) -> None:
    source = tmp_path / "source"
    run_spectrum_probe(
        rows=((7, 4),),
        output_prefix=source,
        heartbeat_seconds=60,
        checkpoint_every=2,
        session_name="source",
        log_path=tmp_path / "source.log",
        command="source",
        out=io.StringIO(),
    )
    output = tmp_path / "dual"
    metadata = run_probe(
        input_prefixes=(source,),
        output_prefix=output,
        heartbeat_seconds=60,
        checkpoint_every=2,
        session_name="dual",
        log_path=tmp_path / "dual.log",
        command="dual",
        row_filter=(7, 4),
        out=io.StringIO(),
    )
    assert metadata["status"] == "complete"
    assert metadata["pairing_failures"] == 0
    with output.with_name("dual_rows.csv").open(newline="") as handle:
        row = next(csv.DictReader(handle))
    assert row["pairing_failures"] == "0"
