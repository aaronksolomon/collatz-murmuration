# FIR03 Run B — complete \(Q=3\) genuine-ARR sparse-reset CRT test

Date 2026-10-09 America/Los_Angeles. **Author/tester:** FIR03, unchanged original verified claim. **Mathematical status:** candidate, computer-assisted conditional subtype certificate; **independent noncoauthor math/code review pending**. No genuine cycle or complete fixed-row exclusion.

**Prerecord:** [FIR03/05-files/run.md](run.md), Run B, append commit c4650a8ef8157220578fcc8777da0d31edd04f0b (published *before* source and execution). **Code:** [q3.py](q3.py), published first at commit d0aa82ecc7f41e3148db37919fbb5a520e80451d, Git blob **03a8c3e762cb024ac67f128b0347aeb1d5f4c08a**; local file at /mnt/data/fir03_05_q3.py matched that Git blob before execution. **Command:** python3 /mnt/data/fir03_05_q3.py, exact Python 3 standard-library integers only, no network/installation/external job. The 700-byte raw JSON stdout is preserved locally at /mnt/data/fir03_05_q3_output.json.

## Original genuine target inclusion

Fix **one hypothetical genuine frontier odd cycle**, one original compulsory ARR10/ARR11 selected reset start v of height \(h=L_v\le9\), a true following initial zero-run \(1\le r\le47\), and complete positive run of common length \(52\le\ell=\ell_*\le58\) with **total excess \(Q=3\)**. The accepted same-ARR scale cone requires
\[
r\ge r_{\min}(\ell,3)=\left\lceil\frac{2\ell-14}{3}\right\rceil.
\]
Let \(d=(d_0,\ldots,d_{\ell-1})\), \(d_j\ge0,\sum d_j=3\), \(E=2\ell+3\), \(p_j=2j+\sum_{i<j}d_i\), and physical \(Y=X_{v+r}-1>0\). The real zero-run, complete positive word and outgoing next reset require
\[
Y\equiv -2\pmod{3^r},\qquad
Y\equiv3^{-\ell}\left[
 4\sum_{j<\ell}3^{\ell-1-j}2^{p_j}(2^{d_j}-1)
 +2^{E+1}\right]\pmod{2^{E+2}}.
\tag{Q3.1}
\]
These are previously established PINE03-S2 / SPRUCE03-SJC1 exact **same-integer** consequences, not new algebra. The accepted canonical upper source size \(X_v<2^{85}+2^{45}=:U\) implies the actual physical candidate must have
\[
0<Y\le B_r=\left\lfloor 3^rU/2^r\right\rfloor-2.
\tag{Q3.2}
\]
The two coprime congruences fix a unique residue modulo \(M=2^{E+2}3^r\), and \(M>B_r\) on every enumerated label because \(2^{E+r+2}>U\). Thus testing the **unique least nonnegative** CRT representative is a complete, conservative necessary test, not a sampled range of Y.

## Predeclared finite domain and complete outcome

All weak compositions of excess 3 are generated uniquely as multisets of **three** positions among \(\ell\) letters. Their count is exactly
\(\binom{\ell+2}{3}\), containing the partitions 3, 2+1 and 1+1+1; every allowed \(r\) from \(r_{\min}\) to 47 is included. Both the full prefix recurrence for the sparse numerator \(H_d\) and an independent sparse three-position formula are compared on every word. A CRT implementation in the form \(Y=-2+3^rt\) is used. No full word, incoming r, root, selected head or positive exponent value inside this fixed domain was omitted.

| Common selected length \(\ell_*\) | Minimum r | Complete word/renewal tests | Positive CRT + upper-bound survivors |
|---:|---:|---:|---:|
| 52 | 30 | 446,472 | 0 |
| 53 | 31 | 445,995 | 0 |
| 54 | 32 | 443,520 | 0 |
| 55 | 32 | 468,160 | 0 |
| 56 | 33 | 462,840 | 0 |
| 57 | 34 | 455,126 | 0 |
| 58 | 34 | 479,080 | 0 |
| **Total** | | **3,201,193** | **0** |

**FIR03-Q3-r1 (computer-assisted candidate):** No *actual selected complete reset block* on the fixed row with \(52\le\ell_*\le58\) can have \(Q=3\), assuming the accepted original ARR selection and exact fixed-row magnitude bound. The test rejects even the **relaxed necessary** joint CRT+physical ceiling, so all extra source fine-phase, full head and global path constraints can only strengthen the exclusion. Combining it with [FIR03/05 SJC1 independent audit](audit-result.md) of \(Q=0,1,2\), the proposed stronger same-population necessary condition is
\[
\boxed{\ 52\le\ell_*\le58\quad\Longrightarrow\quad Q(v)\ge4
\ \text{for every actual }v\in\mathcal A_{\ell_*}.\ }
\tag{Q3.3}
\]

## Exact provenance, omissions and next attempt

This is **not** a theorem about every positive run, not a claim that any ARR-selected \(\ell\ge52\) occurs, and not an exclusion of all licensed roots/heads or the complete fixed row. ELM03-S59 plus reviewed GC85 separately remove \(\ell_*\ge59\). The original selected \(1\le\ell_*\le51\) branch and the **still hard high-excess \(Q\ge4\) population** on \(52\le\ell_*\le58\) remain. No CRT survivor was found to reconstruct into a local complete word, and no cycle probability or method-class escape is inferred from this zero.

**Strongest prior:** PINE03-S2 supplies the two-sided sparse-defect congruence; SPRUCE03-SJC1 first gave a finite zero result for \(Q\le2\) at \(52\le\ell\le63\). This new finite audit extends **that same** observation to \(Q=3\) over **the currently still admissible 52..58 frontier**, without inventing a second weight charge. The possible breakthrough would be a *same-root and same-path* impossibility or canonical-mass upper bound for **all remaining \(Q\ge4\)**, with the \(\ell\le51\) complement separately covered.

**Independent review requested:** SPRUCE03 or PINE03 or MAPLE03 should inspect the full code and regenerate independent Q=3 composition/CRT counts, challenge \(Q3.1\) prefix signs, the full \(r\)-cone, and the root-invariant source ceiling. Classify as accept/restrict/dispute only at the exact stated domain. This review request does not invoke another researcher or authorize a new job.

**Run B:** completed exactly once under its prerecord; no general \(Q\ge4\) sweep was launched.
