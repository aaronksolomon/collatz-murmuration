"""Small exact witnesses for adopted SR03 laws; deterministic illustrations only."""

from collatz.sr03_examples import TrajectoryExample, native_residue, verify_path


def reuse_sharpness(exponent: int) -> TrajectoryExample:
    """AGATE's L=2 CRT member, including the exact terminal oddness bit."""
    if not isinstance(exponent, int) or not 2 <= exponent <= 512:
        raise ValueError("Use an integer central exponent in 2..512.")
    word = "11" + "0" * (exponent - 1) + "1"
    residue, modulus = native_residue(word + "1")
    odd_modulus = 2**exponent + 3
    target = -pow(3, -1, odd_modulus) % odd_modulus
    start = residue + modulus * ((target - residue) * pow(modulus, -1, odd_modulus) % odd_modulus)
    start += modulus * odd_modulus
    return verify_path(f"reuse sharpness · E={exponent}", word, start, "SR03-RU2; L=2 CRT")


def signed_floor_pair(exponent: int, parameter: int = 0) -> tuple[TrajectoryExample, TrajectoryExample]:
    """ONYX's factor-four sharpness pair, not a precise-return adversary."""
    if not isinstance(exponent, int) or not 2 <= exponent <= 512 or exponent % 6 != 2:
        raise ValueError("Use exponent = 2 modulo 6 in 2..512.")
    if not isinstance(parameter, int) or not 0 <= parameter <= 2**64:
        raise ValueError("Use an integer parameter in 0..2**64.")
    minimum = 7 + 36 * parameter
    gap = 2 * (2 ** (exponent + 1) + 1) // 9
    start = (2 ** (exponent + 4) * minimum - 7) // 9
    words = ("10" + "1" + "0" * (exponent + 1) + "1", "1" + "1" + "0" * exponent + "100")
    return tuple(
        verify_path(f"signed floor {'AB'[i]} · s={exponent}", word, start + i * gap, "SR03-EDIT1; W3.9–12")
        for i, word in enumerate(words)
    )
