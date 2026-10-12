# DENALI01/14 — eight exact two-sheet legal/nonunit finite checks

- **Owner:** DENALI01, RP01, 2026-10-12 America/Los_Angeles.
- **Pre-execution preregistration:** [run.md](run.md), on main at commit `bef740ee7340aea8ce934e56b0ee39d7907ffb31` before executing the defined domain.
- **Source:** [rp01_two_sheet_probe.py](rp01_two_sheet_probe.py), commit `a2f0f321f6c20655dcc54826cc246b42ba79f2dd`.
- **Command/environment:** `python3 /mnt/data/rp01_two_sheet_probe.py`, Python 3.13.5, Linux-6.18.44-x86_64-with-glibc2.41; Decimal 70-digit slope choice and otherwise exact Python integers and modular arithmetic, no new dependencies or external execution.
- **Domain:** exactly odd primes \(p=11,13,17,19,23,29,31,37\), \(u=2p\), \(z\) least odd integer strictly above \((\log_2 3-1)u\), \(C=2z-u\); no other tested rows. Each case built a **single original maximum-root legal** bridge with Knight height 2, its true gap/binary word, signed canonical \(Q_L^{\mathrm K}\), and exact rooted \(\rho(L)\bmod D\).
- **Status:** all eight finite cases passed the preregistered legality, coprimality, \(g\in[0,2]\), nonunit valuation, variation, factor-count and modular-character equivalence checks. These are finite corroborations of an independent analytic proof, **not** a proof of infinite family nonattainment or new positive integer cycle.

## Per-case input, structural checks and full-D remainder status

| \(p\) | \((u,z,n)\) | \(C=2z-u\) | \(V(L)=2C\) | Actual internal nonunit \(v_3=1\) count | \(g_{\max}\) | \(\rho(L)\bmod D=0\)? |
|---:|---|---:|---:|---:|---:|---|
| 11 | (22,13,35) | 4 | 8 | 4 | 2 | No |
| 13 | (26,17,43) | 8 | 16 | 8 | 2 | No |
| 17 | (34,21,55) | 8 | 16 | 8 | 2 | No |
| 19 | (38,23,61) | 8 | 16 | 8 | 2 | No |
| 23 | (46,27,73) | 8 | 16 | 8 | 2 | No |
| 29 | (58,35,93) | 12 | 24 | 12 | 2 | No |
| 31 | (62,37,99) | 12 | 24 | 12 | 2 | No |
| 37 | (74,45,119) | 16 | 32 | 16 | 2 | No |

Every case has \(u\) one-bits and total physical length \(n\), exact legal endpoints \(L_0=L_u=0\), positive \(D\), and a genuine primitive word from \(\gcd(n,u)=1\). The script also computes \(\gamma\) by Bézout \(au+bn=1\) as \(\gamma=2^a3^b\bmod D\), verifies \(\gamma^u=2,\gamma^n=3\bmod D\), and checks \(Q_L^{\mathrm K}(\gamma)=0\bmod D\iff\rho(L)=0\bmod D\). None of the eight returns zero.

## Exact number of distinct cyclic physical \(b\)-factors

The conservative preregistered analytic bound is \(p_w(b)\le6[8(b+1)+1]\). No result has been fitted to these finite counts.

| \(p\) | \(b=1\) | 2 | 3 | 4 | 5 | 8 | 12 | 16 | 20 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 11 | 2 | 4 | 7 | 11 | 13 | 19 | 23 | 27 | 31 |
| 13 | 2 | 4 | 7 | 11 | 13 | 16 | 20 | 24 | 28 |
| 17 | 2 | 4 | 7 | 11 | 14 | 23 | 31 | 39 | 45 |
| 19 | 2 | 4 | 7 | 11 | 14 | 20 | 24 | 28 | 32 |
| 23 | 2 | 4 | 7 | 11 | 13 | 20 | 31 | 39 | 47 |
| 29 | 2 | 4 | 7 | 11 | 14 | 20 | 24 | 28 | 32 |
| 31 | 2 | 4 | 7 | 11 | 13 | 19 | 23 | 27 | 31 |
| 37 | 2 | 4 | 7 | 11 | 14 | 23 | 31 | 39 | 47 |

These cases were too short for the rigorous odd-cylinder \(b=2+\lceil14.3\log_2n\rceil\) to give a selective exclusion; the intended **analytic asymptotic** result is based on a symbolic two-sheet factor bound for *all* \(b\), not induction from these samples.

## Falsifiers, residual target and status

The first numerical falsifier for **any** of the declared structural claims would have been: an illegal reconstructed temporal gap, wrong support/variation/nonunit coefficient, failure of the exact \(Q(\gamma)\leftrightarrow\rho\bmod D\) unit test, or an observed factor count exceeding the preregistered linear envelope. None occurred.

All eight finite full-\(D\) evaluations are **nonzero**; this is separate from the analytic eventual family-wide nonattainment proof. The row construction has bounded height and positive legal affine rational phases, but never establishes true integer phase genealogy. The candidate theorem and its strongest-source comparison will be recorded in DENALI01/14 work and require independent proof audit before integration. No general Collatz cycle exclusion, prime \(D\) supply, or method-class impossibility is asserted.
