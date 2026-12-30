"""CCR2/01 run Q3: forward masses of the signed (g, z) chain, against CAIRN1's enumeration M2."""
from collections import defaultdict


def step(g: int, z: int, e: int) -> tuple[int, int]:
    u, v = max(0, -g), max(0, g)
    f = (e + z) & 1
    g2 = g + f - e
    num = 3 ** (max(u + e, v + f) - max(u, v)) * z + 3 ** max(0, -g2) * f - 3 ** max(0, g2) * e
    if num % 2:
        raise ValueError("odd numerator")
    return g2, num // 2


def run(start: tuple[int, int], nmax: int) -> None:
    states: dict[tuple[int, int], int] = {start: 1}
    hit = fuse = 0
    for n in range(1, nmax + 1):
        new: dict[tuple[int, int], int] = defaultdict(int)
        hit *= 2
        fuse *= 2
        for (g, z), mass in states.items():
            for e in (0, 1):
                s = step(g, z, e)
                if s == (0, -1):
                    hit += mass
                elif s == (0, 0):
                    fuse += mass
                else:
                    new[s] += mass
        states = new
        if n in (10, 20, 26):
            scale = 2 ** n
            print(f"start={start} n={n} V={hit / scale:.6f} F={fuse / scale:.6f} "
                  f"open={1 - (hit + fuse) / scale:.6f} states={len(states)}")


def main() -> None:
    run((0, 1), 26)
    run((0, -1), 26)


if __name__ == "__main__":
    main()
