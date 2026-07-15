import json

from tools.probe_constrained_rho_floor_loss import record_for_necklace
from tools.probe_constrained_rho_low_loss import enrich, exact_loss_terms


def stringify(record: dict[str, object]) -> dict[str, str]:
    return {key: str(value) for key, value in record.items()}


def test_single_unit_spike_has_exact_monomial_loss() -> None:
    record = stringify(record_for_necklace((0, 2), ordinal=1))
    enriched = enrich(record, rank=1)

    assert enriched["single_unit_spike"] is True
    assert enriched["template_shape"] == "[1]"
    assert enriched["gap_delta"] == "[-1, 1]"
    assert enriched["loss"] == 2
    assert json.loads(str(enriched["loss_terms"])) == [
        {
            "height": 1,
            "odd_factor": 1,
            "phase": 1,
            "three_exponent": 0,
            "two_exponent": 1,
            "value": 2,
        }
    ]


def test_factored_terms_reproduce_multisite_bridge_loss() -> None:
    record = stringify(record_for_necklace((0, 0, 0, 2, 2), ordinal=1))
    bridge = tuple(json.loads(record["bridge_L"]))
    terms = exact_loss_terms(bridge, int(record["u"]), int(record["z"]))

    assert sum(term["value"] for term in terms) == int(record["floor_loss"])
    assert len(terms) == int(record["bridge_support"])
