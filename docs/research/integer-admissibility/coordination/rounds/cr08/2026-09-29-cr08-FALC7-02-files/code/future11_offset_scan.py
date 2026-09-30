from itertools import product

def incoming_residue(alpha):
    k = len(alpha)
    if k == 0:
        return 0, 1
    mod = 3 ** k
    A = 0
    E = 0
    for g in alpha:
        A = 3 * A + (1 << E)
        E += g + 1
    a = (A * pow(pow(2, E, mod), -1, mod)) % mod
    return a, mod

def future11_center_offset(alpha):
    a, mod3 = incoming_residue(alpha)
    if mod3 == 1:
        return 1, 32
    r = ((a - 1) * pow(32 % mod3, -1, mod3)) % mod3
    c = 1 + 32 * r
    return c, 32 * mod3

def class_capacity(c, Q, B):
    if c >= B:
        return 0
    return 1 + (B - 1 - c) // Q

def main():
    ratios_num_den = [(1,1),(11,10),(5,4),(3,2),(7,4),(2,1)]
    for k in range(0, 15):
        vals = []
        residues3 = []
        for bits in product((0,1), repeat=k):
            a, _ = incoming_residue(bits)
            c, Q = future11_center_offset(bits)
            vals.append((c, bits))
            residues3.append(a)
        vals.sort()
        cs = [c for c,_ in vals]
        assert len(set(cs)) == len(cs)
        if k > 0:
            assert len(set(residues3)) == len(residues3)
        Q = 32 * (3 ** k)
        cuts = [sum(c * d <= Q * n for c in cs) for n,d in [(1,4),(1,2),(3,4)]]
        caps = []
        for n,d in ratios_num_den:
            B = (Q * n) // d
            caps.append((n,d,sum(class_capacity(c,Q,B) for c in cs)))
        print({
            "k": k,
            "classes": len(cs),
            "Q": Q,
            "min_c": cs[0],
            "max_c": cs[-1],
            "quartile_counts": cuts,
            "capacities": caps,
            "min_words": ["".join(map(str,b)) for _,b in vals[:3]],
            "max_words": ["".join(map(str,b)) for _,b in vals[-3:]],
        })

if __name__ == "__main__":
    main()
