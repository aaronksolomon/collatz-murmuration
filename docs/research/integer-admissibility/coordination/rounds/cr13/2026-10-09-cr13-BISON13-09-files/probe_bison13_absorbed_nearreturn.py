#!/usr/bin/env python3
"""BISON13/09 exact absorbed-R=1 same-word near-return calibration.

Preregistered in BISON13/09-files/run.md. Replays only ORCA13/05's
fixed seed index-2 word, independently checks all R4 height bands,
and computes full forward/backward rational traces from one integer root.
"""
from __future__ import annotations

from hashlib import sha256
from math import ceil, log
from random import Random

U, N, K, A = 1836, 2910, 358, 3
D = (1 << N) - 3**U
SEED = 130513


def word_two() -> tuple[list[int], list[int], int]:
    B = ceil(log(U) ** 3)
    count = U // B
    lengths = [U // count + int(j < U % count) for j in range(count)]
    ends = [0]
    for v in lengths:
        ends.append(ends[-1] + v)
    quotas = [K * ends[j + 1] // U - K * ends[j] // U
              for j in range(count)]
    h0 = int((K / U) * B / 4)
    quotas[0] -= h0
    quotas[-1] += h0
    rng = Random(SEED)
    bits: list[int] = []
    for _ in range(3):
        bits = []
        for size, quota in zip(lengths, quotas):
            selected = set(rng.sample(range(size), quota))
            bits.extend(int(j in selected) for j in range(size))
    walk = best = rot = 0
    for j, bit in enumerate(bits):
        if walk > best:
            best, rot = walk, j
        walk += U * bit - K
    assert walk == 0
    b = bits[rot:] + bits[:rot]
    H = [0]
    mass = 0
    for j, bit in enumerate(b, 1):
        mass += bit
        H.append(j * K // U - mass)
    assert min(H) >= 0 and H[-1] == 0 and mass == K
    return b, H, rot


def full_word(b: list[int]) -> tuple[list[int], list[int], int, int]:
    L: list[int] = []
    E: list[int] = [0]
    rho = mech = 0
    three = 3 ** (U - 1)
    for t, bit in enumerate(b):
        L.append(t * N // U - E[-1])
        rho += (1 << E[-1]) * three
        mech += (1 << (t * N // U)) * three
        three //= 3
        E.append(E[-1] + 1 + A * bit)
    assert E[-1] == N and min(L) >= 0 and rho > 0 and mech >= rho
    return L, E, rho, mech


def factor_band_check(b: list[int], L: list[int], mech: int) -> int:
    pow3, s = 3, 1
    for h in range(max(L) + 1):
        while pow3 * D < (1 << (h + 1)) * mech:
            pow3 *= 3
            s += 1
        assert s < U
        current = sum(b[j] << j for j in range(s))
        seen: dict[int, int] = {}
        for start in range(U):
            t = (start + s) % U
            if L[t] <= h:
                if current in seen:
                    raise AssertionError(
                        f"factor repeat h={h} depth={s} phases="
                        f"{(seen[current] + s) % U},{t}")
                seen[current] = start
            current = (current >> 1) | (b[(start + s) % U] << (s - 1))
    return max(L) + 1


def crt_root(b: list[int], rho: int, depth: int) -> tuple[int, int, int]:
    es = [1 + A * bit for bit in b]
    E = P = 0
    for j in range(depth):
        P += (1 << E) * 3 ** (depth - j - 1)
        E += es[j]
    mod2 = 1 << (E + 1)
    r2 = (((1 << E) - P) * pow(3, -depth, mod2)) % mod2
    F = backward = 0
    for j in range(1, depth + 2):
        F += es[-j]
        backward = (1 << es[-j]) * backward + 3 ** (j - 1)
    mod3 = 3 ** (depth + 1)
    r3 = (backward * pow(1 << F, -1, mod3)) % mod3
    r = r2 + mod2 * ((r3 - r2) * pow(mod2, -1, mod3) % mod3)
    modulus = mod2 * mod3
    limit = (rho - 1) // D
    x = r + ((limit - r) // modulus) * modulus
    if x <= 0:
        raise AssertionError(f"no positive root for d={depth}")
    cur = x
    obs_f = [x]
    for j in range(depth):
        value = 3 * cur + 1
        assert value % (1 << es[j]) == 0
        cur = value // (1 << es[j])
        assert cur > 0 and cur % 2
        obs_f.append(cur)
    cur = x
    obs_b = [x]
    for j in range(1, depth + 2):
        value = (1 << es[-j]) * cur - 1
        assert value % 3 == 0
        cur = value // 3
        assert cur > 0 and cur % 2
        obs_b.append(cur)
    observed = obs_b[1:depth + 1][::-1] + obs_f
    assert all(y % 2 and y % 3 for y in observed)
    assert len(set(observed)) == len(observed), "local state collision"
    return x, r, modulus


def formal_trace(b: list[int], L: list[int], E: list[int],
                 rho: int, mech: int, x: int) -> tuple[int, int, int]:
    defect = rho - D * x
    assert defect > 0
    forward = [x]
    periodic_num = [rho]
    for j, bit in enumerate(b):
        forward.append(3 * forward[-1] + (1 << E[j]))
        periodic_num.append(3 * periodic_num[-1] + D * (1 << E[j]))
    back = [0] * (U + 1)
    back_den = [0] * (U + 1)
    back[U] = x
    back_den[U] = 1
    for j in range(U - 1, -1, -1):
        back[j] = (1 << (1 + A * b[j])) * back[j + 1] - back_den[j + 1]
        back_den[j] = back_den[j + 1] * 3
    max_normalized_num = 0
    max_normalized_den = 1
    for j in range(U + 1):
        phase = j % U
        height = 0 if j == U else L[j]
        mech_cut = ((j * N) // U) if j < U else N
        dy = 1 << E[j]
        dz = back_den[j]
        Y, Z, ry = forward[j], back[j], periodic_num[j]
        assert Y > 0 and Z > 0
        assert Y * dz - Z * dy == defect, ("seam mismatch", j)
        assert Y * D < ry, ("forward not below rational state", j)
        assert Z * D * dy < ry * dz, ("reverse not below rational state", j)
        assert ry < (1 << (mech_cut + 1)) * mech, ("rational cap", j)
        assert Y * D < (1 << (mech_cut + 1)) * mech
        assert Z * D < (1 << (height + 1)) * mech * dz
        # exact relative seam <= (2^eta-1)*(delta / y0)
        # left = D*defect/(3^(u-j)*ry), right = D*defect/(3^u*rho)
        assert ry >= (3**j) * rho
        # maximize seam/y_j as a reduced fraction
        num = D * defect
        den = dz * ry
        if num * max_normalized_den > max_normalized_num * den:
            max_normalized_num, max_normalized_den = num, den
    assert forward[U] - x * (1 << N) == defect
    return defect, max_normalized_num, max_normalized_den


def main() -> None:
    assert D > 0 and D % 7 == 0
    b, H, rotation = word_two()
    L, E, rho, mech = full_word(b)
    bands = factor_band_check(b, L, mech)
    print("row", (U, N, K, A), "Q absorption", D % 7,
          "D bits", D.bit_length())
    print("original word #2 SHA256", sha256(bytes(b)).hexdigest(),
          "rotation", rotation, "Hmax/Lmax", max(H), max(L),
          "Cq", sum(H[j] != H[j+1] for j in range(U)),
          "all exact height bands", bands, "M floor", mech // D)
    for d in (1, 2):
        x, residue, J = crt_root(b, rho, d)
        defect, seam_num, seam_den = formal_trace(b, L, E, rho, mech, x)
        delta_float = (defect / D)  # finite diagnostic only
        drift_float = defect / (1 << N)
        normalized_float = seam_num / seam_den
        print("depth", d, "CRT residue/modulus", (residue, J),
              "selected root", x, "defect bits", defect.bit_length(),
              "defect positive", defect > 0, "delta", delta_float,
              "delta < u^0.75", delta_float < U ** .75,
              "formal return", drift_float, "return < 1", defect < (1 << N),
              "max seam / rational state", normalized_float)
        print("first missing integer forward phase, if any:",
              next((j for j in range(d+1, U+1)
                    if forward_state_noninteger(b, x, j)), None))


def forward_state_noninteger(b: list[int], x: int, stop: int) -> bool:
    # Check the first forward nonintegral phase without assuming any
    # prescribed middle odd exponent is realized by actual integers.
    cur, den, E = x, 1, 0
    for j in range(stop):
        cur = 3 * cur + den
        E += 1 + A * b[j]
        den = 1 << E
    return cur % den != 0


if __name__ == "__main__":
    main()
