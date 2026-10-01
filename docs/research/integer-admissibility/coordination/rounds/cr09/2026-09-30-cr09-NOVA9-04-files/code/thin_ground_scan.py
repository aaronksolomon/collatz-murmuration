from math import gcd

MUS = (3, 5, 7, 8)
U_MAX = 2000

def v2(x):
    return (x & -x).bit_length() - 1

def closest_row(u):
    p3 = 3 ** u
    n = (p3 - 1).bit_length()  # least n with 2**n > 3**u
    return n, n-u, p3

def rho_mech(u, z):
    term = 3 ** (u-1)
    rho = term
    U = 0
    for t in range(u-1):
        Unext = ((t+1)*z)//u
        a = Unext - U
        term = (term // 3) * (2 if a == 0 else 4)
        rho += term
        U = Unext
    return rho

def phase_pin(u, z, n, G):
    v = v2(G)
    target = v + 3
    p = (target*u + n - 1)//n
    if not (0 <= p < u):
        return None
    if (p*n)//u != target:
        return None
    if p == 0:
        return None
    a_prev = (p*z)//u - ((p-1)*z)//u
    return p if a_prev == 1 else None

rows = 0
hits = []
for u in range(5, U_MAX+1):
    n, z, p3 = closest_row(u)
    if gcd(u,z) != 1 or not (2*z > u and 3*z < 2*u):
        continue
    D = (1 << n) - p3
    if D <= 1:
        continue
    rows += 1
    rho = rho_mech(u,z)
    q = (rho-1)//D
    X = q - ((q-3) % 4)
    if X <= 0:
        continue
    G_num = rho - D*X
    if G_num % 4:
        raise AssertionError("nonintegral G")
    G = G_num//4
    if G % 8:
        continue
    mus = [mu for mu in MUS if 933*G < mu*D]
    if not mus:
        continue
    p = phase_pin(u,z,n,G)
    if p is None:
        continue
    hits.append((u,z,n,min(mus),v2(G),p,D,G,X))

print("retained_rows", rows)
print("hits", len(hits))
for row in hits[:20]:
    print(row)
