from math import gcd
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def _positive_rows(limit: int):
    for u in range(2, limit):
        for z in range(2, u):
            if gcd(u, z) == 1 and 2 ** (u + z) > 3**u:
                yield u, z


def test_canonical_and_reflected_frobenius_coordinates_transform_weight() -> None:
    checked = 0
    for u, z in _positive_rows(30):
        n = u + z
        for a in range(1, z):
            for b in range(1, u):
                gap = u * z - a * u - b * z
                if gap <= 0:
                    continue
                reflected_a = z - a
                assert gap == reflected_a * u - b * z
                assert 2 ** (u + a - b) * 3**b == 2 ** (
                    n - reflected_a - b
                ) * 3**b
                checked += 1
    assert checked == 17_864


def test_temporal_cells_use_the_canonical_frobenius_coordinate() -> None:
    checked = 0
    for u, z in _positive_rows(40):
        expected_gaps = (u - 1) * (z - 1) // 2
        gaps: set[int] = set()
        for phase in range(1, u):
            prefix = phase * z // u
            residue = phase * z % u
            for height in range(1, prefix + 1):
                a = prefix - height + 1
                b = u - phase
                gap = residue + u * (height - 1)
                assert gap == u * z - a * u - b * z
                gaps.add(gap)
                checked += 1
        assert len(gaps) == expected_gaps
    assert checked == 56_595


def test_current_rwz_stack_uses_only_the_canonical_unaccented_coordinate() -> None:
    paths = [
        ROOT / "docs/research/integer-admissibility/direct-exclusion/root-word-zero-exclusion/results/root-word-zero-exclusion-results.md",
        ROOT / "docs/research/integer-admissibility/direct-exclusion/root-word-zero-exclusion/proofs/root-word-zero-exclusion-proof.md",
        ROOT / "docs/research/integer-admissibility/state-packets/archive/packet-13.2/ia-state-packet-13.2.md",
        ROOT / "docs/research/theory-result-index.md",
    ]
    texts = [path.read_text(encoding="utf-8") for path in paths]
    for text in texts:
        assert r"\Phi(a,b)=au-bz" not in text
        assert r"\Phi(a_i,b_i)=a_i u-b_i z" not in text
        assert "RWZ-R29e" not in text

    results = texts[0]
    packet = texts[2]
    assert r"\Phi(a,b):=uz-au-bz" in results
    assert r"\Phi(a,b):=uz-au-bz" in packet
    assert "### RWZ-R29d." in results
    assert "### RWZ-R29e." not in results
