"""Direct base-h expansion of x^n, h=x^3+x+1, by long division by h^t, for every n < 2^12; compares with peer_sh dump."""
import re, sys
H = 0b1011
pw = [1]
for t in range(1400):
    a, b, r = pw[-1], H, 0
    while b:
        if b & 1: r ^= a
        a <<= 1; b >>= 1
    pw.append(r)
def s_h(n: int) -> int:
    rem, t, cnt = 1 << n, n // 3, 0
    while t >= 0:
        q = 0
        for j in (2, 1, 0):
            if rem >> (3 * t + j) & 1: rem ^= pw[t] << j; q |= 1 << j
        cnt += q != 0; t -= 1
    assert rem == 0
    return cnt
got = {int(m[1]): int(m[2]) for m in re.finditer(r"n (\d+) s (\d+)", open(sys.argv[1]).read())}
bad = [n for n in range(1, 1 << 12) if s_h(n) != got[n]]
print("checked", len(got), "values n < 2^12 against direct division; differences", len(bad), bad[:5])
