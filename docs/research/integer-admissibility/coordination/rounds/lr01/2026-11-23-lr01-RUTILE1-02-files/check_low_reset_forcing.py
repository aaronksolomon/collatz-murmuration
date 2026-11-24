"""One fixed same-ledger synthesis of existing escape and high-reset bounds.

No new packet population is generated. The 34-pair coverage is imported from
ZIRCON1; its arithmetic is independently recalculated on that supplied cover.
"""

from fractions import Fraction
from hashlib import sha256
import json
from math import log1p
from pathlib import Path

from check_connectors import A, exact, require, valuation_two


def unpack(value: dict) -> Fraction:
    return Fraction(int(value["numerator"]), int(value["denominator"]))


def main() -> None:
    directory = Path(__file__).parent
    high_path = directory / "high-reset-input.json"
    returns_path = directory / "escape-returns.json"
    high = json.loads(high_path.read_text(encoding="utf-8"))
    returns = json.loads(returns_path.read_text(encoding="utf-8"))
    T, H, M_A, M_B = 2**17, 2**20, 191069, 2256663
    H0 = Fraction(2 * H - 1, 3)
    theta = Fraction(3**306, 2**485)
    lower, upper = (3 + theta) / (4 * theta), (5 - theta) / (4 * theta)
    require(Fraction(high["constants"]["L"]) == lower, "peer lower endpoint mismatch")
    require(Fraction(high["constants"]["U"]) == upper, "peer upper endpoint mismatch")
    require(Fraction(high["constants"]["theta"]) == theta, "peer row mismatch")

    return_packets = []
    unique_returns = sorted({row["return_state"] for row in returns["groups"]})
    require(len(unique_returns) == 8, "fixed return input changed")
    for b in unique_returns:
        require(b % 2 == 1 and b < T, "return is not a low odd root")
        a = valuation_two(b + 1)
        q = (b + 1) // 2**a
        p = 2 * 3**(a - 1) * q - 1
        d = valuation_two(3**a * q - 1)
        w = (3**a * q - 1) // 2**d
        score = (1 + (1 - Fraction(2, 3)**a) / b) / A(T)**a
        require(p < H and p <= H0, "known return does not force low marked reset")
        return_packets.append({"root": b, "odd_length": a, "odd_part": q,
                               "reset_source": p, "extra_even_steps": d,
                               "destination": w, "signed_score": exact(score),
                               "positive_score": score > 1})

    require(len(high["cover"]) == 34, "only the preregistered cover may be used")
    by_valuation: dict[int, dict[int, Fraction]] = {}
    for row in high["cover"]:
        a, b, p, t, q = (row[key] for key in ("a", "b", "p", "t", "q"))
        require(t % 2 == 1 and b == 2**a * t - 1, "cover root formula")
        require(p == 2 * 3**(a - 1) * t - 1, "cover peak formula")
        require(0 < b < T and H0 < p < H and 1 <= a <= 11, "cover height domain")
        require(valuation_two(3 * p + 1) == q, "cover reset valuation")
        score = (1 + (1 - Fraction(2, 3)**a) / b) / A(T)**a
        require(score == Fraction(row["Q"]), "peer supplied score differs from formula")
        cohort = by_valuation.setdefault(q, {})
        cohort[p] = max(cohort.get(p, Fraction(1)), score)

    all_high_scores = Fraction(1)
    factors = []
    for supplied in high["valuation_factors"]:
        q = supplied["q"]
        product = Fraction(1)
        for score in by_valuation.get(q, {}).values():
            product *= score
        require(product == Fraction(supplied["P"]), "per-valuation product mismatch")
        all_high_scores *= product
        factors.append({"valuation": q, "capacity": exact(product),
                        "profitable_resets": sum(s > 1 for s in by_valuation.get(q, {}).values())})
    require(set(by_valuation) <= {v["q"] for v in high["valuation_factors"]},
            "a represented valuation was omitted")

    base = A(M_B)**87 * A(M_A)**73 * A(T)**146
    winner = max(returns["groups"], key=lambda row: unpack(row["old_exit_group_score"]))
    one_escape_score = unpack(winner["old_exit_group_score"])
    one_escape_envelope = base * one_escape_score
    combined = one_escape_envelope * all_high_scores
    gap = lower - combined
    result = {
        "population": "Existing nine escape groups, eight return roots, existing34 high-reset options",
        "input_sha256": {high_path.name: sha256(high_path.read_bytes()).hexdigest(),
                         returns_path.name: sha256(returns_path.read_bytes()).hexdigest()},
        "checker_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
        "peer_source_blob": high["source_blob"], "peer_work_blob": high["source_work_blob"],
        "return_packets": return_packets, "high_reset_factors": factors,
        "H0": exact(H0), "theta": exact(theta), "lower": exact(lower), "upper": exact(upper),
        "baseline": exact(base), "maximizing_escape_root": winner["root"],
        "maximizing_escape_exit": winner["high_exit"],
        "maximum_one_escape_score": exact(one_escape_score),
        "one_escape_envelope": exact(one_escape_envelope),
        "all_high_marked_score_capacity": exact(all_high_scores),
        "combined_all_high_upper": exact(combined),
        "exact_lower_minus_upper_gap": exact(gap),
        "all_high_marked_class_excluded": combined < lower,
        "display_log_one_escape_envelope": log1p(float(one_escape_envelope - 1)),
        "display_log_all_high_scores": log1p(float(all_high_scores - 1)),
        "display_log_combined_upper": log1p(float(combined - 1)),
        "display_log_lower": log1p(float(lower - 1)),
        "display_gap": float(gap),
        "scope": (
            "Conditional on the inherited carrier and complete high-reset coverage: absence of "
            "any marked reset <=H0 permits at most one profitable escape, hence the combined "
            "upper bound. A passing exclusion forces existence of a low marked reset, not a "
            "positive score at that reset, a rank location, or exclusion of the whole target. "
            "No post-y correction is charged and the forced return packet is identified, not "
            "duplicated, in the actual signed marked list."
        ),
    }
    with (directory / "low-reset-forcing.json").open("w", encoding="utf-8") as out:
        json.dump(result, out, indent=2)
        out.write("\n")
        out.flush()
    print(json.dumps({"all_high_marked_class_excluded": combined < lower,
                      "maximizing_escape_root": winner["root"],
                      "maximum_forced_return_peak": max(v["reset_source"] for v in return_packets),
                      "log_combined_upper": result["display_log_combined_upper"],
                      "log_lower": result["display_log_lower"], "gap": float(gap)}), flush=True)


if __name__ == "__main__":
    main()
