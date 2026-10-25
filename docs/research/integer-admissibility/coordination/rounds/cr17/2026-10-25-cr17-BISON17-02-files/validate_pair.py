"""One preregistered exact CR17 BISON17 two-hull pair; no search parameters."""

from __future__ import annotations

import hashlib
import json
import resource
import sys
import time
from fractions import Fraction
from pathlib import Path

ROW_N, ROW_U, HORIZON, PAST_DEPTH = 485, 306, 3, 1
DIRECTORY = Path(__file__).resolve().parent
COUNTERS = {"words": 0, "positions": 0, "native_edges": 0}


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def record(stage: str, **values: object) -> None:
    event = {"stage": stage, "counters": COUNTERS.copy(), **values}
    line = json.dumps(event, sort_keys=True)
    with (DIRECTORY / "progress.jsonl").open("a", encoding="utf-8") as stream:
        stream.write(line + "\n")
        stream.flush()
    print(line, flush=True)


def rational(value: Fraction) -> dict[str, int]:
    return {"numerator": value.numerator, "denominator": value.denominator}


def ceiling(value: Fraction) -> int:
    return -((-value.numerator) // value.denominator)


def step(value: int) -> int:
    COUNTERS["native_edges"] += 1
    require(COUNTERS["native_edges"] <= 32, "native-edge limit")
    return (3 * value + 1) // 2 if value % 2 else value // 2


def path(value: int, length: int) -> list[int]:
    values = [value]
    for _ in range(length):
        values.append(step(values[-1]))
    return values


def inverse_word(anchor: int) -> tuple[list[int], list[int]]:
    exponents: list[int] = []
    signed = [anchor]
    for _ in range(PAST_DEPTH):
        child = signed[-1]
        candidates = (2, 4) if child % 3 == 1 else (3, 5)
        for exponent in candidates:
            numerator = (1 << exponent) * child - 1
            require(numerator % 3 == 0, "inverse branch not integral")
            parent = numerator // 3
            if parent % 3:
                exponents.append(exponent)
                signed.append(parent)
                break
        else:
            raise ValueError("inverse digit choice unavailable")
    return exponents, signed


def extremizer(bits: list[int], exponents: list[int], latest: bool) -> list[int]:
    head = [index for index, bit in enumerate(bits) if bit]
    odd_count = len(head)
    total_tail = sum(exponents)
    positions = head.copy()
    for temporal in range(odd_count, ROW_U - PAST_DEPTH):
        if latest:
            position = min(
                ROW_N * temporal // ROW_U,
                ROW_N - ROW_U - total_tail + PAST_DEPTH + temporal,
            )
        else:
            position = HORIZON + temporal - odd_count
        positions.append(position)
    tail = [0] * PAST_DEPTH
    elapsed = 0
    for j, exponent in enumerate(exponents, 1):
        elapsed += exponent
        tail[PAST_DEPTH - j] = ROW_N - elapsed
    positions.extend(tail)
    require(len(positions) == ROW_U, "word odd count")
    require(positions[0] == 0 and positions[-1] < ROW_N, "word boundary")
    require(all(a < b for a, b in zip(positions, positions[1:])), "word order")
    require(all(p <= ROW_N * t // ROW_U for t, p in enumerate(positions)), "canonical word")
    observed = [int(index in set(positions)) for index in range(HORIZON)]
    require(observed == bits, "head source bits")
    COUNTERS["words"] += 1
    COUNTERS["positions"] += len(positions)
    return positions


def numerator(positions: list[int]) -> int:
    weight = 3 ** (ROW_U - 1)
    result = 0
    for position in positions:
        result += weight << position
        weight //= 3
    return result


def project(root: Fraction, exponents: list[int], bits: list[int]) -> list[Fraction]:
    ancestors = [root]
    for exponent in exponents:
        ancestors.append(((1 << exponent) * ancestors[-1] - 1) / 3)
    current = ancestors[-1]
    values = [current]
    for exponent in reversed(exponents):
        current = (3 * current + 1) / 2
        values.append(current)
        for _ in range(exponent - 1):
            current /= 2
            values.append(current)
    require(current == root, "projection did not reach root")
    for bit in bits:
        current = (3 * current + 1) / 2 if bit else current / 2
        values.append(current)
    return values


def main() -> None:
    started = time.monotonic()
    resource.setrlimit(resource.RLIMIT_AS, (512 * 1024**2, 512 * 1024**2))
    resource.setrlimit(resource.RLIMIT_CPU, (30, 30))
    record("start", python=sys.version.split()[0], row=[ROW_N, ROW_U], horizon=HORIZON, past=PAST_DEPTH)
    determinant = (1 << ROW_N) - 3**ROW_U
    require(determinant > 0, "D must be positive")
    require((1 << ROW_N) <= 2 * 3**ROW_U, "epsilon at most one")
    require(3 * ROW_U < 2 * ROW_N < 4 * ROW_U, "slope strip")
    require(2 * HORIZON < ROW_N, "proper failure horizon")
    require(HORIZON + PAST_DEPTH <= ROW_U, "head-tail odd capacity")
    require(HORIZON + 4 * PAST_DEPTH <= ROW_N - ROW_U, "head-tail zero capacity")
    require((1 << 84) < 3**53 and 53 * ROW_N - 84 * ROW_U == 1, "fixed lower bracket")
    fibers: dict[str, dict[str, object]] = {}
    for label, anchor, bits in (("minus", -5, [1, 1, 0]), ("plus", -1, [1, 1, 1])):
        exponents, signed = inverse_word(anchor)
        lower_positions = extremizer(bits, exponents, False)
        upper_positions = extremizer(bits, exponents, True)
        lower = Fraction(numerator(lower_positions), determinant)
        upper = Fraction(numerator(upper_positions), determinant)
        require(lower < upper, "nonempty sharp interval")
        fibers[label] = {"anchor": anchor, "bits": bits, "exponents": exponents, "signed_ancestors": signed,
                         "lower": lower, "upper": upper,
                         "lower_word_sha256": hashlib.sha256(json.dumps(lower_positions).encode()).hexdigest(),
                         "upper_word_sha256": hashlib.sha256(json.dumps(upper_positions).encode()).hexdigest()}
    mechanical_positions = [ROW_N * t // ROW_U for t in range(ROW_U)]
    mechanical = Fraction(numerator(mechanical_positions), determinant)
    COUNTERS["words"] += 1
    COUNTERS["positions"] += ROW_U
    record("fibers", words=COUNTERS["words"], root_cap_floor=mechanical.numerator // mechanical.denominator)
    lower_common = max(fibers["minus"]["lower"] + 5, fibers["plus"]["lower"] + 1)
    upper_common = min(fibers["minus"]["upper"] + 5, fibers["plus"]["upper"] + 1)
    dyadic = 1 << (2 * HORIZON + 1)
    ternary = 3 ** (PAST_DEPTH + 1)
    period = dyadic * ternary
    binary_residue = (((1 << HORIZON) + (1 << (2 * HORIZON))) * pow(3**HORIZON, -1, dyadic)) % dyadic
    residue = ternary * ((binary_residue * pow(ternary, -1, dyadic)) % dyadic)
    require(upper_common - lower_common > period, "WIDTH NULL: common interval not wider than period")
    translation = residue + period * (ceiling((upper_common - residue) / period) - 1)
    require(lower_common < translation < upper_common and translation >= 24, "chosen translation outside interval")
    m, c = translation - 5, translation - 1
    require(c - m == 4 and translation % ternary == 0 and translation % dyadic == binary_residue, "same-pair CRT")
    native_forward: dict[str, list[int]] = {}
    native_observed: dict[str, list[int]] = {}
    for label, root in (("minus", m), ("plus", c)):
        fiber = fibers[label]
        exponents = fiber["exponents"]
        bits = fiber["bits"]
        forward = path(root, HORIZON)
        native_forward[label] = forward
        require([x % 2 for x in forward[:-1]] == bits, "native forward source mismatch")
        oldest = root
        for exponent in exponents:
            require(((1 << exponent) * oldest - 1) % 3 == 0, "actual inverse not integral")
            oldest = ((1 << exponent) * oldest - 1) // 3
        past = path(oldest, sum(exponents))
        require(past[-1] == root, "native past failed to attach")
        observed = past[:-1] + forward
        native_observed[label] = observed
        require(all(x > 0 and x % 3 for x in observed), "positive three-unit observed domain")
        require(all(x > root for x in past[:-1] + forward[1:]), "strict observed minimum")
        actual_projection = project(Fraction(root), exponents, bits)
        require(actual_projection == [Fraction(x) for x in observed], "native projection agreement")
        lower, upper = fiber["lower"], fiber["upper"]
        weight = (root - lower) / (upper - lower)
        require(0 < weight < 1, "root outside sharp hull")
        lower_projection = project(lower, exponents, bits)
        upper_projection = project(upper, exponents, bits)
        require(all(v == (1 - weight) * a + weight * b for v, a, b in zip(actual_projection, lower_projection, upper_projection)), "joint affine hull")
        require(all(v < b for v, b in zip(actual_projection, upper_projection)), "original-window upper cap")
        fiber["convex_weight"] = weight
        fiber["relative_cap_deficit"] = (mechanical - root) / mechanical
    require(set(native_forward["minus"]).isdisjoint(native_forward["plus"]), "forward lists intersect")
    record("pair", m=m, c=c, period=period, translation=translation)
    extended_c = path(c, 2 * HORIZON)
    require([x % 2 for x in extended_c[:-1]] == [1] * HORIZON + [0] * HORIZON, "forced drop source word")
    require(extended_c[-1] < m and extended_c[-1] % 2 == 1, "descent below smaller root")
    failures: list[int] = []
    odd_count = 0
    for j, source in enumerate(extended_c[:-1], 1):
        odd_count += source % 2
        if j > ROW_N * odd_count // ROW_U:
            failures.append(j)
    require(failures and failures[0] == ROW_N * HORIZON // ROW_U + 1, "first canonical boundary")
    exact_height = max(max(values) for values in native_observed.values())
    exact_formula = max(native_forward["plus"][-1], *[(3 * native_observed[label][0] + 1) // 2 for label in ("minus", "plus")])
    require(exact_height == exact_formula and max(extended_c) <= exact_height, "physical height accounting")
    require(COUNTERS["words"] == 5 and COUNTERS["positions"] == 5 * ROW_U, "word limits")
    encoded_fibers = {label: {key: rational(value) if isinstance(value, Fraction) else value for key, value in fiber.items()} for label, fiber in fibers.items()}
    result = {"status": "PASS", "row": [ROW_N, ROW_U], "N": HORIZON, "K": PAST_DEPTH,
              "D": determinant, "mechanical_root": rational(mechanical), "fibers": encoded_fibers,
              "common_interval": [rational(lower_common), rational(upper_common)],
              "period": period, "residue": residue, "translation": translation, "m": m, "c": c,
              "observed_paths": native_observed, "forward_paths": native_forward, "extended_c": extended_c,
              "first_canonical_failure": failures[0], "exact_physical_height": exact_height,
              "counters": COUNTERS, "elapsed_seconds": time.monotonic() - started,
              "code_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    destination = DIRECTORY / "fixture.json"
    destination.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    require(destination.stat().st_size < 256 * 1024, "output budget")
    record("complete", status="PASS", m=m, c=c, first_failure=failures[0], descend_to=extended_c[-1], exact_height=exact_height, result_bytes=destination.stat().st_size, elapsed_seconds=time.monotonic() - started)


if __name__ == "__main__":
    try:
        main()
    except BaseException as error:
        record("failure", error_type=type(error).__name__, error=str(error))
        raise
