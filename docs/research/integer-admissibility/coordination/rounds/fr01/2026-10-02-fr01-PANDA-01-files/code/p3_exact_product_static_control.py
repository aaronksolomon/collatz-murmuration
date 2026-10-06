from math import prod

M = 18
CBASE = (1, 5, 7)
DELTA = (1, 3, -4)
INV = (1, 11, 13)

visits = 0
for a in range(1, 301):
    for b in range(3, 301):
        visits += 1
        den = 54*a + 18*b - 46
        num = 72*a*b - 217*a - 75*b + 203
        if den == 0 or num < 0 or num % den:
            continue
        c = num // den
        if c < 0:
            continue

        X = (18*a + 1, 18*b + 5, 18*c + 7)
        Y = (18*b - 49, 18*c + 79, 18*a - 17)

        if min(Y) <= 0:
            continue
        if tuple(x % M for x in X) != (1, 5, 7):
            continue
        if tuple(y % M for y in Y) != (5, 7, 1):
            continue
        if sum(X) != sum(Y):
            continue
        if prod(X) != prod(Y):
            continue

        inv_defect = sum(d*r for d, r in zip(DELTA, INV)) % M
        c2_defect = sum(d*r for d, r in zip(DELTA, CBASE)) % M
        if inv_defect != 0 or c2_defect == 0:
            continue

        print({
            "visits": visits,
            "a": a, "b": b, "c": c,
            "X": X, "Y": Y,
            "sum": sum(X), "product": prod(X),
            "inverse_weight_defect_mod18": inv_defect,
            "C2_residue_moment_mod18": c2_defect,
        })
        raise SystemExit(0)

print({"visits": visits, "witness": None})
