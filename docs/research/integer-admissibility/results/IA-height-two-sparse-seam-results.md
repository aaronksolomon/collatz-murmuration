# Integer admissibility — height-two languages and sparse integer seams

Date: 2026-10-09. Status: canonical, reviewed analytic statements IAHS-R1–R4.
This file follows the [results standard](../../results-file-standard.md).
Independent exact-text review: [IBEX13/07](../coordination/rounds/cr13/2026-10-09-cr13-IBEX13-07-rev.md).
[integration receipt](../coordination/rounds/cr13/2026-10-09-cr13-CPR1-11-int.md).

## Common Result Context

Fix $u,k\in\mathbb Z_{>0}$, $0<k<u$, $n=u+k$, and the lower mechanical binary quotient word
~~~math
c_t=\left\lfloor\frac{(t+1)k}{u}\right\rfloor-
\left\lfloor\frac{tk}{u}\right\rfloor,\qquad
H_0=H_u=0,\quad 0\le H_t\le2,\quad
b_t=c_t+H_t-H_{t+1}\in\{0,1\}.
\tag{IAHS-C1}
~~~
The full $H$ reconstructs $e_t=1+b_t$, $E_t=\sum_{j<t}e_j$, $\sum b_t=k$, and the canonical ordinary height $L=H$. Under $k>0$, the actual exponent-gap gcd is one. If $\gcd(u,k)=1$, this exponent word is primitive. No integer cycle is assumed.

Where $D=2^n-3^u>0$, put
~~~math
q_t=\frac{\rho_t(e)}D,\qquad
M=\frac{\rho_{\rm mech}}D,\qquad
\eta=n-u\log_2 3>0.
\tag{IAHS-C2}
~~~
The $q_t$ form the *unique positive rational periodic* profile for this word. IAQH-R1/R2 gives legality and exact full-$D$ closure; CC-R5 identifies an integral cyclic profile with $D\mid\rho(e)$. The accepted TRA-S135 state bound is $0<q_t<2^{H_t+1}M$. The actual **integer** R4 past-factor-injection theorem applies only when true integer states of least odd period $u$ are present; its word-factor distinctness conclusion can separately be constructed without its premise.

<a id="iahs-r1"></a>

## IAHS-R1 — analytic all-endpoint transfer bridge

**Status: Proved.**
**Bound Result.** Let
~~~math
\gamma=\frac74,\quad
\kappa=\frac5{11}\left(\frac47\right)^{18},
\quad
U=\begin{pmatrix}1&1&0\\0&1&1\\0&0&1\end{pmatrix},
\quad V=U^{\mathsf T},\quad T_1=U,\ T_0=V.
~~~
For every length-$\ell$ factor $w$ of a mechanical word of slope $1/2<k/u<3/5$, define $P(w)=T_{w_0}\cdots T_{w_{\ell-1}}$. Then every reachable endpoint-height pair $i,j\in\{0,1,2\}$ satisfies
~~~math
P(w)_{ij}\ge\kappa\gamma^\ell ;
\qquad \ell\ge14\implies
P(w)_{ij}>0\text{ for all nine pairs}.
\tag{IAHS-R1.1}
~~~

**Proof.** Mechanical balance forbids $00,111,11011$; its zero-return decomposition consists of $A=01$, $B=011$ with no consecutive $B$. Pair each $B$ with the preceding $A$, obtaining complete tiles $A=01$, $C=01011$. Their integer matrices are
~~~math
T_A=VU,\qquad T_C=VUVU^2,
~~~
and for $v=(20,44,29)^{\mathsf T}$ one checks exactly
~~~math
T_Av=(64,137,102)^{\mathsf T}>\gamma^2v,\quad
T_Cv=(376,746,501)^{\mathsf T}>\gamma^5v.
~~~
Every two-complete-tile product is entrywise positive since both $T_A^2$ and $T_C$ are. Trim at most four letters from each boundary of $w$; when $\ell\ge14$ the remaining complete-tile interior has at least two tiles. Its last two tiles send any unit vector $e_j$ above $\mathbf1\ge v/44$, and earlier tile products send $v$ above $\gamma^{\rm length}v$. Restoring trimmed $U,V\ge I$ cannot reduce an entry. At most $18$ powers of $\gamma$ are lost; $\min(v)/44=5/11$ yields (R1.1). For $\ell<14$, $\kappa\gamma^\ell<1$, so the inequality holds for every *reachable* integer path count. QED.

**Scope.** This is path multiplicity of a **selected binary height-two legal language**; it is not endpoint-root attainment, nonattainment or actual integer genealogy. It replaces the finite-transfer premise when used for this slope domain, not the independently reviewed provenance of RAVEN-H2A.

