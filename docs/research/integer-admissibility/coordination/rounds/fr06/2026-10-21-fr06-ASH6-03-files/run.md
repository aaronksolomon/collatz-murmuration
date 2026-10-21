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


## Exact all-short execution result: nonfiring on every one of 124 bands

The preregistered \`python3 harmonic_short.py\` completed without assertion failure (Python 3 standard library and exact fractions). Script SHA-256 \`70f5488dc6253d954491bcd71522cec907f84b71bc2c0061549cce87621005dc\`; 124 output rows over exactly 58,280 declared formal strata; local JSON SHA-256 \`5ead8486aafcf0b8ba3490f55b74e90f782b2bfc8ee9fd547b510f216523c863\`, local console SHA-256 \`d6c12d59fdf07507d8f6e1766378d7cc345d8810fede69714a91ce4c648658d9\`. Full 124-row JSON is **local-only**, regenerable from the committed deterministic script; its SHA identity is recorded here. No source, numerical root, head, complete trajectory, integer candidate or Lean instance was enumerated.

**Exact rational decision:** For every $\ell=1,\ldots,31$ and $J=72,73,74,75$, with $B^{\rm harm}_{\ell,J}$ the *outer upper* computed from ASH6/03 A.4,
\[
\boxed{1+B^{\rm harm}_{\ell,J}>\frac65\,c_0\,2^J.}
\tag{ASH6-03-compute.1}
\]
This is 124 exact rational comparisons. The **smallest** ratio $(1+B^{\rm harm}_{\ell,J})/(c_0 2^J)$ occurs at $(\ell,J)=(31,75)$ and is approximately $1.217723653>6/5$. The strongest case has exact
\[
B^{\rm harm}_{31,75}=
\frac{6831218842589301114239}{38507852687360},
\quad
B^{\rm adapt}_{31,75}=
\frac{27882982399685281287}{157174908928}.
\]
Its calculated improvement relative to adaptive capacity is only about $1.64\cdot10^{-5}$; its implied root cutoff remains $x/2^{71}<19.483579$, weaker than the already licensed $x/2^{71}<16$. The candidate harmonic upper does **not** exclude any selected length or any root subinterval for $\ell=1,\ldots,31$.

**Scope of the nonfiring statement:** (ASH6-03-compute.1) says the **tested source-only upper** fails to contradict the compulsory lower even at the upper endpoint of each entire root band. It is *not* a lower bound on the mass of an attained physical carrier, or an impossibility theorem for all numerical-source approaches. It proves that this particular rational harmonic relaxation makes no new exclusion progress on the short selected classes. No contrary expansion or retuned target was run.

## Separate narrowly preregistered follow-up: the $K=1$ bottleneck

**Status at registration: before additional execution**. The previous all-short comparison shows the aggregate harmonic correction is tiny at $\ell=31,J=75$ despite large formal $K$ in some strata. Test whether the part of the original **unweighted A.4 upper** from *only* $K=1$ strata already exceeds $c_0\,2^{75}$, which would show that *any improvement confined to trimming $K>1$ terms without restricting the $K=1$ stopped-code inventory cannot make this particular additive upper conflict*.

Exactly declared scope: $\ell\in\{25,26,27,28,29,30,31\}$, $J=72,73,74,75$, 47 runs, ten heights = **13,160** formally declared $(\ell,J,r,h)$ entries, all subsets of the earlier run. For each entry recompute exact $H,K,N_\pm,b(v)$ and split the exact upper A.4 into $B_{K=1}$ and $B_{K>1}$. Record the exact fractions at selected $(31,75)$, check $B_{K=1}+B_{K>1}=B^{\rm adapt}$ from the previous exact JSON for all 28 pairs, and compare $1+B_{K=1}$ against $c_0 2^J$ (the upper-end lower) as an **arithmetic capacity partial-sum test**, not a physical carrier. Do not mistake an individually nonfiring $K=1$ upper for a lower bound on all possible source capacities. Script \`python3 k1_bottleneck.py\`, Python 3 exact fractions/standard library only; no trajectory or root search, no external execution. If the $K=1$ partial upper is not itself above the compulsory lower, report that this simple bottleneck claim fails and identify the first stronger needed analysis. New local output and source hashes follow the run.
