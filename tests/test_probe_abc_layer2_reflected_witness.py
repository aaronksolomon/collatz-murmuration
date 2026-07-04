from tools.probe_abc_layer2_reflected_witness import modal_exceptions


def test_modal_exceptions_reports_nonmodal_h_values() -> None:
    rows = [
        {"h": 0, "kappa_from_rDelta": 7},
        {"h": 1, "kappa_from_rDelta": 7},
        {"h": 2, "kappa_from_rDelta": 9},
    ]

    modal, exceptions = modal_exceptions(rows, "kappa_from_rDelta")

    assert modal == 7
    assert exceptions == [2]
