from math import gcd

U_MAX = 80
Z_MAX = 40
B_MAX = 20_000

def ceil_div(a, b):
    return (a + b - 1) // b

def v3(n):
    c = 0
    while n % 3 == 0:
        c += 1
        n //= 3
    return c

def m_gap(g):
    return 0 if g % 2 else 1 + v3(g)

def ceil_log3(y):
    p = 1
    k = 0
    while p < y:
        p *= 3
        k += 1
    return k

POW3 = [1]
for _ in range(100):
    POW3.append(3 * POW3[-1])

def cap_g(B, g, n):
    m = m_gap(g)
    K = max(0, ceil_log3((1 << g) * B + 1) - m - 1)
    total = n if (m == 0 and K >= 1) else 0
    start_b = 1 if m >= 1 else 2
    for b in range(start_b, K + 1):
        r = m + b - 1
        # ceil(A/(2^(g+1)3^r)), A=(B+1)/2
        c = ceil_div(B + 1, (1 << (g + 2)) * POW3[r])
        total += min(n, c)
    return total

def total_capacity(B, hist):
    return sum(cap_g(B, g, n) for g, n in hist)

def first_tail_capacity(B, hist):
    total = 0
    for g, n in hist:
        m = m_gap(g)
        if m == 0:
            total += n
        else:
            c = ceil_div(B + 1, (1 << (g + 2)) * POW3[m])
            total += min(n, c)
    return total

def repair_floor(hist):
    max_m = max(m_gap(g) for g, _ in hist)
    best = 0
    best_a = 1
    for a in range(1, max_m + 2):
        H = sum(n for g, n in hist if m_gap(g) < a)
        r = ceil_div(H, a)
        if r > best:
            best = r
            best_a = a
    return best, best_a

def histograms(z):
    def rec(rem, lo, parts):
        if rem == 0:
            out = []
            last = None
            count = 0
            for x in parts:
                if x != last:
                    if last is not None:
                        out.append((last, count))
                    last = x
                    count = 1
                else:
                    count += 1
            if last is not None:
                out.append((last, count))
            yield tuple(out)
            return
        for x in range(lo, rem + 1):
            parts.append(x)
            yield from rec(rem - x, x, parts)
            parts.pop()
    yield from rec(z, 1, [])

def positive_D(u, z):
    return (1 << (u + z)) > 3 ** u

def largest_B_with_new_failure(hist, R_hist):
    if first_tail_capacity(3, hist) >= R_hist:
        return None
    if first_tail_capacity(B_MAX, hist) < R_hist:
        return B_MAX
    lo, hi = 3, B_MAX
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if first_tail_capacity(mid, hist) < R_hist:
            lo = mid
        else:
            hi = mid
    return lo

def main():
    histogram_count = 0
    for z in range(1, Z_MAX + 1):
        rows = [
            u for u in range(max(3, z + 1), U_MAX + 1)
            if gcd(u, z) == 1 and positive_D(u, z)
        ]
        if not rows:
            continue

        z_count = 0
        for hist in histograms(z):
            z_count += 1
            histogram_count += 1
            R_hist, a = repair_floor(hist)
            B = largest_B_with_new_failure(hist, R_hist)
            if B is None:
                continue

            cap = total_capacity(B, hist)
            feasible_rows = [u for u in rows if u <= cap]
            if feasible_rows:
                print("STRICT-SEPARATION WITNESS")
                print({
                    "u": min(feasible_rows),
                    "z": z,
                    "hist": hist,
                    "B": B,
                    "old_capacity": cap,
                    "R_hist": R_hist,
                    "a": a,
                    "U1": first_tail_capacity(B, hist),
                })
                return 0

        print(f"checkpoint z={z} histograms={z_count}")

    print(f"NO WITNESS histograms={histogram_count}")
    return 1

if __name__ == "__main__":
    raise SystemExit(main())
