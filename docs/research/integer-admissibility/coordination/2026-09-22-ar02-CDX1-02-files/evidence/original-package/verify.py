#!/usr/bin/env python3
"""Audit the AR-02 research return using Python's arbitrary-precision integers.

Default: verify the analytic control, reference entrance, both stored exhaustive
histograms, all 640 thin-branch roots, and deterministic samples of the 45-bit
cylinder. This does NOT independently rerun the billion-root exclusion.

--full: additionally compile and rerun BOTH supplied exhaustive C++ checkers,
then require their complete first-failure histograms to equal the retained data.
The C++ checkers use unsigned __int128 (GCC/Clang extension).
"""
from __future__ import annotations
import argparse
import json
import math
import random
import shutil
import subprocess
import tempfile
from collections import Counter
from fractions import Fraction
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
EVIDENCE = HERE / "evidence"
REF = "1101101101011011010"
CEILING_BITS = 75
P = 45
ENTRANCE = 737824103419
COUNT = 1 << (CEILING_BITS - P)


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def load(name: str) -> dict[str, Any]:
    with (EVIDENCE / name).open(encoding="utf-8") as stream:
        return json.load(stream)


def step(x: int) -> int:
    require(x > 0, "positive integer required")
    return (3 * x + 1) // 2 if x & 1 else x // 2


def first_failure(x: int, limit: int = 10000) -> tuple[int, int]:
    """A(N) counts parity at x,T(x),...,T**(N-1)(x), not the endpoint."""
    odd = 0
    for depth in range(1, limit + 1):
        odd += x & 1
        if 65 * odd - 41 * depth <= 0:
            return depth, odd
        x = step(x)
    raise AssertionError(f"No barrier failure by the stated limit {limit}")


def parity_prefix(x: int, length: int) -> str:
    bits: list[str] = []
    for _ in range(length):
        bits.append(str(x & 1))
        x = step(x)
    return "".join(bits)


def v2(value: Fraction | int) -> int:
    f = Fraction(value)
    require(f != 0, "v2(0) not used")
    def integer_v2(a: int) -> int:
        a = abs(a)
        return (a & -a).bit_length() - 1
    return integer_v2(f.numerator) - integer_v2(f.denominator)


