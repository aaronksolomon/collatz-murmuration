"""Independent residue-class reproduction of the fixed CHERT1/02 pair check.

This checker uses the 15 classes with a,d >= 1 and a+d <= 6.  It does not
scan odd roots and infer their packet types.  Its finite population, four
fixed placement checks and four conditional futures are preregistered in
run.md under 'Independent reproduction allowance'.
"""

from __future__ import annotations

import hashlib
import json
import math
import platform
import resource
import time
from pathlib import Path


ROOT_CAP = 1 << 17
PEAK_CAP = 1 << 20
DELTA_DENOMINATOR = 609961
DELTA_NUMERATOR = 782
MEMORY_LIMIT = 256 * 1024 * 1024
TIME_LIMIT = 20.0
PAIR_LIMIT = 1_500_000
COLLISION_LIMIT = 10_000
FIXED_ORDERED_PAIRS = (
    (19145, 92555),
    (92555, 19145),
    (19153, 92443),
    (92443, 19153),
)


def v2(number: int) -> int:
    if number <= 0:
        raise ValueError("v2 requires a positive integer")
    exponent = 0
    while number % 2 == 0:
        number //= 2
        exponent += 1
    return exponent


def ratio(numerator: int, denominator: int) -> dict[str, int]:
    common = math.gcd(numerator, denominator)
    return {"numerator": numerator // common, "denominator": denominator // common}


def packet(root: int) -> dict[str, int | str]:
    a = v2(root + 1)
    q = (root + 1) // (1 << a)
    top = 3**a * q - 1
    d = v2(top)
    return {
        "root": root,
        "a": a,
        "d": d,
        "length": a + d,
        "q": q,
        "peak": 2 * 3 ** (a - 1) * q - 1,
        "destination": top // (1 << d),
        "word": "1" * a + "0" * d,
    }


def main() -> None:
    resource.setrlimit(resource.RLIMIT_AS, (MEMORY_LIMIT, MEMORY_LIMIT))
    started = time.monotonic()
    output = Path(__file__).with_name("verify_pairs.json")
    evidence: dict[str, object] = {
        "status": "partial",
        "method": "15 exact (a,d) residue classes, not an odd-root type scan",
        "python": platform.python_version(),
        "limits": {"seconds": TIME_LIMIT, "address_space_bytes": MEMORY_LIMIT,
                   "pairs": PAIR_LIMIT, "collisions": COLLISION_LIMIT,
                   "native_steps": 960},
        "residue_classes": [],
        "collisions": [],
        "placement_checks": [],
        "futures": [],
    }

    def save() -> None:
        evidence["elapsed_seconds"] = time.monotonic() - started
        evidence["maximum_rss_kib"] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
        output.write_text(json.dumps(evidence, indent=2) + "\n", encoding="utf-8")

    def check_time() -> None:
        if time.monotonic() - started > TIME_LIMIT:
            raise TimeoutError("Preregistered independent 20-second ceiling reached")

    save()
    try:
        classes: list[dict[str, int]] = []
        collisions: list[dict[str, object]] = []
        seen: dict[tuple[int, int], tuple[int, int, int, int]] = {}
        extra_members: dict[tuple[int, int], list[tuple[int, int, int, int]]] = {}
        stream = hashlib.sha256()
        unordered_digest = 0
        pair_count = 0
        residue_root_count = 0
        allowed_root_count = 0

        for a in range(1, 6):
            power_three = 3**a
            constant = power_three - (1 << a)
            for d in range(1, 7 - a):
                length = a + d
                q_modulus = 1 << (d + 1)
                # Exact d is equivalent to 3^a q == 1+2^d (mod 2^(d+1)).
                q_residue = ((1 + (1 << d)) * pow(power_three, -1, q_modulus)) % q_modulus
                root_residue = (1 << a) * q_residue - 1
                stride = 1 << (length + 1)
                if not 0 < root_residue < stride or q_residue % 2 != 1:
                    raise ValueError("Invalid residue-class derivation")
                class_roots = class_allowed = class_pairs = 0
                for low in range(root_residue, ROOT_CAP, stride):
                    class_roots += 1
                    residue_root_count += 1
                    if low % 3 == 0:
                        continue
                    q = (low + 1) // (1 << a)
                    peak = 2 * 3 ** (a - 1) * q - 1
                    if peak >= PEAK_CAP:
                        continue
                    if v2(low + 1) != a or v2(power_three * q - 1) != d:
                        raise ValueError("Residue generator did not give its declared exact type")
                    class_allowed += 1
                    allowed_root_count += 1
                    multiples = (DELTA_NUMERATOR * low - 1) // (DELTA_DENOMINATOR * stride)
                    for multiple in range(1, multiples + 1):
                        delta = multiple * stride
                        high = low + delta
                        if high % 3 == 0:
                            continue
                        high_q = (high + 1) // (1 << a)
                        if v2(high + 1) != a or v2(power_three * high_q - 1) != d:
                            raise ValueError("Replacement does not have the same exact packet type")
                        pair_count += 1
                        class_pairs += 1
                        if pair_count > PAIR_LIMIT:
                            raise RuntimeError("Preregistered pair ceiling reached")
                        numerator = constant * delta
                        denominator = high * (power_three * low + constant)
                        common = math.gcd(numerator, denominator)
                        key = numerator // common, denominator // common
                        member = (a, d, low, high)
                        serial = f"{a},{d},{low},{high},{key[0]},{key[1]}\n".encode()
                        stream.update(serial)
                        unordered_digest = (unordered_digest + int.from_bytes(hashlib.sha256(serial).digest(), "big")) % (1 << 256)
                        previous = seen.get(key)
                        if previous is None:
                            seen[key] = member
                        else:
                            for prior in [previous, *extra_members.get(key, [])]:
                                disjoint = prior[3] < low or high < prior[2]
                                collisions.append({
                                    "loss": {"numerator": key[0], "denominator": key[1]},
                                    "closed_intervals_disjoint": disjoint,
                                    "replacements": [
                                        {"low": packet(prior[2]), "high": packet(prior[3])},
                                        {"low": packet(low), "high": packet(high)},
                                    ],
                                })
                                if len(collisions) > COLLISION_LIMIT:
                                    raise RuntimeError("Preregistered collision ceiling reached")
                            extra_members.setdefault(key, []).append(member)
                    if residue_root_count % 4096 == 0:
                        check_time()
                classes.append({"a": a, "d": d, "length": length,
                                "q_residue": q_residue, "q_modulus": q_modulus,
                                "root_residue": root_residue, "root_modulus": stride,
                                "generated_roots": class_roots,
                                "allowed_low_roots": class_allowed,
                                "replacement_pairs": class_pairs})
                evidence.update({"residue_classes": classes,
                                 "generated_low_roots": residue_root_count,
                                 "allowed_low_roots": allowed_root_count,
                                 "replacement_pairs": pair_count,
                                 "distinct_losses": len(seen),
                                 "collisions": collisions,
                                 "stream_sha256_a_d_low_high_order": stream.hexdigest(),
                                 "order_independent_sha256_sum_mod_2_to_256": f"{unordered_digest:064x}"})
                save()
                print(f"a={a}, d={d}, roots={class_allowed}, pairs={class_pairs}", flush=True)
                check_time()

        # This separate fixed test never adds seeds in response to new collisions.
        power_three_row = 3**306
        upper_num = 5 * 2**485 - power_three_row
        upper_den = 4 * power_three_row
        powers_two = [1 << n for n in range(241)]
        powers_three = [3**r for r in range(147)]
        placement: list[dict[str, object]] = []
        surviving_rows: dict[tuple[int, int], set[tuple[int, int]]] = {}
        coefficient_cases = 0
        for start, destination in FIXED_ORDERED_PAIRS:
            retained: list[dict[str, object]] = []
            for n in range(1, 241):
                numerator = powers_two[n] * destination
                for odd_count in range(1, min(n, 146) + 1):
                    coefficient_cases += 1
                    denominator = powers_three[odd_count] * start
                    if numerator >= denominator and numerator * upper_den <= denominator * upper_num:
                        retained.append({"steps": n, "odd_sources": odd_count,
                                         "coefficient_ratio": ratio(numerator, denominator)})
                        surviving_rows.setdefault((start, destination), set()).add((n, odd_count))
            placement.append({"start": start, "partner": destination, "retained": retained})
            evidence["placement_checks"] = placement
            evidence["coefficient_cases"] = coefficient_cases
            save()
            print(f"placement {start}->{destination}: {len(retained)} retained", flush=True)
            check_time()

        futures: list[dict[str, object]] = []
        native_steps = 0
        if surviving_rows:
            partners = dict(FIXED_ORDERED_PAIRS)
            for start in (19145, 19153, 92443, 92555):
                value = start
                states = [value]
                word: list[str] = []
                odd_count = 0
                hits: list[dict[str, object]] = []
                for step in range(1, 241):
                    bit = value % 2
                    word.append(str(bit))
                    odd_count += bit
                    value = (3 * value + 1) // 2 if bit else value // 2
                    states.append(value)
                    native_steps += 1
                    if native_steps > 960:
                        raise RuntimeError("Preregistered native-step ceiling reached")
                    if value == partners[start]:
                        hits.append({"steps": step, "odd_sources": odd_count,
                                     "passes_coefficient_gate": (step, odd_count) in surviving_rows.get((start, value), set())})
                    if value == 2:
                        break
                reached_two = value == 2
                futures.append({"start": start, "partner": partners[start],
                                "reached_first_two": reached_two,
                                "steps": len(word), "odd_sources": odd_count,
                                "partner_hits": hits, "word": "".join(word), "states": states})
                evidence["futures"] = futures
                evidence["native_steps"] = native_steps
                save()
                print(f"future {start}: steps={len(word)}, first2={reached_two}, partner_hits={len(hits)}", flush=True)
                if not reached_two:
                    raise RuntimeError("Fixed future did not reach two inside its existing 240-step premise")
                check_time()

        evidence["status"] = "completed"
        evidence["collision_count"] = len(collisions)
        evidence["disjoint_collision_count"] = sum(bool(c["closed_intervals_disjoint"]) for c in collisions)
        evidence["native_steps"] = native_steps
        save()
        print(f"completed: pairs={pair_count}, losses={len(seen)}, collisions={len(collisions)}, native_steps={native_steps}", flush=True)
    except BaseException as error:
        evidence["status"] = "failed_or_partial"
        evidence["failure"] = f"{type(error).__name__}: {error}"
        save()
        raise


if __name__ == "__main__":
    main()
