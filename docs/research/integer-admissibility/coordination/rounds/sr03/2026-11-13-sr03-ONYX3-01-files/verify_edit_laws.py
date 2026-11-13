#!/usr/bin/env python3
"""Exact, fixed-domain falsification of ONYX3/01; see run.md."""
from __future__ import annotations

import csv
import itertools
import json
from pathlib import Path
import signal
import sys
import time

ROOT = Path(__file__).resolve().parent
COUNTS = {"swap_lift_pairs": 0, "middle_pairs": 0,
          "prefix_pair_checks": 0, "merged_paths": 0,
          "family_paths": 0, "transport_lengths": 0}
CURRENT: dict = {}


def words(n: int):
    return ("".join(bits) for bits in itertools.product("01", repeat=n))


def affine(w: str) -> tuple[int, int]:
    u = rho = 0
    for j, bit in enumerate(w):
        if bit == "1":
            rho = 3 * rho + (1 << j)
            u += 1
    return u, rho


def entrance(w: str) -> int:
    u, rho = affine(w)
    modulus = 1 << len(w)
    residue = (-rho * pow(3 ** u, -1, modulus)) % modulus
    return residue or modulus


def orbit(x: int, w: str) -> list[int]:
    path = [x]
    assert x > 0
    for bit in w:
        assert x % 2 == int(bit), (x, bit, w, path)
        x = (3 * x + 1) // 2 if x % 2 else x // 2
        path.append(x)
    return path


def valuation(a: int, p: int) -> int:
    assert a != 0
    a = abs(a)
    e = 0
    while a % p == 0:
        a //= p
        e += 1
    return e


def distance(a: str, b: str) -> int:
    pa = [i for i, v in enumerate(a) if v == "1"]
    pb = [i for i, v in enumerate(b) if v == "1"]
    assert len(pa) == len(pb)
    return sum(abs(i - j) for i, j in zip(pa, pb))


def span(a: str, b: str) -> int:
    different = [i for i, (v, w) in enumerate(zip(a, b)) if v != w]
    return different[-1] - different[0] + 1


