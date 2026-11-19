"""Fixed native second-valuation controls; see run.md for prior scope."""

from fractions import Fraction
import hashlib
import json
from pathlib import Path
import sys
import time


OUT = Path(__file__).resolve().parent
C = Fraction(3, 2)
CASES = [
    ("AGATE4_W1", 3846146139368441511935, 485, 306,
     3842216467152293957969, 134, "strict", None),
    ("ONYX4_W1", 455561934457019941162877714431, 485, 306,
     455096479164449038872094717496, 134, "strict", None),
    ("native_equality_43", 43, 6, 4, 56, 4, "equal", "110101"),
    ("native_three_evens_57", 57, 8, 5, 56, 5, "strict", "10110101"),
    ("native_nonfiring_11", 11, 4, 3, 20, 3, "nonfiring", "1101"),
]


def v3(value):
    assert value > 0
    power = 0
    while value % 3 == 0:
        value //= 3
        power += 1
    return power


def rational(value):
    return {"numerator": str(value.numerator),
            "denominator": str(value.denominator)}


def main():
    started = time.monotonic()
    transitions = 0
    applicable = 0
    equality = 0
    forced_three = 0
    summaries = []
    with (OUT / "second-valuation.jsonl").open("w", encoding="utf-8") as log:
        for label, x, n, u, expected_y, R, disposition, expected_word in CASES:
            row = {"label": label, "x": str(x), "n": n, "u": u, "R": R}
            try:
                states = [x]
                bits = []
                for _ in range(n):
                    z = states[-1]
                    bit = z % 2
                    bits.append(bit)
                    states.append((3 * z + 1) // 2 if bit else z // 2)
                    transitions += 1
                y = states[-1]
                word = "".join(map(str, bits))
                assert y == expected_y and sum(bits) == u
                assert min(states) > 2
                if expected_word is not None:
                    assert word == expected_word
                prefix_odds = u - R
                cut = 0
                seen = 0
                while seen < prefix_odds:
                    seen += bits[cut]
                    cut += 1
                tail = bits[cut:]
                assert sum(tail) == R
                b = Fraction(0)
                for bit in tail:
                    b = (3 * b + 1) / 2 if bit else b / 2
                assert b == y - Fraction(3**R, 2**len(tail)) * states[cut]
                Y = y + 1
                h = v3(Y)
                D1 = 2 ** (h + 1) * (Y // 3**h) - 1
                j = v3(D1)
                D2 = 2 ** (j + 1) * (D1 // 3**j) - 1
                k = v3(D2)
                last = len(tail)
                r = 0
                while last > 0 and tail[last - 1] == 1:
                    r += 1
                    last -= 1
                t = 0
                if last > 0:
                    last -= 1
                    while last > 0 and tail[last - 1] == 1:
                        t += 1
                        last -= 1
                first_odd = tail.index(1)
                evens_after_first_odd = tail[first_odd + 1:].count(0)
                fires = R > h + j
                row.update({"y": str(y), "word": word, "cut": cut,
                            "tail_length": len(tail), "tail_word": word[cut:],
                            "tail_entrance": str(states[cut]), "h": h, "j": j,
                            "k": k, "D1": str(D1), "D2": str(D2),
                            "last_odd_run": r, "penultimate_odd_run": t,
                            "evens_after_first_odd": evens_after_first_odd,
                            "offset": rational(b), "applicable": fires})
                if fires:
                    applicable += 1
                    assert evens_after_first_odd >= 2
                    assert r <= h and t <= (j if r == h else 0)
                    bound = C**R / 4 + C ** (h + j) / 4 + C**h / 2 - 1
                    assert b <= bound
                    M = min(states[i] for i, bit in enumerate(bits) if bit)
                    theta = Fraction(3**u, 2**n)
                    A = 1 + Fraction(1, 3 * M)
                    assert y <= theta * A**prefix_odds * x + bound
                    p = R - h - j
                    if p > k:
                        forced_three += 1
                        assert evens_after_first_odd >= 3 and b < bound
                    if disposition == "equal":
                        assert b == bound == Fraction(101, 64)
                        assert (h, j, k, p) == (1, 1, 2, 2)
                        assert x == 2**p * (D2 // 3**p) - 1
                        equality += 1
                    else:
                        assert disposition == "strict" and b < bound
                    row.update({"bound": rational(bound),
                                "gap": rational(bound - b), "p": p,
                                "exact_two_possible": p <= k,
                                "envelope_checked": True})
                else:
                    assert disposition == "nonfiring"
                if label in ("AGATE4_W1", "ONYX4_W1"):
                    assert Y < 2**101
                    assert h <= 63 and h + j <= 104 and h + j + k <= 130
                    assert abs(y - x) ** 10 < x**9
                row["status"] = "PASS"
                summaries.append({"label": label, "h": h, "j": j, "k": k,
                                  "applicable": fires,
                                  "evens_after_first_odd": evens_after_first_odd})
            except Exception as exc:
                row.update({"status": "FAIL", "error": repr(exc)})
                log.write(json.dumps(row, sort_keys=True) + "\n")
                log.flush()
                raise
            log.write(json.dumps(row, sort_keys=True) + "\n")
            log.flush()
            print(label, "PASS", flush=True)
    arithmetic = {"3^64>2^101": 3**64 > 2**101,
                  "3^105>2^165": 3**105 > 2**165,
                  "3^131>2^207": 3**131 > 2**207}
    assert all(arithmetic.values())
    elapsed = time.monotonic() - started
    assert elapsed < 20 and transitions <= 10000
    receipt = {"status": "PASS", "cases": len(CASES),
               "native_transitions": transitions, "applicable": applicable,
               "attained_equalities": equality, "forced_three_even_cases": forced_three,
               "arithmetic": arithmetic, "case_summaries": summaries,
               "elapsed_seconds": elapsed, "python": sys.version.split()[0],
               "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
               "scope": "five fixed controls; no source/word search or cutoff optimization"}
    (OUT / "second-valuation-summary.json").write_text(
        json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(receipt), flush=True)


if __name__ == "__main__":
    main()
