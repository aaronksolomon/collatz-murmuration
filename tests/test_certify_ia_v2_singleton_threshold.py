from fractions import Fraction

from tools.certify_ia_v2_singleton_threshold import certify


def test_exact_singleton_threshold_certificate() -> None:
    certificate = certify()

    assert certificate["h(5340)"].high < Fraction(10)
    assert certificate["h(5341)"].low > Fraction(10)
    assert certificate["G(8238)"].high < Fraction(0)
    assert certificate["G(8239)"].low > Fraction(0)
