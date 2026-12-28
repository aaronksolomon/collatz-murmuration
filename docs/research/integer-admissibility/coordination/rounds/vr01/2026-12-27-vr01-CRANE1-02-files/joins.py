"""The quadratic strip permutation in the box [0,512)^2, its chains and their joins
(VR01 CRANE1, wave 2, item 16).  Written from GROVE1/01 section 8 and GROVE1/02 section 3 only;
the authors' code (reentry.py and others) was not read.

Strip: nonnegative (a, b) != (0, 0) with -1 < a - sqrt2 b < 1/sqrt2, decided exactly:
a + 1 > sqrt2 b  <=>  (a+1)^2 > 2 b^2,   sqrt2 a < 2b + 1  <=>  2 a^2 < (2b+1)^2.
Map: (a, b) -> (b, a/2) for even a, (a + b, b + (a+1)/2) for odd a.
In the box: cycles; chains = maximal box paths from a head (no predecessor in the box) to the
first state outside (the exit).  From each exit, follow up to CAP steps to the first state
back in the box (a join; it must be a head).
"""

import sys

N = 512
CAP = 2048


def in_strip(a: int, b: int) -> bool:
    return (a, b) != (0, 0) and a >= 0 and b >= 0 and (a + 1) ** 2 > 2 * b * b and 2 * a * a < (2 * b + 1) ** 2


def f(z):
    a, b = z
    return (b, a // 2) if a % 2 == 0 else (a + b, b + (a + 1) // 2)


def inbox(z) -> bool:
    return 0 <= z[0] < N and 0 <= z[1] < N


def main() -> None:
    states = [(a, b) for a in range(N) for b in range(N) if in_strip(a, b)]
    S = set(states)
    bad = sum(1 for z in states if not in_strip(*f(z)))
    image = {}
    for z in states:
        y = f(z)
        if y in image:
            bad += 1
        image[y] = z
    heads = [z for z in states if z not in image or not inbox(image[z]) or image[z] not in S]
    # cycles: states never reached from a head
    on_chain, chains = set(), {}
    for h in heads:
        z, steps, path = h, 0, []
        while inbox(z):
            path.append(z)
            on_chain.add(z)
            z = f(z)
            steps += 1
        chains[h] = (steps, z, path)
    cyc_states = [z for z in states if z not in on_chain]
    seen, cycles = set(), []
    for z in cyc_states:
        if z in seen:
            continue
        c, y = [], z
        while y not in seen:
            seen.add(y)
            c.append(y)
            y = f(y)
        cycles.append(len(c))
    print(f"strip states in box {len(states)}; check failures {bad}; cycles {sorted(cycles)}; "
          f"chains {len(chains)}; longest chain {max(s for s, _, _ in chains.values())} steps incl. exit")
    head_of = {z: h for h, (_, _, path) in chains.items() for z in path}
    joins = []
    for h, (steps, exit_state, _) in chains.items():
        y, t = exit_state, 0
        while t < CAP:
            y = f(y)
            t += 1
            if inbox(y):
                joins.append((t, exit_state, y, y in chains))
                break
    heads_hit = [j[2] for j in joins]
    latest = max(joins)
    print(f"joins within {CAP}: {len(joins)}; distinct heads hit {len(set(heads_hit))}; all at heads "
          f"{all(j[3] for j in joins)}; latest at step {latest[0]} from exit {latest[1]} to {latest[2]}; "
          f"paths of joined chains {len(chains) - len(joins)}")
    # closed components among the joins
    nxt = {}
    for h, (_, exit_state, _) in chains.items():
        for t, e, y, _ in joins:
            if e == exit_state:
                nxt[h] = y
    closed = 0
    for h in chains:
        z, k = h, 0
        while z in nxt and k <= len(chains):
            z = nxt[z]
            k += 1
            if z == h:
                closed += 1
                break
    print(f"heads lying on a closed join component: {closed}")
    mark = (7, 5)
    h = head_of[mark]
    steps, exit_state, path = chains[h]
    i = path.index(mark)
    print(f"mark {mark}: head {h}, {i} steps from head, {steps - i} more to exit {exit_state}")
    y, t = exit_state, 0
    while True:
        y = f(y)
        t += 1
        if inbox(y):
            break
    print(f"  returns after {t} step(s) to {y}, head of a chain: {y in chains}")
    s2, e2, _ = chains[y]
    print(f"  that chain exits after {s2} steps at {e2}")
    z = e2
    back = None
    for t in range(1, CAP + 1):
        z = f(z)
        if inbox(z) and back is None:
            back = t
    print(f"  from {e2}: first re-entry within {CAP} steps: {back}; first coordinate bit length after "
          f"{CAP} steps {z[0].bit_length()}")


if __name__ == "__main__":
    main()
