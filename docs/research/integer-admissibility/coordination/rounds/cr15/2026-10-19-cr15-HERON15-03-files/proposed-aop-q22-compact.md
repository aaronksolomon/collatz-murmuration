# HERON15/03 — destination-ready AOP Q22 and polynomial compact

Author: HERON15; integration-wave candidate, 2026-10-19 America/Los_Angeles.
Source: frozen HERON15/02 §§8–16.1, Git blob e7379a4f5061cd2b5e33887f0a759d04e50d1c62 at reviewed delivery commit 77a581c40a148c435ad9a6429fe10b4607e8dd56.
Proposed canonical destination: append a scoped construction-class result after AOP-R61 in docs/research/integer-admissibility/direct-exclusion/actual-orbit-packing/results/AOP-integrality-results.md. Codex owns numbering, index changes and adoption. The general polynomial lemma may instead be a linked subsidiary result.
Status: proposed standalone statement/proof text, not canonically adopted. Current independent scope receipts are in HERON15/02 §17.2. The corresponding integration review is HERON15/03.
Next discriminator: full actual outside-history attachment for Q22 on the same canonical word with height-at-least-two weighted occupancy and physical caps.
Return: handoff text; no new research experiment.

## A. Source-local conventions and an exact quadratic boundary family

Let $u\ge3$, $u<n<2u$, $D=2^n-3^u>0$, and let $e=(e_0,\ldots,e_{u-1})$ be an original canonical legal positive word, with
\[
E_j=\sum_{i<j}e_i,\qquad m_j=\lfloor jn/u\rfloor,\qquad
L_j=m_j-E_j\ge0,\quad L_0=L_u=0.
\]
Put
\[
\rho_0=\sum_{j<u}3^{u-1-j}2^{E_j},\quad
\rho_{\rm m}=\sum_{j<u}3^{u-1-j}2^{m_j},\quad
q_0=\rho_0/D,\quad M=\rho_{\rm m}/D,\quad U_j=2^{L_j+1}M.
\]
Let $q_j$ denote the periodic positive rational phases for this exact word, with
$2^{e_j}q_{j+1}=3q_j+1$. All modular and $3$-adic assertions about $q_j$
are interpreted with denominator $D$, prime to $6$. Define $F(v)=(3v+1)/4$.

For any integer $k\ge1$ put $s=2016k+1$ and
\[
t=\frac{(3s+1)(7s-4)}{12},\qquad
z=\frac{(7s-4)(3s+4)}{21},\qquad
r=\frac{(21s-5)(3s+4)}{112},\qquad d=378k.
\tag{Q22.1}
\]
All six values $r,s,t,z,F(s),F(t)$ are positive odd ordinary integers
coprime to $3$; $s,t\equiv1\pmod8$ have exact outgoing exponent $2$.
The following two boundary scalar equations are exact:
\[
zF(s)F(t)=rst,\qquad z+F(s)+F(t)=r+s+t.
\tag{Q22.2}
\]
Also $z\equiv1\pmod{32}$ and
\[
\nu_2(3z+1)=\nu_2(3F(z)+1)=2,\qquad F(F(z))=r-d.
\tag{Q22.3}
\]
Proof. The displayed denominators divide their numerators on $s=2016k+1$.
The same progression preserves the odd, nonzero modulo-three and outgoing
native residue classes from the anchor $s=1$. Direct factorization gives
$F(t)=s(21s-5)/16$ and Q22.2. Expanding $z$ gives
$z=1+5568k+4064256k^2\equiv1\pmod{32}$, which proves the two exact
exponents. Substitution yields Q22.3. The intermediate boundary values
are not asserted to be one joined history. $\square$

**Conditional outside-history interface.** Suppose one actual positive odd
trajectory from this numerical $r$ reaches this numerical $z$ in exactly
$u-2$ accelerated odd steps, whose actual exponent word is the first
$u-2$ entries of the original $e$, and suppose its remaining two exponents
are $(2,2)$. Make the *assigned* original indexed source vector from the
actual outside sources, followed by $s,t$. Then Q22.2 and telescoping pay
the exact original source/terminal product and first moment on that *one*
assigned vector. The outside joins are true; the three displayed boundary
joins need not be true. In contrast, the deterministic actual orbit from
$r$ continues at $z,F(z)$ for the final two prescribed exponents and returns
to $r-d\ne r$. Thus this is a conditional nonclosing construction, not a
cycle, and its outside-history premise is not proved by the boundary algebra.

