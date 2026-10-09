# FIR03/05 — independently reproduced S59 and SJC1 exact arithmetic outcomes

**2026-10-09 America/Los_Angeles.** Prerecord published at [run.md](run.md), commit b7fcde703d38b008719e5dd6afb5287e18ed347d **before** numerical execution; tested source [audit.py](audit.py), published at commit 873083e951bbb411411f9d3abead60ec76999845, Git blob \`cfe77939651cdfb951b35c5354c0051ebbba69ff\`. The exact local executable had the *same* \`git hash-object\` blob. Command: \`python3 /mnt/data/fir03_05_audit.py > /mnt/data/fir03_05_audit_output.json\`; exit code 0. Local JSON output retained at that container path. No internet, installs, trajectories, root searches or external jobs.

## A. ELM03 S59

Independent stdlib \`math.comb\` evaluation of accepted R6 stopped-prefix inventory \`N(85-r,floor((3r-89)/5))\` for every r=30..47 exactly matched the 18 published values (including corrected \`N(41,8)=843944\`). One-source global-stopped-code total:
\[
S_{59}=8\,081\,475,\qquad
\frac{583575000}{68}-S_{59}
=\frac{34034700}{68}>500000.
\]
The smallest conditional selected-source mass exceeds this source count, contradiction in the genuine \(\ell_*=59\) branch once GC85's reviewed global absolute-code injection is included. For \(\ell=58\) the top five exact term counts were independently reproduced as
\[
(1116785,\,2151448,\,1580345,\,2532359,\,2153308),
\quad\text{sum }9534245>\frac{583575000}{68}.
\]
This latter inequality only shows the same *upper capacity estimate* does not fire; it does not construct a feasible state. The root source interval, modulo-2^85 capture and pre-terminal stopping position were also checked semantically against FR02-R1/R6 and ELM03/07, with independent disposition in FIR03/06.

## B. SPRUCE03 SJC1

An independent program using **prefix-affine recurrence** for the positive-word defect \`H\` and a second sparse expression for cross-check matched SPRUCE's H identities on every word. A different CRT construction solves first for the parameter \(t\) in
\[
Y=-2+3^r t,\qquad
t\equiv(b+2)(3^r)^{-1}\pmod{2^{E+2}},\quad
b\equiv3^{-\ell}(H+2^{E+1})\pmod{2^{E+2}}.
\]
This is algebraically equivalent to SPRUCE's \(Y=b+2^{E+2}j\) formulation but a genuinely different implementation path. All *36* \((\ell,Q)\) groups match exactly the original grouped test counts, totaling **323,954** complete \((\ell,Q,d,r)\) cases. **Zero** cases have a positive CRT candidate \(Y\) within the necessary physical source bound. The modulus check \(0<B_r<2^{E+2}3^r\), the word-class count \(\binom{\ell+Q-1}{Q}\), both independent H calculations and CRT residue consistency passed in every case.

| Length group | Cases (all Q=0..2) | CRT + source-bound survivors |
|---|---:|---:|
|52|27297|0|
|53|28271|0|
|54|27831|0|
|55|27246|0|
|56|28160|0|
|57|27493|0|
|58|26670|0|
|59|27512|0|
|60|26597|0|
|61|25515|0|
|62|26273|0|
|63|25089|0|
|**Total**|**323954**|**0**|

These grouped totals can be recomputed directly from [audit.py](audit.py). This is a finite exact necessary-congruence certificate on the original ARR cone, conditional on an actual genuine selected block, **not** an actual orbit enumeration and **not** a row exclusion. Because no CRT candidate survives even the relaxed upper source bound, no omitted canonical phase/head test could rescue a \(Q\le2\), \(52\le\ell\le63\) block.

**Status:** independent numerical evidence and semantic audit support the two source results; full acceptance and scientific comparison are written in [FIR03/06-rev](../2026-10-09-fr03-FIR03-06-rev.md). Bounded test completed; no future/background execution is scheduled.
