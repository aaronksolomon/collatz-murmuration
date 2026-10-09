"""BISON13/03 preregistered finite joint-defect probe.

Pure stdlib; fixed rows, fixed seed, at most 150 exact-weight words per row.
Never infer a generic Collatz theorem from these small rows.
"""
from __future__ import annotations

import random
from collections import Counter


def canonical(bits: list[int]) -> tuple[list[int], list[int]]:
    u, z = len(bits), sum(bits)
    running = best = cut = 0
    for j, b in enumerate(bits, 1):
        running += u * b - z
        if running > best:
            best, cut = running, j
    word = bits[cut:] + bits[:cut]
    prefix = 0
    heights = [0]
    for j, b in enumerate(word, 1):
        prefix += b
        heights.append(j * z // u - prefix)
    assert heights[-1] == 0 and min(heights) >= 0
    return word, heights


def numerator(es: list[int]) -> int:
    out = exp = 0
    u = len(es)
    for j, e in enumerate(es):
        out += (1 << exp) * pow(3, u - 1 - j)
        exp += e
    return out


def valuation(v: int, prime: int) -> int:
    if v == 0:
        return -1  # infinite is handled separately
    n = 0
    while v % prime == 0:
        v //= prime
        n += 1
    return n


def check_row(u: int, n: int, sample_count: int = 150) -> None:
    z = n - u
    D = (1 << n) - pow(3, u)
    assert D > 0 and 0 < z < u
    rho_mech = sum(
        (1 << (j * n // u)) * pow(3, u - j - 1)
        for j in range(u)
    )
    rng = random.Random(1313 + u)
    counts: Counter[str] = Counter()
    best: dict | None = None
    for sample in range(sample_count):
        bits = [1] * z + [0] * (u - z)
        rng.shuffle(bits)
        bits, H = canonical(bits)
        es = [1 + b for b in bits]
        max_height = max(H)
        rho = numerator(es)
        assert 0 < rho <= rho_mech
        depth = 0
        while pow(3, depth) * D < (1 << (max_height + 1)) * rho_mech:
            depth += 1
        rich = depth < u and len(
            {tuple(bits[(j + k) % u] for k in range(depth)) for j in range(u)}
        ) == u
        counts["words"] += 1
        if not rich:
            continue
        counts["factor_rich"] += 1
        saw_candidate = False
        for s in range(1, 6):
            E = rho_prefix = 0
            for j in range(s):
                rho_prefix += (1 << E) * pow(3, s - j - 1)
                E += es[j]
            mod2 = 1 << (E + 1)
            r2 = ((1 << E) - rho_prefix) * pow(3, -s, mod2) % mod2
            for t in range(1, 6):
                F = B = 0
                for h in range(1, t + 1):
                    f = es[u - h]
                    F += f
                    B = (1 << f) * B + pow(3, h - 1)
                mod3 = pow(3, t)
                r3 = B * pow(1 << F, -1, mod3) % mod3
                W = mod2 * mod3
                root_residue = (
                    r2 + mod2 * ((r3 - r2) * pow(mod2, -1, mod3) % mod3)
                ) % W
                y_floor = rho // D
                if y_floor < root_residue:
                    continue
                x = root_residue + W * ((y_floor - root_residue) // W)
                if x <= 0:
                    continue
                saw_candidate = True
                counts["crt_candidates"] += 1
                defect = rho - D * x
                assert defect % ((1 << E) * mod3) == 0
                assert defect % W == 0
                if defect:
                    assert abs(defect) >= (1 << E) * mod3
                yy = x
                for j in range(s):
                    numerator_step = 3 * yy + 1
                    assert numerator_step % (1 << es[j]) == 0
                    yy = numerator_step // (1 << es[j])
                    assert yy & 1
                zz = x
                for h in range(1, t + 1):
                    numerator_step = (1 << es[u - h]) * zz - 1
                    assert numerator_step % 3 == 0
                    zz = numerator_step // 3
                    assert zz > 0 and (zz & 1)
                counts["verified_arms"] += 1
                if 0 <= defect < u * D:
                    counts["near_x"] += 1
                    # All 306 (or 41) forward formal real states are
                    # positive and have the actual word's phase caps.
                    formal_numer = x
                    exp_sum = 0
                    all_caps = True
                    for j, e in enumerate(es):
                        if (
                            formal_numer <= 0
                            or formal_numer * D
                            >= (1 << (exp_sum + H[j] + 1)) * rho_mech
                        ):
                            all_caps = False
                        formal_numer = 3 * formal_numer + (1 << exp_sum)
                        exp_sum += e
                    if formal_numer <= 0:
                        all_caps = False
                    if all_caps:
                        counts["all_caps"] += 1
                        candidate = {
                            "sample": sample, "u": u, "n": n,
                            "s": s, "t": t, "height": max_height,
                            "factor_depth": depth, "x": x, "W": W,
                            "defect": defect, "D": D, "rho": rho,
                            "bits": "".join(map(str, bits)),
                        }
                        if (
                            best is None
                            or s + t > best["s"] + best["t"]
                            or (
                                s + t == best["s"] + best["t"]
                                and defect * best["D"] < best["defect"] * D
                            )
                        ):
                            best = candidate
        if not saw_candidate:
            counts["no_candidates"] += 1
    print("row", (u, n, z), "counts", dict(counts))
    assert best is not None, "No witnessed joint relaxation in this finite panel"
    defect, rho = best["defect"], best["rho"]
    vv2, vv3 = valuation(defect, 2), valuation(defect, 3)
    Es = 0
    reach = 0
    for j, b in enumerate(best["bits"]):
        if Es + 1 <= vv2:
            reach = j
        Es += 1 + int(b)
    if Es + 1 <= vv2:
        reach = u
    print("selected witness:", {k: v for k, v in best.items() if k not in ("rho", "D", "defect", "bits")})
    print("binary word:", best["bits"])
    print("rho:", rho, "D:", D)
    print("defect:", defect, "v2:", vv2, "v3:", vv3)
    print("first odd-state forward failure after step:", reach)
    print("exact one-turn drift as ratio:", str(defect) + "/2^" + str(n))
    assert defect > 0 and defect < u * D


if __name__ == "__main__":
    for row in ((41, 65), (306, 485)):
        check_row(*row)