## B. Weighted-height obstruction and the uniform height-one exclusion

**Proposed theorem (QH, special Q22 carrier).** In addition to the
conditional outside history in A, suppose the same complete word is
canonical with
\[
0<\eta=n-u\log_2 3<1/u,
\tag{QH.1}
\]
and impose the *one original phase cap* $t<U_{u-1}=2M$. Under a canonical
word ending in $(2,2)$, $L_{u-2}=L_{u-1}=0$.

Define
\[
\omega_j=\frac{3^{u-1-j}2^{m_j}}{\rho_{\rm m}},\quad
\sum_{j<u}\omega_j=1,\quad
\theta=\frac{q_0}{M}=\sum_{j<u}\omega_j2^{-L_j}.
\]
Then the required actual attachment obeys
\[
\boxed{\quad
\theta<
\Theta(s):=\frac{1071s^2+2349s-732}
 {112(3s+1)(7s-4)}<\frac12.\quad}
\tag{QH.2}
\]
Consequently no such complete actual outside history can satisfy the stated
canonical, ultra-close, $t$-capped hypotheses with every $L_j\le1$.
No root cap $r\le M$ or any other phase cap is needed for this
particular exclusion.

More generally write
\[
W_{\ge2}=\sum_{\{j:L_j\ge2\}}\omega_j.
\]
Every such Q22 attachment must have
\[
W_{\ge2}>1-2\Theta(s);
\qquad \liminf_{k\to\infty}W_{\ge2}\ge5/56
\tag{QH.3}
\]
along any unbounded admitted family. If the word additionally has
$L_j\le2$, the sharper bound on $W_2=\sum_{\{j:L_j=2\}}\omega_j$ is
\[
W_2>2-4\Theta(s);
\qquad \liminf_{k\to\infty}W_2\ge5/28.
\tag{QH.4}
\]
These are normalized *mechanical numerator weights*, not ordinary counts.

**Proof.** The two final exponent-two steps give
\[
L_{u-1}=2-\lceil n/u\rceil=0,\qquad
L_{u-2}=4-\lceil2n/u\rceil=0
\]
because $3/2<n/u<2$; the inequality $n/u>3/2$ follows from $D>0$.
Write $\kappa=[3(2^\eta-1)]^{-1}$. The mechanical numerator formula yields
\[
M< u\left(\kappa+\frac13\right).
\tag{QH.5}
\]
The *same assigned vector* pays the exact product from A; in particular
\[
2^\eta=\prod_{j<u}\left(1+\frac1{3x_j}\right)>
1+\frac1{3s},
\]
so $\kappa<s$ and
\[
M<u(s+1/3),\qquad
u>\frac{t}{2(s+1/3)}=\frac{7s-4}{8}.
\tag{QH.6}
\]
These are consequences of the one original product and the same cap, not
separate independent conservation laws.

The complete actual return from A gives
\[
d=\beta(r-q_0)=\beta(r-\theta M)>0,\qquad
\beta=\frac{D}{2^n}=1-2^{-\eta}
       <\eta\ln2<1/u.
\]
Since $t<2M$ and $r-\theta M>0$, QH.6 implies
\[
d<\frac{r-\theta M}{u}
 <\frac{r-\theta t/2}{u}
 < (s+1/3)\left(\frac{2r}{t}-\theta\right).
\]
Isolating $\theta$ and substituting Q22.1 gives the first inequality
in QH.2. The other is an exact positive polynomial check:
\[
\frac12-\Theta(s)=
\frac{105s^2-2629s+508}{112(3s+1)(7s-4)}>0
\]
for every $s=2016k+1\ge2017$.

If all heights are at most one, then
$\theta=\sum\omega_j2^{-L_j}\ge1/2$, contradicting QH.2.
For arbitrary heights, the phases below height two each contribute at
least half their weight, giving
$\theta\ge(1-W_{\ge2})/2$ and QH.3. Under $L_j\le2$,
$\theta\ge1/2-W_2/4$, giving QH.4.
Finally $\Theta(s)\to51/112$, hence the two liminf constants.
$\square$

