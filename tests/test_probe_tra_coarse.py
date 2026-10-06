"""Focused exact controls for critical-root observation quotients."""

from itertools import combinations

import pytest

from tools.probe_tra_coarse import (
    Carrier,
    coarse_key,
    critical_candidate,
    decoded_prefix,
    g0_gate,
    g1_index,
    precision_panel,
)
from tools.probe_tra_cover import root_inventory
from tools.probe_tra_root import root_states


def parity_prefix(value: int, length: int) -> str:
    bits = []
    for _ in range(length):
        bit = value % 2
        bits.append(str(bit))
        value = (3 * value + 1) // 2 if bit else value // 2
    return "".join(bits)


def test_dyadic_decoder_including_zero_and_empty_precision() -> None:
    for bits in range(7):
        for residue in range(1 << bits):
            assert decoded_prefix(residue, bits) == parity_prefix(residue + (1 << bits), bits)
    assert decoded_prefix(0, 0) == ""
    with pytest.raises(ValueError, match="negative"):
        decoded_prefix(0, -1)


def test_integer_panel_crossings_and_controls() -> None:
    assert precision_panel(21, 13, 807) == [
        (0, 0),
        (6, 0),
        (6, 1),
        (6, 2),
        (6, 3),
        (6, 4),
        (7, 0),
        (7, 1),
        (7, 2),
        (7, 3),
        (8, 0),
        (21, 13),
    ]
    assert precision_panel(22, 13, 312) == [(0, 0), (7, 0), (7, 1), (7, 2), (8, 0), (8, 1), (8, 2), (9, 0), (22, 13)]


def test_full_projection_replays_known_state_survivor() -> None:
    word = "11010110111" + "00010010111"
    root = root_inventory(word, 2**22 - 3**13)[0]
    key = coarse_key(root.k, root.a, root.r2, root.r3, 13, 22, 13)
    gate = g0_gate(key, 13, 22, 13, 312)
    old = root_states(root, 312)
    pool = [critical_candidate(x, 22, 13, 312) for x in range(1, 313)]
    assert gate["initial"] == old["initial"]
    assert gate["window"]["count"] == old["retained"] == 1
    assert g1_index(pool, 13, 22, 13)[key] == (107,)


def test_g0_matches_direct_bounded_prefix_and_congruence_scan() -> None:
    root = root_inventory("11111000", 2**8 - 3**5)
    for b, c in ((0, 0), (1, 1), (2, 1), (8, 5)):
        for observed in root:
            key = coarse_key(observed.k, observed.a, observed.r2, observed.r3, 5, b, c)
            gate = g0_gate(key, 5, b, c, 100)
            bits = min(b, observed.k)
            expected = []
            for x in range(1, 101):
                if x % (1 << bits) != key[2] or x % (3 ** min(c, 5 - observed.a)) != key[3]:
                    continue
                value, inside = x, True
                for symbol in decoded_prefix(key[2], bits):
                    assert value % 2 == int(symbol)
                    value = (3 * value + 1) // 2 if value % 2 else value // 2
                    inside = inside and 1 <= value <= 100
                if inside:
                    expected.append(x)
            window = gate["window"]
            actual = list(range(window["first"], window["last"] + 1, window["modulus"])) if window["count"] else []
            assert actual == expected


def test_g1_subset_and_full_equality_on_complete_toy_words() -> None:
    n, u, upper = 8, 5, 312
    pool = [critical_candidate(x, n, u, upper) for x in range(1, upper + 1)]
    for b, c in ((0, 0), (1, 1), (2, 2), (8, 5)):
        index = g1_index(pool, u, b, c)
        seen = set()
        for ones in combinations(range(n), u):
            positions = set(ones)
            word = "".join("1" if i in positions else "0" for i in range(n))
            root = root_inventory(word, 2**n - 3**u)[0]
            key = coarse_key(root.k, root.a, root.r2, root.r3, u, b, c)
            if key in seen:
                continue
            seen.add(key)
            gate = g0_gate(key, u, b, c, upper)
            assert len(index.get(key, ())) <= gate["window"]["count"]
            if (b, c) == (n, u):
                assert len(index.get(key, ())) == gate["window"]["count"]


def test_properness_uses_necklaces_and_canonical_phases_not_word_count() -> None:
    first = (0, 10, 0, 7, 5, 3, 1, 2)
    carrier = Carrier(first)
    carrier.add(first)
    carrier.add((1, 10, 1, 7, 5, 3, 1, 2))
    assert carrier.words == 2 and not carrier.proper
    carrier.add((2, 11, 0, 7, 5, 3, 1, 2))
    assert not carrier.proper
    carrier.add((3, 12, 0, 8, 5, 3, 1, 2))
    assert carrier.proper


def test_type_only_does_not_silently_use_closure_or_repeated_state() -> None:
    candidate = critical_candidate(1, 21, 13, 807)
    assert candidate.inside
    assert len(set(candidate.states)) < len(candidate.states)
    assert candidate.k + candidate.a >= 16
    assert candidate.k - 1 + candidate.a - int(candidate.prefix[-1]) < 16


def test_extreme_overdisclosure_control_decodes_every_zero() -> None:
    for n, u in ((21, 13), (22, 13)):
        z = n - u
        root = root_inventory("0" * z + "1" * u, 2**n - 3**u)[0]
        key = coarse_key(root.k, root.a, root.r2, root.r3, u, z, 0)
        assert root.k > z
        assert decoded_prefix(key[2], z) == "0" * z
