from math import gcd, ceil, log
from itertools import product

CSTAR = 1 - log(2)/log(3)

def primitive(bits):
    u = len(bits)
    for d in range(1, u):
        if u % d == 0 and all(bits[i] == bits[i % d] for i in range(u)):
            return False
    return True

def block_num(e, start, length):
    u = len(e)
    C = 0
    E = 0
    for j in range(length):
        C += (3 ** (length - 1 - j)) * (2 ** E)
        E += e[(start + j) % u]
    return C

def block_nums_all(e, length):
    u = len(e)
    C0 = block_num(e, 0, length)
    E = sum(e[:length])
    Cs = [C0]
    C = C0
    pow3 = 3 ** length
    for i in range(u - 1):
        rhs = 3 * C + (1 << E) - pow3
        den = 1 << e[i]
        assert rhs % den == 0
        C = rhs // den
        E = E - e[i] + e[(i + length) % u]
        Cs.append(C)
    rhs = 3 * C + (1 << E) - pow3
    den = 1 << e[u - 1]
    assert rhs % den == 0
    assert rhs // den == C0
    return Cs

def factors_unique(e, k):
    u = len(e)
    factors = [tuple(e[(i+j) % u] for j in range(k)) for i in range(u)]
    return len(set(factors)) == u

def Hs_fast(e, k):
    u = len(e)
    Ck = block_nums_all(e, k)
    Cc = block_nums_all(e, u-k)
    return [gcd(Ck[i], Cc[(i+k) % u]) for i in range(u)]

def row_positive(bits):
    u = len(bits)
    z = sum(bits)
    return 0 < z < u and 2 ** (u + z) > 3 ** u

def phase1():
    # Stop at the first witness in the preregistered order.
    for u in range(8, 25):
        minz = next(z for z in range(u+1) if 2 ** (u+z) > 3 ** u)
        k0 = ceil(CSTAR * u)
        for tail in product((0,1), repeat=u-1):
            bits = (1,) + tail  # WLOG rotate a nonzero gap to phase 0.
            z = sum(bits)
            if z < minz or z >= u or not primitive(bits):
                continue
            e = tuple(1+b for b in bits)
            for k in range(max(1, k0), u):
                if not factors_unique(e, k):
                    continue
                hs = Hs_fast(e, k)
                if all(h == 1 for h in hs):
                    return {
                        "u": u, "z": z, "n": u+z, "k": k,
                        "gap_word": "".join(map(str,bits)),
                        "D": 2 ** (u+z) - 3 ** u,
                        "H": hs,
                    }
    return None

def phase2():
    checked = 0
    all_coprime = []
    selected = []
    for u in range(20, 1001):
        k = ceil(CSTAR * u)
        A = u - 2*k - 1
        if not (1 <= A <= k-2):
            continue
        bits = tuple([1]*A + [0]*k + [1]*k + [0])
        if not row_positive(bits):
            continue
        checked += 1
        e = tuple(1+b for b in bits)
        hs = Hs_fast(e, k)
        nontrivial = [(i,h) for i,h in enumerate(hs) if h != 1]
        if not nontrivial:
            all_coprime.append((u,k,A))
            if u in (21,34,85,180,431,529,630,814,890,969,998):
                selected.append({
                    "u":u,"k":k,"A":A,"z":sum(bits),"n":u+sum(bits),
                    "D":2**(u+sum(bits))-3**u,
                    "max_H":1
                })
    return {
        "checked": checked,
        "all_coprime_count": len(all_coprime),
        "all_coprime": all_coprime,
        "selected": selected,
        "largest": all_coprime[-1] if all_coprime else None,
    }

if __name__ == "__main__":
    import json
    print(json.dumps({"phase1":phase1(), "phase2":phase2()}, sort_keys=True))
