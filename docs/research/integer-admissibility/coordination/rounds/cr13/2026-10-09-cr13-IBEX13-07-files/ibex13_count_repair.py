"""Exact, bounded R13.4 counterexample; not a cycle search.

Source audit: BOBCAT13/13 B13-R13.4 and binary-gap repair (IBEX13-CB1).
"""
from __future__ import annotations


def height_paths(u: int, k: int, *, require_binary_gap: bool) -> tuple[int, str]:
    if not (u > 0 and 0 < k < u):
        raise ValueError("Require 0 < k < u")
    paths = [1, 0]  # H_0 = 0; height alphabet is {0,1}
    clock: list[str] = []
    for t in range(u):
        c = ((t + 1) * k) // u - (t * k) // u
        clock.append(str(c))
        nxt = [0, 0]
        for h in (0, 1):
            for h_next in (0, 1):
                b = c + h - h_next
                if b >= 0 and (not require_binary_gap or b <= 1):
                    nxt[h_next] += paths[h]
        paths = nxt
    return paths[0], "".join(clock)  # H_u=0


def lucas(n: int) -> int:
    a, b = 2, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def main() -> None:
    u, k = 17, 10
    all_legal, clock = height_paths(u, k, require_binary_gap=False)
    binary_gap, clock2 = height_paths(u, k, require_binary_gap=True)
    determinant = 2 ** (u + k) - 3**u
    L18 = lucas(18)
    assert clock == clock2 == "01010110101101011"
    assert determinant == 5_077_565 > 0
    assert all_legal == 5_832 and binary_gap == 485
    assert L18 == 5_778
    assert all_legal > L18  # phi^18 < L18 because (1-phi)^18 > 0
    print(f"u={u}, k={k}, D={determinant}, c={clock}")
    print(f"unrestricted legal height<=1: {all_legal}")
    print(f"restricted binary-gap height<=1: {binary_gap}")
    print(f"Lucas(18)={L18}; phi^18 < {L18} < {all_legal}")
    print("RESULT: B13-R13.4 false as all-legal statement; binary scope not refuted")


if __name__ == "__main__":
    main()