def paired(prefix: str, a: str, b: str, suffix: str):
    k, t = prefix.count("1"), a.count("1")
    delta = affine(a)[1] - affine(b)[1]
    assert delta % (3 ** (k + t)) == 0
    shift = (1 << len(prefix)) * (delta // (3 ** (k + t)))
    w, wp = prefix + a + suffix, prefix + b + suffix
    x = entrance(w)
    modulus = 1 << len(w)
    if x + shift <= 0:
        x += ((1 - x - shift + modulus - 1) // modulus) * modulus
    xp = x + shift
    path, pathp = orbit(x, w), orbit(xp, wp)
    assert path[-1] == pathp[-1]
    assert path[len(prefix) + len(a)] == pathp[len(prefix) + len(b)]
    return x, xp, path, pathp


def main() -> None:
    started = time.monotonic()
    with (ROOT / "checks.jsonl").open("w", encoding="utf-8") as events, \
         (ROOT / "witnesses.csv").open("w", newline="", encoding="utf-8") as witnesses:
        writer = csv.DictWriter(witnesses, fieldnames=[
            "kind", "prefix", "a", "b", "suffix", "distance", "span",
            "x", "xp", "path", "pathp"])
        writer.writeheader()
        witnesses.flush()

        def emit(kind: str, **kwargs):
            event = {"kind": kind, "counters": dict(COUNTS), **kwargs}
            line = json.dumps(event, sort_keys=True)
            events.write(line + "\n")
            events.flush()
            print(line, flush=True)

        def sample(kind: str, p: str, a: str, b: str, s: str, data):
            x, xp, path, pathp = data
            writer.writerow({"kind": kind, "prefix": p, "a": a, "b": b,
                             "suffix": s, "distance": distance(a, b),
                             "span": span(a, b), "x": x, "xp": xp,
                             "path": json.dumps(path), "pathp": json.dumps(pathp)})
            witnesses.flush()

        def interrupted(signum, _frame):
            emit("interrupted", signal=signum, current=CURRENT)
            raise SystemExit(128 + signum)

        signal.signal(signal.SIGTERM, interrupted)
        signal.signal(signal.SIGINT, interrupted)
        emit("start", python=sys.version, domain="run.md; fixed phases A/B/C")
        try:
            # A: every oriented adjacent edge, four independently selected lifts.
            for n in range(2, 11):
                modulus = 1 << n
                for w in words(n):
                    for j in range(n - 1):
                        if w[j:j + 2] != "01":
                            continue
                        wp = w[:j] + "10" + w[j + 2:]
                        k, v = w[:j].count("1"), w[j + 2:].count("1")
                        for lift, liftp in itertools.product((0, 1), repeat=2):
                            x = entrance(w) + lift * modulus
                            xp = entrance(wp) + liftp * modulus
                            CURRENT.update(phase="A", w=w, wp=wp, x=x, xp=xp)
                            y, yp = orbit(x, w)[-1], orbit(xp, wp)[-1]
                            dx, dy = xp - x, yp - y
                            assert dx % (1 << j) == 0 and dy % (3 ** v) == 0
                            d, q = dx // (1 << j), dy // (3 ** v)
                            assert 3 ** (k + 1) * d - (1 << (n - j)) * q == 1
                            assert valuation(dx, 2) == j and valuation(dy, 3) == v
                            assert d * q > 0
                            assert 3 ** (k + 1) * abs(dx) >= modulus - (1 << j)
                            assert modulus <= 3 ** (j + 1) * abs(dx) + abs(dx)
                            determinant = modulus - 3 ** w.count("1")
                            assert 3 ** (k + 1) * ((yp - xp) - (y - x)) == \
                                -determinant * q - (1 << j)
                            COUNTS["swap_lift_pairs"] += 1
                emit("swap_length_complete", n=n)

            # B: small equal-count middles; all short common prefixes/suffixes.
            prefixes = [w for j in range(4) for w in words(j)]
            suffixes = ("", "0", "1", "01", "10", "11")
            recorded = set()
            for m in range(1, 9):
                buckets: dict[int, list[str]] = {}
                for w in words(m):
                    buckets.setdefault(w.count("1"), []).append(w)
                for t, bucket in buckets.items():
                    for a, b in itertools.combinations(bucket, 2):
                        edit = distance(a, b)
                        if edit > 3:
                            continue
                        delta = affine(a)[1] - affine(b)[1]
                        assert delta != 0
                        COUNTS["middle_pairs"] += 1
                        for p in prefixes:
                            k = p.count("1")
                            CURRENT.update(phase="B", prefix=p, a=a, b=b)
                            COUNTS["prefix_pair_checks"] += 1
                            if edit <= 2:
                                assert valuation(delta, 3) <= t
                            if delta % (3 ** (k + t)):
                                continue
                            assert edit >= (2 if k == 0 else 3)
                            if edit == 3:
                                assert span(a, b) >= 3 ** k + 3
                            z = m - t
                            assert (2 ** z - 1) * (3 ** t - 2 ** t) >= 3 ** (k + t)
                            for s in suffixes:
                                data = paired(p, a, b, s)
                                COUNTS["merged_paths"] += 1
                                key = (k, m, edit)
                                if key not in recorded:
                                    sample("middle_class", p, a, b, s, data)
                                    recorded.add(key)
                emit("middle_length_complete", m=m)

            # C: fixed positive-control families, with no adaptive enlargement.
            for k in range(5):
                p = "1" * k
                r = 3 ** k
                m = r + 3
                a = "".join("1" if i in (0, r) else "0" for i in range(m))
                b = "".join("1" if i in (1, r + 2) else "0" for i in range(m))
                assert distance(a, b) == 3 and span(a, b) == 3 ** k + 3
                assert valuation(affine(b)[1] - affine(a)[1], 3) == k + 2
                for s in suffixes:
                    data = paired(p, a, b, s)
                    COUNTS["family_paths"] += 1
                    sample("sharp_three_swap", p, a, b, s, data)
                for r2 in range(1, 2 * 3 ** k + 1):
                    possible = (2 ** r2 - 1) % (3 ** (k + 1)) == 0
                    assert possible == (r2 == 2 * 3 ** k)
                    COUNTS["transport_lengths"] += 1
                    if possible:
                        a2, b2 = "0" * r2 + "1", "1" + "0" * r2
                        for s in suffixes:
                            data = paired(p, a2, b2, s)
                            COUNTS["family_paths"] += 1
                            sample("minimal_one_odd_transport", p, a2, b2, s, data)
                emit("symbolic_parameter_complete", k=k)
            assert orbit(4, "001") == [4, 2, 1, 2]
            assert orbit(5, "100") == [5, 8, 4, 2]
            assert orbit(51, "1100100") == [51, 77, 116, 58, 29, 44, 22, 11]
            assert orbit(49, "1010001") == [49, 74, 37, 56, 28, 14, 7, 11]
            emit("complete", elapsed_seconds=time.monotonic() - started,
                 witness_classes=len(recorded), result="all checks passed")
        except Exception as exc:
            emit("failed", current=CURRENT, error=repr(exc))
            raise


if __name__ == "__main__":
    main()
