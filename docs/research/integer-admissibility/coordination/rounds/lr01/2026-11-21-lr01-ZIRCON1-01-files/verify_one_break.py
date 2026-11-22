#!/usr/bin/env python3
"""Seventeen preregistered fixed checks; no path or parameter enumeration."""
from fractions import Fraction as Q
from pathlib import Path
import hashlib
import json
import platform

HERE = Path(__file__).resolve().parent
B, MB = 2**20, 2256663
records = []
checkpoint = HERE / "one_break_checks.jsonl"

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

checkpoint.write_text("", encoding="utf-8")
correction_cases = [
    ("q4", Q(29, 87381) + Q(102, B), Q(7, 10000)),
    ("q5", Q(24, 43690) + Q(102, B), Q(7, 10000)),
    ("q6_large", Q(18, 32767) + Q(102, B), Q(7, 10000)),
    ("q6_middle", Q(16, 27000) + Q(102, B), Q(7, 10000)),
    ("q6_small", Q(15, 21845) + Q(98, 3*B) + Q(87, 3*MB),
     Q(74, 100000)),
    ("q_ge7", Q(782, 781*2048) + Q(102, B), Q(7, 10000)),
]
for name, upper, cap in correction_cases:
    extra = name != "q_ge7" or Q(782, 781*2048) < Q(1, 2000)
    check("correction_" + name, upper < cap < Q(3, 4003) and extra,
          upper=upper, displayed_cap=cap, required_log_floor=Q(3, 4003))

# Each difference is increasing in m. Positivity at 781 proves it for m>=781.
for q, n in [(4, 4), (5, 5), (6, 7), (7, 9)]:
    slope = Q(2**q, 3) - Q(3**n, 2**n)
    at_781 = Q(2**q*781 - 1, 3) - (Q(3**n, 2**n)*782 - 1)
    check("minimum_ascent_q" + str(q), slope > 0 and at_781 > 0,
          q=q, n=n, minimum_m_checked=781,
          difference_slope=slope, difference_at_minimum=at_781)

check("q6_cutoff_27000", 3**9*27001 < 512*(B+1),
      left=3**9*27001, right=512*(B+1))

# Increasing left sides exclude all larger s, not just these fixed boundary values.
s_middle = 17
v_middle = (8*s_middle - 11 + 11)//12
check("q6_middle_source_time", 13*s_middle + v_middle - 5 > 219,
      s=s_middle, minimum_V_from_gap=v_middle,
      required_steps=13*s_middle + v_middle - 5, available_steps=219)
s_small = 16
check("q6_small_source_time", 14*s_small + 1 - 5 > 219,
      s=s_small, minimum_V=1,
      required_steps=14*s_small + 1 - 5, available_steps=219)

check("twelve_gap_vertices", 2*(3**12 - 2**12) > B,
      minimum_gap_sum=2*(3**12 - 2**12), low_band_upper=B)
check("required_log_floor", Q(74, 100000) < Q(3, 4003),
      uniform_exclusion_cap=Q(74, 100000), required_log_floor=Q(3, 4003))
check("twelve_past_spacing", 2*3**12 > B,
      spacing=2*3**12, low_band_upper=B)

source_path = HERE / "fixed_checks.json"
prior = json.loads(source_path.read_text(encoding="utf-8"))
states = prior["witnesses"]["attached_24271"]["full_attached"]["all_states"][:21]
threshold = 90000
native = all(states[i+1] == ((3*x+1)//2 if x % 2 else x//2)
             for i, x in enumerate(states[:-1]))
positions = [i for i, x in enumerate(states[:-1]) if x % 2]
chronological = [states[i] for i in positions]
ranked = sorted(chronological)
rank = {x: i for i, x in enumerate(ranked)}
sigma = {rank[x]: rank[y] for x, y in zip(chronological, chronological[1:])}
valuations = {rank[x]: positions[i+1]-positions[i]
              for i, x in enumerate(chronological[:-1])}
low = [x for x in ranked if x <= threshold]
L = len(low)
breaks = [j for j in range(L-1) if sigma[j+1] != sigma[j]+1]
A, s, d, q = 6, 2, 5, 3
V = sum(x <= threshold < y for x, y in zip(chronological, chronological[1:]))
roots = [rank[y] for x, y in zip(chronological, chronological[1:])
         if x > threshold >= y]
H = L-A
gap_map = {j: sigma[j] for j in range(L-1)
           if sigma[j+1] == sigma[j]+1 and sigma[j] < L-1}
incoming = set(gap_map.values())
components = []
for start in range(L-1):
    if start in incoming:
        continue
    component, current = [], start
    while True:
        component.append(current)
        if current not in gap_map:
            break
        current = gap_map[current]
    components.append(component)
gaps = [b-a for a, b in zip(low, low[1:])]
first_root_time = next(i for i in positions if states[i] <= threshold)
J = 0
while (1 << J)*(low[0]+1) <= 2*threshold:
    J += 1
paid_steps = L+V+(V-1)*(J-1)+H*(q-1)
theta = Q(3**len(chronological), 2**20)
delta = Q(abs(states[0]-states[-1]), states[0])/(1-theta)
witness = {
    "entrance": states[0], "endpoint": states[-1], "all_states": states,
    "shortcut_word": "".join(str(x % 2) for x in states[:-1]),
    "shortcut_steps": 20, "odd_sources": len(chronological),
    "chronological_odd_sources": chronological, "sorted_odd_sources": ranked,
    "threshold": threshold, "low_sources": low, "rank_map": sigma,
    "valuations": valuations, "low_internal_breaks": breaks,
    "A": A, "s": s, "d": d, "P": s+d, "q": q, "L": L, "H": H, "V": V,
    "entry_root_ranks": roots, "gap_map": gap_map,
    "gap_components": components, "adjacent_low_gaps": gaps,
    "gap_component_sums": [sum(gaps[j] for j in component)
                           for component in components],
    "first_root_shortcut_index": first_root_time,
    "remaining_observed_shortcut_steps": 20-first_root_time,
    "entry_valuation_lower_bound_J": J, "paid_suffix_steps": paid_steps,
    "row_alignment_delta": delta,
    "omitted_target_conditions": [
        "Threshold is 90000, not 2^20.",
        "Row is 20/9, not 485/306.",
        "The long arrival requirement is omitted.",
        "Quarter alignment fails.",
        "No claim of a target carrier or new finite recovery verification."
    ],
}
check("native_one_break_control",
      native and len(chronological) == 9 and min(states) == 24271
      and L == 7 and breaks == [5] and sigma[6] < sigma[5]
      and all(sigma[j] == j+s and valuations[j] == 1 for j in range(A))
      and all(sigma[j] == j-d and valuations[j] == q for j in range(A, L))
      and all(sigma[j] == (j+s) % (s+d) for j in range(L) if sigma[j] < L)
      and V == 1 and roots == [0] and len(components) == V+1
      and components == [[0, 2, 4], [1, 3, 5]]
      and paid_steps == 20-first_root_time == 10 and delta > Q(1, 4),
      witness=witness)
assert len(records) == 17
out = {
    "status": "passed", "named_checks": len(records), "python": platform.python_version(),
    "input_file": "fixed_checks.json",
    "input_sha256": hashlib.sha256(source_path.read_bytes()).hexdigest(),
    "scope": "fixed arithmetic and one previously saved finite path; no enumeration",
    "checks": records, "witness": serial(witness),
}
(HERE / "one_break_checks.json").write_text(
    json.dumps(out, indent=2, sort_keys=True) + "\n", encoding="utf-8")
print(json.dumps({"status": "passed", "named_checks": len(records)}), flush=True)

