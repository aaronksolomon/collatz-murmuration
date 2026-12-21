"""VEGA1/05 Run 5: injectivity on D_e, the silent test and the bound (13) for 3x + c, c = -1, 5, 7."""

import math
import time

from qlib import T, make_Q

T0 = time.time()


def H2(t):
    return -t * math.log2(t) - (1 - t) * math.log2(1 - t)


for c in (-1, 5, 7):
    Qf = make_Q(3, c)
    floor = abs(c) + 1
    # F1
    img = [{}, {}]
    for v in range(1, 1 << 17):
        t = T(v, 3, c)
        e = Qf(2 * v)
        assert t not in img[e], (c, v, img[e].get(t))
        img[e][t] = v
    nm = 0
    for z in range(1, 100000):
        if (2 * z - c) % 3 == 0 and (2 * z - c) // 3 >= 1:
            a, b = 2 * z, (2 * z - c) // 3
            assert T(a, 3, c) == z and T(b, 3, c) == z and Qf(2 * a) != Qf(2 * b), (c, z)
            nm += 1

    # F2
    def B(z):
        if Qf(4 * z) == 0:
            return 2 * z
        if (2 * z - c) % 3 == 0:
            return (2 * z - c) // 3
        return None

    na = nb = 0
    for x0 in range(floor + 1, 20000):
        xs = [x0]
        for s in range(1, 13):
            if Qf(xs[-1]) != 0:
                break
            xs.append(T(xs[-1], 3, c))
            if min(xs) <= floor:
                break
            assert Qf(2 * xs[s]) == 0
            z = xs[s]
            for i in range(s - 1, 0, -1):
                z = B(z)
                assert z == xs[i], (c, x0, s, i)
            na += 1
    for z0 in range(floor + 1, 3000):
        if Qf(2 * z0) != 0:
            continue
        z = z0
        for s in range(1, 13):
            if s > 1:
                z = B(z)
                if z is None or z <= floor:
                    break
            preds = [2 * z] + ([(2 * z - c) // 3] if (2 * z - c) % 3 == 0 else [])
            for x0 in preds:
                if x0 <= floor:
                    continue
                y = x0
                for i in range(s):
                    assert Qf(y) == 0 and y > floor, (c, z0, s, x0)
                    y = T(y, 3, c)
                assert y == z0
                nb += 1
    # F3
    worst = 0.0
    for L in range(1, 13):
        words = {v: 0 for v in range(1, 1 << L)}
        cur = {v: v for v in range(1, 1 << L)}
        for s in range(1, L + 1):
            cnt = {}
            for v in list(cur):
                if cur[v] <= 0:
                    del cur[v]
                    continue
                words[v] = (words[v] << 1) | Qf(cur[v])
                cur[v] = T(cur[v], 3, c)
                cnt[words[v]] = cnt.get(words[v], 0) + 1
            big = max(cnt.values())
            bound = min(2 * 3 ** math.floor(th * s) * ((1 << L) + abs(c)) / 2**s + 2 ** (s * H2(th)) * 2.0 ** (L - s) for th in [k / 100 for k in range(51, 100)])
            assert big <= bound, (c, L, s, big, bound)
            worst = max(worst, big / bound)
    print(f"3x{c:+d}: F1 injective on both sets, {nm} mergers separated; F2 {na} forward segments, {nb} walk outputs; F3 largest count / bound {worst:.3f}: PASS")
print(f"wall time {time.time() - T0:.1f} s")