**Auxiliary length restriction.** Under this theorem's hypotheses,
$u>1764k+3/8$ from QH.6, while the same exact product and
$0<\eta<1/u$ give $u<3s=6048k+3$.
Thus any integer carrier would have
\[
1764k+1\le u\le6048k+2.
\tag{QH.7}
\]
This is a necessary interval, not an attained history or a length census.

## C. Exact all-phase ternary depth after any Q22 attachment

**Proposed theorem (QPIN, special Q22 carrier).** Retain only the actual
outside-history premise of A, its final $(2,2)$ word and $D>0$.
Canonical rooting, QH.1, and phase caps are unnecessary for this part.
Put $a=\nu_3(k)$; for the assigned original sources $x_j$ and exact
periodic rational phases $q_j$ of this same word,
\[
\boxed{\quad\min_{0\le j<u}\nu_3(x_j-q_j)=1+\nu_3(k).\quad}
\tag{QPIN.1}
\]
Consequently simultaneous original-phase congruence modulo $3^h$ holds
*if and only if* $h\le1+\nu_3(k)$, for integers $h\ge1$.
Under the additional canonical, ultra-close and original $t$-cap
hypotheses of B this entails
\[
3^h\le3k<u/588.
\tag{QPIN.2}
\]

**Proof.** Because the actual complete-turn return is $-d$, the
reference affine recurrence gives
\[
r-q_0=\frac{2^n378k}{D},\qquad \nu_3(r-q_0)=a+3.
\]
Along the entire *actual* outside prefix, after $j$ accelerated steps
the difference from $q_j$ has valuation $a+3+j$;
at its terminal $z$ it is $a+u+1$.
But direct factorizations give
\[
z-s=3k(1184+1354752k),\quad
t-F(s)=3k(1568+2370816k).
\]
Both parenthesized factors are nonzero modulo three. Thus
$\nu_3(s-q_{u-2})=a+1$. Also
$F(s)-q_{u-1}=(3/4)(s-q_{u-2})$ has valuation $a+2$,
so $\nu_3(t-q_{u-1})=a+1$. The minimum is therefore
attained at the two free sources and is exactly QPIN.1.
QPIN.2 follows from $3^h\le3^{a+1}\le3k$ and
$u>1764k+3/8$. $\square$

