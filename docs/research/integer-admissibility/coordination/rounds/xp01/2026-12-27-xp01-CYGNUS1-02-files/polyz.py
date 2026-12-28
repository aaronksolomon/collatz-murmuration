"""Exact polynomials over Z/M as numpy int64 coefficient arrays, low degree first."""
import numpy as np


def trim(a: np.ndarray) -> np.ndarray:
    nz = np.nonzero(a)[0]
    return a[: nz[-1] + 1] if len(nz) else a[:1] * 0


def mul(a: np.ndarray, b: np.ndarray, M: int) -> np.ndarray:
    return trim(np.convolve(a, b) % M)


def power(a: np.ndarray, e: int, M: int) -> np.ndarray:
    r = np.array([1], dtype=np.int64)
    base = a.copy()
    while e:
        if e & 1:
            r = mul(r, base, M)
        e >>= 1
        if e:
            base = mul(base, base, M)
    return r


def divmod_monic(a: np.ndarray, h: np.ndarray, M: int) -> tuple[np.ndarray, np.ndarray]:
    d = len(h) - 1
    r = a.copy() % M
    if len(r) <= d:
        return np.zeros(1, dtype=np.int64), trim(r)
    q = np.zeros(len(r) - d, dtype=np.int64)
    for t in range(len(r) - 1, d - 1, -1):
        c = r[t] % M
        if c:
            q[t - d] = c
            r[t - d : t + 1] = (r[t - d : t + 1] - c * h) % M
    return trim(q), trim(r[:d])


def digits(a: np.ndarray, h: np.ndarray, M: int) -> list[np.ndarray]:
    """Base-h digits (polynomials of degree < deg h), lowest place first."""
    out = []
    a = trim(a % M)
    while np.any(a):
        a, r = divmod_monic(a, h, M)
        out.append(r)
    return out


def weight(a: np.ndarray, h: np.ndarray, M: int) -> int:
    return sum(1 for c in digits(a, h, M) if np.any(c))


def from_bits(n: int) -> np.ndarray:
    return np.array([(n >> i) & 1 for i in range(max(1, n.bit_length()))], dtype=np.int64)
