"""Ledger C31 (COPPER-6): s_2(3^(2k)) and s_2(3^(2k+1)) against (3/2) s_2(3^k) (VR01 CRANE1, item 17).

Written from the ledger row and GCR4/01's description only; no author's code read.
Doubled margin of a child c of parent k: 2 s_2(c) - 3 s_2(3^k).  Prints failures for k >= 64,
the least doubled margins (and where), and the counts at k = 33.

  python3 copper6.py KMAX
"""

import sys


def main() -> None:
    kmax = int(sys.argv[1])
    s = [0] * (2 * kmax + 2)
    x = 1
    for e in range(2 * kmax + 2):
        s[e] = x.bit_count()
        x *= 3
    fails = [(k, c) for k in range(64, kmax + 1) for c in (2 * k, 2 * k + 1) if 2 * s[c] < 3 * s[k]]
    m_even = min((2 * s[2 * k] - 3 * s[k], k) for k in range(64, kmax + 1))
    m_odd = min((2 * s[2 * k + 1] - 3 * s[k], k) for k in range(64, kmax + 1))
    print(f"k=64..{kmax}: {kmax - 63} parents; failures {len(fails)} {fails[:5]}; least doubled margin "
          f"even child {m_even}, odd child {m_odd}; k=33: s2 = {s[33]}, {s[66]}, {s[67]}")
    last = max([k for k in range(1, 64) for c in (2 * k, 2 * k + 1) if 2 * s[c] < 3 * s[k]], default=None)
    print(f"largest failing k below 64: {last}")


if __name__ == "__main__":
    main()
