# COBALT1 run 7: relations between cycles of equal length.
def step(z, eps):
    a, b = z
    if a & 1 == 0: return (a // 2 + b, -(a // 2))
    a2 = eps * (-a + 2 * b) + 1; b2 = eps * (-a - 2 * b)
    return (a2 // 2 + b2, -(a2 // 2))
def cyc(z, eps):
    pts = []; cur = z
    while True:
        pts.append(cur); cur = step(cur, eps)
        if cur == z: return pts
def minrot(w):
    s = w + w; n = len(w); return min(s[i:i + n] for i in range(n))
conj = lambda z: (z[0] + z[1], -z[1]); neg = lambda z: (-z[0], -z[1])
def periodic(z, eps, cap):
    cur = z
    for k in range(1, cap + 1):
        cur = step(cur, eps)
        if cur == z: return k
    return None
for eps, A, B in [(1, (-7, -286), (-151, -262)), (-1, (11, -26), (7, 24)), (-1, (229, 40), (379, -188))]:
    ca, cb = cyc(A, eps), cyc(B, eps); n = len(ca); assert len(cb) == n
    wa = "".join(str(z[0] & 1) for z in ca); wb = "".join(str(z[0] & 1) for z in cb)
    comp = lambda w: "".join("1" if c == "0" else "0" for c in w)
    rel = {"same": minrot(wa) == minrot(wb), "reversal": minrot(wa[::-1]) == minrot(wb), "complement": minrot(comp(wa)) == minrot(wb), "reversed complement": minrot(comp(wa)[::-1]) == minrot(wb)}
    sb = set(cb); sa = set(ca)
    maps = {}
    for name, g in (("conj", conj), ("neg", neg), ("negconj", lambda z: neg(conj(z)))):
        img = [g(z) for z in ca]
        maps[name] = (sum(1 for z in img if z in sb), sum(1 for z in img if z in sa), periodic(img[0], eps, 3 * n), periodic(img[0], -eps, 3 * n))
    # agreement of words position by position at best rotation
    best = max(sum(1 for i in range(n) if wa[i] == wb[(i + r) % n]) for r in range(n)) if n <= 2000 else None
    print("eps=%+d n=%d words related: %s ; images of A (points on B, on A, period under same sign, under other sign): %s ; best positionwise agreement of words: %s of %d" % (eps, n, rel, maps, best, n))
