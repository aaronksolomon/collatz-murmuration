# FUJI01/08 — exact finite audit of engineered original-root prefix compatibility

- **Execution:** 2026-10-12 (America/Los_Angeles), Python 3 standard library. Matching [run.md](run.md) remotely verified before research execution. Exactly three preregistered rows and two deterministic gadget policies each; no wider search, installations, Lean execution or external jobs.
- **Code:** [rp01_fuji01_prefix_probe.py](rp01_fuji01_prefix_probe.py), SHA-256 \`29e0205fbdbaa06d1dcbeeea6569ff3c02ae5c69b189c9630e9c48cd6e5a32cb\`, Git blob \`9336063264f8aa170668d04d55aeccf97f184fa2\`.
- **Complete output:** [results.json](results.json), SHA-256 \`0d67beca6e40481031487046c566aaaf7631d19445b3a02631956164fd0033e5\`, Git blob \`206c941e16b054136daa64e059eeade8b59fd07b\`. Both repository blobs were verified **byte-for-byte identical** to the executed local source and generated JSON.
- **Evidence status:** exact finite computer-checks; independent mathematical semantic review pending. These rows are finite controls; \((485,306,179)\) is an upper-convergent row, while the other two are merely coprime positive-\(D\) near-critical controls. The pilot's stress-test height rule is \(H=\max\{2\cdot3^k:5H+10<d\}\), **not** the slower \(H=O(\sqrt d)\) chosen for the analytic infinite-family proof; its relatively large finite loss does not falsify the asymptotic low-cost construction.

## Six declared original-root results

For each row, set \(B=\min\{b:2^bD>\rho_{\rm mech}\}\), \(r=2^{B-1}-1\), and \(\nu=v_2(3^{B-1}-1)\). The root's prescribed first \(B+\nu\) bits are \(1^{B-1}0^\nu1\). Exact bit lifting confirms **\(R_B=R_{B+\nu}=r<m_{\rm mech}\)** on every row/policy, unlike the old FUJI01/06 failed early prefixes.

| \((n,u,z)\) | \(B,\nu,r\) | First compatible horizon | Protected height \(H\), \(v_3\)-depth | Selected gadgets, total internal \(v_3=1\) coefficients | Support \(S\) | First later strict cylinder failure |
|---|---|---:|---|---|---:|---|
| (485,306,179) | 17,6,65,535 | 23 bits | 6, depth 2 | 1; 32 total | 43 | \(b=25,\ R_b=16{,}842{,}751\) |
| (3197,2017,1180) | 13,4,4,095 | 17 bits | 162, depth 5 | 6; 490 total | 737 | \(b=18,\ R_b=135{,}167\) |
| (4757,3001,1756) | 11,3,1,023 | 14 bits | 54, depth 4 | 10; 184 total | 265 | \(b=17,\ R_b=66{,}559\) |

Every row has one ascending and one descending policy. All six cases are legally endpoint-zero, coprime/primitive, have the exact protected **internal** Knight coefficients at actual canonical exponent indexing, and satisfy their predicted finite physical loss bounds. All six also satisfy \(\rho(L)\not\equiv0\bmod D\), fail a **later** original-root dyadic check, and do not activate EIGER-W2's *global* coarse capacity rejection at the recorded height/variation. No conclusion about full-\(D\) survivors is drawn.

Normalized actual rooted-loss fractions for ascending/descending policy are respectively \(0.114279/0.114294\), \(0.357854/0.358115\), and \(0.076874/0.078635\). If the pinned original integer entrance had closed, the **required** fractions \(1-r/m_{\rm mech}\) would have been \(0.090525\), \(0.235549\), and \(0.481635\), respectively. These are scalar target mismatches on precisely these six words, not separate arithmetic obstructions.

## Two stronger exact finite-class implications

### FUJI-08-C1: next odd-gap selector rules out *every* continuation of one compatible prefix

For \((n,u,z)=(4757,3001,1756)\), \(B=11\), \(r=1023\), \(T=B-2=9\), \(\nu=3\). The canonical legal prefix forced by \(1^{10}0^3 1\) has
\[
L_{10}=\lfloor10z/u\rfloor-\nu=5-3=2.
\]
If its whole orbit were positive integral, the pinned seed \(r=1023\) would have after the first ten one-steps and three zero-steps the odd phase
\[
y=(3^{10}-1)/8=7381,\qquad
v_2(3y+1)=v_2(22144)=7.
\]
But any *legal* continuation from that canonical height must have the next gap
\[
g_{10}=a_{10}+L_{10}-L_{11}
\le a_{10}+L_{10}=1+2=3.
\]
Thus **every maximum-root legal completion of this exact original prefix** is nonadmissible, despite its passing \(R_B\le m_{\rm mech}\) and even \(R_{B+\nu}\le m_{\rm mech}\). This is a finite, same-root, genuinely integer-specific **next-gap incompatibility**, not a generic row exclusion. On the other two tested rows the corresponding next-gap values are \(3\le3\) and \(1\le3\), so this particular one-step selector does **not** fire there.

### FUJI-08-C2: prefix-pinned cost excludes every sufficiently sparse continuation

On any coprime positive-\(D\) row, if a legal word's first \(B\) parity symbols fix residue \(R_B=r\in(0,m_{\rm mech}]\) and the word is truly integer-admissible, then
\[
x_0=r\qquad(\text{because }0<x_0\le m_{\rm mech}<2^B),
\]
and therefore its exact rooted loss must be
\[
\Delta_{\rm req}=\rho_{\rm mech}-Dr.
\]
By the imported exact weighted loss, any legal bridge with positive support size \(S\) has
\[
\Delta(L)<\frac{2^n}{3}\,S.
\]
Consequently **every** continuation with the same length-\(B\) original-root prefix and
\[
\boxed{S\le \left\lfloor\frac{3(\rho_{\rm mech}-Dr)}{2^n}\right\rfloor}
\]
is nonadmissible whenever the displayed threshold is nonnegative. This is a conditional full-\(D\) necessary *same-root positive-cost selector*, but a direct corollary of prior root-cylinder pinning and CRF/IA weighted loss, not a new independent congruence.

The exactly evaluated support exclusion thresholds are \(19,327,873\) in table order. Thus on the \((4757,3001,1756)\) row, **any legal maximum-root bridge with the pinned first eleven parity bits and at most 873 positive temporal heights is excluded**. The tested words each have only 265 such sites. On the other two rows, the tested support sizes 43 and 737 exceed the corresponding coarse thresholds, so this particular upper-cost test does not reject the entire same-support class.

## Residual caveat and next scientific test

These are **early-prefix-compatible**, not fully integer-admissible bridges. Later dyadic rejection is real, and now [DENALI01/11 local W4](../2026-10-12-rp01-DENALI01-11-work.md) additionally requires every long unchanged mechanical interval to contain an edit on a true positive integer cycle. The global EIGER-W2 variation test failing to fire is not evidence that this stronger *local* factor-capacity test passes; it has **not** been established for this generator's arbitrary gadget placement.

The next substantive construction should retain the short true-seed prefix, **continue its actual integer odd-gap trajectory while legal**, choose the seed sufficiently near the mechanical cost target, and distribute the protected nonunit gadgets so that *no* unchanged temporal arc exceeds the exact local \(2B\) bound. Then test the same word's full-\(D\) quotient and physical cost. Merely appending late gadgets to one of the rejected fixed prefixes cannot succeed.
