"""FM01/GORGE1. Exhaust low coefficients for gaining choices, check residual mark."""
from itertools import product
from collections import Counter
from native import add, mul, degree, systems
from charts import build, advance


def gain(p: int, m: int, h: int, steps: int) -> int:
    u = 0
    for _ in range(steps):
        a = h % p
        busy = (a + m) % p != 0
        u += int(busy)
        h = add(mul(h//p,m,p) if busy else h//p,a,p)
    return degree(m,p)*u - steps


def steer() -> None:
    for p,m in systems():
        if degree(m,p) != (3 if p == 2 else 2):
            continue
        lead = 1
        for j in range(p):
            counts = Counter()
            for beta in range(p**(2*p)):
                best = max(gain(p,m,add(beta, mul(lead,a,p), p),p) for a in range(p))
                if best > 0:
                    counts["one"] += 1
                    continue
                best = max(gain(p,m,add(beta,mul(lead,a+b*p**p,p),p),2*p)
                           for a,b in product(range(p),repeat=2))
                if best <= 0:
                    raise ValueError((p,m,j,beta,best))
                counts["two"] += 1
            print("steer",p,m,j,counts["one"],counts["two"])
            lead = mul(lead,m,p)


def residual() -> None:
    states, g, _, _ = build(2,15,1,1,2,128)
    print("graph",states,g)
    for c in range(1,8):
        pair = (0,mul(15,c,2))
        mark = pair[1]
        seen = {}
        for i in range(4097):
            s,a = pair
            if s == 0 and not a % 2:
                print("released",mark,i)
                break
            if pair in seen:
                print("captured",mark,seen[pair],i-seen[pair])
                break
            seen[pair] = i
            if i in (0,1,128,512,1024,2048,4096):
                print("trace",mark,i,s,degree(a,2),a % 65536)
            pair = advance(g,2,15,*pair)
        else:
            print("unresolved",mark)


if __name__ == "__main__":
    steer()
    residual()