<a id="iahs-r2"></a>

## IAHS-R2 — one canonical binary height-two word with all short cyclic factors distinct

**Status: Proved conditional.**
**Bound Result.** For every sufficiently large coprime pair $u,k$ with $1/2<k/u<3/5$, put
~~~math
s=\left\lfloor2\log_3u-5\right\rfloor,\quad
N_2(H)=\#\{t:H_t=2\},\
\sigma(H)=\#\{t:H_t>0\},\
C_q(H)=\#\{t:H_t\ne H_{t+1}\}.
~~~
There are $\exp[(\ln(7/4)-o(1))u]$ distinct globally legal canonical profiles satisfying simultaneously
~~~math
\boxed{\quad p_b(s)=u,\quad H_{\max}=2,\quad
N_2(H)>u/1000,\quad
\sigma(H)>u/100,\quad C_q(H)>u/100.\quad}
\tag{IAHS-R2.1}
~~~

**Proof.** Partition the u positions into blocks of lengths in
$[B,2B]$, $B=\lceil(\ln u)^3\rceil$. Independently sample each entire
height-zero-to-height-zero legal path, uniformly over its finite set,
and concatenate. This is one canonical whole word, $\sum b=k$,
not iid binary output letters. By R1 a fixed-endpoint length-s
bridge has at least $\kappa\gamma^s$ completions. Condition outside
one test window: its one/two residual bridges admit at least
$\kappa^2\gamma^s$ uniform completions. Equal disjoint factor
windows force one output; overlapping windows at cyclic separation
$h<s$ force its unique h-periodic continuation. A fixed initial
height and output determine at most one path. Thus each collision
event has probability at most
$p=\kappa^{-2}\gamma^{-s}=O(u^{-\nu})$,
$\nu=2\log_3\gamma>1$; it depends on at most four whole-block
variables, with degree $\Delta\le24Bu$. The symmetric local lemma,
with event weights $2p$, yields
~~~math
\Pr(p_b(s)=u)\ge\exp[-O(u^{2-\nu})].
\tag{IAHS-R2.2}
~~~
R1 supplies at least $\kappa^{O(u/B)}\gamma^u=
\exp[(\ln\gamma-o(1))u]$ equally likely block-path tuples.
For $N_2\le\epsilon u$, mark the at most $\epsilon u$ height-two
sites, then count binary-height interval paths via Fibonacci shears:
~~~math
\#\{N_2\le\epsilon u\}
\le2\varphi^u\sum_{j\le\epsilon u}\binom uj2^j,
\quad \varphi=(1+\sqrt5)/2.
~~~
Analogous legal-path counts for small support or $C_q$ are
$2\sum_{j\le\epsilon u}\binom uj2^j$. Their entropy exponents
at $\epsilon=1/1000$ for $N_2$, and $1/100$ for the other two,
are **strictly below** $\ln(7/4)$; hence their probabilities are
$e^{-\Omega(u)}$, negligible relative to R2.2 because
$2-\nu<1$. Subtract all three bad sets **from the same product
space**. The remaining profiles have the displayed conjunction.
Coprimality makes each word primitive. QED.

**Scope.** Eventually existential and not an effective modest-row
threshold. This is a *single-word* factor-richness and population
theorem for an exact legal lattice; it does **not** supply actual
integer-state injection or $\rho(e)\equiv0\pmod D$.

<a id="iahs-r3"></a>

## IAHS-R3 — coprime near-critical rational hard controls with nonzero full-D endpoint

**Status: Proved conditional.**
**Bound Result.** There are infinitely many coprime rows with
~~~math
\frac47<k/u<\frac35,\qquad
\frac1u\le\eta:=n-u\log_2 3<\frac6u,\qquad
n=u+k,\quad D>0.
\tag{IAHS-R3.1}
~~~
On **every sufficiently large such row**, the IAHS-R2 good family
contains at least one **single** primitive legal word $e$ meeting
(R2.1), for which *all* positive rational periodic phases satisfy
~~~math
q_t>\frac{u^2}{144}>2^{71},\quad
\frac{u^2}{36}<M<u^2,\quad
p_b\!\left(\left\lceil\log_3(2^{h+1}M)\right\rceil\right)=u\
(h=0,1,2),
\quad D\nmid\rho(e).
\tag{IAHS-R3.2}
~~~

