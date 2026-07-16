from tools.probe_ia_quarter_routing import minimum_legal_support_weights, quarter_contacts, support_cap


def test_minimum_legal_support_weights_match_bruteforce_small_row() -> None:
    assert minimum_legal_support_weights(8, 5, 4) == (64, 120, 184, -1)


def test_quarter_contacts_bracket_target() -> None:
    contacts = quarter_contacts(13, 8)
    cuts = [k * 13 // 8 for _, k in contacts]
    assert min(cuts) <= 4 <= max(cuts)


def test_support_cap_uses_strict_inequality() -> None:
    assert support_cap(0, 9) == 0
    assert support_cap(9, 9) == 3
