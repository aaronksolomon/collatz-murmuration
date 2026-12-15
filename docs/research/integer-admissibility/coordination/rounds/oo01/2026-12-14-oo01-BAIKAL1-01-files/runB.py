"""Run B: closure of the four-step transducer on cosets beta + kappa m^j F_2[x]^4."""
from collections import deque

from f2 import B as B_POLY
from f2 import M, deg, divmod2, fourth, mul, power, show, step_h, to_h

KAPPA = 0b1101  # x^3 + x^2 + 1
M4 = power(M, 4)
ALPHA = [mul(KAPPA, power(M, j)) for j in range(4)]


def normal_form(beta: int, alpha: int) -> tuple[int, int]:
    """Return (r, q) with beta = r + alpha * q(x)^4 and r free of monomials x^d, d >= deg alpha, d = deg alpha mod 4."""
    da = deg(alpha)
    q = 0
    d = deg(beta)
    while d >= da:
        if (beta >> d) & 1 and (d - da) % 4 == 0:
            k = (d - da) // 4
            q ^= 1 << k
            beta ^= mul(alpha, fourth(1 << k))
        d -= 1
    return beta, q


def four_steps(c: int) -> tuple[int, int]:
    u = 0
    for _ in range(4):
        c, p = step_h(c)
        u += p
    return c, u


def transition(j: int, beta: int, a: int) -> tuple[int, int, int, int, int]:
    """Coset (j, beta), digit a = A(0). Returns (j', beta', u, e, Bcorr) with A' = m^e (A + a)/x + Bcorr."""
    alpha = ALPHA[j]
    c = beta ^ (alpha if a else 0)
    c4, u = four_steps(c)
    e, j2 = divmod(j + u, 4)
    r, q = normal_form(c4, ALPHA[j2])
    return j2, r, u, e, q


def closure(start: tuple[int, int], cap: int = 5000, degcap: int = 200):
    states = {start: 0}
    order = [start]
    edges = {}
    todo = deque([start])
    while todo:
        s = todo.popleft()
        for a in (0, 1):
            j2, r, u, e, q = transition(s[0], s[1], a)
            t = (j2, r)
            edges[(s, a)] = (t, u, e, q)
            if t not in states:
                if len(states) >= cap or deg(r) > degcap:
                    return states, order, edges, False
                states[t] = len(states)
                order.append(t)
                todo.append(t)
    return states, order, edges, True


if __name__ == "__main__":
    states, order, edges, closed = closure((1, 0))
    print("closed:", closed, "states:", len(states))
    for s in order[:60]:
        print(f"S{states[s]}: j={s[0]} beta={show(s[1])}")
        for a in (0, 1):
            if (s, a) in edges:
                t, u, e, q = edges[(s, a)]
                print(f"    a={a}: -> S{states.get(t, '?')}  u={u} e={e} B={show(q)}  gain(deg A)={2*e-1}")
    # follow the orbit of b
    h = to_h(B_POLY)
    h, _ = step_h(h)  # step 1: phase n = 1 mod 4
    hit = None
    for j in range(4):
        r, q = normal_form(h, ALPHA[j])
        if (j, r) in states:
            hit = (j, r, q)
    print("b at step 1:", hit)
    # at low degree the normal form is ambiguous; find the first phase-1 step that lands in a state, then track
    n = 1
    while hit is None and n < 400:
        for _ in range(4):
            h, _ = step_h(h)
        n += 4
        for j in range(4):
            r, q = normal_form(h, ALPHA[j])
            if (j, r) in states:
                hit = (j, r, q)
    print("first hit at step", n, "state", states[(hit[0], hit[1])], "deg A", deg(hit[2]))
    s = (hit[0], hit[1])
    A = hit[2]
    visits = {}
    words = []
    ok = True
    for k in range(5000):
        a = A & 1
        t, u, e, q = edges[(s, a)]
        A = mul(power(M, e), A >> 1) ^ q
        for _ in range(4):
            h, _ = step_h(h)
        s = t
        visits[states[s]] = visits.get(states[s], 0) + 1
        if h != (mul(ALPHA[s[0]], fourth(A)) ^ s[1]):
            ok = False
            print("MISMATCH at block", k)
            break
    print("orbit tracked for 5000 blocks, consistent:", ok, "visits:", dict(sorted(visits.items())))