**Proof.** Take adjacent convergents $P/Q>\lambda=\log_2 3>P'/Q'$,
with determinant $PQ'-P'Q=1$. Put
$\epsilon=P-\lambda Q>0$, $\epsilon'=\lambda Q'-P'>0$,
$A=\lceil\epsilon'/\epsilon\rceil+1$,
$u=AQ+Q'$, $n=AP+P'$. Then $\gcd(u,n)=1$,
$\eta=t\epsilon$ with $t=A-\epsilon'/\epsilon\in[1,2)$.
The determinant identity $Q\epsilon'+Q'\epsilon=1$
gives $u\eta=t(1+tQ\epsilon)\in[1,6)$.
There are infinitely many upper convergents to the irrational
$\lambda$, so these rows are unbounded, and $k/u\to\lambda-1$
in the asserted slope interval.

For a height-two word periodically extend $m_{t+u}=m_t+n$ and $H_{t+u}=H_t$.
Every cyclic exponent sum obeys
$E_{t,j}=m_{t+j}-m_t-(H_{t+j}-H_t)>jn/u-3$.
Hence $\rho_t(e)>u3^{u-1}/8$.
Since $D=3^u(2^\eta-1)<6\cdot3^u/u$,
$q_t>u^2/144$. Similarly the mechanical numerator bounds and
$1/u\le\eta<6/u$ give $u^2/36<M<u^2$.
Thus $s=\lfloor2\log_3u-5\rfloor$ in R2 is smaller than every
$s_h=\lceil\log_3(2^{h+1}M)\rceil$, so factor uniqueness at s
implies it at $s_h$.

If distinct $H,G$ differ first at index $f$, their numerator
difference has a nonzero lowest 2-adic term at $f$; all later
exponent terms have strictly higher 2-adic order. Therefore
$H\mapsto\rho(H)$ is injective. Any endpoint-attaining word
has distinct positive integer $x_0=\rho(H)/D<2M<u^2\cdot2$
by the canonical height-zero TRA-S135 bound, so at most $2M=O(u^2)$
of the exponentially many R2-good words can attain the endpoint.
Choose the first remaining one with $D\nmid\rho(e)$. The same
word retains ALL stated factor/population/rational-basin conditions.
QED.

**Scope.** The selected **nonattaining rational profile** establishes
nonemptiness of a particular conjunction of *numerical structural
necessary tests*. It does not give an actual integer orbit, prove
$\mathcal Z_{u,k}=\emptyset$ or include a prime-D asymptotic claim.
The $\eta\ge1/u$ matched family must not be identified with the
$\eta<1/u$ upper-convergent family of the next result.

<a id="iahs-r4"></a>

## IAHS-R4 — one indexed integer vector with sparse true-equation failures

**Status: Proved conditional.**
**Bound Result.** On every sufficiently large **reduced upper-convergent** row
~~~math
\frac nu>\log_2 3,\quad0<\eta=n-u\log_2 3<1/u,\quad
k=n-u,\quad D>0,\quad \gcd(u,k)=1,
\tag{IAHS-R4.1}
~~~
choose a word from IAHS-R2 with height $H\le2$ and
factor-distinctness at $s$. Put $q_t=\rho_t(e)/D$,
$M=\rho_{\rm mech}/D$,
~~~math
\ell=\lfloor(\log_2u)/4\rfloor,\quad
B=\lceil u/\ell\rceil,\quad W=u^{7/4}.
~~~
Then **one globally indexed vector** of pairwise distinct positive odd
integers $x_t$ exists with $3\nmid x_t$, every $x_t>2^{71}$
and $x_t<2^{H_t+1}M$, such that exactly $u-B$ indexed edges
are genuine accelerated steps, while each of the other $B$ edges has
~~~math
\boxed{\quad
d_t=2^{e_t}x_{t+1}-3x_t-1\ne0,\qquad
|d_t|<56W=o(M),\qquad
q_t<x_t<q_t+8W.
\quad}
\tag{IAHS-R4.2}
~~~
These $B=O(u/\log u)$ specified seam edges include the cyclic wrap;
the defect bound is a **local equation** bound, not
$|\rho(e)-Dx_0|$. A deterministic exhaustive-root selector
exists; no practical complexity bound is claimed.

**Proof.** The accepted IAQH factor-complexity upper bound and
$p_b(s)=u$ force
$\sigma\ge C_q/2\ge(u-s-1)/(2s)$.
The scaled mechanical recurrence for the same word gives
~~~math
U_t-2^{-H_t}q_t
=\frac1D\sum_{j<u}2^{m_{t+j}-m_t}
3^{u-1-j}(1-2^{-H_{t+j}})
>\frac{\sigma3^{u-1}}{4D},
\tag{IAHS-R4.3}
~~~
where $U_t$ is its phase-$t$ mechanical state with
$U_t<2M$. On (R4.1) $D<2(\ln2)3^u/u$,
so the physical cap margin
$2^{H_t+1}M-q_t>\sigma u/(24\ln2)
=\Omega(u^2/\ln u)$, **uniformly in phase**.
Also $q_t\ge M/4\gg u^2>2^{71}$ eventually.

