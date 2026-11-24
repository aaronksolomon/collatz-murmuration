"""Exact bounded calibration of CHERT1/03, preregistered in run.md."""

from __future__ import annotations

from fractions import Fraction
import hashlib
import json
from pathlib import Path
import resource
import sys
import time

resource.setrlimit(resource.RLIMIT_AS, (256 * 1024**2, 256 * 1024**2))
START = time.monotonic()
OUT = Path(__file__).with_name("one_bit.json")
COUNTS = dict(repairs=0, phases=0, entrances=0, steps=0,
              coalescent=0, local_bound_below_one=0, quarter_aligned=0)
LIMITS = dict(repairs=1000, phases=20000, entrances=40000, steps=1000000)
RESULT: dict = {"status": "running", "counts": COUNTS, "by_k": [],
                "controls": [], "smallest_gap": None}
DIGEST = hashlib.sha256()


def guard() -> None:
    if time.monotonic() - START > 19:
        raise RuntimeError("preregistered wall-time ceiling")
    for key, ceiling in LIMITS.items():
        if COUNTS[key] > ceiling:
            raise RuntimeError(f"preregistered {key} ceiling")


def pair(q: Fraction) -> list[int]:
    return [q.numerator, q.denominator]


def save() -> None:
    RESULT["elapsed_seconds"] = time.monotonic() - START
    RESULT["maximum_rss_kib"] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    RESULT["stream_sha256"] = DIGEST.hexdigest()
    OUT.write_text(json.dumps(RESULT, indent=2) + "\n")


def affine(word: str) -> tuple[int, int, int]:
    p, rho = 1, 0
    for i, letter in enumerate(word):
        bit = int(letter)
        rho = (3 if bit else 1) * rho + bit * 2**i
        p *= 3 if bit else 1
    return 2**len(word), p, rho


def trace(word: str, x: int) -> list[int]:
    states = [x]
    for bit in word:
        v = states[-1]
        assert v > 0 and v % 2 == int(bit), (word, x, len(states) - 1)
        states.append((3 * v + 1) // 2 if v % 2 else v // 2)
        COUNTS["steps"] += 1
    return states


def primitive(word: str) -> bool:
    return all(len(word) % d or word != word[:d] * (len(word) // d)
               for d in range(1, len(word)))


def v2(value: int) -> int:
    value = abs(value)
    assert value
    return (value & -value).bit_length() - 1


def record(word: str, x: int, label: str = "") -> dict:
    n2, p, rho = affine(word)
    states = trace(word, x)
    assert p < n2 and n2 * states[-1] == p * x + rho
    root = Fraction(rho, n2 - p)
    return dict(label=label, word=word, x=x, y=states[-1], states=states,
                n=len(word), u=word.count("1"), theta=pair(Fraction(p, n2)),
                root=pair(root), gap=pair(abs(1 - root / x)),
                above_two=min(states) > 2, distinct=len(set(states)) == len(states))


def main() -> None:
    for k in range(2, 10):
        before = COUNTS.copy()
        for mask in range(2**k):
            uword = format(mask, f"0{k}b")
            a = uword.count("1")
            pfull, nfull = 3**(2 * a + 1), 2**(2 * k)
            if not (nfull < 3 * pfull and pfull < nfull):
                continue
            for j in range(k):
                if uword[j] != "0":
                    continue
                vword = uword[:j] + "1" + uword[j + 1:]
                word = uword + vword
                COUNTS["repairs"] += 1
                assert primitive(word)
                for phase in range(2 * k):
                    rot = word[phase:] + word[:phase]
                    first, second = rot[:k], rot[k:]
                    changes = [t for t in range(k) if first[t] != second[t]]
                    assert len(changes) == 1
                    edit = changes[0]
                    tail_odds = first[edit + 1:].count("1")
                    assert tail_odds == second[edit + 1:].count("1")
                    assert edit + tail_odds >= a
                    mod, p, rho = affine(rot)
                    assert p == pfull and mod == nfull
                    root = Fraction(rho, mod - p)
                    theta = Fraction(p, mod)
                    gap_factor = 1 - theta
                    mu = Fraction(3**second.count("1"), 2**k)
                    min_mu = min(Fraction(1), mu)
                    lower_height = max(2**edit, 3**tail_odds)
                    address = (-rho * pow(p, -1, mod)) % mod or mod
                    COUNTS["phases"] += 1
                    for lift in (0, 1):
                        x = address + mod * lift
                        states = trace(rot, x)
                        z, y = states[k], states[-1]
                        COUNTS["entrances"] += 1
                        assert mod * y == p * x + rho
                        assert z != x and v2(z - x) == edit
                        assert (y - z) % (3**tail_odds) == 0
                        assert Fraction(y) == theta * x + gap_factor * root
                        maximum = max(Fraction(x), root)
                        assert maximum >= min_mu * max(x, z, y)
                        if y == z:
                            COUNTS["coalescent"] += 1
                            assert first[edit] == "1" and second[edit] == "0"
                            assert y > 3 * x
                            assert abs(1 - root / x) > 2 / gap_factor
                        else:
                            assert max(x, z, y) >= lower_height
                            bound = root / (min_mu * lower_height)
                            uniform = Fraction(9, 2) * Fraction(3, 2)**a
                            uniform /= gap_factor * lower_height
                            assert root / maximum < uniform
                            if bound < 1:
                                COUNTS["local_bound_below_one"] += 1
                                assert root / x <= bound
                        delta = abs(1 - root / x)
                        if delta <= Fraction(1, 4):
                            COUNTS["quarter_aligned"] += 1
                        old = RESULT["smallest_gap"]
                        if old is None or delta < Fraction(*old["gap"]):
                            RESULT["smallest_gap"] = dict(
                                word=rot, x=x, y=y, states=states, phase=phase,
                                n=2*k, u=2*a+1, root=pair(root), gap=pair(delta))
                        DIGEST.update(f"{rot},{x},{y},{edit},{tail_odds}\n".encode())
                    guard()
        difference = {key: COUNTS[key] - before[key] for key in COUNTS}
        RESULT["by_k"].append(dict(k=k, **difference))
        save()
        print(json.dumps(dict(k=k, counts=COUNTS, elapsed=time.monotonic()-START)),
              flush=True)

    controls = [
        ("00110111", 108, "reviewed one-bit aligned repair"),
        ("00110011", 76, "unmodified square"),
        ("10111110101101110111101001110110111111001111000101010001001110",
         41, "reviewed containing-word control"),
    ]
    controls.extend(("00" + "01" * (2 * r - 1), 8,
                     f"periodic detuning-sector control r={r}") for r in (2, 3, 5))
    for word, x, label in controls:
        result = record(word, x, label)
        if len(word) % 2 == 0:
            half = len(word) // 2
            result["half_hamming"] = sum(a != b for a, b in
                                          zip(word[:half], word[half:]))
        RESULT["controls"].append(result)
        guard()
    assert RESULT["controls"][0]["y"] == 107
    assert RESULT["controls"][1]["y"] == 26
    assert RESULT["controls"][2]["y"] == 40
    RESULT["python"] = sys.version.split()[0]
    RESULT["status"] = "complete"
    save()
    print(json.dumps({"status": "complete", "counts": COUNTS,
                      "elapsed": RESULT["elapsed_seconds"],
                      "rss_kib": RESULT["maximum_rss_kib"]}), flush=True)


if __name__ == "__main__":
    try:
        main()
    except BaseException as exc:
        RESULT["status"] = "partial-failed"
        RESULT["failure"] = f"{type(exc).__name__}: {exc}"
        save()
        raise
