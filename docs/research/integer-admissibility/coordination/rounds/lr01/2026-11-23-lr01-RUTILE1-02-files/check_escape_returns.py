"""Exact high-return comparison on CHERT1's existing nine profitable groups.

The checker verifies finite continuations and rational capacity arithmetic.
The owning work supplies the proof that common returns forbid co-occurrence.
It does not enumerate a basin or supply an original aligned trajectory.
"""

from fractions import Fraction
import json
from math import log1p
from pathlib import Path

from check_connectors import A, exact, require, word


def save(evidence: dict) -> None:
    with Path(__file__).with_name("escape-returns.json").open("w", encoding="utf-8") as out:
        json.dump(evidence, out, indent=2)
        out.write("\n")
        out.flush()


def main() -> None:
    T, H = 2**17, 2**20
    M_A, M_B = 191069, 2256663
    representatives = [(8191, 12), (20479, 10), (24575, 10), (26623, 10),
                       (29695, 9), (32767, 9), (33791, 9), (35839, 9), (41983, 8)]
    evidence = {
        "population": "Exactly CH1.18's nine existing profitable exit-group representatives",
        "source_blob": "d14940886645ec48505cdcd2fd88ea43220a3bc2",
        "threshold": T, "high_threshold": H,
        "per_root_step_limit": 240, "total_step_limit": 2160,
        "status": "registered fixed continuations in progress", "groups": [],
    }
    save(evidence)
    class_members: dict[str, list[dict]] = {}
    scores: dict[int, Fraction] = {}
    total_steps = 0

    for root, r in representatives:
        require(3**6 < root < T < M_A, "finite-future input domain")
        expected_exit = Fraction(3, 2)**r * (root + 1) - 1
        require(expected_exit.denominator == 1, "nonintegral inherited exit")
        states = [root]
        label = None
        for step in range(1, 241):
            v = states[-1]
            states.append((3 * v + 1) // 2 if v % 2 else v // 2)
            v = states[-1]
            if step <= r:
                require(v % 2 == 1, "inherited escape is not an odd ascent")
                if step < r:
                    require(v < H, "earlier high exit in inherited packet")
                else:
                    require(v == expected_exit and v > H, "exit mismatch")
            elif v == 2:
                label = "terminal:first2"
                break
            elif v % 2 == 1 and v < T:
                label = "odd:" + str(v)
                break
        require(label is not None, "no return or first2 inside imported240-step limit")
        require(all(v != 2 for v in states[:-1]), "unrecorded first2")
        require(len(states) == len(set(states)), "repeated state in fixed continuation")
        require(all(v >= T for v in states[r:-1] if v % 2), "missed earlier low odd return")
        run_c = 1 + (1 - Fraction(2, 3)**r) / root
        score = run_c * A(H) / A(T)**(r + 1)
        require(score > 1, "prior profitable maximum is not positive")
        exit_value = int(expected_exit)
        scores[exit_value] = score
        total_steps += len(states) - 1
        row = {
            "root": root, "ascent_odd_sources_below_H": r,
            "high_exit": exit_value, "exit_time": r,
            "first_low_return_class": label, "return_state": states[-1],
            "time_from_root": len(states) - 1,
            "odd_sources_from_root": sum(v % 2 for v in states[:-1]),
            "time_after_exit": len(states) - 1 - r,
            "odd_sources_after_exit": sum(v % 2 for v in states[r:-1]),
            "states": states, "word": word(states),
            "high_continuation_odd_states": [v for v in states[r:] if v % 2],
            "old_exit_group_score": exact(score),
        }
        evidence["groups"].append(row)
        class_members.setdefault(label, []).append(row)
        save(evidence)
        print(json.dumps({"root": root, "exit": exit_value, "return": label,
                          "steps": len(states) - 1}), flush=True)

    require(total_steps <= 2160, "total step limit exceeded")
    base = A(M_B)**87 * A(M_A)**73 * A(T)**146
    all_scores = Fraction(1)
    for score in scores.values():
        all_scores *= score
    class_product = Fraction(1)
    classes = []
    for label, members in sorted(class_members.items()):
        winner = max(members, key=lambda row: scores[row["high_exit"]])
        winning_score = scores[winner["high_exit"]]
        class_product *= winning_score
        classes.append({
            "return_class": label,
            "member_roots": [m["root"] for m in members],
            "member_exits": [m["high_exit"] for m in members],
            "maximizing_root": winner["root"],
            "maximizing_exit": winner["high_exit"],
            "maximum_score": exact(winning_score),
        })
    old_bound = base * all_scores
    new_bound = base * class_product
    theta = Fraction(3**306, 2**485)
    lower, upper = (3 + theta) / (4 * theta), (5 - theta) / (4 * theta)
    require(1 < new_bound < old_bound < lower < upper, "strict capacity comparisons failed")
    fixed_pair = [row for row in evidence["groups"] if row["high_exit"] in (1062881, 1417175)]
    require(len(fixed_pair) == 2 and len({r["first_low_return_class"] for r in fixed_pair}) == 1,
            "analytic prototype did not share its first low return")
    require(all(597871 in r["states"][r["exit_time"]:] for r in fixed_pair),
            "analytic prototype merger was not present")

    # log(P) >= log(C)-log(bound) > kappa*log(C), conditional on C>=lower.
    # The strict last inequality uses log(bound)<bound-1 and (lower-1)/lower<log(lower).
    kappa = 1 - (new_bound - 1) * lower / (lower - 1)
    require(0 < kappa < 1, "logarithmic fraction certificate outside unit interval")
    convenient_numerator = (1000 * kappa.numerator) // kappa.denominator
    convenient_fraction = Fraction(convenient_numerator, 1000)
    require((new_bound - 1) < (1 - convenient_fraction) * (lower - 1) / lower,
            "rounded-down rational mass certificate failed")
    evidence.update({
        "status": "all nine fixed continuations and rational comparisons complete",
        "total_native_steps": total_steps, "return_classes": classes,
        "old_envelope": exact(old_bound), "return_group_envelope": exact(new_bound),
        "strict_reduction_ratio": exact(old_bound / new_bound),
        "target_lower": exact(lower), "target_upper": exact(upper),
        "required_signed_packet_product": exact(lower / new_bound),
        "log_mass_fraction_exact_certificate": exact(kappa),
        "log_mass_fraction_convenient": exact(convenient_fraction),
        "display_log_old_envelope": log1p(float(old_bound - 1)),
        "display_log_return_group_envelope": log1p(float(new_bound - 1)),
        "display_log_target_lower": log1p(float(lower - 1)),
        "display_log_mass_fraction": float(kappa),
        "scope": (
            "One actual original path may use at most one profitable exit group per first-return class. "
            "This conclusion needs the analytic coverage proof in the work note. All signed marked "
            "packet scores and outside factors remain. The bound need not be attained; it does not "
            "exclude the target. No post-observation correction factor is charged."
        ),
    })
    save(evidence)
    print(json.dumps({"classes": len(classes), "maximizing_roots": [r["maximizing_root"] for r in classes],
                      "total_native_steps": total_steps,
                      "log_new_envelope": evidence["display_log_return_group_envelope"],
                      "mass_fraction": exact(convenient_fraction)}), flush=True)


if __name__ == "__main__":
    main()