Partition the $u$ original vertex indices into blocks of
at most $\ell$ vertices. For each block beginning at $a$, the
one exact dyadic starting-root congruence modulo
$J_a=2^{1+\sum_{\text{internal edges}}e_t}\le\sqrt u$
forces its $m-1$ internal prescribed accelerated steps to be
genuine positive odd integers; require its start also to be
$1\pmod3$. CRT gives one class modulo
$3J_a\le3\sqrt u$. Its representatives in
$(q_a,q_a+W)$ number at least $u^{5/4}/3-2$.
Each internal phase is a positive affine function of that block
root with distinct slopes, and differences from the same phase
of the rational orbit satisfy
$0<x_{a+j}-q_{a+j}<8W$ by the mechanical floor
relation and $H\le2$.
The cap margin above dominates $8W$.

At each block step, coincidences with earlier assigned states,
inside the block, or exact equality at its incoming/outgoing
designated seams exclude at most
$mu+\binom m2+2=O(u\ln u)$ candidate roots.
The CRT supply $\Omega(u^{5/4})$ dominates; choose the first
surviving root. At the final block also exclude the closure seam
to the already selected $x_0$.
The union is **one** globally indexed integer phase vector;
every internal edge is genuinely correct, and the $B$ seams
are deliberately not. Since the same rational periodic phases
satisfy the original equations and $e_t\le2$,
$|d_t|<(2^{e_t}+3)8W\le56W=o(M)$.
Every state is odd, 3-coprime, above the basin and below its
phase-specific cap. QED.

**Target-containing relaxation and exact countermodel meaning.**
Define the selected test class by the **truth of** canonical
binary H2 legality, primitive composition, $p_b(s)=u$,
correct integer state type/basin/phase cap and full indexed
pairwise distinctness, plus **at least $u-B$** true indexed
accelerated steps and $|d_t|\le56W$ on the remaining identified
seams. **Zero seam defects are allowed**. An actual integer cycle
*if its word belongs to this selected carrier* satisfies these
tests with $x_t=q_t$ and $d_t=0$; there is **no general
coverage theorem** that every actual cycle belongs here.
The constructed nonclosing vector also satisfies them, so their
conjunction does not logically imply all seams zero or
$Dx_0=\rho(e)$. A method reading the full word and vector may
compute the missing equations; no information-theoretic
indistinguishability or unrestricted proof-method impossibility is claimed.

**Critical product boundary (not a new IAHS theorem).** Let
~~~math
\Pi(\mathbf x)=
\frac{\prod_{t<u}(3+1/x_t)}{2^n}.
\tag{IAHS-D1}
~~~
For any genuine cycle $\Pi=1$, and for the positive rational
periodic vector $\mathbf q$, $\Pi(\mathbf q)=1$.
But the R4 constructed vector has $x_t>q_t$ at **every phase**;
since $v\mapsto3+1/v$ strictly decreases,
~~~math
\boxed{\Pi(\mathbf x)<\Pi(\mathbf q)=1.}
\tag{IAHS-D2}
~~~
This is the direct one-sided special case of
[OTTER13/11 PB1/PB2](../coordination/rounds/cr13/2026-10-09-cr13-OTTER13-11-work.md)
and is a **sound incompatibility**, irrespective of mixed signs
of the seam defects. Hence IAHS-R4 is **NOT** a witness for a
product-balanced observation class, and no union of R4 with
the exact product condition is promotable. OTTER C-I owns the
separate product-compensation and PB3 inventory results.

**Open boundary.** A true cycle requires ALL indexed seams
correct, the exact full-$D$ endpoint and exact product,
whereas IAHS-R4 intentionally fails these. The all-phase
outgoing-valuation, guarded-backward, growing $6^{h(u)}$
and near-return extensions remain separately review-gated;
none has been shown to survive the product law. There is
no exclusion of arbitrary height, a=2, ultra-close unmatched
rows or $a\ge3,Q\mid D$ absorbed classes.


## Source-falsifier and review boundary

The unused unrestricted all-legal population formula BOBCAT13/13 B13-R13.4 is
false: at $(u,k)=(17,10)$, 5832 legal height-one paths exceed the claimed
$\varphi^{18}<5778$ bound. R2 uses the independently accepted safe **binary-gap**
count, not that formula. IAHS-R1–R4 describe a product-blind observation class;
zero seam defects are allowed for target inclusion. No stronger all-outgoing,
common-root or growing-precision composite is imported.

## Source map

BOBCAT13/14 R1–R4, exact proposed text; independent IBEX13/07, with source
reviews named there. Stronger joins and absorbed/high-height transfers remain
at their explicit holds in OTTER13/19 and the integration receipt.
