"""Closed coset systems beta + K m^j A^q under H^q, built by closure (my own code; BAIKAL1/01 runB generalised)."""
from collections import deque

from f2 import M, deg, mul, power, step_h


def frob(a: int, q: int) -> int:
    r, i = 0, 0
    while a >> i:
        if (a >> i) & 1:
            r |= 1 << (q * i)
        i += 1
    return r


def normal_form(beta: int, alpha: int, q: int) -> tuple[int, int]:
    da, quo, d = deg(alpha), 0, deg(beta)
    while d >= da:
        if (beta >> d) & 1 and (d - da) % q == 0:
            k = (d - da) // q
            quo ^= 1 << k
            beta ^= mul(alpha, frob(1 << k, q))
        d -= 1
    return beta, quo


class System:
    def __init__(self, K0: int, j0: int, q: int, cap: int = 48, degcap: int = 160):
        self.K0, self.j0, self.q = K0, j0, q
        self.alpha = [mul(K0, power(M, j)) for j in range(q)]
        self.states = [(j0, 0)]
        self.index = {(j0, 0): 0}
        self.cells = {}
        self.closed = True
        todo = deque([(j0, 0)])
        while todo:
            j, beta = todo.popleft()
            s = self.index[(j, beta)]
            for a in (0, 1):
                c = beta ^ (self.alpha[j] if a else 0)
                u = 0
                for _ in range(q):
                    c, p = step_h(c)
                    u += p
                e, j2 = divmod(j + u, q)
                r, B = normal_form(c, self.alpha[j2], q)
                t = (j2, r)
                if t not in self.index:
                    if len(self.states) >= cap or deg(r) > degcap:
                        self.closed = False
                        return
                    self.index[t] = len(self.states)
                    self.states.append(t)
                    todo.append(t)
                self.cells[(s, a)] = (self.index[t], e, B, u)

    def step(self, s: int, A: int) -> tuple[int, int]:
        t, e, B, u = self.cells[(s, A & 1)]
        A1 = A >> 1
        if e:
            A1 = mul(power(M, e), A1)
        return t, A1 ^ B

    def potential(self, sign: int = 1):
        """Bellman-Ford for phi with sign*(g - (phi' - phi)) >= 0 on every edge; returns phi or None."""
        n = len(self.states)
        dist = [0] * n
        edges = [(s, t, sign * (2 * e - 1)) for (s, a), (t, e, B, u) in self.cells.items()]
        for it in range(n + 1):
            changed = False
            for s, t, g in edges:
                if dist[s] + g < dist[t]:
                    dist[t] = dist[s] + g
                    changed = True
            if not changed:
                return dist
        return None
