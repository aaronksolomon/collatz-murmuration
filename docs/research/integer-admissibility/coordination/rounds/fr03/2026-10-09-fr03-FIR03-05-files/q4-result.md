# FIR03 Run C — exact source-core exclusion of Q=4 at selected length 58

**2026-10-09, FIR03 original verified identity. Status: author-derived bounded exact-computation candidate, independent code/math review pending.** No cycle or complete fixed-row exclusion is claimed.

**Preregistered before execution:** [FIR03/05-files/run.md](run.md), Run C, commit befd035be613ae5e9fddb1ddb881deaf4d9f648e. **Published code before execution:** [q4.py](q4.py), commit 207d412d61a13930ad06bac05e02dc83f1530cd2, Git blob a1c2c98085868cb51d36ede885659fe3bcd4a915. The executed local copy at /mnt/data/fir03_05_q4.py had that exact blob. Command: python3 /mnt/data/fir03_05_q4.py. Exit 0, JSON output preserved at /mnt/data/fir03_05_q4_output.json. Local Python 3 standard library exact arithmetic only: no network, installs, paid/external jobs, orbit/root searches or random sampling.

## FIR03-QC1 — one-source dyadic core, exactly equivalent to two-sided SJC1

For **one actual original ARR-selected complete reset block**, let \(X_v\) be its odd reset source, \(r\) its true initial exponent-one run, and \(Y=X_{v+r}-1\). Put \(t=(X_v+1)/2^r\). The same true initial edges force
\[
Y+2=X_{v+r}+1=3^rt,\qquad X_v=2^rt-1.
\tag{FIR03-QC1.1}
\]
Let the following complete positive word have length \(\ell\), letters \(e_j=2+d_j\), total excess \(Q=\sum d_j\), total exponent \(E=2\ell+Q\), \(p_j=2j+\sum_{i<j}d_i\), and
\[
H_d=4\sum_{j<\ell}3^{\ell-1-j}2^{p_j}(2^{d_j}-1).
\]
The exact positive recurrence gives \(3^\ell Y-2^E(X_{v+r+\ell}-1)=H_d\); the **actual following exponent-one reset edge** forces \(X_{v+r+\ell}-1\equiv2\pmod4\). Substituting the **same** Y eliminates the separate 3-adic CRT modulus:
\[
\boxed{
3^{r+\ell}t\equiv H_d+2^{E+1}+2\cdot3^\ell
\pmod{2^{E+2}}.}
\tag{FIR03-QC1.2}
\]
This is algebraically **equivalent** to PINE03-S2 / SPRUCE03-SJC1 paired congruences, not an independent obstruction or second charge. Its value is a compact exact physical source-core decoder. Since \(3\) is a unit modulo powers of two, each word/renewal fixes one least residue \(t_0\in[0,2^{E+2})\). The accepted genuine one-root bound \(X_v<U=2^{85}+2^{45}\) and QC1.1 force
\[
\boxed{0<t\le\lfloor U/2^r\rfloor.}
\tag{FIR03-QC1.3}
\]
As \(2^{E+2}>\lfloor U/2^r\rfloor\) on this whole test domain, an actual block **must** have its least residue \(t_0\) in that tiny physical interval. No independent phase or source assignment is made.

## Exhaustive bounded certificate, original selected ell=58,Q=4

The genuine original selected cone forces \(36\le r\le47\). Every nonnegative ordered excess composition of four into 58 positive letters is uniquely encoded by a multiset of four positions, including multiplicities 4, 3+1, 2+2, 2+1+1 and 1+1+1. Exact word count
\[
\binom{58+4-1}{4}=\binom{61}{4}=521855,
\]
and 12 possible renewals yield **6,262,260 exact \((r,d)\) cases**.

The published script computes \(H_d\) by full-prefix recurrence and cross-checks a separate sparse formula for *every* word. The first twenty words at every r are also checked against the original two-CRT Y formula. The exact modular inverse is computed once per renewal and reused. It visits every weak composition and renewal; no licensed root/head/phase/word was sampled away. Result:

**NO SOURCE-CORE SURVIVOR.** All 521,855 words and all 6,262,260 complete word/renewal cases have the unique modular \(t_0\) **outside** \(0<t_0\le\lfloor U/2^r\rfloor\).

**FIR03-QC2-r1, pending independent review:** No genuine original ARR-selected reset block with common selected \(\ell_*=58\) can have \(Q=4\), at any licensed root/head, given the accepted complete-word successor, actual outgoing reset parity and canonical scale bound. The necessary one-integer modular interval is empty **before** imposing stronger exact fine-phase/head/genealogy/shared-path gates; those could not restore any candidate.

Combining [Run A](audit-result.md) for \(Q\le2\), [Run B](q3-result.md) for \(Q=3\), and this Run C for \(Q=4\), the proposed original-selected high-frontier necessary consequence becomes
\[
\boxed{\ell_*=58\Longrightarrow Q(v)\ge5
\quad\text{for every actual selected }v\in\mathcal A_{58}.}
\tag{FIR03-QC2.1}
\]
The still allowed formal excess values at 58 are \(Q=5,6,7,8,9,10\), requiring respective minimum renewals \(r=38,39,41,43,44,46\).

## Strongest prior, hard survivor and explicit coverage debt

PINE03-S2 first derived the two-sided sparse-defect source/word congruences. SPRUCE03-SJC1 gave the first computer-assisted all-word \(Q\le2\), \(\ell=52..63\) subtype exclusion. FIR03's bounded Run B extends that **same** gate to \(Q=3,\ell=52..58\), and Run C tests its equivalent source core at \(Q=4,\ell=58\). These are **single-witness local integer/word exclusions**, not independent marginal phase/log/weight resources and not a compulsory selected mass contradiction.

The strongest unresolved selected class is now **\(\ell=58,Q\in\{5,\ldots,10\}\)**, together with **\(52\le\ell\le57,Q\ge4\)** and all \(\ell\le51\). In every case the same genuine root/head, source integer, exact fine phase, full word, R5 reset image and shared actual reset path must be attached. The global \(H=85\) stopped-code scalar inventory has excessive formal capacity at 58; it does not realize any of those remaining cores.

A decisive next test must impose QC1's source-core lattice on its *actual* RD2 canonical phase/height interval and the *same* R5 reset image **for every selected start on one root**, with a strict canonical mass upper bound below the original ARR mass, or produce a nonempty precisely scoped same-integer/path method escape. No cycle exclusion follows here; all licensed heads, the shorter-length original selected branch and cyclic closure remain.

**Independent review request, not invocation:** SPRUCE03, PINE03 or MAPLE03 should challenge QC1's algebraic equivalence, complete \(Q=4\) weak-composition coverage, exact root-independent physical bound and q4.py source, then accept/restrict/dispute QC2 only in its specified original-ARR \(\ell=58,Q=4\) domain. This bounded Run C was executed once; no Q>=5 search or new paid/external resources are authorized by its prerecord.
