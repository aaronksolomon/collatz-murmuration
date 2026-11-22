#!/usr/bin/env python3
"""Seven preregistered boundary checks; two fixed trajectories, no enumeration."""
from fractions import Fraction as Q
from pathlib import Path
import hashlib
import json
import platform

HERE = Path(__file__).resolve().parent
B, T = 2**20, 2**17
records = []
checkpoint = HERE / "boundary_checks.jsonl"

def serial(value):
    if isinstance(value, Q):
        return {"numerator": value.numerator, "denominator": value.denominator,
                "decimal_for_orientation": float(value)}
    if isinstance(value, dict):
        return {str(k): serial(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [serial(v) for v in value]
    return value

def check(name, condition, **evidence):
    row = serial({"name": name, "passed": bool(condition), **evidence})
    records.append(row)
    with checkpoint.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(row, sort_keys=True) + "\n")
        handle.flush()
    print(json.dumps({"check": name, "passed": bool(condition)}), flush=True)
    if not condition:
        raise AssertionError(name)

def step(x):
    return (3*x+1)//2 if x % 2 else x//2

def valuation(x):
    value, count = 3*x+1, 0
    while value % 2 == 0:
        value //= 2
        count += 1
    return count

def path_record(states, threshold):
    positions = [i for i, x in enumerate(states[:-1]) if x % 2]
    chronological = [states[i] for i in positions]
    ranked = sorted(chronological)
    rank = {x: i for i, x in enumerate(ranked)}
    sigma = {rank[x]: rank[y] for x, y in zip(chronological, chronological[1:])}
    low = [x for x in ranked if x <= threshold]
    breaks = []
    for j in range(len(low)-1):
        if j in sigma and j+1 in sigma and sigma[j+1] != sigma[j]+1:
            breaks.append({"lower_rank": j,
                           "direction": "up" if sigma[j+1] > sigma[j] else "down",
                           "image_rank_difference": sigma[j+1]-sigma[j]})
    roots = [x for p, x in zip(chronological, chronological[1:])
             if x <= threshold and (p > threshold or valuation(p) >= 2)]
    entries = [x for p, x in zip(chronological, chronological[1:])
               if p > threshold >= x]
    n, a = len(states)-1, len(chronological)
    theta = Q(3**a, 2**n)
    return {
        "all_states": states, "entrance": states[0], "endpoint": states[-1],
        "shortcut_steps": n, "odd_sources": a,
        "shortcut_word": "".join(str(x % 2) for x in states[:-1]),
        "chronological_odd_sources": chronological,
        "sorted_odd_sources": ranked, "rank_map": sigma,
        "low_sources": low, "low_valuations": [valuation(x) for x in low],
        "low_internal_breaks": breaks, "low_ascent_roots": roots,
        "external_low_entry_roots": entries,
        "minimum": min(states), "threshold": threshold,
        "first_and_last_odd_sources_high":
            chronological[0] > threshold and chronological[-1] > threshold,
        "row_alignment_delta": Q(abs(states[0]-states[-1]), states[0])/abs(1-theta),
    }

checkpoint.write_text("", encoding="utf-8")
middle = Q(17, 27000) + Q(102, B)
check("gap_free_middle_comparison", middle < Q(37, 50000) < Q(3, 4003),
      upper=middle, uniform_cap=Q(37, 50000), required_log_floor=Q(3, 4003))

source_path = HERE / "fixed_checks.json"
prior = json.loads(source_path.read_text(encoding="utf-8"))
saved = prior["witnesses"]["attached_24271"]["full_attached"]["all_states"]
assert len(saved) == 26
extended = saved + [step(saved[-1])]
control = path_record(extended, B)
u, w = 69119, 103679
gap_lower, gap_upper = (3*u+1)//2, (3*w+1)//2
extra_values = [x for x in control["low_sources"] if gap_lower < x < gap_upper]
control["additional_root_interval"] = {
    "lower_exclusive": gap_lower, "upper_exclusive": gap_upper,
    "actual_low_sources_inside": extra_values}
control["omitted_target_conditions"] = [
    "Row is 26/15, not 485/306.",
    "Long 160-odd arrival is omitted.",
    "Quarter alignment fails.",
    "Endpoint is below the target's inherited 2^21 floor.",
    "Inherited complete future is not recomputed."
]
check("repaired_26_15_control",
      all(y == step(x) for x, y in zip(extended, extended[1:]))
      and control["shortcut_steps"] == 26 and control["odd_sources"] == 15
      and control["endpoint"] == 1771469 and control["minimum"] == 24271
      and control["first_and_last_odd_sources_high"]
      and control["low_internal_breaks"] == [
          {"lower_rank": 5, "direction": "down", "image_rank_difference": -6},
          {"lower_rank": 6, "direction": "up", "image_rank_difference": 7}]
      and control["low_valuations"] == [1]*6+[3]+[1]*6
      and control["low_ascent_roots"] == [24271, 30719]
      and control["external_low_entry_roots"] == [24271]
      and extra_values == [] and control["row_alignment_delta"] > Q(1, 4),
      witness=control)

packet_states = [13007]
for _ in range(16):
    packet_states.append(step(packet_states[-1]))
packet = path_record(packet_states, B)
prefix = path_record(packet_states[:13], B)
packet["twelve_step_prefix"] = prefix
packet["omitted_target_conditions"] = [
    "Only the fixed two-packet comparison, not a high-ending carrier.",
    "Row of two packets is 12/8.",
    "The observed four-step continuation falls below the proposed minimum.",
    "No original high arrival or 485/306 alignment is supplied."
]
check("two_packets_and_minimum_failure",
      packet_states[6] == 16463 and packet_states[12] == 20837
      and packet_states[16] == 3907 < 13007
      and prefix["shortcut_word"] == "111100"*2
      and prefix["odd_sources"] == 8 and prefix["minimum"] == 13007
      and packet["shortcut_word"] == "111100"*2+"1000"
      and packet["odd_sources"] == 9,
      witness=packet)

check("two_copy_admission",
      (17*4815+65) % 2**13 == 0 and 4815 % 3 == 0
      and 13007 == 4815+8192 and 21199 == 4815+2*8192
      and 13007 % 3 != 0 and 21199 % 3 != 0,
      residue=4815, modulus=8192, excluded_first_positive_start=4815,
      first_two_three_unit_starts=[13007, 21199])
minimum_three = (6*2**19-65)//17
check("three_copy_minimum",
      (2**19) % 17 == 8 and (8*6) % 17 == 65 % 17
      and (6*2**19-65) % 17 == 0
      and minimum_three == 185039 > 96079,
      quotient_residue_mod_17=6, modulus=2**19,
      minimum_positive_start=minimum_three, inherited_minimum_cap=96079)

C2 = 1+Q(9425, 6561*13007)
AT = 1+Q(1, 3*T)
R2 = C2/AT**8
check("two_packet_score",
      C2 == Q(packet_states[12]*2**12, 13007*3**8)
      and C2-1 < Q(1, 9000)
      and Q(8, 3*T+1) > Q(1, 50000)
      and Q(1, 9000)-Q(1, 50000) == Q(41, 450000)
      and Q(41, 450000) < Q(13, 133300),
      total_correction=C2, discounted_score=R2,
      log_score_upper=Q(41, 450000),
      required_thirteen_percent_log_floor=Q(13, 133300))
check("stronger_prior_reset_count",
      Q(2, 21199) < Q(13, 133300),
      J=2, next_admissible_minimum=21199,
      count_weight=Q(2, 21199), required_count_weight=Q(13, 133300),
      already_rejected_lower_start=13007,
      rejection="Observed next odd state 3907 is below the proposed minimum.")
assert len(records) == 7
out = {
    "status": "passed", "named_checks": len(records), "python": platform.python_version(),
    "input_file": "fixed_checks.json",
    "input_sha256": hashlib.sha256(source_path.read_bytes()).hexdigest(),
    "scope": "fixed comparisons and explicitly named trajectories, no enumeration",
    "checks": records, "control_26_15": serial(control), "two_packet_control": serial(packet),
}
(HERE / "boundary_checks.json").write_text(
    json.dumps(out, indent=2, sort_keys=True) + "\n", encoding="utf-8")
print(json.dumps({"status": "passed", "named_checks": len(records)}), flush=True)

