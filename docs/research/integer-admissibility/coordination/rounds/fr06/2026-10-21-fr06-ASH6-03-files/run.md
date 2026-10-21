# ASH6/03 — preregistered short selected-length harmonic occupancy audit

Author: **ASH6**. Date: **2026-10-21, America/Los_Angeles**.
Status when registered: **before any ASH6/03 numerical execution**.
Owned theorem [ASH6/03](../2026-10-21-fr06-ASH6-03-work.md), first work publication \`ea50aeec9f26fa3638492a0ac6ede4597498a025\`.
Source: FR05-R1.3/R1.4/R1.5, ASH6/01 A.1–A.4 and B.1–B.2, ASH6/03 A.1–A.4. The independently reviewed ASH6/01 conditional formulas and pending author-only ASH6/02 numerical results remain separate.

## Research hypothesis / prediction fixed before test

The rational \(g(K)=\min(K,7K/10+1/2)\) improves the actually attained \(\ell\le31\) stopped-code inventory enough to cut at least one upper licensed root subinterval without discarding any actual original selected source. Especially test \(\ell=31,J=75\), where the previous A.4 source upper is $\approx177.4$ million, versus the maximum selected lower near $c_0 2^{75}\approx145.68$ million. Contrary result: no short selected length obtains an improved partial root bound; record largest surviving source-capacity margin and precise missing phase/word/image gate.

## Exactly bounded execution

Domain: \(\ell=1,\ldots,31\); \(J\in\{72,73,74,75\}\); \(r=1,\ldots,47\); \(h=0,\ldots,9\). **Exactly 58,280 formal $(\ell,J,r,h)$ strata**, not actual roots, records, full cycles or random samples. Within each, $R=r+\ell$, $H=\min(h+J,r+2\ell)$, $L=H-r$, integer $K=2^{h+J-H}$, $q_c,q_\pm,\tau$ as FR05-R1.5, $N(L,q)$ as FR05-R1.4. The low and high inventories are nested; impossible/empty strata contribute zero. Calculate both ASH6/01 A.4 \(B_\text{adapt}\) and ASH6/03 A.4 \(B_\text{harm}\), each as **exact rational** fractions, plus the strict comparisons \(1+B<c_0\,2^{J-1}\) (whole band) and \(x<(1+B)/c_0\) against the actual band range. No outward-rounding approximation is necessary: $g,b,N,c_0$ are rational. Each term must satisfy $B_\text{harm}\le B_\text{adapt}$; otherwise stop and withhold claims.

Program: \`python3 harmonic_short.py\` in the matching evidence directory, Python 3 standard library only, \`fractions.Fraction\`, integer combination counts with memoization and JSON. Source and output identities to be appended upon execution. No new packages, external jobs, Lean, git trees/branches, generic or exhaustive root search. Resource bound ~60,000 constant-size stratum arithmetic evaluations and at most 58,280 inventory lookups per phase side; each exact $K$ is represented by one power-of-two integer, **not** enumerated by its number of candidate lifts. Nothing runs in parallel or in the background.

Check the **same** original compulsory population and one root throughout, and count the phase-zero source at most once. Record all $(\ell,J)$ rows, including nonfiring and dominated bounds, compare the strongest prior FR05 (35–40 unaffected by this script) and ASH6/02's 32–40 root ceilings. Do not claim selected length exclusion unless every allowed band root is eliminated by a strict lower-vs-upper contradiction, including valid full-band roots and root/head coverage. A new root cap requires independent semantic and exact-computation review to be treated as accepted.

## Outcome

Pending the described execution. Preserve this preregistration and append run results without rewriting its scope or prediction.
