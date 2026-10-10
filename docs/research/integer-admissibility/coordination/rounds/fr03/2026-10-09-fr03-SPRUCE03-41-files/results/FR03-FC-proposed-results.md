# FR03 F-C — proposed source/phase stopped-code and physical-capture results

Date: 2026-10-09, America/Los_Angeles. **Status: PROPOSED FR03-local integration text, not canonical promotion or an adopted FR03 result.** Owner SPRUCE03; existing immutable claim token in [SPRUCE03/01](../../2026-10-09-fr03-SPRUCE03-01-work.md).

**Scope.** Dependency-ordered proof-bearing consolidation of independently reviewed PC75, CAP27, RUL2-A/B and APR1 on the *same hypothetical genuine* fixed frontier integer cycle and its *original* compulsory ARR10/ARR11 selected population. FR02 revision 2 remains the authoritative parent. The labels \`FR03-FC-R1\`–\`FR03-FC-R5\` are **provisional staging labels**; the FR03 integrator assigns final local result IDs and eliminates duplicative text. The fixed frontier row is **not excluded**.

**Source/review interface.** The exact file/blob and reviewed claim map is in [SPRUCE03/41 F-C proposal](../../2026-10-09-fr03-SPRUCE03-41-prop.md). The proposal explicitly holds TCH26/EX26 and other new combinations. This draft contains *only independently accepted source results* and standard consequence proofs.

## Common Result Context

**Imported proved (FR02 revision 2 C1–C6, R1/R5/R6).** Fix
\[
\begin{gathered}
(n,u,z)=(217976794617,137528045312,80448749305),\
 n=u+z,\quad \gcd(u,z)=1,\\
D=2^n-3^u>0,\quad \Lambda=2^n/3^u=1+\delta,\
0<\delta<2^{-40},\quad u\log_2\Lambda<\tfrac14 .
\end{gathered}
\tag{FR03-FC-C1}
\]
Assume **one genuine positive odd least-period \(u\) cycle** with canonical root \(x=X_0\),
\[
2^{71}\le \min_tX_t,\qquad 2^{71}+3\le x<2^{75},
\quad X_u=x,
\quad 2^{e_t}X_{t+1}=3X_t+1,\quad e_t\ge1.
\tag{FR03-FC-C2}
\]
The integral rooted bridge and genuine phase data are
\[
U_t=\lfloor tz/u\rfloor,\quad m_t=t+U_t,\quad q_t=[tz]_u,\quad
B_t=m_t-L_t,\quad e_t=B_{t+1}-B_t,\quad L_0=L_u=0,\ L_t\ge0 .
\tag{FR03-FC-C3}
\]
At each \(0\le t\le u\), set
\[
A_t=3^t2^{-B_t}
=2^{L_t+q_t/u}\Lambda^{-t/u}\quad(0\le t<u),\qquad
\theta_t=\frac{X_t}{A_tx}-1,\quad
w_t=\frac1{\Lambda A_t}=2^{-L_t-q_t/u}\Lambda^{t/u-1}.
\tag{FR03-FC-C4}
\]
Use the lifted integer/mechanical coordinates for a block crossing \(u\), with periodic \(X_{t+u}=X_t\), \(L_{t+u}=L_t\), \(A_{t+u}=A_t/\Lambda\); at the root \(X_0=x\) is an **equality**, not a strict nonroot corridor. For \(0<t<u\), \(0<\theta_t<\delta\).

**Imported proved actual original selection (FR02-R6).** Let \(\mathcal A_\ell\subseteq\{0,\ldots,u-1\}\) denote the **single actual ARR10/ARR11 compulsory selected reset population**. It has **one common** complete following positive-run length \(\ell\ge1\). Every selected source has an actual height \(h=L_s\le9\), a maximal initial \(r\) exponent-one reset run with \(1\le r\le47\), following ordered positive letters \(e_i=2+d_i\), \(d_i\ge0\), excess \(Q=\sum d_i\), and the **next** reset's actual exponent-one edge, with
\[
2\ell+5Q\le3r+29,\qquad
W(\mathcal A_\ell)=\sum_{s\in\mathcal A_\ell}w_s>
\vartheta W>F:=\frac{145893750}{17},\
\vartheta=\frac{7781}{5440000},\
W=\frac{3\delta x}{\Lambda}.
\tag{FR03-FC-C5}
\]
Here \(W>6\cdot10^9\) and the numeric lower \(F\) are from FR02-R6. No other PINE/ASH/FIR/OAK cohort is substituted. Every theorem below is a **necessary consequence if this genuine cycle exists**. There is **one** weight/clock resource; stopped-code, word, height and phase bounds must not be multiplied as independent mass costs.

For later coding let \(N(L,Q)\) be **exactly** the accepted FR02-R6.3 terminal-saturation first-crossing inventory, \(N(L,Q)=0\) when \(Q<0\):
\[
N(L,Q)=
\sum_{j=\lceil(L-Q)/2\rceil}^{\lfloor(L+1)/2\rfloor}
\binom{\min(Q,L-2j+1)+j-1}{j-1}.
\tag{FR03-FC-C6}
\]
Only viable actual first-crossing strata are used. Binomial coefficients with impossible parameters contribute zero.

## FR03-FC-R1 — Fixed-height physical interval and one absolute stopped-code source

**Status: Proved conditional, independently reviewed (PC75-A, ELM03/13).**

**Bound Result.** Let \(x\) be the **same** licensed root for two genuine nonroot phases \(1\le s,t<u\) of equal height \(h\). Put \(a=u^{-1}-\log_2\Lambda>3/(4u)>0\). Then every such actual integer state lies in one fixed-root, fixed-height interval:
\[
\boxed{
x2^{h+a}<X_s<x2^{h+1-a},\qquad
\operatorname{diam}I_h(x)<x2^h<2^{h+75}.}
\tag{FR03-FC-R1.1}
\]
For an actually attained first-crossing positive-word source code at precision
\[
H_h=h+75,\quad 0\le h\le9,
\tag{FR03-FC-R1.2}
\]
the accepted affine-prefix residue pins \(X_s\bmod2^{H_h}\). Thus at **fixed root, height and initial renewal**, one such stopped code represents **at most one genuine nonroot source**, across all chronological phases and source-oriented 55-cells.

**Proof.** Since \(\gcd(u,z)=1\), at nonroot \(1\le q_s\le u-1\) and \(0<s/u<1\). From FR03-FC-C4,
\[
X_s=x2^{h+q_s/u-s\log_2\Lambda/u}(1+\theta_s),\quad
0<\theta_s<\delta .
\]
Use \(q_s\ge1\), \(s/u<1\) for the lower bound and \(q_s\le u-1\), \((1+\theta_s)<\Lambda\) for the upper bound. The diameter is \(x2^h(2^{1-a}-2^a)<x2^h\) because \(a>0\). A stopped code through the genuine first crossing \(H_h\) determines its absolute dyadic source residue by the same affine numerator and first-disagreement lemma of FR02-R6.3: the unrecorded saturated crossing exponent does not occur in the numerator at this precision. Two distinct occurrences of the same code would differ by at least \(2^{H_h}\), contradicting the strict diameter. Least odd period forbids counting an identical integer at two genuine indices. \(\square\)

**Scope.** This code exists only when an **actual complete positive word crosses** \(H_h\); it is not imputed to a shorter word. At \(s=0\) use \(X_0=x\) and charge at most one canonical weight \(w_0=1/\Lambda<1\) separately. Formal codes need not be occupied.

## FR03-FC-R2 — Phase-conditioned source/exit-height capacity, selected \(\ell\le44\)

**Status: Proved conditional, independently reviewed (PC75-B/C, ELM03/13).**

**Bound Result.** On the genuine original \(\mathcal A_\ell\), define for \(1\le r\le47,\ 0\le h\le9,\ R=r+\ell\),
\[
\begin{aligned}
k&=\lfloor Rz/u\rfloor,\quad t=Rz-ku\in(0,u),\quad\tau=u-t,\quad
q_{\rm cone}=\left\lfloor\frac{3r+29-2\ell}{5}\right\rfloor,\\
q_{\rm lo}&=\min(q_{\rm cone},h+k-\ell),\qquad
q_{\rm hi}=\min(q_{\rm cone},h+k+1-\ell),\\
N_{\rm lo}&=N(h+75-r,q_{\rm lo}),\quad
N_{\rm hi}=N(h+75-r,q_{\rm hi}),\quad \beta=2^{-\tau/u}.
\end{aligned}
\tag{FR03-FC-R2.1}
\]
Whenever an actual selected positive word crosses \(H_h\), its unique selected source/height/phase/code lies in the physical source family of R1. At fixed \((r,h)\), its low and high true mechanical phase subsets \(q_s<\tau\), \(q_s\ge\tau\) obey
\[
m_{\rm lo}\le N_{\rm lo},\quad
m_{\rm lo}+m_{\rm hi}\le N_{\rm hi},\quad
W(\mathcal A_\ell\cap\{r,h\})
<2^{-h}\left[\beta N_{\rm hi}+(1-\beta)N_{\rm lo}\right],
\tag{FR03-FC-R2.2}
\]
aside from a single possible canonical root source.

For exact rational bounds define
\[
b(v)=
\begin{cases}
1-\frac47v,&0\le v\le\frac12,\\
\frac{13}{14}-\frac37v,&\frac12\le v\le1,
\end{cases}\qquad
B_\ell=
\sum_{r=1}^{47}\sum_{h=0}^{9}
2^{-h}\left[b(\tau/u)N_{\rm hi}+
(1-b(\tau/u))N_{\rm lo}\right].
\tag{FR03-FC-R2.3}
\]
For each selected \(\ell\ge45\), all viable actual words first cross \(H_h\) within their complete positive run and \(W(\mathcal A_\ell)<B_\ell+1\). The following exact arithmetic and monotone estimate hold:
\[
\begin{gathered}
B_{45}=\frac{125292584731082421473}{15403141074944},\quad
B_{46}=\frac{49363946710860102891}{7701570537472},\\
V_{47}:=\sum_{r,h}2^{-h}N\!\left(h+75-r,\,
\min\!\left(q_{\rm cone},h+\left\lceil\frac{(r+47)z}{u}\right\rceil-47\right)\right)
=\frac{1419368893}{256},\\
B_{45}+1<F,\qquad B_{46}+1<F,\qquad
V_{\ell+1}\le V_\ell\le V_{47}<F-1\quad(\ell\ge47).
\end{gathered}
\tag{FR03-FC-R2.4}
\]
Therefore, on **every** licensed root/head, the original selected common length satisfies
\[
\boxed{1\le\ell_*\le44.}
\tag{FR03-FC-R2.5}
\]

**Proof.** For an actual complete word its exit height is \(L_{s+R}=h+C_s-(\ell+Q)\ge0\), where
\(C_s=U_{s+R}-U_s=\lfloor(q_s+Rz)/u\rfloor\).
Since \(Rz=ku+t\), \(C_s=k\) for \(q_s<\tau\), otherwise \(k+1\). Its *own* excess Q is bounded by the same-source cone and appropriate exit-height cap \(q_{\rm lo/hi}\). Thus first-crossing code sets with low Q are nested inside those allowed at high Q. R1 injects **the union** of these sets into actual sources, proving the two source counts R2.2. Since each actual source weight is \(w_s<2^{-h-q_s/u}\), its high-region weight is below \(2^{-h}\beta\) and its low-region weight below \(2^{-h}\). Maximizing these weights subject to the nested code counts gives the last inequality in R2.2; it is not a product of independent phase and source capacities.

Convexity of \(2^{-v}\) and \(1/\sqrt2<5/7\) show \(2^{-v}\le b(v)\) for \(0\le v\le1\). As \(N_{\rm hi}\ge N_{\rm lo}\), substituting b preserves the upper. For \(\ell\ge45\), the genuine cone gives sufficiently large r that \(r+2\ell+Q\ge H_h\) while \(r<H_h\), so every viable actual complete positive word supplies its first-crossing code before its terminal edge finishes; R2.3 is target-covering for that length. The finite expression in R2.3 gives the exact first two fractions; the strictly positive \(\ell=45\) difference is
\[
F-(B_{45}+1)=
\frac{117247810920811760911}{261853398274048}>0.
\tag{FR03-FC-R2.6}
\]
For \(\ell\ge47\), \(q_{\rm cone}(\ell)\) is nonincreasing and \(h+\lceil(r+\ell)z/u\rceil-\ell\) is nonincreasing because \(0<z/u<1\). The unsplit N upper \(V_\ell\) is therefore nonincreasing. At \(\ell=47\) the exact displayed fraction is already below F−1; the accepted parent R6 bounds \(\ell\le63\), so every \(\ell\ge45\) is contradicted. One possible root selected source is charged once at weight \(<1\); no S129 root alternative is discarded. \(\square\)

**Compute Support.** The finite exact rational \(B_{45},B_{46},V_{47}\) obligation is discharged by the source \`SPRUCE03/20-files/cphase_code.py\` (blob \`1987d44e67d321817cf89681da78e1092fbe6de5\`) and its \`results.txt\`, independently recomputed with separate exact \`Fraction\` code and \`pc75_independent.log\` in ELM03/13-files. The closed formula and positive fraction in R2.6, rather than an empirical success rate, constitute the mathematical certificate. See the pinned WILLOW/ELM reviews in the proposal.

**Scope.** The conclusion bounds **only the one original selected complete following positive-run length**. It does not exclude every \(\ell\)-length positive word on an arbitrary trajectory, establish any root/head existence, prove full cycle nonexistence, or justify treating a different selected high-Q population as this one.

## FR03-FC-R3 — Root-uniform physical integer lifts and the exact phase/word interface

**Status: Proved conditional, independently reviewed (RUL2 A/B, OAK03/14; ASH03/16).**

**Bound Result.** Fix any actual first-crossing absolute source code \(c\) at \(H_h=h+75\) for one original reset source of height \(h\in[0,9]\), renewal r and genuine root anywhere in \(2^{71}+3\le x<2^{75}\). Its fixed affine-prefix dyadic class is \(X_s\equiv a(c,r)\pmod{2^{H_h}}\). Every physical selected integer lies in
\[
J_h=\left(\frac{2^{h+71}}{\Lambda},\,2^{h+76}\Lambda\right),
\quad |J_h|<2^{h+76}=2\cdot 2^{H_h},
\tag{FR03-FC-R3.1}
\]
so
\[
\boxed{\#\{X\in J_h\cap\mathbb Z_{>0}:X\equiv a(c,r)
\pmod{2^{H_h}}\}\le2.}
\tag{FR03-FC-R3.2}
\]
Restricted to candidate roots \(x<2^{74}\), that same class has **at most one** possible integer across the entire root strip. Both bounds count *possible* physical integer source values, not occupied selected starts.

For a proposed actual source integer \(X_s\), chronological index and height, its accelerated odd successor word is deterministic. It must realize the prescribed reset/positive-word length, the exact actual next-reset exponent one, state floor, legal canonical heights, and physical \(R5\) image **on this same X**. At a nonroot lifted time \(t=p+ku\), \(0<p<u\), its exact permitted numerical root lies in the rational interval
\[
\boxed{\frac{X_t}{\Lambda^{k+1}A_t}<x<
\frac{X_t}{\Lambda^kA_t}.}
\tag{FR03-FC-R3.3}
\]
At \(p=0\) retain \(X_t=x,\ L_t=0\). Intersect these **same-root** intervals with the actual S129 head/root conditions; nonempty intervals do not imply an attained legal integer root or shared cyclic orbit.

**Proof.** By C4, across every allowed root \(x\), \(\Lambda^{-1}2^{h+71}<X_s<\Lambda2^{h+76}\). The width is \(<2^{h+76}\) iff \(32\delta<\Lambda^{-1}\), implied by C1. Three distinct points with one residue modulo \(2^{H_h}\) would span at least \(2^{H_h+1}=2^{h+76}\). For \(x<2^{74}\), replace the upper envelope by \(2^{h+75}\Lambda\) and use \(16\delta<\Lambda^{-1}\), forcing width \(<2^{H_h}\). The phase tube follows from \(A_{p+ku}=A_p/\Lambda^k\), periodic \(X_{p+ku}=X_p\), and the strict nonroot corridor \(A_px<X_p<\Lambda A_px\). All successor/map conditions are necessary for one actual integer input; none is separately assigned. \(\square\)

**Scope.** This theorem provides its code and two-lift source normal form only **where the actual positive run reaches \(H_h\)**. R2 ensures such crossing on \(\ell\ge45\), but the currently live \(\ell\le44\) must use R4's conditional captured subset or R5's lower precision.

## FR03-FC-R4 — Compulsory genuine strong-code mass for \(27\le\ell\le44\)

**Status: Proved conditional, independently reviewed (CAP27-r1, WILLOW03/29).**

Define the **actual** nonroot selected captured and missed populations
\[
\mathcal A_\ell^{\rm cap}
=\{s\in\mathcal A_\ell:1\le s<u,\
E_s:=r_s+2\ell+Q_s\ge h_s+75\},\quad
\mathcal A_\ell^{\rm miss}
=\{s\in\mathcal A_\ell:1\le s<u,\ E_s<h_s+75\}.
\tag{FR03-FC-R4.1}
\]

**Bound Result.** Set
\[
r_{\min}(\ell,Q)=\max\!\left(1,
\left\lceil\frac{2\ell+5Q-29}{3}\right\rceil\right),\quad
h_{\min}(\ell,Q)=r_{\min}(\ell,Q)+Q+2\ell-74 .
\tag{FR03-FC-R4.2}
\]
For every genuine \(\ell\in[27,44]\), the following **same actual selected population** bound holds uniformly on all licensed roots/heads:
\[
\begin{aligned}
W(\mathcal A_\ell^{\rm miss})&<U_\ell,\\
U_\ell&=
\sum_{\substack{Q\ge0\\h_{\min}(\ell,Q)\le9}}
\binom{\ell+Q-1}{Q}
\left(10-\max(0,h_{\min}(\ell,Q))\right)
\,2^{-h_{\min}(\ell,Q)},\\
U_{\ell+1}&\le U_\ell\le U_{27}
=\boxed{\frac{14580805}{8}}.
\end{aligned}
\tag{FR03-FC-R4.3}
\]
Hence, allowing **at most one** possible selected root-phase source of weight \(<1\),
\[
\boxed{
W(\mathcal A_\ell^{\rm cap})>
F-U_\ell-1\ge F-\frac{14580805}{8}-1
=\frac{919276179}{136}>6{,}759{,}383,\quad
27\le\ell\le44.}
\tag{FR03-FC-R4.4}
\]
Every actual source counted on the left **really reaches** \(H_h\) during its true positive run, so R3 supplies its same-source at-most-two physical integer candidate normal form. No code is assumed realized by any independently chosen integer.

**Proof.** Fix the one true complete word \((1^r,2+d_0,\ldots,2+d_{\ell-1})\), with exponent sum \(E=r+2\ell+Q\). Its endpoint has actual *following* exponent one, so its output is \(Y\equiv3\pmod4\); the full affine equation
\(2^E Y=3^{r+\ell}X_s+\rho_{\mathrm{full}}\)
forces one residue class for \(X_s\pmod{2^{E+2}}\). By the fixed-height PC75 interval R1.1, the number of **distinct actual** source integers of this same word and height is at most
\[
2^{\max(0,h+73-E)}.
\tag{FR03-FC-R4.5}
\]
There are exactly \(\binom{\ell+Q-1}{Q}\) ordered nonnegative excess words, with repeats allowed. An actually uncaptured source has \(E<h+75\), i.e.
\(r\le h+74-2\ell-Q\); the genuine cone forces \(r\ge r_{\min}\). For \(\ell\ge27\) this upper is always \(\le29<47\), so no renewal is omitted. If \(h\ge h_{\min}\) put \(D=h-h_{\min}\). At fixed \(\ell,Q,h\), summing the source-cylinder upper over the permitted renewals gives exactly
\[
\sum_{i=0}^{D}2^{\max(0,D-1-i)}
=2^D\qquad(D\ge0).
\tag{FR03-FC-R4.6}
\]
Each source contributes its **one true canonical weight** \(w_s<2^{-h}\). Multiplication by \(2^{-h}\) gives \(2^{-h_{\min}}\) for each allowed \(h\); summing \(h=\max(0,h_{\min}),\ldots,9\) yields U. Distinct actual selected sources have unique \(h,r,Q,\mathbf d\); formal word classes and phases are not multiplied as independently attained populations.

At \(\ell=27\), \(Q=0,\ldots,7\) are the only potentially missed excess totals. The eight exact term contributions to U are
\[
20480,\ 138240,\ 241920,\ 292320,\ 548100,\
339822,\ \tfrac{283185}{2},\ \tfrac{4272048\cdot3}{128};
\tag{FR03-FC-R4.7}
\]
their sum is \(14580805/8\). The final term is **exactly** \(100126+\tfrac18\), repairing a placeholder in CAP27's historical printed table without changing its theorem. For a fixed \(Q\le7\), increasing \(\ell\) increases \(h_{\min}\) by at least two, while the word-count ratio \((\ell+Q)/\ell\le34/27<4\). The height factor \(F(j)=(10-\max(0,j))2^{-j}\) obeys \(F(j+2)\le F(j)/4\); no new Q becomes admissible at larger \(\ell\). Hence U is nonincreasing on \(27\le\ell\le44\). Subtract the **same** missed and possible root weights from the accepted one compulsory \(W(\mathcal A_\ell)>F\) to obtain R4.4. \(\square\)

**Scope.** This is a genuine original-selected **lower bound on the H-captured subset**, *not* a contradiction or nonempty arbitrary code list. The root contributes at most one weight unit, even if it is not in the selection. The proposed result makes **no** unreviewed \(H_h\)-capture assertion for \(\ell\le26\).

## FR03-FC-R5 — Adaptive genuine physical-source code across \(1\le\ell\le44\)

**Status: Proved conditional, independently reviewed (APR1-r1, MAPLE03/14 r5).**

**Bound Result.** For an actual selected reset source of height \(h\le9\), renewal \(r\le47\), following complete positive length \(\ell\ge1\), define
\[
\boxed{H(h,r,\ell)=\min\{h+75,\ r+2\ell\}.}
\tag{FR03-FC-R5.1}
\]
This threshold satisfies \(r<H(h,r,\ell)\le E=r+2\ell+Q\). It is therefore crossed on a **real actual positive exponent letter** (possibly the final one), and the actual stopped prefix fixes the same integer source modulo \(2^{H(h,r,\ell)}\). Across **all licensed root octaves**, each such code supports at most
\[
\boxed{2^{\max(1,h+76-r-2\ell)}}
\tag{FR03-FC-R5.2}
\]
possible physical integer values; restricted to roots \(x<2^{74}\), at most
\[
2^{\max(0,h+75-r-2\ell)}.
\tag{FR03-FC-R5.3}
\]
For \(\ell\ge35\), the genuine selection cone guarantees the full high precision \(H(h,r,\ell)=h+75\) at **every** source height. For \(1\le\ell\le34\), the adaptive code retains target-inclusion where a hypothetical high-precision code may not physically occur; it need not have a small candidate list.

**Proof.** The actual \(r\) leading exponent-one edges have sum r and each positive letter adds at least two, so the first crossing of \(H\) exists during the actual positive run. Its affine prefix fixes the dyadic source class modulo \(2^H\) before the terminal overshoot is recorded. The whole-root height-h source interval R3.1 has width \(<2^{h+76}\), which is \(K2^H\) for \(K=2^{h+76-H}\). More than K distinct integers of a common \(2^H\) residue would have span at least \(K2^H\), impossible. Substituting the definition of H yields R5.2. On the narrower first-three-octave interval width \(<2^{h+75}\), the analogous count is \(2^{h+75-H}\), giving R5.3. The actual cone implies \(r\ge\max(1,\lceil(2\ell-29)/3\rceil)\), and at \(\ell=35\), \(r_{\min}=14\) so \(r+2\ell\ge84\ge h+75\); this persists for larger \(\ell\). \(\square\)

**Scope.** A code is an **actual word prefix**, not an assigned formal suffix; source integers, exact mechanical phase, full word, R5 image, licensed head and integral shared paths all remain on one witness. R4 is strictly more informative for compulsory original weight when \(27\le\ell\le44\); R5 is the correct *coverage fallback* for the genuinely short \(1\le\ell\le26\), not another additive capacity.

## Open boundary and source map

1. **The fixed frontier row and positive integer cycles remain unexcluded.** R2 restricts the **one original selected common** length to \(\ell\le44\); R4 forces a physically H-captured selected subpopulation for \(27\le\ell\le44\); R5 represents true source prefixes for all shorter lengths but gives no uniform small-lift budget.
2. **Not promoted here:** WILLOW TCH26 and SPRUCE EX26 obtain the same exact \(\ell=26\) terminal-height source-capacity formula \(191899329/32\) and lower captured-mass fraction \(1406310863/544\), with separate preregistered supporting computations. They are **author statements awaiting noncoauthor semantic/code review**, not an independent review merely because two similar implementations agree. Incorporate them into an **R4 successor** only after reviewing the changed source+terminal-height union and its full finite evidence. Likewise HCC1, SC28, symbolic count-LP and local synthetic head/packet constructions remain outside these promoted-source candidates.
3. **Imports, not duplication:** HP35-r2 head/packet root pinning (independently reviewed by ASH03/19 and SPRUCE03/39) and root-inclusive TCC1/TCC3 DAG capacity (independently reviewed by SPRUCE03/40) are separate F-G/MAPLE objects. A later jointly reviewed composition may combine R4 captured mass with one true shared head, *subtracting the early 35-index cost at most once*. It still needs a strict common-root, actual integer reset-path **upper bound**. A one-head/root singleton and two-integer source candidates do not by themselves exclude a cycle.
4. **No canonical extrapolation:** Every numerical inequality and selected \(\ell\) ceiling here uses the fixed row and accepted genuine ARR selection, not an arbitrary row. The generic finite affine/parity-cylinder identity is existing infrastructure and is not a new IA canonical theorem. No theorem is claimed for the fractional-envelope layer without a separately reviewed coordinate/scope transfer.

**Source map (exact pinned revisions).**

- Frozen parent [FR02 revision 2](../../../fr02/2026-10-08-fr02-CPR1-01-files/results/FR02-results.md), blob \`35d2b3d7cd865ab9a2922ee7a1b014b87813cfac\`.
- [PC75 source](../../2026-10-09-fr03-SPRUCE03-22-work.md), blob \`3846da3e9aea1806adf51da682844daee5d16314\`; [ELM independent acceptance](../../2026-10-09-fr03-ELM03-13-rev.md), blob \`fb156049b32d620258624ea9294ade4dae9f29f4\`; primary exact [code](../../2026-10-09-fr03-SPRUCE03-20-files/cphase_code.py), blob \`1987d44e67d321817cf89681da78e1092fbe6de5\`; [output](../../2026-10-09-fr03-SPRUCE03-20-files/results.txt), blob \`767d6919e5d38b89fdcc4e5b3692b82b929911f8\`; independent [code](../../2026-10-09-fr03-ELM03-13-files/pc75_independent.py), blob \`80df01be2529537134992ba5c0e123c9e7fa8b38\`; [independent output](../../2026-10-09-fr03-ELM03-13-files/pc75_independent.log), blob \`99f0e88692a6708888faea58380e7fdc921ea8b5\`.
- [RUL2 source](../../2026-10-09-fr03-SPRUCE03-25-work.md), blob \`f244d8cd84fd18f11e84826bcd05d6c9e6d96f8e\`, [scope correction](../../2026-10-09-fr03-SPRUCE03-26-rev.md), blob \`60cd4c60ef136fc0d90f3218f44ab6d89714a042\`; [OAK independent review](../../2026-10-09-fr03-OAK03-14-rev.md), blob \`dc1e633f2c68b254c6ca0ee7ffcb67d48b472d93\`; [ASH independent review](../../2026-10-09-fr03-ASH03-16-rev.md) (exact hash in proposal).
- [CAP27 source](../../2026-10-09-fr03-SPRUCE03-30-work.md), blob \`9c6d9b1cf5d66b3f6ecdf8428d7f2957c21801d5\`; [WILLOW independent acceptance](../../2026-10-09-fr03-WILLOW03-29-rev.md), blob \`116ceca1679ff9ee1f89d0258a9915d970800098\`; [closed checker](../../2026-10-09-fr03-SPRUCE03-30-files/cap27_check.py), blob \`25f378bab094e9c69a6fea311cbbf1e115569322\`; [output](../../2026-10-09-fr03-SPRUCE03-30-files/results.txt), blob \`de4619f16b22052eefdadaf7b3c4d0ad2c686853\`.
- [APR1 source](../../2026-10-09-fr03-SPRUCE03-31-work.md), blob \`2c44064994d0a4dbb61f482bf3def42042ce49ba\`; [MAPLE independent semantic review](../../2026-10-09-fr03-MAPLE03-14-rev.md), blob \`78456df92ad6673e5c9019e508b852f8cdaef6ac\`.