def bridge_data(u: int, z: int, L: list[int]) -> dict[str, Any]:
    require(len(L) == u + 1 and L[0] == L[u] == 0, "anchored bridge")
    U = [t * z // u for t in range(u + 1)]
    a = [U[t + 1] - U[t] for t in range(u)]
    require(all(L[t] >= 0 and L[t + 1] <= L[t] + a[t]
                for t in range(u)), "legal bridge")
    g = [a[t] + L[t] - L[t + 1] for t in range(u)]
    j = [t + U[t] - L[t] for t in range(u)]
    D = (1 << (u + z)) - 3 ** u
    rho = sum((1 << j[t]) * 3 ** (u - 1 - t) for t in range(u))
    x = [Fraction(rho, D)]
    for gap in g:
        x.append((3 * x[-1] + 1) / (1 << (gap + 1)))
    require(x[-1] == x[0], "cyclic rational parent")
    rho_mech = sum((1 << (t + U[t])) * 3 ** (u - 1 - t)
                   for t in range(u))
    S = Fraction(rho_mech - rho, 4)
    # Minimal elements of the gap poset are gaps 1,...,z-1. A retained
    # such gap is the height-one cell at a supported column with z*t mod u < z.
    minimum_weights = [Fraction((1 << (t + U[t])) * 3 ** (u - 1 - t), 8)
                       for t in range(1, u) if L[t] and (z * t) % u < z]
    E = S - min(minimum_weights) if minimum_weights else Fraction(0)
    return dict(U=U, a=a, g=g, j=j, D=D, rho=rho, x=x, S=S, E=E,
                word="".join("1" + "0" * gap for gap in g))


def audit_control() -> None:
    c = load("seam_control.json")
    u, z, L, K, m = c["u"], c["z"], c["L"], c["K"], c["m"]
    d, child = bridge_data(u, z, L), bridge_data(u, z, K)
    require(math.gcd(u, z) == 1 and d["D"] > 1, "positive coprime row")
    require(all(k <= l for k, l in zip(K, L)) and K != L and any(K),
            "proper nonempty legal child")
    require(d["x"][0].denominator != 1, "control must NOT be a full-zero parent")
    h = [l - k for l, k in zip(L, K)]
    f = [Fraction(4 * m)]
    for t in range(u - 1):
        require(v2(d["x"][t] + f[t]) == h[t], "forced head height")
        nxt = (3 * f[t] + (1 << h[t]) - 1) / (1 << (d["g"][t] + 1))
        require(nxt > 0 and nxt.denominator == 1, "integral head response")
        f.append(nxt)
    require([int(value) for value in f] == c["forward_responses"], "head trace")
    t = u - 1
    ft = Fraction((1 << (d["g"][t] + 1)) * 4 * m - ((1 << h[t]) - 1), 3)
    require(ft == 127 and f[t] == 135, "two exact seam responses")
    require(v2(d["x"][t] + ft) == v2(d["x"][t] + f[t]) == h[t] == 2,
            "same admissible seam height")
    require((3 * ft + (1 << h[t]) - 1) / (1 << (d["g"][t] + 1)) == 4 * m,
            "backward tail reaches the prescribed endpoint")
    M = Fraction(child["rho"] - d["rho"], 4)
    require(M == c["removed_mass_M"], "removed mass")
    require(Fraction(4 * (M - m * d["D"]),
                     (1 << d["j"][t]) * 3 ** (u - t)) == f[t] - ft == 8,
            "exact response seam identity")
    r = next(t for t in range(1, u) if L[t])
    end = r
    while d["g"][end] == 0:
        end += 1
    top = L.copy()
    for t in range(r, end + 1):
        top[t] -= 1
    topdata = bridge_data(u, z, top)
    C = Fraction(topdata["rho"] - d["rho"], 4)
    least_retained = topdata["S"] - topdata["E"]
    B = d["S"] - least_retained
    require(C == c["first_edit_hull_C"] and B == c["first_edit_hull_B"], "hull")
    require(C <= m * d["D"] <= B == d["E"], "bounded hull admission")
    require(m == 3 and r == 2 and d["g"][r] == 0, "RR-R34 residue gate")
    require((m * d["D"] - (1 << (d["j"][u - 1] - 2)) * ((1 << 2) - 1)) % 3 == 0,
            "AR02.5 terminal digit")
    y = d["x"][0] + 4 * m
    require(child["word"] == c["child_word"], "candidate word")
    # Odd-denominator rational parity coding, not integer-state coding.
    value = y
    for bit in c["physical_prefix"]:
        actual = value.numerator * pow(value.denominator, -1, 2) % 2
        require(actual == int(bit), "actual rational head prefix")
        value = (3 * value + 1) / 2 if actual else value / 2
    require(value == 4 * y + 3, "physical head exit")
    require(4 * y == Fraction(*c["physical_tail_entrance"]), "tail entrance")
    require(value == Fraction(*c["physical_head_exit"]), "head exit data")
    require(v2(child["x"][0] - y) == 25, "prefix admission precision")
    require(m % (1 << 23) == 3 and m % 3 == 0 and h[-2] % 2 == 0,
            "nontrivial beta0 and beta1 labels")
    require(int(d["E"] // d["D"]) == 15, "carry fiber range")


def audit_finite_data() -> None:
    tree, flat = load("prefix_tree_45.json"), load("mechanical_prefix_45_flat.json")
    require(ENTRANCE == (-1568693 * pow(7153, -1, 1 << P)) % (1 << P),
            "reference entrance")
    require(0 < ENTRANCE < (1 << P), "entrance bounds")
    pref = parity_prefix(ENTRANCE, P)
    require(pref == (REF * 3)[:P], "reference prefix")
    require(all(65 * pref[:N].count("1") - 41 * N > 0 for N in range(1, P + 1)),
            "no omitted earlier rejection")
    require(tree["histogram"] == flat["histogram"], "independent histogram agreement")
    require(sum(tree["histogram"].values()) == COUNT, "coverage sum")
    require(tree["covered"] == flat["rejected"] == COUNT, "exhaustive coverage fields")
    require(tree["overflow"] == flat["overflow"] == tree["unresolved"] == flat["unresolved"] == 0,
            "no overflow or unresolved class")
    require(max(map(int, tree["histogram"])) == tree["max_depth"] == flat["max_depth"] == 482,
            "last first-failure depth")
    root = int(tree["max_depth_root"])
    require((root - ENTRANCE) % (1 << P) == 0 and root < (1 << 75), "witness in cylinder")
    require(first_failure(root) == (482, 304), "arbitrary-precision extremal witness")
    flat_root = ENTRANCE + flat["max_depth_index"] * (1 << P)
    require(first_failure(flat_root)[0] == 482, "independent extremal witness")
    rng = random.Random(20260922)
    for index in [0, COUNT - 1] + [rng.randrange(COUNT) for _ in range(1000)]:
        require(first_failure(ENTRANCE + index * (1 << P))[0] <= 482,
                "arbitrary-precision cylinder sample")
    for s in (65, 67):
        evidence = load(f"screen_s{s}.json")
        modulus = 1 << (s + 1)
        ref_entrance = (-1568693 * pow(7153, -1, modulus)) % modulus
        e = ref_entrance ^ (1 << s)
        n = 1 << (74 - s)
        hist = Counter(first_failure(e + i * modulus)[0] for i in range(n))
        require(dict(sorted(hist.items())) == {int(k): v for k, v in evidence["histogram"].items()},
                f"all exact first-departure roots at s={s}")
    require((19 * 28) // 12 - 1 == 43 and (19 * 29) // 12 == 45,
            "first-shift conversion")
    require((19 * 29) // 12 - (19 * 28) // 12 - 1 == 0,
            "r=29 cannot be first support")


def full_rerun() -> None:
    compiler = shutil.which("c++") or shutil.which("g++") or shutil.which("clang++")
    if compiler is None:
        raise RuntimeError("A GCC/Clang C++ compiler is required for --full")
    expected = load("prefix_tree_45.json")["histogram"]
    with tempfile.TemporaryDirectory(prefix="ar02-check-") as directory:
        work = Path(directory)
        programs = [("prefix_tree", ["45", str(ENTRANCE)]),
                    ("screen", ["44", str(ENTRANCE), str(COUNT), "10000"])]
        for name, arguments in programs:
            executable = work / name
            subprocess.run([compiler, "-O3", "-std=c++17", str(HERE / f"{name}.cpp"),
                            "-o", str(executable)], check=True)
            result = subprocess.run([str(executable), *arguments], check=True,
                                    text=True, capture_output=True)
            data = json.loads(result.stdout)
            require(data["histogram"] == expected, f"full {name} histogram")
            require(data["overflow"] == data["unresolved"] == 0, f"full {name} completeness")
            require(data.get("covered", data.get("rejected")) == COUNT, f"full {name} coverage")
            print(f"Full {name}: PASS; {COUNT:,} roots; maximum first failure 482")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--full", action="store_true", help="rerun both exhaustive C++ computations")
    args = parser.parse_args()
    audit_control()
    audit_finite_data()
    print("PASS: exact seam control, reference arithmetic, retained histogram agreement,")
    print("      all 640 thin-branch roots, and 1,002 sampled 45-bit-cylinder roots.")
    if args.full:
        full_rerun()
    else:
        print("The default audit does not rerun the exhaustive billion-root computations.")
        print("Use --full to reproduce both complete enumerations from source.")


if __name__ == "__main__":
    main()
