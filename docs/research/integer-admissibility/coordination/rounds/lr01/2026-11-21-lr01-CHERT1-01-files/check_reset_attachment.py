"""Fixed nine-destination reset attachments; no branching or orbit search."""

from __future__ import annotations

import hashlib
import json
import math
import platform
import time
from fractions import Fraction
from pathlib import Path


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def decode(value: dict[str, int]) -> Fraction:
    return Fraction(value["numerator"], value["denominator"])


def encode(value: Fraction) -> dict[str, int]:
    return {"numerator": value.numerator, "denominator": value.denominator}


def valuation_two(value: int) -> int:
    require(value > 0, "Valuation input must be positive")
    return (value & -value).bit_length() - 1


def factor(value: int) -> Fraction:
    return Fraction(3 * value + 1, 3 * value)


def execute_word(entrance: int, word: str) -> list[int]:
    states = [entrance]
    for bit in word:
        value = states[-1]
        require(value % 2 == int(bit), "Prescribed parity is not native")
        states.append((3 * value + 1) // 2 if bit == "1" else value // 2)
    return states


def main() -> None:
    started = time.monotonic()
    directory = Path(__file__).parent
    output = directory / "reset_attachment.json"
    input_path = directory / "independent_check.json"
    input_bytes = input_path.read_bytes()
    certificate = json.loads(input_bytes)
    h, truncation, floor_b, floor_a = 2**20, 2**17, 2256663, 191069
    baseline = factor(truncation)
    target = decode(certificate["exact_required_product"])
    capacity = decode(certificate["refined_exact_product_upper"])
    representatives = sorted(certificate["representatives"], key=lambda item: item["start"])
    expected = [8191, 20479, 24575, 26623, 29695, 32767, 33791, 35839, 41983]
    require([item["start"] for item in representatives] == expected, "Nine fixed destinations changed")
    require(len({item["exit"] for item in representatives}) == 9, "Good exit group duplicated")
    theta = Fraction(3**306, 2**485)
    require(target == (1 - (1 - theta) / 4) / theta, "Target mismatch")
    good_sources: dict[int, list[int]] = {}
    rebuilt = factor(floor_b) ** 87 * factor(floor_a) ** 73 * baseline**51 * factor(h) ** 9
    for item in representatives:
        word = "1" * item["low_count"]
        path = execute_word(item["start"], word)
        require(path[-1] == item["exit"] and path[-2] < h <= path[-1], "Fixed good exit mismatch")
        require(all(value % 2 == 1 for value in path), "Good packet lost odd state")
        good_sources[item["start"]] = path
        rebuilt *= math.prod((factor(value) for value in path[:-1]), start=Fraction(1))
    require(rebuilt == capacity, "Refined capacity reconstruction mismatch")
    require(2**9 * min(expected) > 3 * h + 1, "Larger reset exponents not excluded")
    source_sets = {key: set(values) for key, values in good_sources.items()}
    require(sum(map(len, source_sets.values())) == len(set().union(*source_sets.values())), "Fixed good packets overlap")
    candidates: list[dict] = []
    accepted: list[tuple[Fraction, dict]] = []
    result = {
        "status": "running",
        "python": platform.python_version(),
        "source_certificate_sha256": hashlib.sha256(input_bytes).hexdigest(),
        "domain": {"H": h, "T": truncation, "destinations": expected,
                   "reset_exponents": list(range(2, 9)), "maximum_pairs": 63,
                   "minimum_guard": "5*b > 3908", "reverse_step_limit": 20,
                   "remaining_T_filler_slots": 51, "time_limit_seconds": 10},
        "refined_capacity": encode(capacity),
        "required_capacity": encode(target),
        "required_reset_score": encode(target / capacity),
        "candidates": candidates,
        "omitted_conditions": [
            "The other eight high joins between selected good packets are not constructed.",
            "The first 87 M_B sources and next 73 M_A sources are factor floors, not a native arrival.",
            "The 485 shortcut steps, 306 odd sources, entrance bounds and quarter alignment are not attained.",
            "Only the displayed reset and its chosen good ascent are executed; no post-high-exit continuation is run.",
            "The high-exit correction factor in the capacity is an upper bound; the observed fragment ends at that exit.",
        ],
    }
    output.write_text(json.dumps(result, indent=2) + "\n")
    print("Checking 63 fixed reset candidates against the refined capacity", flush=True)
    for representative in representatives:
        destination = representative["start"]
        for exponent in range(2, 9):
            require(time.monotonic() - started < 9.5, "Fixed time ceiling approached")
            record: dict = {"destination": destination, "reset_exponent": exponent}
            candidates.append(record)
            numerator = 2**exponent * destination - 1
            if numerator % 3:
                record.update(status="rejected", reason="Nonintegral reset source")
                continue
            peak = numerator // 3
            record["reset_source"] = peak
            if peak <= 0 or peak % 2 != 1 or peak % 3 == 0 or peak >= h:
                record.update(status="rejected", reason="Reset source outside positive odd three-unit low domain")
                continue
            require(valuation_two(3 * peak + 1) == exponent, "Reset valuation mismatch")
            require(5 * peak > 3908, "Reset source below inherited floor")
            reverse_chain = [peak]
            stop_reason = ""
            for _ in range(20):
                reverse_numerator = 2 * reverse_chain[-1] - 1
                if reverse_numerator % 3:
                    stop_reason = "Nonintegral inverse valuation-one step"
                    break
                previous = reverse_numerator // 3
                if previous <= 0 or previous % 2 != 1 or previous % 3 == 0:
                    stop_reason = "Inverse step outside positive odd three-unit domain"
                    break
                if 5 * previous <= 3908:
                    stop_reason = "Inherited minimum guard"
                    break
                require(previous < reverse_chain[-1], "Inverse ascent did not decrease")
                reverse_chain.append(previous)
            require(bool(stop_reason), "Reverse step ceiling reached")
            record.update(reverse_chain=reverse_chain, reverse_stop_reason=stop_reason,
                          inverse_steps=len(reverse_chain) - 1)
            low_options = [value for value in reverse_chain if value < truncation]
            if not low_options:
                record.update(status="rejected", reason="No allowed start below T")
                continue
            entrance = low_options[-1]
            require(entrance == reverse_chain[-1], "Earliest admissible start was not selected")
            odd_sources = list(reversed(reverse_chain))
            ascent_count = len(odd_sources) - 1
            word = "1" * (ascent_count + 1) + "0" * (exponent - 1)
            path = execute_word(entrance, word)
            require(path[-1] == destination, "Native reset fragment missed its destination")
            require([value for value in path[:-1] if value % 2] == odd_sources, "Odd source inventory mismatch")
            require(len(set(path)) == len(path), "Reset fragment repeats a state")
            require(all(value < h for value in odd_sources), "Bad packet has a high odd source")
            require(all(5 * value > 3908 for value in path), "Fragment breaches inherited minimum floor")
            product = Fraction((entrance + 1) * (3 * peak + 1), 3 * entrance * (peak + 1))
            direct = math.prod((factor(value) for value in odd_sources), start=Fraction(1))
            require(product == direct, "Reset product formula failed")
            require(product == Fraction(2 ** len(word) * destination, 3 ** len(odd_sources) * entrance), "Reset affine product failed")
            score = product / baseline ** len(odd_sources)
            require(len(odd_sources) <= 51, "Reset source cost exceeds remaining T fillers")
            bad_sources = {value for value in odd_sources if value < truncation}
            for value in bad_sources:
                e = valuation_two(value + 1)
                q = (value + 1) // 2**e
                require(2 * 3 ** (e - 1) * q - 1 == peak < h, "Bad source eligibility failed")
            require(not set(odd_sources).intersection(set().union(*source_sets.values())), "Bad packet duplicates a good source")
            require([key for key, values in source_sets.items() if destination in values] == [destination], "Reset destination duplicated across good groups")
            joined_word = word + "1" * representative["low_count"]
            joined_path = execute_word(entrance, joined_word)
            require(joined_path[-1] == representative["exit"], "Attached good ascent missed its first exit")
            require(len(set(joined_path)) == len(joined_path), "Joined local fragment repeats a state")
            augmented = capacity * score
            record.update(
                status="accepted local attachment", entrance=entrance, ascent_count=ascent_count,
                odd_sources=odd_sources, bad_sources_below_T=sorted(bad_sources),
                excluded_destination=destination, parity_word=word, shortcut_states=path,
                odd_source_count=len(odd_sources), shortcut_step_count=len(word),
                reset_correction=encode(product), reset_score=encode(score),
                augmented_capacity=encode(augmented), restores_scalar_capacity=augmented >= target,
                approximate_reset_log_score=math.log(float(score)),
                approximate_augmented_capacity_log=math.log(float(augmented)),
                remaining_T_fillers=51 - len(odd_sources),
                attached_good_group={"start": destination, "exit": representative["exit"],
                                     "low_count": representative["low_count"]},
                joined_fragment={"entrance": entrance, "endpoint": joined_path[-1],
                                 "parity_word": joined_word, "shortcut_states": joined_path,
                                 "observed_shortcut_horizon": len(joined_word),
                                 "odd_source_count_before_exit": joined_word.count("1"),
                                 "minimum": min(joined_path),
                                 "includes_high_exit_as_source": False},
            )
            accepted.append((score, record))
        output.write_text(json.dumps(result, indent=2) + "\n")
    require(len(candidates) == 63, "Candidate domain incomplete")
    require(bool(accepted), "No native fixed attachment")
    best_score, best = max(accepted, key=lambda pair: pair[0])
    result.update(
        status="completed", candidate_count=len(candidates), accepted_count=len(accepted),
        restoring_count=sum(record["restores_scalar_capacity"] for _, record in accepted),
        strongest_attachment={"destination": best["destination"], "reset_exponent": best["reset_exponent"],
                              "entrance": best["entrance"], "reset_source": best["reset_source"],
                              "reset_score": encode(best_score),
                              "restores_scalar_capacity": best["restores_scalar_capacity"],
                              "candidate_index": candidates.index(best)},
        approximate_refined_capacity_log=math.log(float(capacity)),
        approximate_required_capacity_log=math.log(float(target)),
        approximate_required_reset_log_score=math.log(float(target / capacity)),
        elapsed_seconds=time.monotonic() - started,
        code_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        scope="Fixed scalar relaxation with one paid native reset-to-good attachment; no whole-target attainment or global joining.",
    )
    require(result["elapsed_seconds"] < 10, "Execution exceeded preregistered limit")
    output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({key: result[key] for key in ["status", "candidate_count", "accepted_count", "restoring_count", "strongest_attachment", "approximate_required_reset_log_score", "elapsed_seconds"]}), flush=True)


if __name__ == "__main__":
    main()
