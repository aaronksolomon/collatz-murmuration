"""CCR1/02 run 1: the pair-chain recurrence against actual integer pairs."""

import random

STEPS = 400
PAIRS = 300
SEED = 20261231


def shortcut(x: int) -> tuple[int, int]:
    """One shortcut 3x+1 step; returns (image, parity)."""
    if x % 2 == 0:
        return x // 2, 0
    return (3 * x + 1) // 2, 1


def state_of(x: int, y: int, u: int, v: int) -> tuple[int, int]:
    g = v - u
    z = 3 ** max(-g, 0) * y - 3 ** max(g, 0) * x
    return g, z


def step(g: int, z: int, e: int) -> tuple[int, int, int]:
    """Recurrence: returns (g', z', f) for first parity e."""
    f = e ^ (z % 2)
    g2 = g + f - e
    if g >= 1:
        dh = f
    elif g <= -1:
        dh = e
    else:
        dh = max(e, f)
    num = 3**dh * z + 3 ** max(-g2, 0) * f - 3 ** max(g2, 0) * e
    if num % 2 != 0:
        raise ValueError("odd numerator")
    return g2, num // 2, f


def main() -> None:
    rng = random.Random(SEED)
    mismatches = 0
    parity_mismatches = 0
    checked = 0
    fused = 0
    for shift in (1, -1):
        for _ in range(PAIRS):
            x = rng.randint(1, 2**400)
            y = x + shift
            u = v = 0
            g, z = state_of(x, y, u, v)
            for _ in range(STEPS):
                x, e = shortcut(x)
                y, f_true = shortcut(y)
                u += e
                v += f_true
                g, z, f = step(g, z, e)
                if f != f_true:
                    parity_mismatches += 1
                if (g, z) != state_of(x, y, u, v):
                    mismatches += 1
                checked += 1
            if (g, z) == (0, 0):
                fused += 1
    assert step(0, 0, 0)[:2] == (0, 0) and step(0, 0, 1)[:2] == (0, 0)
    print(f"steps checked {checked}")
    print(f"state mismatches {mismatches}")
    print(f"parity mismatches {parity_mismatches}")
    print(f"pairs fused by step {STEPS}: {fused} of {2 * PAIRS}")
    print("fusion state (0,0) absorbing under both coins: yes")


if __name__ == "__main__":
    main()
