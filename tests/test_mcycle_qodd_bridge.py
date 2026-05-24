from tools.probe_mcycle_qodd_bridge import (
    ab_envelope_bits,
    exact_bridge,
    row_bridge,
    stable_row_gap_bits,
)


def test_ab_envelope_bits_rejects_negative_denominator_rows() -> None:
    assert ab_envelope_bits(1, 1) is None


def test_row_bridge_exposes_hercher_thresholds_without_huge_words() -> None:
    bridge = row_bridge(217_976_794_617, 137_528_045_312)

    assert bridge.hercher_m_ok
    assert bridge.hercher_k_ok
    assert bridge.ab_local_minima == 80_448_749_305
    assert bridge.ab_load is None
    assert bridge.ab_envelope_bits is not None
    assert bridge.ab_envelope_bits > 70


def test_stable_row_gap_bits_handles_close_large_rows() -> None:
    bits = stable_row_gap_bits(217_976_794_617, 137_528_045_312)

    assert bits is not None
    assert bits > 35


def test_row_bridge_computes_small_ab_diagnostics() -> None:
    bridge = row_bridge(317, 200)

    assert bridge.asymptotic_bits is not None
    assert bridge.ab_local_minima == 117
    assert bridge.hercher_m_ok
    assert not bridge.hercher_k_ok
    assert bridge.ab_load is not None


def test_exact_bridge_reports_load_cap_survivors() -> None:
    bridge = exact_bridge(8, 5, load_cap=0.75)

    assert bridge.necklaces > 0
    assert bridge.ab_load == bridge.load_max
    assert bridge.cap_count > 0
    assert bridge.cap_best_floor_ratio is not None
