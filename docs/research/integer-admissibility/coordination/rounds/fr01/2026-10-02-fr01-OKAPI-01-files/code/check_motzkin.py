#!/usr/bin/env python3
U = 137_528_045_312
ELL = 76
MECH = 2 * ELL + 1  # 153

def motzkin_weight(q: int) -> int:
    # Up/down weights 1; level-step weight q-2.
    dp = [0] * (ELL + 2)
    dp[0] = 1
    for _ in range(ELL):
        nxt = [0] * (ELL + 2)
        for h, w in enumerate(dp):
            if not w:
                continue
            nxt[h] += w * (q - 2)   # k
            nxt[h + 1] += w         # d / rise
            if h:
                nxt[h - 1] += w     # i / fall unit
        dp = nxt
    return sum(dp)

for d in (33, 32):
    q = d - 1
    S = U // d
    N = U - S
    Z = motzkin_weight(q)
    lhs = pow(N, q) * pow(q - 2, ELL * (q - 2))
    rhs = pow(MECH, q) * pow(Z, q)
    diff = lhs - rhs
    print(f"d={d} q={q}")
    print(f"S=floor(u/d)={S}")
    print(f"Nmin={N}")
    print(f"Zq={Z}")
    print(f"predicate={diff > 0}")
    print(f"lhs_bits={lhs.bit_length()}")
    print(f"rhs_bits={rhs.bit_length()}")
    print(f"gap_sign={1 if diff>0 else (-1 if diff<0 else 0)}")
    print(f"gap_bits={abs(diff).bit_length() if diff else 0}")
