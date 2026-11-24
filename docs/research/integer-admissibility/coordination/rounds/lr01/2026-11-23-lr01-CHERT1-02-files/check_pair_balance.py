"""Preregistered exact correction-ratio collisions; no orbit search."""

from __future__ import annotations

import hashlib
import json
import math
import platform
import resource
import time
from collections import Counter
from pathlib import Path


def valuation_two(value: int) -> int:
    return (value & -value).bit_length() - 1


def packet(root: int) -> dict[str, int]:
    a = valuation_two(root + 1)
    q = (root + 1) // 2**a
    d = valuation_two(3**a * q - 1)
    return {"root": root, "a": a, "q": q, "d": d,
            "peak": 2 * 3 ** (a - 1) * q - 1,
            "end": (3**a * q - 1) // 2**d}


def main() -> None:
    started = time.monotonic()
    output = Path(__file__).with_name("pair_balance.json")
    seen: dict[tuple[int, int], list[tuple[int, int, int, int]]] = {}
    collisions: list[dict[str, object]] = []
    counts: Counter[str] = Counter()
    digest = hashlib.sha256()
    tested_roots = 0
    candidates = 0
    status = "partial"

    def checkpoint() -> None:
        record = {"status": status, "python": platform.python_version(),
                  "odd_roots_inspected": tested_roots, "replacement_pairs": candidates,
                  "distinct_losses": len(seen), "per_a_d": dict(sorted(counts.items())),
                  "candidate_stream_sha256": digest.hexdigest(),
                  "collision_pair_count": len(collisions),
                  "disjoint_collision_pair_count": sum(bool(x["disjoint_intervals"]) for x in collisions),
                  "collisions": collisions, "elapsed_seconds": time.monotonic() - started,
                  "maximum_rss_kib": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}
        output.write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")

    checkpoint()
    for low in range(1, 2**17, 2):
        tested_roots += 1
        if low % 3:
            lower = packet(low)
            a, d = lower["a"], lower["d"]
            length = a + d
            if lower["peak"] < 2**20 and length <= 6:
                step = 2 ** (length + 1)
                largest_k = (782 * low - 1) // (781**2 * step)
                for k in range(1, largest_k + 1):
                    delta = step * k
                    high = low + delta
                    if high % 3 == 0:
                        continue
                    higher = packet(high)
                    if (higher["a"], higher["d"]) != (a, d):
                        checkpoint()
                        raise ValueError("Same native packet admission failed")
                    numerator = (3**a - 2**a) * delta
                    denominator = high * (3**a * low + 3**a - 2**a)
                    common = math.gcd(numerator, denominator)
                    key = (numerator // common, denominator // common)
                    witness = (low, high, a, d)
                    for old in seen.get(key, []):
                        disjoint = old[1] < low or high < old[0]
                        collisions.append({"loss_numerator": key[0], "loss_denominator": key[1],
                                           "first": {"low": packet(old[0]), "high": packet(old[1])},
                                           "second": {"low": lower, "high": higher},
                                           "disjoint_intervals": disjoint})
                    seen.setdefault(key, []).append(witness)
                    candidates += 1
                    counts[f"{a},{d}"] += 1
                    digest.update(f"{low},{high},{a},{d},{key[0]},{key[1]}\n".encode())
                    if candidates > 1500000 or len(collisions) > 10000:
                        checkpoint()
                        raise RuntimeError("Preregistered candidate/collision ceiling reached")
        if tested_roots % 4096 == 0:
            checkpoint()
            print(f"roots={tested_roots}, pairs={candidates}, collisions={len(collisions)}", flush=True)
            if time.monotonic() - started > 20:
                raise TimeoutError("Preregistered twenty-second ceiling reached")
            if resource.getrusage(resource.RUSAGE_SELF).ru_maxrss > 256 * 1024:
                raise MemoryError("Preregistered 256MiB ceiling reached")
    status = "completed"
    checkpoint()
    print(f"status={status}, pairs={candidates}, collisions={len(collisions)}", flush=True)


if __name__ == "__main__":
    main()
