from __future__ import annotations

from tools.probe_sza_crt_amplitude import ReturnArc
from tools.probe_sza_proper_window_witnesses import proper_window_witnesses


def test_witness_audit_uses_only_individual_proper_windows() -> None:
    arcs = (
        ReturnArc(0, 0, 1, (0,), 4, 3, 1),
        ReturnArc(1, 1, 2, (1,), 8, 3, 5),
        ReturnArc(2, 2, 3, (2,), 4, 9, 1),
        ReturnArc(3, 3, 0, (3,), 2, 3, 1),
    )
    audits = proper_window_witnesses(arcs, cap=100)
    assert len(audits) == 4
    for audit in audits:
        if audit["witness_covered"]:
            assert int(audit["backward_radius"]) + int(audit["forward_radius"]) < len(arcs)
            assert audit["gate_status"] != "survivor"
