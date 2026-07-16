from tools.probe_ia_contact_cut import (
    contact_cut_record,
    mechanical_word,
    rho_prefixes,
    rho_suffixes,
    v2,
)


def direct_rho(word: tuple[int, ...]) -> int:
    value = 0
    for index, bit in enumerate(word):
        value = (3 if bit else 1) * value + (2**index if bit else 0)
    return value


def test_mechanical_rho_slices_match_direct_evaluation() -> None:
    word = mechanical_word(13, 8)
    prefixes = rho_prefixes(word)
    suffixes = rho_suffixes(word)

    assert sum(word) == 8
    for cut in range(14):
        assert prefixes[cut] == direct_rho(word[:cut])
        assert suffixes[cut] == direct_rho(word[cut:])


def test_contact_cut_exact_identities_and_phase_fields() -> None:
    record = contact_cut_record(29, 18, 4)
    modulus = 2**record.suffix_length
    rotated = 3**record.k * record.suffix_s + modulus * record.prefix_a

    assert (3**record.suffix_ones * record.suffix_residue + record.suffix_s) % modulus == 0
    assert record.required_prefix_c == (2**record.cut_b * record.suffix_residue - 3**record.k * record.pinned_root_h)
    assert record.pinned_loss_k * modulus == rotated - record.denominator * record.suffix_residue
    if record.pinned_loss_k > 0:
        assert record.loss_v2 == v2(record.pinned_loss_k)


def test_invalid_contact_cut_is_rejected() -> None:
    try:
        contact_cut_record(13, 8, 8)
    except ValueError as error:
        assert "cut phase" in str(error)
    else:
        raise AssertionError("invalid contact cut was accepted")
