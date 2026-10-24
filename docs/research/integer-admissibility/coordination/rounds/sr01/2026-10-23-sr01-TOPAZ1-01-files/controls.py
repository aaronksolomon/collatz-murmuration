"""SR01 fixed rational controls; exact arithmetic, no word/trajectory census."""

from __future__ import annotations

import json
import time
from fractions import Fraction
from math import gcd, lcm
from pathlib import Path


N = 65
U = 41
Z = N - U
D = 2**N - 3**U
OUT = Path(__file__).resolve().parent
MAX_SECONDS = 30


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def pair(value: Fraction) -> list[int]:
    return [value.numerator, value.denominator]


def numerator(word: list[int]) -> int:
    value = 0
    for j, bit in enumerate(word):
        value = (3 if bit else 1) * value + bit * 2**j
    return value


def word_from_bridge(bridge: list[int]) -> list[int]:
    require(len(bridge) == U + 1, "bridge length")
    require(bridge[0] == bridge[-1] == 0, "bridge endpoints")
    require(min(bridge) >= 0, "negative bridge height")
    increments = [(t + 1) * Z // U - t * Z // U for t in range(U)]
    require(all(bridge[t + 1] <= bridge[t] + increments[t] for t in range(U)), "illegal bridge")
    positions = [N * t // U - bridge[t] for t in range(U)]
    require(positions[0] == 0, "missing odd root")
    require(all(a < b for a, b in zip(positions, positions[1:])), "overlapping positions")
    require(positions[-1] < N, "position outside row")
    word = [0] * N
    for j in positions:
        word[j] = 1
    return word


def controls() -> list[tuple[str, list[int], int | None]]:
    result: list[tuple[str, list[int], int | None]] = [("mechanical", [0] * (U + 1), None)]
    increments = [(t + 1) * Z // U - t * Z // U for t in range(U)]
    for t in range(1, U):
        if increments[t - 1] == 1:
            bridge = [0] * (U + 1)
            bridge[t] = 1
            result.append((f"singleton-{t:02d}", bridge, t))
    result.append(("grouped", [t * Z // U for t in range(U)] + [0], None))
    require(len(result) <= 42, "family ceiling")
    return result


def initial_odd_run(word: list[int]) -> int:
    return next((j for j, bit in enumerate(word) if not bit), len(word))


def exact_profile(name: str, bridge: list[int], carrier: list[int]) -> dict:
    word = word_from_bridge(bridge)
    require(sum(word) == U and len(word) == N, "row mismatch")
    positions = [j for j, bit in enumerate(word) if bit]
    rho = numerator(word)
    require(rho == sum(3 ** (U - 1 - t) * 2**j for t, j in enumerate(positions)), "affine formula mismatch")
    rhos = [numerator(word[j:] + word[:j]) for j in range(N)]
    for j, bit in enumerate(word):
        require(2 * rhos[(j + 1) % N] == (3 if bit else 1) * rhos[j] + bit * D, "rotation recurrence")
    profile = [Fraction(value, D) for value in rhos]
    require(min(profile) == profile[0], "minimum-root locking failed")
    require(profile.count(profile[0]) == 1 and len(set(profile)) == N, "distinctness failed")
    require(all(value > 0 for value in profile), "nonpositive profile")
    require(len({value.denominator for value in profile}) == 1, "denominator invariance")
    require(all(value.denominator % 2 == 1 and value.numerator % 2 == bit for value, bit in zip(profile, word)), "rational native parity")
    odd_values = sorted(profile[j] for j in positions)
    min_spacing = min(b - a for a, b in zip(odd_values, odd_values[1:]))
    product = Fraction(1)
    for value in odd_values:
        product *= 1 + 1 / (3 * value)
    require(product == Fraction(2**N, 3**U), "product identity")
    modulus_rho = 0
    ones = 0
    prefixes = []
    first_cap_failure = None
    first_carrier_failure = None
    for length, bit in enumerate(word, start=1):
        modulus_rho = (3 if bit else 1) * modulus_rho + bit * 2 ** (length - 1)
        ones += bit
        modulus = 2**length
        address0 = (-modulus_rho * pow(3**ones, -1, modulus)) % modulus
        address = address0 or modulus
        surviving = [x for x in carrier if x % modulus == address0]
        prefixes.append({"length": length, "ones": ones, "rho": modulus_rho, "address": address, "carrier": surviving})
        if first_cap_failure is None and address > 1152:
            first_cap_failure = length
        if first_carrier_failure is None and not surviving:
            first_carrier_failure = length
    exact_candidates = []
    for x in prefixes[-1]["carrier"]:
        states = [x]
        for _ in range(N):
            current = states[-1]
            states.append((3 * current + 1) // 2 if current % 2 else current // 2)
        require([v % 2 for v in states[:-1]] == word, "cylinder membership mismatch")
        exact_candidates.append({"start": x, "states": states, "return": states[-1] == x, "odd_count": sum(v % 2 for v in states[:-1]), "least_return": next((k for k in range(1, N + 1) if states[k] == x), None)})
    return {
        "name": name, "bridge": bridge, "word": "".join(map(str, word)),
        "positions": positions, "rho": rho, "rotation_numerators": rhos,
        "denominator": profile[0].denominator, "root": pair(profile[0]),
        "root_floor": profile[0].numerator // profile[0].denominator,
        "minimum_phase": 0, "maximum": pair(max(profile)),
        "odd_min_spacing": pair(min_spacing), "odd_spacing_at_least_two": min_spacing >= 2,
        "product_identity": True, "least_period": N, "initial_odd_run": initial_odd_run(word),
        "root_mod_12": (profile[0].numerator * pow(profile[0].denominator, -1, 12)) % 12,
        "prefixes": prefixes, "first_cap_failure": first_cap_failure,
        "first_carrier_failure": first_carrier_failure, "full_prefix_candidates": exact_candidates,
    }


def main() -> None:
    started = time.monotonic()
    carrier = [x for x in range(2, 1153) if x % 12 in (7, 11)]
    require(len(carrier) == 192, "carrier count")
    require(2**19 < 3**12 and 3**41 < 2**65, "Farey source inequalities")
    require(617 * 3**246 <= 576 * 2**390, "AOP minimum ceiling")
    require(D == 420491770248316829, "determinant arithmetic")
    records = []
    with (OUT / "controls.jsonl").open("w", encoding="utf-8") as evidence, (OUT / "controls.log").open("w", encoding="utf-8") as log:
        for name, bridge, singleton_t in controls():
            require(time.monotonic() - started <= MAX_SECONDS, "wall ceiling")
            record = exact_profile(name, bridge, carrier)
            if singleton_t is not None:
                mechanical = records[0]
                loss = 2 ** (N * singleton_t // U - 1) * 3 ** (U - 1 - singleton_t)
                require(record["rho"] == mechanical["rho"] - loss, "singleton unit loss")
                require(gcd(loss, D) == 1, "singleton loss not a unit")
                require(lcm(record["denominator"], mechanical["denominator"]) == D, "denominator complementarity")
                record["mechanical_numerator_loss"] = loss
            evidence.write(json.dumps(record, separators=(",", ":")) + "\n")
            evidence.flush()
            progress = {"completed": len(records) + 1, "name": name, "root_floor": record["root_floor"], "denominator": record["denominator"], "spacing_ge_2": record["odd_spacing_at_least_two"], "first_cap_failure": record["first_cap_failure"], "first_carrier_failure": record["first_carrier_failure"]}
            line = json.dumps(progress, separators=(",", ":"))
            print(line, flush=True)
            log.write(line + "\n")
            log.flush()
            records.append(record)
            require(not any(c["return"] for c in record["full_prefix_candidates"]), "unexpected actual integer return; records preserved")
    lower = Fraction(3**U - 2**U, D)
    upper = Fraction(records[0]["rho"], D)
    lower_ceiling = -(-lower.numerator // lower.denominator)
    upper_floor = upper.numerator // upper.denominator
    smaller_carrier = [x for x in carrier if lower <= x <= upper]
    summary = {
        "status": "complete", "n": N, "u": U, "z": Z, "D": D,
        "profiles": len(records), "singleton_profiles": len(records) - 2,
        "minimum_interval": {"lower": pair(lower), "upper": pair(upper), "integer_lower": lower_ceiling, "integer_upper": upper_floor},
        "original_carrier_count": len(carrier), "reduced_carrier_count": len(smaller_carrier), "reduced_carrier": smaller_carrier,
        "all_product_identities": all(r["product_identity"] for r in records),
        "spacing_ge_two_count": sum(r["odd_spacing_at_least_two"] for r in records),
        "denominators": sorted({r["denominator"] for r in records}),
        "full_prefix_survivors": sum(len(r["full_prefix_candidates"]) for r in records),
        "controls": [{k: r[k] for k in ("name", "rho", "root", "root_floor", "denominator", "odd_min_spacing", "odd_spacing_at_least_two", "initial_odd_run", "first_cap_failure", "first_carrier_failure")} for r in records],
    }
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    require(sum(p.stat().st_size for p in (OUT / "controls.jsonl", OUT / "controls.log", OUT / "summary.json")) <= 2_000_000, "output ceiling")
    print(json.dumps({"status": "complete", "profiles": len(records), "reduced_carrier": len(smaller_carrier), "minimum_integer_interval": [lower_ceiling, upper_floor]}), flush=True)


if __name__ == "__main__":
    main()
