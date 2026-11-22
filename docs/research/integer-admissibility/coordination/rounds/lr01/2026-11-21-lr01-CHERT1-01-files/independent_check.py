"""Independent exact validation of the fixed CHERT1 ascent certificate.

Reviewer: read-only prior_audit assistant, not a mathematical coauthor.
Explicitly authorized local output paths: independent_check.py/.json.
The fixed domain was preregistered in run.md. Check at most 65,536 odd
integers below T=2**17; only the eligible pure affine ascents are followed,
for at most 20 steps, stopping at the first odd value above H=2**20.
No general Collatz orbit, continuation above H, or parameter search is run.
The proof upper bound drops the visit-cost constraint; no dynamic program
or generator from the author implementation is imported.
"""
from fractions import Fraction
from pathlib import Path
import hashlib
import json
import math
import platform
import time


def require(condition: bool, reason: str) -> None:
    if not condition:
        raise ValueError(reason)


def encoded(value: Fraction) -> dict[str, int]:
    return {'numerator': value.numerator, 'denominator': value.denominator}


def main() -> None:
    began = time.monotonic()
    H, T, M_B = 2**20, 2**17, 2256663
    A_H = 1 + Fraction(1, 3*H)
    A_T = 1 + Fraction(1, 3*T)
    A_B = 1 + Fraction(1, 3*M_B)
    inspected = eligible = 0
    positive_options: list[dict] = []
    group_max: dict[int, tuple[Fraction, dict]] = {}
    for v in range(1, T, 2):
        inspected += 1
        if v % 3 == 0:
            continue
        binary_part = (v + 1) & -(v + 1)
        e = binary_part.bit_length() - 1
        q = (v + 1) // binary_part
        if 2 * 3**(e-1) * q - 1 <= H:
            continue
        eligible += 1
        # Shifted height makes the prescribed affine ascent multiplication
        # explicit, independently of the author's e/q progression generator.
        shifted, r = v + 1, 0
        while shifted - 1 < H:
            require(shifted % 4 == 0, 'A valuation change occurs before exit')
            shifted = 3 * (shifted // 2)
            r += 1
            require(r <= 20, 'Fixed ascent step ceiling exceeded')
        w = shifted - 1
        require(w % 2 == 1 and H < w < (3*H+1)//2, 'Invalid first odd exit')
        reward = Fraction(w, v) * Fraction(2, 3)**r
        score = reward * A_H / A_T**(r+1)
        option = {'start': v, 'exponent': e, 'odd_part': q, 'low_count': r,
                  'cost_with_exit': r+1, 'exit': w, 'reward': encoded(reward),
                  'score': encoded(score)}
        if score > 1:
            positive_options.append(option)
            previous = group_max.get(w)
            if previous is None or score > previous[0]:
                group_max[w] = (score, option)
        require(time.monotonic() - began < 10, 'Fixed validation time ceiling exceeded')
    require(inspected == 65536 and eligible == 325, 'Unexpected domain count')
    require(len(positive_options) == 15, 'Unexpected positive option count')
    require(len(group_max) == 9, 'Unexpected profitable exit count')
    representatives = [item[1] for _, item in sorted(group_max.items())]
    gain = math.prod((item[0] for item in group_max.values()), start=Fraction(1))
    upper = A_B**87 * A_T**219 * gain
    total_cost = sum(item['cost_with_exit'] for item in representatives)
    require(total_cost == 95, 'Unexpected representative total cost')
    theta = Fraction(3**306, 2**485)
    target = Fraction(3, 4) / theta + Fraction(1, 4)
    require(upper < target, 'Exact product comparison failed')
    rational_log_upper = (Fraction(87, 3*M_B) + Fraction(124, 3*T)
                          + Fraction(9, 3*H)
                          + sum((Fraction(1, item['start']) for item in representatives), start=Fraction(0)))
    require(rational_log_upper < Fraction(1, 1333), 'Simple rational logarithmic upper bound failed')
    require(theta < Fraction(999, 1000), 'Simple theta upper bound failed')
    # Independent fixed arithmetic check for the subsequently supplied mass
    # consumer. Its coverage is reviewed separately; this is not a new search.
    mass_margin = Fraction(47, 50) * (target - 1) / target - (upper - 1)
    require(mass_margin > 0, 'Six-percent logarithmic mass comparison failed')
    # Independently reviewed fixed refinement: with the inherited M_A/240
    # future bound and the actual minimum >3**6, the first160 odd sources
    # are >=M_A. This changes only73 fixed baseline factors, not any option.
    M_A = 191069
    A_A = 1 + Fraction(1, 3*M_A)
    refined_upper = upper * (A_A/A_T)**73
    refined_margin = Fraction(87, 100) * (target - 1) / target - (refined_upper - 1)
    require(refined_margin > 0, 'Thirteen-percent refined mass comparison failed')
    result = {
        'status': 'passed independent fixed validation', 'python': platform.python_version(),
        'reviewer': 'CHERT1 independent prior_audit assistant; noncoauthor',
        'input_constants': {'H': H, 'T': T, 'M_B': M_B, 'first_high_count': 87, 'remaining_count': 219},
        'method': 'Direct odd-start enumeration, explicit affine ascents, one independent maximum per exit; cost constraint discarded.',
        'odd_candidates_inspected': inspected, 'eligible_count': eligible,
        'positive_option_count': len(positive_options), 'profitable_group_count': len(group_max),
        'positive_options': positive_options, 'representatives': representatives,
        'representative_cost': total_cost, 'filler_count': 219-total_cost,
        'exact_product_upper': encoded(upper), 'exact_required_product': encoded(target),
        'product_upper_below_required': True,
        'simple_rational_log_upper': encoded(rational_log_upper),
        'simple_log_upper_below_1_over_1333': True, 'theta_below_999_over_1000': True,
        'upper_minus_one_below_47_over_50_times_target_relative_gap': True,
        'mass_comparison_positive_margin': encoded(mass_margin),
        'reviewed_assembly_sha256': '002e7168ff1956b16dd1c34e876d1a59abdee304ba4e31ec93a77dc69475f107',
        'fixed_refinement_premises': 'Inherited M_A=191069/240-step future bound and actual minimum >3**6; first160 sources >=M_A, first87 >=M_B.',
        'fixed_refinement_source_floors': {'M_B_slots': 87, 'M_A_slots': 73, 'T_slots': 51, 'H_slots': 9, 'ascent_low_slots': 86},
        'refined_exact_product_upper': encoded(refined_upper),
        'refined_upper_minus_one_below_87_over_100_times_target_relative_gap': True,
        'refined_mass_comparison_positive_margin': encoded(refined_margin),
        'approximate_refined_product_upper_log': math.log(float(refined_upper)),
        'approximate_product_upper_log': math.log(float(upper)),
        'approximate_required_product_log': math.log(float(target)),
        'approximate_simple_log_upper': float(rational_log_upper),
        'code_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'elapsed_seconds': time.monotonic()-began,
        'scope': 'Fixed symbolic relaxation certificate; no target attainment or canonical promotion.'
    }
    Path(__file__).with_suffix('.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({key: result[key] for key in [
        'status', 'odd_candidates_inspected', 'eligible_count', 'positive_option_count',
        'profitable_group_count', 'representative_cost', 'product_upper_below_required',
        'simple_log_upper_below_1_over_1333', 'theta_below_999_over_1000',
        'upper_minus_one_below_47_over_50_times_target_relative_gap',
        'refined_upper_minus_one_below_87_over_100_times_target_relative_gap',
        'approximate_refined_product_upper_log',
        'approximate_product_upper_log', 'approximate_required_product_log',
        'approximate_simple_log_upper', 'elapsed_seconds']}, indent=2))


if __name__ == '__main__':
    main()
