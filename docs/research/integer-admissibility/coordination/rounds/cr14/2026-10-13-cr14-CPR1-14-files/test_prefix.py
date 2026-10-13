"""Exhaustive small-domain comparison with direct iteration, no research search."""

from select_prefix import Node, child, lattice


def test_prefix_cylinders_against_all_small_odd_roots():
    # Exact independently iterated finite oracle, including interval truncation.
    u, z, floor = 137, 80, 8
    allowed = frozenset(range(100))
    layer = [Node((), 0, 1, 0, 11, 511, 1, -1)]
    for depth in range(1, 9):
        layer = [
            c
            for n in layer
            for e in range(1, depth + depth * z // u - n.B + 1)
            if (c := child(n, e, u, z, floor, allowed)) is not None
        ]
        actual = {}
        for n in layer:
            first, modulus, count = lattice(n)
            for i in range(count):
                x = first + modulus * i
                assert x not in actual
                actual[x] = n.word
        expected = {}
        for root in range(11, 512, 2):
            y, B, word = root, 0, []
            for t in range(1, depth + 1):
                q, e = 3 * y + 1, 0
                while q % 2 == 0:
                    q //= 2
                    e += 1
                B += e
                word.append(e)
                h = t + t * z // u - B
                y = q
                if h < 0 or y < floor or not (root * 2**h < y < root * 2 ** (h + 1)):
                    break
            else:
                expected[root] = tuple(word)
        assert actual == expected


def test_endpoint_extra_bit_and_class_rejection():
    n = Node((), 0, 1, 0, 11, 511, 1, -1)
    c = child(n, 1, floor=1, allowed=frozenset(range(100)))
    assert c is not None and c.residue == 3 and lattice(c)[1] == 4
    assert child(n, 1, floor=1, allowed=frozenset({43})) is not None
    assert child(n, 1, floor=1, allowed=frozenset({0})) is None