**Finite-prefix nonemptiness control.** For every fixed nonempty positive
exponent word of sum $N$ and every integer $h\ge1$, infinitely many positive
Q22 parameters realize that actual finite word at numerical root $r(k)$
while having $\nu_3(k)=h-1$. Indeed
\[
r(k)=1+2f(k),\quad f(k)=1755k+1143072k^2,
\]
and
\[
\nu_2(f(k')-f(k))=\nu_2(k'-k)
\]
because the complementary factor is odd. Thus $f$ permutes
$\mathbb Z/2^N\mathbb Z$; the exact odd native cylinder determines one
parameter class modulo $2^N$. CRT with
$k\equiv3^{h-1}\pmod{3^h}$ gives infinitely many positive parameters.
This proves *finite prefix + parameter divisibility*, not the
complete outside endpoint, the cap, global overlap or a cycle.

## D. Optional algebraic precursor: polynomial repair degree bound

**Proposed companion lemma (POLY, construction-class only).** Let
$F(s)=as+b$ and $G(t)=ct+d$ be fixed positive nonempty native affine
maps with $a,b,c,d>0$ and $a,c,ac\ne1$. Let $r,z,s,t$ be eventually
positive real polynomials in a parameter $\tau$, with $s,t$
nonconstant. Suppose the boundary identities
\[
zF(s)G(t)=rst,\qquad z+F(s)+G(t)=r+s+t
\tag{POLY.1}
\]
hold as polynomial identities, or at infinitely many unbounded parameters.
Writing $S=\deg s$, $T=\deg t$, one necessarily has
\[
\deg r=\deg z=\max(S,T),\qquad
\max(S,T)\le3\min(S,T).
\tag{POLY.2}
\]
The outside word itself may vary; no actual outside history is constructed.

**Proof.** Set $U=F(s)$, $\delta=U-s$, $h=s-cU$,
$J=d-h$, $C=1-c$, $K=d+\delta$, and
$\mathscr D=ht-dU$. Eliminate $r$ from POLY.1, multiply by $h^2$,
and reduce modulo $\mathscr D$ to obtain the exact polynomial identity
\[
\mathscr D\{h^2z-s(C\mathscr D+2CdU-Kh)\}=sdU\delta J.
\tag{POLY.3}
\]
Each of $s,U,\delta,J$ has degree $S$ with nonzero leading term:
$a\ne1$ and $ac\ne1$ remove the two possible leading cancellations.
Thus the right side is nonzero of degree $4S$. On the left,
$\deg\mathscr D=S+T$ because $ht$ dominates $dU$.
Divisibility gives $T\le3S$; interchanging the free maps gives
$S\le3T$. The product implies $\deg r=\deg z=:R$ and leading
ratio $r/z=ac$. If $S\ne T$, the moment gives $R=\max(S,T)$.
If $S=T$ and $R<S$, then
\[
r-acz=z\left(\frac{ad}{t}+\frac{bc}{s}+\frac{bd}{st}\right)
\]
would be a positive polynomial tending to zero, impossible.
Therefore $R=S$ also in the equal-degree case. $\square$

For fixed singleton maps $F(v)=(3v+1)/4$, $G(v)=(3v+1)/2$
and $\deg s=1<\deg t$, the complete eventually positive polynomial
families reparametrized by $s$ are the following two:
\[
\begin{array}{c|c|c|c}
& t& z&r\\
\hline
\mathrm{cubic},\ A=s^2+3s-16&
(3s+1)A/48&(3s-8)A/12&
(9s^3+6s^2-215s+360)/32\\
\mathrm{quadratic}&(3s+1)(s-4)/12&
(s-4)(3s-14)/3&(3s-14)(3s-11)/8
\end{array}
\]
The relevant denominator is
$\mathscr D=-((s+3)t+(3s+1))/8$;
it divides $s(3s+1)(1-s)(s+7)/256$.
Its four distinct linear factors and the normalization
$\mathscr D(-3)=1$ give exactly the two positive choices;
the other degree-three divisor choices give eventually negative $t$.
Direct substitution verifies both identities in each displayed case.
The extremal degree-three integer singleton classification further
restricts the exponents to $(2,1)$ up to interchange, as derived in
HERON15/02 §9; its full integrality case distinction is preserved there.
This is a polynomial-method boundary, not a target-required normal form.

## E. Promotion scope and source evidence

Propose the **QH** weighted restriction and height-one exclusion as the
smallest independently meaningful construction-class conclusion.
**QPIN** is a distinct exact residue-depth determination on the same
conditional Q22 boundary family; retain as a companion if a dedicated
conditional local-history diagnostic is useful. The POLY lemma can be a
separately scoped algebraic precursor or deferred to avoid diluting
the minimal package. It does not confer target coverage on Q22.

Strongest prior: AOP-R53 (same product compensation), AOP-R55
(exact product potential), AOP-R56/R59 (fixed-outside fiber/divisor),
AOP-R60 (native classes); IAQH original canonical heights and caps.
QH does not introduce a second scalar; it couples the attained-return
identity and one original cap to the inherited exact product.
QPIN is exact on an *assumed actual outside prefix*, not a claim about
separately reconstructed pasts.

Independent analytic receipts:
- HERON15/02 polynomial-assembly-review.md (§§8–13.3);
- quad22-review.md and quad22-assembly-review.md (§§12–13);
- weighted-height-review.md (QH.1–8);
- height-one-carrier-review.md (direct height-one exclusion);
- pin-depth-review.md (QPIN, finite-word/CRT);
- final-ledger-review.md (final scope and revision audit).

The mathematical body of HERON15/02 is pinned at its unchanged
65,909-byte prefix, SHA256
483e2baa382a56b6749307a4ac2c6f603af0607c30ac61a20f08a310037d3cd8.
This rearranged compact is a **new presentation** and requires targeted
noncoauthor delta review before canonical insertion. Its mathematical
source is already independently reviewed; the present author cannot be
the sole independent reviewer of this revised compact.

Do not assert that Q22's outside trajectory, higher-height carrier,
original remaining caps, basin, pairwise distinctness, overlapping
reconstructed histories, full indexed joins or a nontrivial cycle
has been constructed or excluded. The original $Dx_0=\rho_0$
periodic-reference branch of the genuine target remains wholly
outside this deliberately nonclosing family.