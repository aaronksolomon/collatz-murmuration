"""TIBER1/01 run 3: odd starts of degree <= 6 with long orbits (m = x^2+x+1 over F_2)."""
CAP = 200_000


def accel(g: int) -> tuple[int, int]:
    h = g ^ (g << 1) ^ (g << 2) ^ 1
    v = (h & -h).bit_length() - 1
    return h >> v, v


def follow(f: int) -> tuple[str, int, list[int], list[tuple[int, int, int]]]:
    d0 = f.bit_length() - 1
    g, steps, vs, marks = f, 0, [], []
    saved, power, lam = f, 1, 0
    mindeg = d0
    while steps < CAP:
        g, v = accel(g)
        steps += 1
        if len(vs) < 60:
            vs.append(v)
        d = g.bit_length() - 1
        mindeg = min(mindeg, d)
        if steps & (steps - 1) == 0:
            marks.append((steps, d, mindeg))
        if d < d0:
            return "descend", steps, vs, marks
        if g == f:
            return "cycle", steps, vs, marks
        lam += 1
        if g == saved:
            return "preperiodic", steps, vs, marks
        if lam == power:
            saved, power, lam = g, power * 2, 0
    return "cap", steps, vs, marks


if __name__ == "__main__":
    for f in range(1, 128, 2):
        outcome, steps, vs, marks = follow(f)
        print(f"start={f:#x} deg={f.bit_length() - 1} outcome={outcome} steps={steps}")
        if outcome == "cap":
            print("   v sequence:", "".join(str(v) if v < 10 else f"({v})" for v in vs))
            print("   (steps, degree, running min degree):", marks)
