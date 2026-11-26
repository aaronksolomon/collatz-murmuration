"""Fixed evaluator regression fixtures and reviewed controls, with no search."""

import argparse
import json
from fractions import Fraction
from pathlib import Path

from evaluate import evaluate_request, evaluate_word, native_window


def fraction(data):
    return Fraction(int(data["numerator"]), int(data["denominator"]))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True, help="New owned control JSONL.")
    args = parser.parse_args()
    controls = [
        ("whole-power", {"word": "0101"}, [4, 2], "2", Fraction(0)),
        ("one-bit-repair", {"seed": "108", "length": 8}, [8, 5], "107", Fraction(64, 351)),
        ("same-row-contrast", {"seed": "41", "length": 62}, [62, 39], "40", None),
        ("onyx485", {"seed": "11750041759", "length": 485}, [485, 306], "11738036600", None),
        ("non-surviving-control", {"word": "10"}, [2, 1], "1", Fraction(0)),
    ]
    summary = []
    with args.output.open("x") as output:
        for label, spec, row, end, error in controls:
            request = {
                **spec,
                "expected_row": row,
                "provenance": {
                    "generator": "published-fixed-control",
                    "label": label,
                    "phase": "displayed original cut",
                    "reason": "reproduction",
                    "prior_coverage": "LR02 prior map",
                    "contrast": "control cohort",
                },
            }
            record = evaluate_request(request)
            value = record["least"]
            assert [value["n"], value["u"]] == row
            assert value["end"] == end
            if error is not None:
                assert fraction(value["root_relative_error"]) == error
            output.write(json.dumps(record, sort_keys=True) + "\n")
            summary.append({"control": label, "word_id": value["word_id"], "n": value["n"]})

    repeated = evaluate_word("0101", 1)
    assert repeated["start"] == "18" and repeated["end"] == "11"
    assert fraction(repeated["root_relative_error"]) == Fraction(8, 9)
    assert not evaluate_word("10")["survives_above_two"]
    assert not evaluate_word("1010")["source_distinct"]
    for n in (2, 4):
        value = evaluate_word("0" * (n - 1) + "1")
        assert value["full_native_join"]
    parent = evaluate_word("00110111")
    child = evaluate_word("01010111")
    k, a, n, u = 1, 0, 8, 5
    drho = -(2**k) * 3 ** (u - a - 1)
    assert int(child["rho"]) - int(parent["rho"]) == drho
    assert (int(child["least_positive_address"]) - int(parent["least_positive_address"])) % 2**n == (
        2**k * pow(3, -a - 1, 2**n)
    ) % 2**n
    observation = evaluate_request(
        {
            "seed": "18",
            "length": 4,
            "expected_row": [4, 2],
            "provenance": {
                "generator": "fixture",
                "phase": 0,
                "reason": "lift distinction",
                "prior_coverage": "MICA1/02 section 7",
                "contrast": "least=2",
            },
        }
    )
    assert observation["least"]["start"] == "2"
    assert observation["observed_or_lifted"]["start"] == "18"
    assert native_window(108, 3, 2) == ("10", 41)
    for invalid in (
        {"word": "0101", "lift": 0.0},
        {"word": "0101", "lift": False},
        {"word": "0101", "lift": -1},
        {"seed": 18.5, "length": 4},
        {"seed": True, "length": 4},
        {"seed": "18.0", "length": 4},
        {"seed": "18", "length": 4, "offset": 1.0},
        {"seed": "18", "length": 4, "lift": 0},
        {"word": "0101", "expected_row": [5, 2]},
    ):
        try:
            evaluate_request({**invalid, "provenance": observation["request"]["provenance"]})
        except ValueError:
            pass
        else:
            raise AssertionError("Inexact or inconsistent request accepted.")
    for word in ("", "2", "000", "111"):
        try:
            evaluate_word(word)
        except ValueError:
            pass
        else:
            raise AssertionError("Invalid word accepted.")
    # Known ONYX minimum and exact row-specialization constants.
    word, _ = native_window(11750041759, 0, 485)
    value = evaluate_word(word)
    assert value["minimum_observed"] == "445753855"
    assert value["minimum_observed_at"] == 439
    assert 2**474 < 2**485 - 3**306
    assert Fraction(2**179 * (3**306 - 2**306), 2**485 - 3**306) < 2**190
    print(
        json.dumps(
            {
                "status": "PASS",
                "controls": summary,
                "checks": [
                    "native replay",
                    "least/lift distinction",
                    "exact correction",
                    "adjacent swap",
                    "survival and repeats",
                    "fixed row cap",
                ],
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
