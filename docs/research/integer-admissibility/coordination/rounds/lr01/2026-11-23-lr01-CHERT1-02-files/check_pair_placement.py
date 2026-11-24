"""Place the unique arithmetic collision on its original count interface."""

from __future__ import annotations

import json
import platform
import time
from fractions import Fraction
from pathlib import Path


def main() -> None:
    started = time.monotonic()
    theta = Fraction(3**306, 2**485)
    upper = (5 - theta) / (4 * theta)
    pairs = ((19145, 92555), (92555, 19145), (19153, 92443), (92443, 19153))
    result: dict[str, object] = {"status": "partial", "python": platform.python_version(),
                               "coefficient_domain": "1<=N<=240, 1<=R<=min(N,146)",
                               "pairs": [], "futures": [], "native_steps": 0}
    output = Path(__file__).with_name("pair_placement.json")

    def save() -> None:
        result["elapsed_seconds"] = time.monotonic() - started
        output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")

    save()
    entries: list[dict[str, object]] = []
    any_candidate = False
    for source, target in pairs:
        candidates: list[dict[str, object]] = []
        for length in range(1, 241):
            for odd_count in range(1, min(length, 146) + 1):
                numerator = 2**length * target
                denominator = 3**odd_count * source
                if denominator <= numerator and numerator * upper.denominator <= denominator * upper.numerator:
                    candidates.append({"N": length, "R": odd_count,
                                       "correction": str(Fraction(numerator, denominator))})
        entries.append({"source": source, "target": target, "candidates": candidates})
        any_candidate |= bool(candidates)
        result["pairs"] = entries
        save()
        print(f"{source}->{target}: {len(candidates)} coefficient candidates", flush=True)
    if any_candidate:
        futures: list[dict[str, object]] = []
        steps = 0
        for source in (19145, 19153, 92443, 92555):
            states = [source]
            bits: list[str] = []
            odd_counts = [0]
            for _ in range(240):
                value = states[-1]
                if value == 2:
                    break
                odd = value % 2
                bits.append(str(odd))
                states.append((3 * value + 1) // 2 if odd else value // 2)
                odd_counts.append(odd_counts[-1] + odd)
                steps += 1
            matches = [{"target": entry["target"], "hits": [
                {"N": index, "R": odd_counts[index]} for index, value in enumerate(states)
                if value == entry["target"]]} for entry in entries if entry["source"] == source]
            futures.append({"source": source, "first_two_reached": states[-1] == 2,
                            "states": states, "word": "".join(bits), "odd_prefix_counts": odd_counts,
                            "partner_hits": matches})
            result["futures"], result["native_steps"] = futures, steps
            save()
            print(f"source={source}, steps={len(bits)}, reached_two={states[-1] == 2}", flush=True)
            if states[-1] != 2:
                raise ValueError("Inherited future premise failed within fixed cap")
    result["status"] = "completed"
    result["disposition"] = "coefficient_admission_failed" if not any_candidate else "conditional_native_futures_checked"
    save()
    print(f"status=completed, native_steps={result['native_steps']}", flush=True)


if __name__ == "__main__":
    main()
