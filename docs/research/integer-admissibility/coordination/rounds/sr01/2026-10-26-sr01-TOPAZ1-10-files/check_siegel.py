"""TOPAZ1 bounded finite identity check; NOT independent theorem verification.

Run in a fresh directory: python -I -S -u check_siegel.py
The experiment's fixed domain is preregistered in run.md.
"""
from __future__ import annotations

from fractions import Fraction as F
import hashlib
import json
from pathlib import Path
import signal
import time


def require(condition: bool, label: str) -> None:
    if not condition:
        raise AssertionError(label)


def chi(a: int) -> F:
    """Finite numen by the low-to-high one positions, not branch composition."""
    require(a >= 0, "finite address is nonnegative")
    total, k, b = F(0), 0, 0
    while a:
        if a & 1:
            total += F(3**k, 2**(b+1))
            k += 1
        a >>= 1
        b += 1
    return total


def affine(word: str) -> tuple[int, int]:
    """Chronological shortcut numerator and odd count."""
    c, s = 0, 0
    for j, bit in enumerate(word):
        require(bit in "01", "binary word")
        if bit == "1":
            c = 3*c + 2**j
            s += 1
    return c, s


def valuation3(x: F) -> int | None:
    if x == 0:
        return None
    a, b, v = abs(x.numerator), x.denominator, 0
    while a % 3 == 0:
        a //= 3
        v += 1
    while b % 3 == 0:
        b //= 3
        v -= 1
    return v


def cyl_f(n: int, a: int) -> F:
    return chi(a) - F(n * 3**a.bit_count(), 2**(n+2))


def main() -> None:
    started = time.monotonic()
    signal.alarm(10)
    counts = dict(cylinders=0, parent_additivity=0, finite_differences=0,
                  inverse_scalar_examples=0, finite_word_bit_updates=0,
                  generated_native_transitions=0, generated_inverse_trajectories=0)
    result: dict = {}
    controls = []
    for word, root in (("10", 1), ("01", 2)):
        c, s = affine(word)
        counts["finite_word_bit_updates"] += len(word)
        n, address = len(word), int(word, 2)
        require(chi(address) == F(c, 2**n), f"orientation {word}")
        value = chi(address) / (1-F(3**s, 2**n))
        require(value == root, f"periodic root {word}")
        controls.append(dict(word=word, width=n, finite_address=address,
                             periodic_address=str(F(address, 1-2**n)),
                             finite_numen=str(chi(address)), periodic_value=str(value)))
    wrong = chi(1)/(1-F(3,2))
    require(wrong == -1, "trimmed-width negative control")
    result["cycle_conventions"] = controls
    result["wrong_trimmed_width_value"] = str(wrong)

    head, m = "110110110101101101011", 941051
    heads = []
    for n in (20,21):
        word = head[:n]
        c, s = affine(word)
        counts["finite_word_bit_updates"] += n
        address = int(word, 2)
        require(chi(address) == F(c,2**n), f"SR orientation {n}")
        entrance = (-c*pow(3**s,-1,2**n)) % (2**n)
        endpoint = F(3**s*m+c,2**n)
        require(entrance == (941051 if n==20 else 1989627), f"SR entrance {n}")
        require(endpoint == (F(1430840) if n==20 else F(4292521,2)), f"SR endpoint {n}")
        if n == 21:
            require(c == 16739677 and s == 14, "known head numerator/count")
        heads.append(dict(length=n, word=word, address=address, numerator=c,
                          odd_count=s, least_entrance=entrance,
                          finite_numen=str(chi(address)), formal_endpoint=str(endpoint)))
    require(1430840 % 2 == 0 and 1430840//2 == 715420 < m, "known actual even successor")
    result["fixed_SR_control"] = dict(root=m, heads=heads, actual_step21=715420,
                                    new_trajectory=False)

    levels = {}
    for n in range(9):
        levels[n] = [cyl_f(n,a)/2**n for a in range(2**n)]
        for value in levels[n]:
            v = valuation3(value)
            require(v is None or v >= 0, "bounded cylinder mass")
            counts["cylinders"] += 1
    for n in range(8):
        for a, parent in enumerate(levels[n]):
            require(parent == levels[n+1][a]+levels[n+1][a+2**n], "two-child additivity")
            counts["parent_additivity"] += 1
    require(levels[0] == [F(0)], "total mass zero")
    for a in (0,1,2):
        s = a.bit_count()
        for n in range(a.bit_length()+1, a.bit_length()+7):
            require(cyl_f(n+1,a)-cyl_f(n,a) == F(3**s*(n-1),2**(n+3)),
                    "finite-address non-Cauchy difference")
            counts["finite_differences"] += 1
    result["measure_identity_checks"] = dict(levels=[0,8], total_mass="0",
                                             parent_levels=[0,7], exact_rationals=True,
                                             infinite_claim_proved_by_samples=False)

    selector = {1:2,2:3,4:2,5:3,7:4,8:5}
    residues = []
    for r,e0 in selector.items():
        for x in (r,r+9):
            e = 4 if x==1 else e0
            numerator = 2**e*x-1
            require(numerator % 3 == 0, "inverse integer")
            y = numerator//3
            require(y>x>0 and y%3 != 0, "strict increasing positive3-unit")
            require(3*y+1 == 2**e*x, "inverse block equation")
            residues.append(dict(x=x, residue_mod9=r, exponent=e, inverse_value=y))
            counts["inverse_scalar_examples"] += 1
    result["inverse_selector_scalar_checks"] = residues
    require(counts["cylinders"] == 511 and counts["parent_additivity"] == 255,
            "measure operation counts")
    require(counts["finite_word_bit_updates"] == 45 and counts["finite_differences"] == 18,
            "word/difference operation counts")
    require(counts["inverse_scalar_examples"] == 12, "selector operation count")
    result.update(status="PASS_FINITE_SIEGEL_IDENTITY_CHECKS", author="TOPAZ1",
                  independent_review=False, source_work_blob="8f15b5c831eb0e7bf80a6a6d43966ca9b1f99ab2",
                  counts=counts, elapsed_seconds=time.monotonic()-started,
                  source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                  scope="Only conventions, the existing fixed SR head, and finite identities; no verification by sampling of infinite claims.")
    raw = json.dumps(result, indent=2, sort_keys=True)+"\n"
    require(len(raw.encode()) < 100000, "output ceiling")
    with Path("finite-checks.json").open("x",encoding="utf-8") as out:
        out.write(raw)
    print(raw, end="", flush=True)
    signal.alarm(0)


if __name__ == "__main__":
    main()
