"""One preregistered BISON17 joint-hull fixture; exact arithmetic, no search."""
from __future__ import annotations

from fractions import Fraction
import json
from pathlib import Path
import platform
import sys
import time

N, U, P, Q, B, K = 65, 41, 19, 12, 1, 1
OUT = Path(sys.argv[1] if len(sys.argv) == 2 else "fixture.json")
record: dict[str, object] = {
    "status": "partial",
    "stage": "registered",
    "python": platform.python_version(),
    "input": {"n": N, "u": U, "p": P, "q": Q, "b": B, "k": K},
    "checks": [],
}
started = time.monotonic()

def save(stage: str) -> None:
    record["stage"] = stage
    OUT.write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
    print(stage, flush=True)

def check(condition: bool, label: str) -> None:
    if not condition:
        record["status"] = "failed"
        record["failed_check"] = label
        save("failed")
        raise ValueError(label)
    record["checks"].append(label)  # type: ignore[union-attr]

def frac(x: Fraction | int) -> dict[str, str]:
    f = Fraction(x)
    return {"numerator": str(f.numerator), "denominator": str(f.denominator)}

def ceil_frac(x: Fraction) -> int:
    return -(-x.numerator // x.denominator)

def residue(x: Fraction | int, modulus: int) -> int:
    f = Fraction(x)
    return f.numerator * pow(f.denominator, -1, modulus) % modulus

def step(x: int) -> int:
    return (3 * x + 1) // 2 if x % 2 else x // 2

def positions(latest: bool) -> list[int]:
    h = K + 1
    result = []
    for t in range(U):
        if t <= B:
            value = t
        elif t >= U - h:
            value = N - 2 * (U - t)
        elif latest:
            value = min(N * t // U, N - U - h + t)
        else:
            value = t
        result.append(value)
    return result

def rational_profile(pos: list[int], root: Fraction) -> list[Fraction]:
    occupied = set(pos)
    result = [root]
    for j in range(N):
        x = result[-1]
        bit = int(j in occupied)
        check(residue(x, 2) == bit, f"rational parity at {j} in {pos[1:3]}")
        result.append((3 * x + 1) / 2 if bit else x / 2)
    check(result[-1] == root, "rational cycle closes")
    check(min(result[:-1]) == root, "canonical root is numerical minimum")
    return result

save("started")
D = 2**N - 3**U
check(Q * N - P * U == 1, "determinant-one bracket")
check(2**P < 3**Q and 3**U < 2**N, "strict bracket by integer powers")
check(2**N <= 2 * 3**U, "epsilon at most one")
check(B + K + 2 <= U and K + 1 <= N - U, "head/tail budgets")
low_pos, high_pos = positions(False), positions(True)
for name, pos in [("lower", low_pos), ("upper", high_pos)]:
    check(len(set(pos)) == U and pos == sorted(pos), f"{name} strict positions")
    check(all(pos[t] <= N * t // U for t in range(U)), f"{name} canonical caps")
    check(pos[:B+1] == list(range(B+1)), f"{name} common head")
    check(pos[-K-1:] == list(range(N-2*(K+1), N, 2)), f"{name} common tail")
rho_low = sum(3**(U-1-t) * 2**v for t, v in enumerate(low_pos))
rho_high = sum(3**(U-1-t) * 2**v for t, v in enumerate(high_pos))
lo, hi = Fraction(rho_low, D), Fraction(rho_high, D)
geometric = 3**U * (1 - Fraction(2, 3)**(U-K-1))
geometric += 2**N * (1 - Fraction(3, 4)**(K+1))
check(geometric == rho_low, "lower geometric sum")
lower_width_bound = Fraction((U-B-2*K-20) * 3**U, 6 * D)
check(hi-lo > lower_width_bound > 0, "analytic hull width lower bound")
record["extrema"] = {
    "D": str(D), "rho_lower": str(rho_low), "rho_upper": str(rho_high),
    "lower": frac(lo), "upper": frac(hi), "width": frac(hi-lo),
    "width_lower_bound": frac(lower_width_bound),
    "lower_positions": low_pos, "upper_positions": high_pos,
}
lower_profile = rational_profile(low_pos, lo)
upper_profile = rational_profile(high_pos, hi)
for endpoint in [lo, hi]:
    check(residue(endpoint, 2**(B+1)) == 2**(B+1)-1, "shared dyadic root class")
    check(residue(endpoint, 3**(K+1)) == 1, "shared ternary root class")
save("rational_extrema_checked")

mod2, mod3 = 2**(2*B+3), 3**(K+1)
r2 = ((2**(B+1) + 2**(2*B+2)) * pow(3**(B+1), -1, mod2) - 1) % mod2
M = mod2 * mod3
mres = r2 + mod2 * ((1-r2) * pow(mod2, -1, mod3) % mod3)
record["cylinder"] = {"dyadic_modulus": mod2, "ternary_modulus": mod3,
                      "dyadic_residue": r2, "modulus": M, "residue": mres}
if hi-lo <= M:
    record["status"] = "nonfiring"
    save("width_not_greater_than_declared_modulus")
    sys.exit(0)
m = mres + M * (ceil_frac((hi-mres)/M)-1)
check(1 < lo < m < hi, "integer candidate inside sharp hull")
check(0 < hi-m <= M, "within one lattice spacing of same upper extremizer")
check((3**(B+1)*(m+1)-2**(B+1)-2**(2*B+2)) % mod2 == 0,
      "forced-descent dyadic refinement")
check(m % mod3 == 1, "candidate common ternary class")
incoming = [1 + Fraction(4, 3)**t*(m-1) for t in range(K, 0, -1)]
outgoing = [Fraction(3, 2)**t*(m+1)-1 for t in range(B+1)]
odd_states = incoming + outgoing
check(all(x.denominator == 1 and int(x) % 2 == 1 and int(x) % 3 != 0
          for x in odd_states), "all observed odd states are positive odd three-units")
check(len(set(odd_states)) == len(odd_states), "observed odd states distinct")
native = [int(incoming[0])]
for _ in range(2*K+B):
    native.append(step(native[-1]))
check(native[2*K] == m, "one native itinerary joins at same root")
check(min(native) == m and native.count(m) == 1, "strict observed physical minimum")
physical = list(range(N-2*K, N)) + list(range(B+1))
check(len(physical) == len(native), "one common indexed observation vector")
theta = (m-lo)/(hi-lo)
for phase, actual in zip(physical, native):
    projected = (1-theta)*lower_profile[phase] + theta*upper_profile[phase]
    check(projected == actual, f"joint convex interpolation at phase {phase}")
    check(0 < (upper_profile[phase]-actual)/upper_profile[phase] <= M/(hi-1),
          f"same-upper-profile relative proximity at phase {phase}")
record["native_observation"] = {
    "root": m, "odd_states": [int(x) for x in odd_states],
    "physical_phases": physical, "states": native,
    "theta": frac(theta), "distance_to_upper": frac(hi-m),
}
save("joint_integer_observation_checked")

continuation = [m]
for _ in range(2*B+2):
    continuation.append(step(continuation[-1]))
y = Fraction(3, 4)**(B+1)*(m+1) - Fraction(1, 2)**(B+1)
check(y.denominator == 1 and y == continuation[-1], "actual next odd state formula")
check(y < m and int(y) % 2 == 1, "certified later descent")
valuation_input = 3*continuation[B] + 1
v = 0
while valuation_input % 2 == 0:
    valuation_input //= 2
    v += 1
check(v == B+2, "actual next accelerated exponent")
guard_j = N*(B+1)//U + 1
check(guard_j < N, "guard failure is proper prefix")
check(sum(x % 2 for x in continuation[:guard_j]) == B+1,
      "odd source count at certified guard depth")
check(guard_j > N*(B+1)//U, "canonical deadline violated")
occupied = set(high_pos)
actual, first_mismatch = m, None
for j in range(N):
    if actual % 2 != int(j in occupied):
        first_mismatch = j
        break
    actual = step(actual)
check(first_mismatch is not None, "upper word is not full actual itinerary")
formal_gap = Fraction(D, 2**N)*(hi-m)
check(formal_gap > 0, "formal return gap is nonzero")
record["failure"] = {
    "native_forward_states": continuation, "next_exponent": v,
    "next_odd_state": int(y), "certified_guard_depth": guard_j,
    "first_upper_word_parity_mismatch": first_mismatch,
    "formal_upper_word_return_gap": frac(formal_gap),
    "formal_gap_less_than_one": formal_gap < 1,
}
record["counters"] = {"fixtures": 1, "rational_profiles": 2,
                      "rational_steps": 2*N,
                      "forward_word_steps_before_mismatch": first_mismatch}
record["elapsed_seconds"] = time.monotonic()-started
record["status"] = "completed"
save("completed")
print(json.dumps({"root": m, "lower": str(lo), "upper": str(hi),
                  "native_observation": native, "continuation": continuation,
                  "status": record["status"]}, indent=2), flush=True)
