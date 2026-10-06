#!/usr/bin/env python3

M = 3_370_832_656
ELL = 80
MECH = 2 * ELL + 1  # 161

def floor4_weight(q: int) -> int:
    # Equivalent to balance >= -4, represented as a walk starting at height 4.
    # d/up and i/down have weight 1; k/level has weight q-2.
    dp = [0] * (4 + ELL + 2)
    dp[4] = 1
    for _ in range(ELL):
        nxt = [0] * len(dp)
        for h, w in enumerate(dp):
            if not w:
                continue
            nxt[h] += w * (q - 2)   # k
            nxt[h + 1] += w         # d
            if h:
                nxt[h - 1] += w     # i
        dp = nxt
    return sum(dp)

for q in (50, 46, 45):
    Z = floor4_weight(q)
    rise_floor = M // q + 1
    lhs = pow(M, q) * pow(q - 2, ELL * (q - 2))
    rhs = pow(MECH, q) * pow(Z, q)
    diff = lhs - rhs
    print(f"q={q}")
    print(f"Zq4={Z}")
    print(f"rise_floor_candidate={rise_floor}")
    print(f"predicate={diff > 0}")
    print(f"lhs_bits={lhs.bit_length()}")
    print(f"rhs_bits={rhs.bit_length()}")
    print(f"gap_sign={1 if diff > 0 else (-1 if diff < 0 else 0)}")
    print(f"gap_bits={abs(diff).bit_length() if diff else 0}")
