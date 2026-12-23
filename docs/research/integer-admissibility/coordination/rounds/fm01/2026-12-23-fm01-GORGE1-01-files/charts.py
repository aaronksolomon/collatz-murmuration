"""Exact FM01 charts over two prime fields. Coefficient masks, low first."""
import sys
from collections import Counter
from itertools import product
from native import add, degree, divide, mul, systems

State = tuple[int, int]
Edge = tuple[int, int, int, int]
Graph = list[list[Edge]]


def coefficients(p: int, m: int, k: int, q: int) -> list[int]:
    out = [k]
    for _ in range(1, q):
        out.append(mul(m, out[-1], p))
    return out


def normalize(c: int, h: int, p: int, q: int) -> tuple[int, int]:
    d = degree(h, p)
    move = 0
    for i in range((degree(c, p) - d) // q, -1, -1):
        a = (c // (p ** (d + i*q)) * (h // p**d)) % p
        if a:
            move += a * p**i
            c = add(c, h * p**(i*q), p, -a)
    return c, move


def build(p: int, m: int, k: int, j: int, q: int, cap: int
          ) -> tuple[list[State], Graph, list[int], int]:
    leads = coefficients(p, m, k, q)
    states = [(j, 0)]
    index = {states[0]: 0}
    depths = [0]
    graph = []
    height = 0
    for s, (i, b) in enumerate(states):
        edges = []
        for a in range(p):
            c = add(b, leads[i], p, a) if a else b
            u = 0
            for _ in range(q):
                t = c % p
                busy = (t + m) % p != 0
                c = mul(c // p, m, p) if busy else c // p
                c = add(c, t, p)
                u += int(busy)
            e, l = divmod(i + u, q)
            beta, off = normalize(c, leads[l], p, q)
            key = l, beta
            if key not in index:
                index[key] = len(states)
                states.append(key)
                depths.append(depths[s] + 1)
                height = max(height, degree(beta, p) - degree(leads[l], p))
                if len(states) > cap:
                    return states, [], depths, height
            edges.append((index[key], e, off, u))
        graph.append(edges)
    return states, graph, depths, height


def potential(graph: Graph, r: int, sign: int) -> list[int] | None:
    phi = [0] * len(graph)
    for _ in graph:
        changed = False
        for i, row in enumerate(graph):
            for j, e, _, _ in row:
                cost = phi[i] + sign * (r*e - 1)
                if phi[j] > cost:
                    phi[j] = cost
                    changed = True
        if not changed:
            return phi
    return None


def graph_type(graph: Graph, r: int) -> str:
    low = potential(graph, r, 1)
    high = potential(graph, r, -1)
    return ("L" if low is not None else "") + ("U" if high is not None else "") or "mixed"


def neutral(graph: Graph, r: int) -> str:
    # Edges on zero-gain closed walks. A mixed-sign SCC permits compensation.
    n = len(graph)
    dist = []
    for sign in [1, -1]:
        a = [[10**6]*n for _ in range(n)]
        for i, row in enumerate(graph):
            a[i][i] = 0
            for j, e, _, _ in row:
                a[i][j] = min(a[i][j], sign*(r*e-1))
        for k, i in product(range(n), repeat=2):
            if a[i][k] >= 10**6:
                continue
            for j in range(n):
                if a[k][j] < 10**6:
                    a[i][j] = min(a[i][j], a[i][k] + a[k][j])
        dist.append(a)
    rows = []
    for i, row in enumerate(graph):
        ds = []
        for j, e, _, _ in row:
            g = r*e - 1
            if dist[0][j][i] <= -g and dist[1][j][i] <= g:
                ds.append(j)
        rows.append(".".join(map(str, ds)) or "-")
    return "/".join(rows)


def advance(g: Graph, p: int, m: int, s: int, a: int) -> State:
    j, e, off, _ = g[s][a % p]
    t = mul(a // p, m, p) if e else a // p
    return j, add(t, off, p)


def profile(g: Graph, p: int, m: int, h: int) -> list:
    # Actual pairs, cycles through nonzero root parameters only.
    factor = add(m, p, p, -1)
    def native(a: int) -> bool:
        power = sum((a // p**i % p) * p**(p*i) for i in range(degree(a,p)+1))
        return bool(factor) and not divide(add(mul(power,h,p), m % p, p),factor,p)[1]
    def measure(mark: int) -> tuple[str, int]:
        seen = set()
        pair = (0, mark)
        for t in range(129):
            if pair[0] == 0 and not pair[1] % p:
                return "R", t
            if pair in seen:
                return "C", t
            seen.add(pair)
            pair = advance(g, p, m, *pair)
        return "?", 128
    marks = Counter()
    first = {}
    for c in range(1, p**(6-degree(m,p))):
        mark = mul(m, c, p)
        fate, t = measure(mark)
        marks[fate] += 1
        first.setdefault(fate, mark)
        if native(mark):
            marks["n"+fate] += 1
    cycles = Counter()
    prev = {}
    same = across = None
    partial = 0
    for a in range(1, p**5):
        pair = (0, a)
        amin = a
        returned = False
        for step in range(1, 129):
            pair = advance(g, p, m, *pair)
            s, b = pair
            if s:
                continue
            if not returned and a % p:
                for old in prev.get(b, []):
                    if degree(old,p)==degree(a,p):
                        same = same or (old,a,b)
                    else:
                        across = across or (old,a,b)
                prev.setdefault(b, []).append(a)
                returned = True
            if b == a:
                if step <= 32 and amin == a:
                    cycles[str(step)] += 1
                    if native(a):
                        cycles["n"+str(step)] += 1
                break
            if b and degree(b,p) <= 4:
                amin = min(amin,b)
            if step >= 32:
                break
        partial += int(bool(a % p) and not returned)
    def show(v: tuple | None) -> str:
        return ".".join(map(str, v)) if v else "-"
    return [*(marks[z] for z in ("R","C","?","nR","nC","n?")),first.get("C","-"),
            show(same),show(across),partial,
            "/".join(k+":"+str(v) for k,v in sorted(cycles.items())) or "-"]


def main() -> None:
    print("p,M,j,states,P,height,neutral,R,C,unknown,nR,nC,nUnknown,firstC,"
          "same,across,miss128,periods")
    for p, m in systems():
        if not degree(m,p):
            continue
        leads = coefficients(p,m,1,p)
        for j in range(p):
            states,g,depths,height = build(p,m,1,j,p,128)
            row = [p,m,j,len(states)]
            if g:
                row += [graph_type(g,degree(m,p)),height,neutral(g,degree(m,p))]
                row += profile(g,p,m,leads[j])
            else:
                row += ["cut",height]+["-"]*12
            print(*row,sep=",",flush=True)
    with open("extended.csv","w") as f:
        print("q,K,j,states,P,last_depth,height",file=f)
        for q in [1,2,4,8]:
            for k in range(1,256,2):
                if not divide(k,7,2)[1]:
                    continue
                for j in range(q):
                    states,g,depths,height = build(2,7,k,j,q,512)
                    kind = graph_type(g,2) if g else "cut"
                    print(q,k,j,len(states),kind,depths[-1],height,sep=",",file=f,flush=True)
            print("finished q",q,file=sys.stderr,flush=True)


if __name__ == "__main__":
    main()
