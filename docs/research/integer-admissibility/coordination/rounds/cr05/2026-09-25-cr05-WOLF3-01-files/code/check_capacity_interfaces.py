#!/usr/bin/env python3
"""Bounded exact WOLF3/01 audit; domains are preregistered in ../run.md."""
import hashlib
import itertools as it
import json
import math
import pathlib
import sys
import time

START = time.monotonic()
RESULTS = {}


def checkpoint(name, counts):
    RESULTS[name] = counts
    print(json.dumps({"checkpoint": name, **counts}, sort_keys=True),
          file=sys.stderr, flush=True)
    assert time.monotonic() - START < 30, "preregistered wall-time stop"


def compositions(q, upper):
    if q == 1:
        for e in range(1, upper + 1):
            yield (e,)
    else:
        for e in range(1, upper - q + 2):
            for tail in compositions(q - 1, upper - e):
                yield (e,) + tail


def cylinders():
    words = reps = exact_steps = 0
    by_length = {}
    for q in range(1, 6):
        count = 0
        for word in compositions(q, 12):
            count += 1
            total = c = 0
            for e in word:
                c = 3 * c + (1 << total)
                total += e
            modulus = 1 << (total + 1)
            residue = (((1 << total) - c)
                       * pow(3 ** q, -1, modulus)) % modulus
            assert residue > 0 and residue % 2 == 1
            for k in range(3):
                start = residue + k * modulus
                x = start
                for e in word:
                    numerator = 3 * x + 1
                    assert numerator % (1 << e) == 0
                    x = numerator >> e
                    assert x > 0 and x % 2 == 1
                    exact_steps += 1
                assert (x << total) == 3 ** q * start + c
                assert (3 ** q * start + c) % (1 << total) == 0
                reps += 1
            words += 1
        assert count == math.comb(12, q)
        by_length[str(q)] = count
    checkpoint("composition_cylinder", {
        "words": words, "representatives": reps,
        "exact_valuation_steps": exact_steps, "words_by_length": by_length})


def mechanical_and_heights():
    rows = increments = seams = equal_pairs = 0
    for u in range(2, 18):
        for z in range(1, u):
            n = u + z
            if math.gcd(u, z) != 1 or (1 << n) - 3 ** u <= 1:
                continue
            rows += 1
            for q in range(1, u):
                lo, hi = n * q // u, (n * q + u - 1) // u
                values = sorted({lo, hi})
                for t in range(u):
                    actual = (n * (t + q) // u) - (n * t // u)
                    assert lo <= actual <= hi
                    increments += 1
                    seams += int(t + q >= u)
                for ks, kt in it.product(values, repeat=2):
                    for hs, ht, es, et in it.product(range(4), repeat=4):
                        total_s, total_t = ks + hs - es, kt + ht - et
                        if total_s == total_t:
                            assert total_s >= lo + max(hs, ht) - max(es, et)
                            equal_pairs += 1
    checkpoint("mechanical_unequal_height", {
        "rows": rows, "increments": increments, "seam_crossings": seams,
        "equal_total_pairs": equal_pairs})


def histogram_translation():
    tests = profiles = 0
    for u in range(2, 6):
        for heights in it.product(range(3), repeat=u):
            profiles += 1
            tails = [sum(v > H for v in heights) for H in range(3)]
            for mask in range(1 << u):
                for q in range(1, u):
                    for h in range(3):
                        selected = [t for t in range(u)
                                    if (mask >> t) & 1 and heights[t] <= h]
                        for H in range(3):
                            bad = sum(heights[(t + q) % u] > H
                                      for t in selected)
                            assert bad <= tails[H]
                            tests += 1
    checkpoint("histogram_translation", {"profiles": profiles, "tests": tests})


def schedule_instances():
    for k in range(1, 6):
        for spacings in it.product(range(2, 8), repeat=k):
            yield spacings, (0,) * k
    # The all-zero cases have already been included.
    for k in range(1, 4):
        for spacings in it.product(range(2, 8), repeat=k):
            for bases in it.product(range(2), repeat=k):
                if any(bases):
                    yield spacings, bases


def shields():
    instances = tests = selected_windows = charges_total = 0
    for spacings, bases in schedule_instances():
        instances += 1
        k, u = len(spacings), sum(spacings)
        positions = [0]
        for e in spacings[:-1]:
            positions.append(positions[-1] + e)
        regular = [spacings[j] in (3, 4, 5)
                   and bases[j] == bases[(j + 1) % k] for j in range(k)]
        edge_is_good = [ok for e, ok in zip(spacings, regular)
                        for _ in range(e)]
        for q in range(1, min(12, u - 1) + 1):
            for h in range(max(bases) + 1):
                low = [j for j in range(k) if bases[j] <= h]
                surviving = sum(all(edge_is_good[(positions[i] + d) % u]
                                    for d in range(q)) for i in low)
                charges = [0] * k
                for i in low:
                    distance, j = 0, i
                    while distance < q:
                        if not regular[j]:
                            charges[j] += 1
                            assert bases[j] <= h
                            break
                        distance += spacings[j]
                        j = (j + 1) % k
                assert sum(charges) == len(low) - surviving
                cap = (q + 2) // 3
                exceptional = sum(not regular[j] and bases[j] <= h
                                  for j in range(k))
                assert all(c <= cap for c in charges)
                assert surviving >= len(low) - q * exceptional
                assert surviving >= len(low) - cap * exceptional
                tests += 1
                selected_windows += len(low)
                charges_total += sum(charges)
    checkpoint("exceptional_link_shields", {
        "instances": instances, "scale_cutoff_tests": tests,
        "selected_windows": selected_windows, "first_exception_charges": charges_total})


def main():
    cylinders()
    mechanical_and_heights()
    histogram_translation()
    shields()
    result = {
        "status": "passed_all_preregistered_finite_domains",
        "scope": "interface checks only; no R1 admission or independent semantic review",
        "python": sys.version.split()[0],
        "script_sha256": hashlib.sha256(pathlib.Path(__file__).read_bytes()).hexdigest(),
        "elapsed_seconds": round(time.monotonic() - START, 6),
        "results": RESULTS,
    }
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
