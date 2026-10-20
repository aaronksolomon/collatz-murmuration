# Integer admissibility — height-two languages and sparse integer seams
2026-10-14 closure supplement: IAHS-R9; [adoption and exact review boundaries](../coordination/rounds/cr14/2026-10-14-cr14-CPR1-17-int.md). Earlier result identities and domains remain.
2026-10-19 supplement: [reviewed CR15/FR05/RP02 adoption](../coordination/rounds/cr15/2026-10-19-cr15-CPR1-11-int.md). Earlier statements and source domains are preserved.


Date: 2026-10-12. Status: canonical analytic statements IAHS-R1–R8; R5–R8 are the reviewed CR14 extension, with separate source domains.
This file follows the [results standard](../../results-file-standard.md).
R1–R4 independent exact-text review: [IBEX13/07](../coordination/rounds/cr13/2026-10-09-cr13-IBEX13-07-rev.md).
[integration receipt](../coordination/rounds/cr13/2026-10-09-cr13-CPR1-11-int.md).


The2026-10-12 extension is adopted in [CPR1/13](../coordination/rounds/cr14/2026-10-12-cr14-CPR1-13-int.md), including independent changed-export review and exact source identities.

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




## CR14 common result context — arbitrary assignments override cyclic-orbit defaults

**Override of an actual-cycle context.** Fix $u\ge1$, an original word $e_t\in\mathbb Z_{\ge1}$, cyclic indices, $E_j=\sum_{t<j}e_t$, $n=E_u$, and

~~~math
D=2^n-3^u>0,\qquad
\rho(e)=\sum_{t<u}2^{E_t}3^{u-1-t},\qquad
q_t=\rho_t(e)/D,\qquad
2^{e_t}q_{t+1}=3q_t+1.
\tag{CR14-C1}
~~~

Thus $q>0$ is the unique rational periodic reference. An assigned vector $x>0$ need not follow the indexed recurrence. Define, with the **original $n$ fixed even under edits**,

~~~math
\Pi(x)=2^{-n}\prod_{t<u}(3+1/x_t),\quad
L(x)=\ln\Pi(x),\quad
\mathcal M(x)=\sum_{t<u}\left(\frac{3x_t+1}{2^{e_t}}-x_t\right).
\tag{CR14-C2}
~~~

The reference has $\Pi(q)=1$ and $\mathcal M(q)=0$. Product and first moment are separately imposed resources. If every $x_t$ is an ordinary positive odd integer with actual outgoing valuation $e_t$, splitting into true blocks telescopes them to $\prod z_i=\prod r_i$ and $\sum(z_i-r_i)=0$. These scalar equations do not identify original indexed joins. Even $Dx_0=\rho(e)$ does not identify an arbitrary broken assignment with $q$ at its other phases.

For the binary constructions write $k=n-u$, $\gcd(u,k)=1$, $c_t=\lfloor(t+1)k/u\rfloor-\lfloor tk/u\rfloor$, $e_t=1+b_t$, and
$b_t=c_t+L_t-L_{t+1}\in\{0,1\}$, $L_0=L_u=0$, $0\le L_t\le2$.
An **R2-good word** has, for $s_0=\lfloor2\log_3u-5\rfloor$, all $u$ cyclic length-$s_0$ factors distinct, maximum height two,

~~~math
\#\{t:L_t=2\}>u/1000,\quad
\sigma:=\#\{t:L_t>0\}>u/100,\quad
C_q:=\#\{t:L_t\ne L_{t+1}\}>u/100.
\tag{CR14-C3}
~~~

Its actual exponent-gap gcd is $a=1$, the quotient branch is $R=1$, and its word is primitive; an actual least-period orbit is not thereby supplied. Put $M=\rho_{\rm mech}/D$ and $U_t=2^{L_t+1}M$ for the **original phase caps**.

| Population and quantified choice | Reference bounds and endpoint selection | Used by |
|---|---|---|
| IAHS-R3 infinite coprime rows, $1/u\le\eta=n-u\log_2 3<6/u$; choose an R2-good word specifically satisfying $D\nmid\rho(e)$ | $u^2/36<M<u^2$; $q_t\ge M/4$ and $q_t<U_t\le8M$ | TWO and its same-history local refinement |
| The same moderate-detuning row sequence; any R2-good word on a sufficiently large row | The same mechanical-scale and cap bounds; the specially nonattaining R3 word is **not required** | M12 |
| Coprime reduced upper convergents, $0<\eta<1/u$; any selected R2-good word on a sufficiently large source row | $q_t\ge M/4$, $M\ge c u^2$ for an absolute $c>0$; **no bound $M<u^2$ is imported** | M10/M11 |

In the first two rows the positive-height identity gives
$U_t-q_t>u^2/7200$ for every phase and $M-q_0>u^2/7200$.
The corresponding upper-convergent margin is
$U_t-q_t,\ M-q_0>\sigma u/(24\ln2)$.
These are original canonical-root margins, not claims that $x_0$ is the numerical minimum. Reusing the algebraic cap identity across rows does not reuse the disjoint detuning hypothesis.

Reviewed CR14 promotion adopted2026-10-12; this additional context does not alter preceding theorem domains. R3, upper-convergent, real, algebraic and ordinary-integer populations stay distinct.


**Legacy equation aliases.** Within these CR14 statements, A1–A7 = AOP-R55.1–7; B1–B8 = AOP-R56.1–8; C1–C8 = IAHS-R5.1–8; D1–D3 = IAHS-R6.1–3; E1–E3 = IAHS-R7.1–3; F1–F9 = AOP-R57.1–9; G1–G3 = IAHS-R8.1–3; H1 = AOP-R58.1. Bare section letters refer to those same groups. Source-derivation appendices retain their explicitly source-local labels.

<a id="iahs-r5"></a>

## IAHS-R5 — TWO: exact scalars with two algebraic slots; local nonobstruction

**Status: Proved conditional.** Source/assembly reviews are retained in the adoption receipt.


**Sources and status:** IBEX TWO1–TWO4 and OTTER DYAD1, with independent receipts below.
On every sufficiently large R3 source row choose an R2-good nonattaining word as in the CR14 common result context. Choose two nonroot, mutually nonadjacent singleton phases $j,l$ with incoming/outgoing patterns $(e_{j-1},e_j)=(2,1)$ and $(e_{l-1},e_l)=(1,2)$. Split the other phases into full length-$b$ blocks with at most two short remainders, where

~~~math
b=\left\lfloor\frac{\log_2u}{4}\right\rfloor,\quad
S_0=\left\lfloor\frac{\log_6u}{8}\right\rfloor,\quad
J_i=2^{N_i+S_0}3^{S_0}\le u^{5/8}=:J,\quad
m=O(u/\log u).
\tag{IAHS-R5.1}
~~~

For each block take the first ordinary integer $r_i>q_{a_i}$ in the reference CRT class modulo $J_i$ and follow its original affine steps. All $u-2$ assigned nonexceptional phases and their outgoing terminals are positive odd three-units with exact prescribed outgoing valuation, and their displacement from the reference lies in $(0,8J)$. The two remaining positive values $s,t$ can be chosen with

~~~math
s-q_j=O(uJ),\quad t-q_l=O(uJ),\quad
Z(3s+1)(3t+1)=8Ast,\quad
t=2s+4K+3.
\tag{IAHS-R5.2}
~~~

Thus the **same vector** has exact product and exact first moment, original strict numerical phase caps, every value above $2^{71}$ eventually, an ordinary canonical root $x_0<M$, and at least $u-2-m$ true original integer edges. The two exceptional values are real algebraic of degree at most two. They are not proved ordinary integers or rational; global pairwise distinctness is not supplied. At most $m+2$ joins are unchecked or false. Since the chosen word satisfies $D\nmid\rho(e)$, full original indexed closure is impossible on it.

**Proof.** Height bounds give linear supplies of the required singleton patterns and uniform block slopes. The residue selection makes $r_i-q_i$ divisible by $2^{N_i+S_0}$ and $3^{S_0}$ locally; the true affine paths are ordinary odd three-units. Their full product log deficit is $O(J/u^3)$ and moment error $O(uJ)$. After eliminating $t$ by exact moment, the log-product derivative in $s-q_j$ is negative with magnitude bounded below by $c/u^4$ throughout a fixed $O(uJ)$ neighborhood. The intermediate value theorem gives the unique positive near-reference solution, and the quadratic gives its degree. Since $uJ=o(u^2)$, the source cap and root margins survive.

**TWO3: no separate singleton type filter.** If that physically selected $s$ is an ordinary integer, $t=2s+C$ is an integer and remains positive. Odd $A,Z$ and $K\in2\mathbb Z$ imply $C\equiv3\pmod8$. If $s$ were even the product's two-adic valuations would disagree; if $s\equiv1\pmod4$ they would also disagree. Consequently

~~~math
s\equiv3\pmod4,\quad t\equiv1\pmod8,\quad
\nu_2(3s+1)=1,\quad\nu_2(3t+1)=2,\quad3\nmid st.
\tag{IAHS-R5.3}
~~~

The last conclusion is product modulo three. The older separate $s\equiv3\pmod4$ test is absorbed. Original receiving joins and global distinctness remain separate.

**TWO4/DYAD1 on the actual same CRT histories.** Refine the singleton choice before building the histories so one of $(211,122)$ or $(212,121)$ occurs at the two central phases. Height-two run counts give linearly many choices for at least one pair; bounded deletions preserve nonroot separation. For $S_0\ge2$ the actual polynomial $P$ in B.1 obeys

~~~math
H(w)=P(4w+3)/32\in\mathbb Z[w],\qquad
H(w)\equiv w^2+w\pmod2,\qquad
\operatorname{Disc}(P)/64\equiv1\pmod8.
\tag{IAHS-R5.4}
~~~

It has two simple roots over $\mathbb Q_2$, both with the outgoing types in (C3). One satisfies
$s-q_j\in2^{S_0+1}\mathbb Z_2$, $t-q_l\in2^{S_0+2}\mathbb Z_2$;
the other has respective exact valuations $2,3$.
TWO4 gives two unit roots over $\mathbb Q_3$ for the same polynomial under the retained opposite incoming labels. The CRT product and moment errors are correlated in C4's proof; arbitrary coefficients are not substituted.

Neither pair of local roots identifies the selected real branch as an ordinary integer, proves a rational-square discriminant, occupies a full physical PIN, or supplies an adelic-to-integer implication. Additional local splitting tests on this selected refinement are therefore pruned as a route to universal rejection of it.

### C.1 Conditional cross-block prime sharing after removing local gcds

**Sources:** RAVEN PR2's quotient bounds and XF1/XF2, independently accepted by IBEX/33 with its /34 count clarification. This corollary **assumes**, without asserting existence, that IAHS-R5's selected $s,t$ are ordinary integers. Eventually $u^2/288<s,t<8u^2$, every outside $r_i>u^2/144$, $r_i,z_i<9u^2$, and the block numerators satisfy $B_i<6\ell_i3^{\ell_i}$.

Put $G_0=\gcd(A,Z)$, $a_0=A/G_0$, $b_0=Z/G_0$, and $d_0=8a_0-9b_0>0$. Product and coprimality give

~~~math
b_0\mid st,\quad a_0\mid(3s+1)(3t+1),\quad
d_0\mid3(s+t)+1,\qquad
u^2/1729<b_0<64u^4,\quad a_0<128u^4.
\tag{IAHS-R5.5}
~~~

For $g_i=\gcd(r_i,z_i)$ and $b$ as in C1, define

~~~math
\Gamma=\frac{\gcd(A,Z)}{\prod_i g_i}\in\mathbb Z_{>0},\qquad
N_\times=\#\{(i,j):i\ne j,\ \gcd(r_i,z_j)>1\}.
\tag{IAHS-R5.6}
~~~

**Bound Result.** On any such sufficiently large integral completion,

~~~math
\Gamma>
\frac1{128u^4\,3^{u-2}}\left(\frac{u^2}{864b}\right)^m,\qquad
\ln\Gamma\ge(8\ln2-\ln3-o(1))u,\qquad
\Gamma\mid\prod_{i\ne j}\gcd(r_i,z_j).
\tag{IAHS-R5.7}
~~~

Consequently $N_\times>\ln\Gamma/\ln(9u^2)$, and along any hypothetical unbounded sequence of successful integral completions of this source architecture,

~~~math
\liminf\frac{N_\times}{m}\ge1-\frac{\ln3}{8\ln2}.
\tag{IAHS-R5.8}
~~~

**Derivation.** Dividing exact product by $G_0$ gives C5, including
$d_0/b_0=3/s+3/t+1/(st)$. The affine block identity gives $g_i\mid B_i$, so
$\prod_i g_i<(6b)^m3^{u-2}$; meanwhile $G_0=A/a_0>(u^2/144)^m/(128u^4)$. Division gives C7. For the cross-pair divisibility, remove $\min(\nu_p(r_i),\nu_p(z_i))$ at every index. The residual source and terminal supplies are disjoint at each index and can be matched through distinct-index pairs, each with capacity at most $\nu_p(\gcd(r_i,z_j))$. This proves the divisibility prime by prime. Each nontrivial cross gcd is below $9u^2$. Finally use only $m\ge(u-2)/b$ and the selected construction's $m=O(u/\ln u)$ for the rate; the stronger maximal-block equality is unnecessary.

$N_\times$ counts **ordered distinct-index pairs**, not a fraction of all $m(m-1)$ pairs, blocks, primes or correctly indexed seams. No independence or prime-distribution heuristic is used. PR2's reduced quadratic is absorbed into AOP-R56's equivalent global gate; C7–C8 are the additional source-qualified distribution consequence of the same product, not a new conservation law or a demonstrated obstruction on every target.


### Complete source derivation: 2026-10-12-cr14-IBEX14-18-work

Source definitions and labels apply locally to this derivation; the adopted statement and corrections above govern its imported scope.

## 1. Infinite original word and two separated singleton phases

Use every sufficiently large row in the IAHS-R3 infinite family, with one selected canonically rooted primitive binary height-two good word and all its simultaneous source properties:

```math
\begin{gathered}
u<n<2u,\quad \gcd(u,n-u)=1,\quad
1/u\le\eta=n-u\lambda<6/u,\quad \lambda=\log_2 3,\quad D=2^n-3^u>0,\\
e_t=1+b_t\in\{1,2\},\quad
0\le L_t\le2,\quad \sigma(L)>u/100,\quad C_q(L)>u/100,\quad
D\nmid\rho(e),\\
q_t=\rho_t(e)/D>u^2/144,\quad
u^2/36<M=\rho_{\rm mech}/D<u^2,\quad
0<q_t<U_t:=2^{L_t+1}M.
\end{gathered}
\tag{IB14-TWO.1}
```

The factor-distinctness and height-two occupation in IAHS-R2/R3 remain on this SAME original word. In particular $q_t<8u^2$ for all phases. Positive height support supplies uniform physical/root headroom on the same word as proved in ONE-SLOT OS.10–OS.12:

```math
U_t-q_t>u^2/7200\quad(\forall t),\qquad M-q_0>u^2/7200.
\tag{IB14-TWO.2}
```


**Choice of singleton indices (proved nonempty on all large rows).** Choose two nonroot, mutually nonadjacent original phases $j,\ell$ with

```math
(b_{j-1},b_j)=(1,0),\qquad
(b_{\ell-1},b_\ell)=(0,1).
\tag{IB14-TWO.3}
```

Their **outgoing exponents** are $e_j=1,e_\ell=2$, while their **incoming exponents** are 2 and 1, respectively, hence the rational reference residues are distinct:
$q_j\equiv2^{-2}=+1$, $q_\ell\equiv2^{-1}=-1\pmod3$.

To verify availability on the actual height-two word rather than presuppose it, let $\alpha=(n-u)/u\in(4/7,3/5)$. Over any cyclic interval of $r$ positions,

```math
\sum b_t=\lfloor(t+r)\alpha\rfloor-\lfloor t\alpha\rfloor-(L_{t+r}-L_t),
\quad0\le L\le2.
```

The floor increment differs from $r\alpha$ by less than one. A run of $r$ zeros has $r\alpha<3$, so $r\le5$; a run of $r$ ones has $r(1-\alpha)<3$, so $r\le7$. Thus the cyclic binary word contains $\Omega(u)$ alternating 10 and 01 boundaries. For sufficiently large $u$, choose the two required phases outside $\{u-1,0,1\}$ and with cyclic distance at least two. This preserves an ordinary integral canonical-root block at phase zero.

Partition all $u-2$ remaining original phases into consecutive nonempty blocks separated by these two singleton phases, each length at most

```math
b=\left\lfloor\frac{\log_2 u}{4}\right\rfloor,\qquad
S=\left\lfloor\frac{\log_6u}{8}\right\rfloor\ge1.
\tag{IB14-TWO.4}
```

There are $m=O(u/\log u)$ blocks and $\sum_i \ell_i=u-2$. Every block is part of the ORIGINAL prescribed exponent word and has affine true-step map

```math
G_i(v)=c_iv+\beta_i
=\frac{3^{\ell_i}v+B_i}{2^{N_i}},\quad
F_i(v)=G_i(v)/v=c_i+\beta_i/v,
\qquad
c_i=\frac{3^{\ell_i}}{2^{N_i}},\quad B_i>0.
\tag{IB14-TWO.5}
```


## 2. Construct $u-2$ ordinary odd-integer phases on one vector

For each block starting at its original phase $a_i$, set

```math
J_i=2^{N_i+S}3^S
\le 2^{2b}6^S\le u^{5/8}=:J=o(u).
\tag{IB14-TWO.6}
```

The reference $q_{a_i}$ is a unit modulo $2$ and $3$ because every cyclic numerator and $D$ are coprime to six. Take the **first ordinary integer strictly above** $q_{a_i}$ in its uniquely defined CRT residue class modulo $J_i$; denote it $r_i$. Then

```math
0<\delta_i:=r_i-q_{a_i}\le J_i\le J,\quad
\delta_i\in2^{N_i+S}\mathbb Z_2\cap3^S\mathbb Z_3.
\tag{IB14-TWO.7}
```

Use the exact prescribed accelerated recurrence from each $r_i$ for all $\ell_i$ positions, including its terminal successor $z_i=G_i(r_i)$. The same original-word reference obeys the identical affine map, and at every prefix $h\le\ell_i$

```math
x_{a_i+h}^{(\rm block)}-q_{a_i+h}
=\frac{3^h}{2^{E_{i,h}}}\delta_i,\qquad
0< x_{a_i+h}^{(\rm block)}-q_{a_i+h}<8J .
\tag{IB14-TWO.8}
```

The height-two cyclic-prefix bound $E_{t,h}>hn/u-3$ gives the last inequality. Dyadic divisibility in (TWO.7) and the reference's 2-adic-unit status imply **every block phase and terminal successor is an ordinary positive odd integer** and has its EXACT prescribed original outgoing valuation. The ternary congruence makes all block phases and terminals three-free. All these same-vector ordinary integer states exceed $q_t>u^2/144>2^{71}$ for sufficiently large $u$; strict physical caps and $r_0=x_0<M$ hold by (TWO.2) and $8J=o(u^2)$. The singleton roots are not yet assigned. Pairwise distinctness across the integer blocks is **not asserted**; as in ONE-SLOT, the first-in-residue selection does not pay IAHS-R4's separate collision-exclusion budget.

At the block level define the exact positive **odd integer** aggregates

```math
A:=\prod_{i=1}^m r_i,\qquad
B:=\prod_{i=1}^m z_i,\qquad
K:=\sum_{i=1}^m(z_i-r_i)\in 2\mathbb Z .
\tag{IB14-TWO.9}
```

The assigned true interiors telescope from global product and first moment to these exact block products and differences.

## 3. TWO1 — two positive algebraic slots solve both exact scalar laws

**Imported construction statement (independently accepted):** There are strictly positive real values $s=x_j,t=x_\ell$, each within $O(uJ)=o(u^2)$ of its own reference $q_j,q_\ell$, for which the SAME assigned full vector (the above $u-2$ ordinary odd integer phases plus exactly these two values) satisfies

```math
\boxed{\quad
B(3s+1)(3t+1)=8Ast,\qquad
K+\frac{s+1}{2}+\frac{1-t}{4}=0.
\quad}
\tag{IB14-TWO1.1}
```

Equivalently the original unscaled **full exact product** and **full exact successor first moment** both hold. These values are real algebraic of degree $\le2$, possibly but not proved rational/ordinary integral. Every phase, including the two algebraic slots, is positive, above the **numerical** $2^{71}$ threshold and within its ORIGINAL phase-specific physical cap. The exact original canonical root $x_0$ is an **ordinary odd three-free integer** with $x_0<M$. At least $u-2-m=u-O(u/\log u)$ originally indexed equations are genuine ordinary positive odd integer transitions, and at most $m+2=O(u/\log u)$ indexed edges remain unchecked/broken. Since the word is selected with $D\nmid\rho(e)$, full original indexed closure is impossible on this fixed original word, even if the slots later prove integral.

**Existence proof with uniform bounds.** Let

```math
L:=\sum_i\log\frac{F_i(q_{a_i})}{F_i(r_i)}>0,\qquad
E:=\sum_i(c_i-1)\delta_i .
\tag{IB14-TWO1.2}
```

The source bounds $q_{a_i}>u^2/144$, $B_i/3^{\ell_i}<6\ell_i$, $\sum\ell_i=u-2$, and $0<\delta_i\le J$ yield

```math
0<L\le 6\cdot144^2 \frac{J}{u^3},\qquad
|E|\le7mJ\le7uJ .
\tag{IB14-TWO1.3}
```

No stochastic cancellation is used. The reference's exact first moment, subtracting genuine block contributions, says that (TWO1.1)'s moment equation is equivalent to

```math
t=q_\ell+2(s-q_j)+4E.
\tag{IB14-TWO1.4}
```

Write $w=s-q_j$, $t=q_\ell+2w+4E$ and let $F_1(v)=(3+1/v)/2,\ F_2(v)=(3+1/v)/4$. The remaining exact product is

```math
H(w):=
\log\frac{F_1(q_j+w)}{F_1(q_j)}
+\log\frac{F_2(q_\ell+2w+4E)}{F_2(q_\ell)}
=L .
\tag{IB14-TWO1.5}
```

All logarithms have positive arguments on a real interval around zero. Since $q_j,q_\ell\in[u^2/144,8u^2]$ and $uJ=o(u^2)$, on any fixed range $|w|\le C uJ$ both perturbed arguments are positive and differ from their references by $o(u^2)$. There,

```math
H'(w)=
-\frac1{(q_j+w)(3(q_j+w)+1)}
-\frac2{(q_\ell+2w+4E)(3(q_\ell+2w+4E)+1)}
<-\frac{c_0}{u^4}
\tag{IB14-TWO1.6}
```

for one absolute $c_0>0$ and all sufficiently large $u$; e.g. bound each perturbed positive argument above by $9u^2$. Moreover $|H(0)|=O(|E|/u^4)=O(J/u^3)$, and $L=O(J/u^3)$, both uniformly. Choose a fixed sufficiently large $C$ relative to those source-bound constants and $c_0$. By strict monotonicity and the mean-value theorem,

```math
H(-CuJ)>L>H(CuJ)
```

for all sufficiently large $u$. The intermediate-value theorem gives a **unique** solution $w\in(-CuJ,CuJ)$, proving

```math
s-q_j=O(uJ),\qquad t-q_\ell=O(uJ)=o(u^2).
\tag{IB14-TWO1.7}
```

Both positivity and original caps follow from (TWO.1–2) and the $o(u^2)$ errors. The scalar laws follow exactly from the defining equations, not as approximations.

For **algebraicity**, the second equation in (TWO1.1) is linear with integer coefficients and the first becomes a degree-two polynomial with integer coefficients after substitution, so any such real root has algebraic degree at most two. This does **not** imply rationality or the existence of ordinary odd integer values. The two selected phases were chosen away from phase zero and mutually nonadjacent, preserving an ordinary root and separating the two possible noninteger sites.

## 4. TWO2 — one quadratic integer gate, with automatically coupled valuations

Define

```math
C:=4K+3\in2\mathbb Z+1,\qquad C\equiv3\pmod8
\tag{IB14-TWO2.1}
```

(the congruence follows because every odd block output minus odd start is even, so $K$ is even). Exact first-moment balance is **equivalent** to

```math
\boxed{t=2s+C.}
\tag{IB14-TWO2.2}
```

Substitute into exact product to obtain the **single explicit integer quadratic**

```math
\boxed{\quad
(18B-16A)s^2+\bigl(9(C+1)B-8AC\bigr)s+(3C+1)B=0.
\quad}
\tag{IB14-TWO2.3}
```

All $A,B,K,C$ are ordinary integers already determined by the $u-2$ genuine blocks. The leading coefficient is strictly negative, hence not zero: exact reference block-product equality gives

```math
\frac BA
=\prod_iF_i(r_i)
<
\prod_iF_i(q_{a_i})
=\frac8{(3+1/q_j)(3+1/q_\ell)}
<\frac89,
\quad\text{so }8A>9B .
\tag{IB14-TWO2.4}
```

The selected real near-reference root is simple by (TWO1.6), so the ordinary integer discriminant

```math
\mathfrak D=
\bigl(9(C+1)B-8AC\bigr)^2
-4(18B-16A)(3C+1)B
\tag{IB14-TWO2.5}
```

is strictly positive. Rationality of either algebraic root requires—and is equivalent to—$\mathfrak D$ being an exact nonnegative **integer square**. Even if that succeeds, ordinary integrality of the *selected physically bounded root* still requires the exact quadratic formula to produce an integer, not merely a rational number.

**Correct outgoing valuation and three-free type collapse to one root check.** If a positive ordinary integer solution $s$ of this quadratic gives $t=2s+C>0$, then:
- If $s$ is **odd** and $s\equiv3\pmod4$, then $t$ is also odd, $t\equiv1\pmod8$ by $C\equiv3\pmod8$, and therefore

```math
\nu_2(3s+1)=1,\qquad \nu_2(3t+1)=2.
\tag{IB14-TWO2.6}
```

Conversely, prescribed *odd* outgoing valuations at both singleton phases require this same $s\equiv3\pmod4$. There is **one**, not two independent, dyadic singleton valuation checks.
- Since $A,B$ are products of positive three-free ordinary odd block starts and outputs, reduction of $B(3s+1)(3t+1)=8Ast$ modulo 3 forces $3\nmid st$ automatically. No separate prime-three gate is needed once both singleton integers and exact product hold.

Thus the **simultaneous ordinary odd integer singleton/valuation completion** of this fixed same-vector construction is equivalent to selecting the physically bounded real quadratic root that satisfies

```math
\boxed{\quad s\in\mathbb Z_{>0},\quad s\equiv3\pmod4,\quad
t=2s+C>0.\quad}
\tag{IB14-TWO2.7}
```

The real-root $O(uJ)$ box is already known to provide positive $s,t$, caps and large numerical magnitude. For an **ordinary integral** candidate, oddness, outgoing exponents and three-free status follow as above. The remaining full physical requirements include **pairwise distinctness of the selected integer phases**, which was not imposed in the block CRT selection, and indexed seams/full-$D$ attainment: because the source word is deliberately nonattaining, **not all seams can close**.

**Boundary, not a solver:** The discriminant square and residue-class checks might fail for every selected IAHS-R3 good word and CRT block choice, or could succeed on some. Neither possibility is proved here; an algebraic real root is *not* an integer candidate until these exact tests pass. No unlabeled local-field unit claim is assigned to an arbitrary real quadratic irrational. If a rational root exists, its corresponding 2-adic/3-adic conditions must be checked with the same original word and root. This construction does not assert an integer Collatz cycle even in the successful arithmetic branch because its fixed original word is nonattaining at $D$.

### Complete source derivation: 2026-10-12-cr14-IBEX14-19-work

Source definitions and labels apply locally to this derivation; the adopted statement and corrections above govern its imported scope.

## The sharp integer-root criterion

Retain EXACTLY the integers defined in TWO2:

```math
A=\prod_i r_i,\quad B=\prod_i z_i,\qquad
K=\sum_i(z_i-r_i)\in2\mathbb Z,\quad
C=4K+3\equiv3\pmod8
```

with $A,B$ positive odd three-free. For the exceptional values $s=x_j,t=x_\ell$, the two exact scalar laws are

```math
t=2s+C,\qquad
B(3s+1)(3t+1)=8Ast.
\tag{IB14-TWO3.1}
```

Eliminating $t$ gives exactly [TWO2.3](../coordination/rounds/cr14/2026-10-12-cr14-IBEX14-18-work.md):

```math
(18B-16A)s^2+\bigl(9(C+1)B-8AC\bigr)s+(3C+1)B=0.
\tag{IB14-TWO3.2}
```


**Strengthened theorem (proved):** If $s,t$ are **positive ordinary integers** satisfying (TWO3.1), then, **without separately assuming either is odd or any 2-adic outgoing valuation**, necessarily

```math
\boxed{
s\equiv3\pmod4,\qquad t\equiv1\pmod8,\qquad
\nu_2(3s+1)=1,\qquad \nu_2(3t+1)=2,\qquad 3\nmid st.
}
\tag{IB14-TWO3.3}
```

In particular ordinary integrality of the physically selected real root $s$ in TWO1 **automatically supplies both singleton positive odd 3-free integer types and both prescribed exact outgoing valuations**, because $t=2s+C$ is then an integer and is already positive by TWO1's real/cap bounds. The extra condition $s\equiv3\bmod4$ written in [TWO2.7](../coordination/rounds/cr14/2026-10-12-cr14-IBEX14-18-work.md) is **redundant**, not an independent filter. TWO2's earlier sufficiency was sound, but the stronger necessity had not been stated.

**Proof.** Since $C\equiv3\bmod8$, $t=2s+C$ is odd for every ordinary integer $s$. All $A,B$ are odd.

If $s$ were even, then $3s+1$ is odd while $t\equiv3\bmod4$, so $3t+1\equiv2\bmod4$. Consequently the left side of the product equation has 2-adic valuation **one**, while the right side $8Ast$ has valuation $3+\nu_2(s)\ge4$, a contradiction.

Thus $s$ is odd. If $s\equiv1\bmod4$, then $3s+1\equiv0\bmod4$, while $t=2s+C\equiv5\bmod8$ makes $3t+1\equiv0\bmod8$. The left side of the product then has 2-adic valuation at least $2+3=5$, but the right side has valuation exactly 3, another contradiction.

Therefore $s\equiv3\bmod4$, giving $\nu_2(3s+1)=1$; and $t=2s+C\equiv6+3=1\bmod8$, so $\nu_2(3t+1)=2$. Finally reduce the same product modulo three: $B(3s+1)(3t+1)\equiv B\not\equiv0\bmod3$, while $8Ast$ is a unit multiple of $st$; hence $3\nmid st$. This proves the complete integer/valuation/3-free claim. QED.

### Complete source derivation: 2026-10-12-cr14-IBEX14-20-work

Source definitions and labels apply locally to this derivation; the adopted statement and corrections above govern its imported scope.

## 1. Original same-vector data

Use the precise [TWO1/18](../coordination/rounds/cr14/2026-10-12-cr14-IBEX14-18-work.md) source domain: one IAHS-R3 canonical legal primitive height-two **nonattaining** word, outgoing singleton exponents $e_j=1,e_\ell=2$, *opposite incoming* exponents $e_{j-1}=2,e_{\ell-1}=1$, and all other same-word true blocks with positive odd 3-coprime ordinary starts $r_i$ and positive odd terminals $z_i$. Each such selected start satisfies

```math
r_i\equiv q_{a_i}\pmod{3^S},\qquad S\ge1,
```

where $q_t=\rho_t(e)/D\in\mathbb Z_3^\times$ is the exact rational periodic reference at that original phase and the congruence is in $\mathbb Z_3$. Set

```math
A=\prod_i r_i,\quad B=\prod_i z_i,\quad K=\sum_i(z_i-r_i)\in2\mathbb Z,\quad C=4K+3 .
\tag{IB14-TWO4.1}
```

Both full scalar equations on exceptional starts $s,t$ are exactly

```math
t=2s+C,\qquad
P(s):=B(3s+1)\bigl(3(2s+C)+1\bigr)-8As(2s+C)=0.
\tag{IB14-TWO4.2}
```


## 2. TWO4 — both mod-three roots always lift to exact 3-adic unit solutions

**Theorem (proved).** The integer data $A,B,C$ from this **exact same-word CRT block construction** satisfy

```math
\boxed{\quad B\equiv A\not\equiv0\pmod3,\qquad C\equiv0\pmod3.\quad}
\tag{IB14-TWO4.3}
```

Consequently the explicit integer quadratic obeys

```math
\boxed{
P(s)\equiv A(1-s^2)\pmod3.
}
\tag{IB14-TWO4.4}
```

It has precisely two roots $s\equiv+1,-1\pmod3$, both **simple**, because $P'(s)\equiv-2As\not\equiv0\pmod3$ there. Each lifts uniquely to a root in $\mathbb Z_3^\times$ by ordinary one-variable Hensel lifting. The corresponding $t=2s+C$ is also a 3-adic unit, with $t\equiv-s\pmod3$.

Thus the same **integer-coefficient completion quadratic** has **exactly two distinct 3-adic unit roots**, one each with the correct original incoming labels $(s,t)\equiv(q_j,q_\ell)=(+1,-1)\pmod3$ and the swapped labels $(-1,+1)$. In particular its integer discriminant is **a square in $\mathbb Q_3$**; this **does not imply** that it is a rational/integer square or that the physically near-reference **real** root is an ordinary odd integer.

**Proof of (TWO4.3).** At the chosen original singleton phases, the exact rational past congruence and recurrence give

```math
q_j\equiv2^{-e_{j-1}}=2^{-2}\equiv+1,\qquad
q_\ell\equiv2^{-e_{\ell-1}}=2^{-1}\equiv-1\pmod3.
```

On the same original rational reference, products over all genuine block ratios and two singleton ratios telescope:

```math
\prod_i F_i(q_{a_i})F_1(q_j)F_2(q_\ell)=1,\quad
F_1(v)=\frac{3+1/v}2,\quad F_2(v)=\frac{3+1/v}4.
```

At the two reference residues,
$F_1(q_j)F_2(q_\ell)\equiv(1/(2\cdot1))(1/(4\cdot(-1)))\equiv(+1)\pmod3$.
Therefore $\prod_iF_i(q_{a_i})\equiv1\pmod3$. Since $r_i\equiv q_{a_i}\pmod3$, each $F_i(v)$ is 3-adically continuous and unit-valued on $\mathbb Z_3^\times$, so

```math
B/A=\prod_i F_i(r_i)\equiv\prod_i F_i(q_{a_i})\equiv1\pmod3.
```

As $A$ is a 3-adic unit, $B\equiv A\not\equiv0\pmod3$.

For the first moment, put $K_0=\sum_i(G_i(q_{a_i})-q_{a_i})\in\mathbb Z_3$. Each $G_i(v)=c_iv+\beta_i$ has $c_i\in3\mathbb Z_3$, so $K-K_0=\sum_i(c_i-1)(r_i-q_{a_i})\equiv0\pmod3$. The exact rational reference's total first-moment identity gives

```math
K_0+\frac{q_j+1}{2}+\frac{1-q_\ell}{4}=0
\quad\Longrightarrow\quad
4K_0+3=q_\ell-2q_j .
```

Thus

```math
C=4K+3\equiv q_\ell-2q_j\equiv(-1)-2(+1)=0\pmod3.
```

This proves (TWO4.3). Reducing (TWO4.2) modulo three gives

```math
P(s)\equiv B-8As(2s+C)
\equiv B-A s^2
\equiv A(1-s^2)\pmod3.
```

Derivative nonvanishing at $s=\pm1$ and ordinary Hensel lifting give exactly the two $\mathbb Z_3^\times$ roots. The leading coefficient $18B-16A\equiv-A\not\equiv0\pmod3$, so there are no third roots of the quadratic in $\mathbb Z_3$; any 3-adic root must reduce to one of the two displayed classes. Since it splits over $\mathbb Q_3$, the discriminant is a square there. QED.

### Complete source derivation: 2026-10-12-cr14-OTTER14-14-work

Source definitions and labels apply locally to this derivation; the adopted statement and corrections above govern its imported scope.

## 2. DYAD1 — compatible incoming and following exponents can be selected

Use one actual IAHS-R3 word from TWO, with its original canonical cut and
height-two bounds. Let $N_1,N_2$ count its exponents 1 and 2. The source gives

```math
N_1>\frac{2u}{5},\qquad
N_2<\frac{3u}{5},\qquad
N_2-N_1>\frac u7.
\tag{OTTER14-DYAD.1}
```

The maximum run lengths are five for exponent 1 and seven for exponent 2,
as already proved in TWO from the same cyclic height bounds.

We can choose separated nonroot singleton phases j and l with

```math
(e_{j-1},e_j)=(2,1),\qquad
(e_{l-1},e_l)=(1,2),\qquad e_{j+1}\ne e_{l+1}.
\tag{OTTER14-DYAD.2}
```

More precisely, one of the two pattern pairs

```math
(211,\ 122),\qquad(212,\ 121)
\tag{OTTER14-DYAD.3}
```

has linearly many choices of each central phase.

**Proof of availability.** Let R be the common number of runs of each symbol,
and let $L_\nu,I_\nu$ be the numbers of runs of length at least two and
of isolated runs, respectively. Since $R\le N_1$ and
$N_2-R\le6L_2$, (DYAD.1) gives $L_2>u/42$.
If $L_1\ge u/100$, the first phases of these two long-run classes yield
the pair $211,122$, with linearly many choices on both sides.

Otherwise $L_1<u/100$, and

```math
R\ge N_1-4L_1>\frac{9u}{25},\qquad
I_1=R-L_1>\frac{7u}{20},\qquad
I_2\ge2R-N_2>\frac{3u}{25}.
```

The isolated-run classes yield $212,121$. Deleting the original root
neighborhood and the finitely many positions adjacent to the other selected
phase leaves valid choices for sufficiently large u. QED.

This selects the slots **before** constructing the ordinary histories.
It does not change the source word, rotate its root, or move already chosen states.

## 3. The actual TWO integer polynomial has two simple dyadic branches

Keep the ordinary block histories from TWO or MC3. At each nonexceptional
block start retain the actual CRT condition

```math
r_i-q_i\in 2^{N_i+S}\mathbb Z_2\cap3^S\mathbb Z_3,\qquad S\ge2.
\tag{OTTER14-DYAD.4}
```

Here $N_i\ge1$ is that block's exponent sum. All $r_i,z_i$ are the same
construction's positive odd ordinary integers and three-units. Put

```math
A=\prod_i r_i,\qquad Z=\prod_i z_i,\qquad
K=\sum_i(z_i-r_i)\in2\mathbb Z,\qquad C=4K+3.
```

For the two exceptional starts s,t, the exact scalar equations are

```math
t=2s+C,\qquad
P(s):=Z(3s+1)\bigl(3(2s+C)+1\bigr)-8As(2s+C)=0.
\tag{OTTER14-DYAD.5}
```

These are the existing TWO equations, with integer coefficients.

**Claim DYAD1.** On the selection (DYAD.2), the actual polynomial P has exactly
two roots in $\mathbb Q_2$. Both have

```math
s\equiv3\pmod4,\qquad t\equiv1\pmod8,
```

and therefore both prescribed dyadic outgoing types. One branch is close
to the original reference:

```math
s-q_j\in2^{S+1}\mathbb Z_2,\qquad
t-q_l\in2^{S+2}\mathbb Z_2.
\tag{OTTER14-DYAD.6}
```

The other branch has exact discrepancies

```math
\nu_2(s-q_j)=2,\qquad \nu_2(t-q_l)=3.
\tag{OTTER14-DYAD.7}
```

Equivalently, for the **unscaled** P in (DYAD.5),

```math
\boxed{\quad
\frac{\operatorname{Disc}(P)}{64}\equiv1\pmod8,\qquad
\nu_2(\operatorname{Disc}(P))=6.
\quad}
\tag{OTTER14-DYAD.8}
```


### Reference parity and integral normalization

Write

```math
q=q_j=4a_*+3,\qquad \widetilde q=q_l=8b_*+1,\qquad a_*,b_*\in\mathbb Z_2.
```

Their rational reference outgoing states are

```math
U=(3q+1)/2=6a_*+5,\qquad
V=(3\widetilde q+1)/4=6b_*+1.
```

In the binary reference, $a_*$ is odd exactly when $e_{j+1}=1$;
$b_*$ is odd exactly when $e_{l+1}=1$. Thus (DYAD.2) makes
$b_*-a_*$ odd.

Use subscript 0 for the products and outside moment of the same rational
reference histories. The exact reference moment gives

```math
C_0=4K_0+3=\widetilde q-2q,\qquad
(C_0+5)/8=b_*-a_*.
```

Hence $K_0\in4\mathbb Z_2$.
CRT transport gives $K-K_0\in2^S\mathbb Z_2$, so $S\ge2$ forces
$K\in4\mathbb Z$. Therefore

```math
\gamma=(C+5)/8=K/2+1
```

is an **odd ordinary integer**.

For two same-length lists of odd integers, expanding products around 1 modulo
four gives $Z-A\equiv\sum(z_i-r_i)=K\pmod4$.
Consequently $A\equiv Z\pmod4$. The following polynomial is integral:

```math
\begin{aligned}
H(w):=\frac{P(4w+3)}{32}
={}&(9Z-8A)w^2\\
&+[9Z(\gamma+1)-A(8\gamma+7)]w\\
&+\frac{Z(30\gamma+5)-A(24\gamma+3)}4.
\end{aligned}
\tag{OTTER14-DYAD.9}
```

The constant is integral because $\gamma$ is odd and $A\equiv Z\pmod4$.
Both the leading and linear coefficients are odd, so $H'(w)$ is a dyadic
unit for every $w\in\mathbb Z_2$.
The actual CRT coherence, not arbitrary unrelated coefficients, determines
the remaining constant parity.

### One extra digit from the correlated product and moment errors

Put $\Delta A=A-A_0$, $\Delta Z=Z-Z_0$, $\Delta K=K-K_0$.
Each block start error has depth at least $S+1$, and each terminal error
depth at least S. Thus

```math
\Delta A\in2^{S+1}\mathbb Z_2,\qquad
\Delta K\in2^S\mathbb Z_2.
```

Expanding the terminal product relative to its reference gives

```math
\frac{\Delta Z}{Z_0}
\equiv\sum_i(z_i-q_i^+)
\equiv\Delta K\pmod{2^{S+1}}.
\tag{OTTER14-DYAD.10}
```

For the first congruence, each reference terminal is an odd unit, its inverse
differs from 1 by an even number, and all product cross terms have depth
$2S\ge S+1$. For the second, the sum of the start errors has depth $S+1$.
In particular,
$\Delta Z-Z_0\Delta K\in2^{S+1}\mathbb Z_2$.

Evaluate P at the original q, using $C=C_0+4\Delta K$ and
the reference identity $Z_0UV=A_0q\widetilde q$:

```math
\frac{P(q)}8
=UV\Delta Z-q\widetilde q\,\Delta A
 +3ZU\Delta K-4Aq\Delta K.
\tag{OTTER14-DYAD.11}
```

Modulo $2^{S+1}$, this equals

```math
Z_0U(V+3)\Delta K\equiv0,
```

since $V+3$ is even; replacing Z by $Z_0$ in the product with
$\Delta K$ costs depth $2S$.
Therefore

```math
P(q)\in2^{S+4}\mathbb Z_2,\qquad
H(a_*)\in2^{S-1}\mathbb Z_2.
\tag{OTTER14-DYAD.12}
```

Since $S\ge2$, the constant term of H is even. We have the exact certificate

```math
\boxed{\quad H(w)\equiv w^2+w\pmod2.\quad}
\tag{OTTER14-DYAD.13}
```


### Lifting and discriminant

Both residues 0 and 1 are simple roots of H modulo two. Each lifts uniquely
to a root in $\mathbb Z_2$. The branch in the residue class of $a_*$
has $w-a_*\in2^{S-1}\mathbb Z_2$, because the derivative is a unit.
The substitutions $s=4w+3$, $t=2s+C$ give (DYAD.6).
The other w differs from $a_*$ by a dyadic unit; (DYAD.7) follows, since
$C-C_0$ has depth $S+2$. Both branches have the original dyadic types.

The quadratic has no other roots. Its integral normalized discriminant is
$1\pmod8$, since H has odd leading/linear coefficients and even constant.
Under the affine change and scaling,
$\operatorname{Disc}(P)=64\operatorname{Disc}(H)$, proving (DYAD.8).
This also directly verifies the exact depth, not just a sufficient Hensel condition.
QED.

## 4. What the dyadic result preserves and what it does not

The incoming patterns in (DYAD.2) remain those of TWO4, so the **same**
ordinary outside histories also give its two simple ternary unit branches.
Thus the same integer-coefficient quadratic splits over both
$\mathbb Q_2$ and $\mathbb Q_3$.

The source construction still has its positive, cap-valid real solution with
exact product and exact first moment, and the ordinary histories remain the
same chosen ones. The refined slot choice works with MC3's enlarged intervals
and explicit seam avoidance. Conditional on that author theorem, it also keeps
the downward repairs, all original physical bounds and the exact sparse,
diverging false-seam count. No extra ordinary state or full PIN is inserted.

**Ordinary integrality remains unpaid.** A discriminant square in both local
fields need not be a rational square. Even a rational square would still
require the selected quadratic-formula divisibility and physical branch.
There is no justified identification of the positive real root with the
reference-aligned dyadic or ternary branch as an ordinary integer.

The correct method-limit statement is: **bare dyadic and ternary solvability
cannot reject all choices of this refined, nonempty TWO constructor.**
It is not a claim that every unrefined TWO slot pair has dyadic roots,
or that any current hard ordinary-integer completion has been found.
Possible obstructions at other primes or in global integer size/divisibility
are not ruled out.

The selected word remains R3, binary height two and $a=1$, with its
nonattaining full D. There is no absorbed-family, high-height, ultra-close,
numerical-minimum or actual least-period upgrade.
<a id="iahs-r6"></a>

## IAHS-R6 — M10/M11: ordinary integers with exact moment and zero full PIN occupation

**Status: Proved conditional.** Source/assembly reviews are retained in the adoption receipt.


**Sources and status:** BOBCAT/22–23, independently accepted by OTTER/13; author correction uptake in BOBCAT/25.
On every sufficiently large upper-convergent source row in the CR14 common result context, and a selected R2-good word, let
$\ell=\max(2,\lfloor\ln u/4\rfloor)$ and choose $h_2,h_3\ge1$ with $T=2^{h_2}3^{h_3}\le u^{1/4}$. Both depths may diverge. Reserve separated exponent-one and exponent-two singletons and split the remainder into full length-$\ell$ blocks plus at most two short remainders. With $k=u/\ell+O(1)$ total blocks there exists one assignment of pairwise distinct ordinary positive odd three-units $x_t$ such that

~~~math
x_t>2^{71},\quad x_t<U_t,\quad x_0<M,\quad
Dx_0\ne\rho(e),\quad \nu_2(3x_t+1)=e_t,
\tag{IAHS-R6.1}
~~~

and exactly $u-k$ original indexed edges are true, every designated join is false, and

~~~math
\mathcal M(x)=0,\qquad
\prod_{i=1}^kz_i-\prod_{i=1}^kr_i\in T\mathbb Z\setminus\{0\},\qquad
\frac{P_+}{P_-}\longrightarrow1,\quad
P_\pm=\sum_t(\pm(x_t-q_t))_+.
\tag{IAHS-R6.2}
~~~

Both AOP-R53 necessary mass-compensation inequalities consequently hold eventually, without making product exact.

Let $s_t=\lceil\log_3 U_t\rceil$ and
$\pi_t=[q_t]_{3^{s_t}}$ be the licensed original least nonnegative full physical PIN. The source polynomial state bound gives $s_t=O(\log u)<u$. The same selection can additionally ensure

~~~math
x_t\ne\pi_t\quad\hbox{for every phase},\qquad
x_{i,j}\equiv q_{i,j}\pmod{3^{h_3+j}}
\quad\hbox{inside every selected block}.
\tag{IAHS-R6.3}
~~~

Partial depth grows along a true block and resets at a seam. It does not identify the phase with its full PIN.

**Proof and retained fixes.** Choose integer centers in the full block class modulo $Q_i=2^{N_i}T$, then amplitudes $j_i\in[J_0,2J_0]$, $J_0=\lceil100u\ell\rceil$. Reject collisions, designated joins and full-PIN equalities for **both** prospective signs before signing; their count is below the available interval. Include every nonreserved remainder, even of length one. A two-dimensional dependence-elimination argument balances moment and signed mass; round the last two fractional coefficients to their **nearest** endpoints. The two singleton increments $2T$ and $4T$ change moment by $+T$ and $-T$; they cancel its integer multiple of $T$ exactly. A common bounded integer parameter avoids the remaining collisions, joins, root equality, PINs and **at most one** positive product-root parameter. Existence of that product root is not asserted. All changes are $o(u^2)$ and preserve caps/basin. This yields D2's nonzero product defect by selection.

This is a nonempty method-limit witness for the stated integer, finite-product-precision, exact-moment observation class. Requiring its false joins or zero PIN occupancy as target predicates would exclude genuine cycles by definition; the corresponding target-containing relaxation allows those joins to be true. No exact-product conclusion is transferred from TWO or Q27.


### Complete source derivation: 2026-10-12-cr14-BOBCAT14-22-work

Source definitions and labels apply locally to this derivation; the adopted statement and corrections above govern its imported scope.

## 1. B14-M10 — exact statement and nonempty domain

Let $u\to\infty$ run along the **coprime reduced upper-convergent** rows of adopted IAHS-R4,

```math
u<n<2u,\quad 0<\eta=n-u\log_2 3<1/u,\quad
\tfrac12<(n-u)/u<\tfrac35,\quad D=2^n-3^u>0.
\tag{B14-M10.1}
```

On each sufficiently large row select **one** canonical binary exponent word $e_t=1+b_t$, with legal ordinary/quotient height $L_t\in\{0,1,2\}$, satisfying **all** IAHS-R2 simultaneous conditions: $C_q>u/100$, $\sigma>u/100$, $N_2>u/1000$ and all distinct length-$s_0=\lfloor2\log_3u-5\rfloor$ cyclic factors. R2 supplies exponentially many such words, so this population is nonempty. The word is primitive, has exact gap gcd $a=1$, and $R=1,D_*=D$, but no full-D endpoint zero is presumed.

Let $q_t=\rho_t(e)/D$, $M=\rho_{\rm mech}/D$ and
$U_t=2^{L_t+1}M$ be the reference profile and **original strict physical phase caps**. IAHS-R4 gives uniformly

```math
q_t\ge M/4\gg u^2,\qquad
U_t-q_t>\frac{\sigma u}{24\ln2}>
\frac{u^2}{2400\ln2},\qquad
\frac1{16}<\frac{3^j}{2^{E_{t,j}}}<8
\quad(0\le j\le\ell),
\tag{B14-M10.2}
```

where $\ell=\max(2,\lfloor\ln(u)/4\rfloor)$. The last bound follows also from the cyclic floor and height-two formula, as in M8/M9.

Choose integer precisions $h_2,h_3\ge1$ with

```math
T=2^{h_2}3^{h_3}\le u^{1/4}.
\tag{B14-M10.3}
```

Both may diverge (e.g. logarithmically). Choose one **phase of exponent 1** and one **different, nonadjacent phase of exponent 2** as singleton blocks. Both exponent populations are linear in $u$ because $1/2<(n-u)/u<3/5$, so such choices exist. Split each of the remaining one or two cyclic intervals into blocks of length $\ell$ plus at most one shorter remainder per interval. Thus every non-singleton block has length $\le\ell$, all but $O(1)$ have length $\ell$, and

```math
k=\frac u\ell+O(1)=O(u/\ln u)
\tag{B14-M10.4}
```

is the number of all blocks, including the two singletons. Require all indexed edges **inside** each block to be exact accelerated odd steps; block joins may fail. Denote starts $r_i$, actual odd outgoing terminals $z_i$, lengths $\ell_i$, exponent sums $N_i$, and prefix multipliers

```math
c_i=\frac{3^{\ell_i}}{2^{N_i}},\quad
a_{i,j}=\frac{3^j}{2^{E_{i,j}}},\quad
S_i=\sum_{0\le j<\ell_i}a_{i,j},\quad
Q_i=2^{N_i}T.
\tag{B14-M10.5}
```


**Imported construction theorem (independently accepted at the corrected source scope).** For all sufficiently large such rows/selected words there is one **globally indexed** assignment of $u$ positive **odd** integers $x_t$, such that:

1. Every $x_t$ is prime to three and greater than $2^{71}$, pairwise distinct, and obeys $0<x_t<U_t$ at its original canonical phase. The word retains $H_{\max}=2$, $C_q>u/100$, the IAHS factor-richness and the automatic $a=1,R=1$ quotient branch. Its canonical root satisfies $Dx_0\ne\rho(e)$, by an **explicitly nonzero** root displacement.
2. Every actual outgoing $2$-valuation is $e_t=\nu_2(3x_t+1)$. Exactly $u-k$ original indexed edges (all those interior to blocks) are true, and **all $k$ block joins** are false.
3. The separate **successor first moment holds as an exact integer equality**:

```math
\boxed{\quad
\sum_{t<u}\frac{3x_t+1}{2^{e_t}}=\sum_{t<u}x_t,
\quad\text{equivalently }\sum_{i=1}^k(z_i-r_i)=0.
\quad}
\tag{B14-M10.6}
```

4. The **product difference** is an integer multiple of the growing declared modulus and is **provably nonzero** on the selected assignment:

```math
\boxed{\qquad
\prod_i z_i-\prod_i r_i\ \in\
T\mathbb Z\setminus\{0\}.
\qquad}
\tag{B14-M10.7}
```

Thus exact global product is not asserted and fails for this particular witness; the same-word exact local valuations and moment are not being confused with indexed or endpoint closure.
5. The same-vector positive/negative reference-displacement masses $P_\pm=\sum_t(\pm(x_t-q_t))_+$ satisfy

```math
\boxed{\quad P_+/P_-\longrightarrow1. \quad}
\tag{B14-M10.8}
```

In particular, eventually **both** independently adopted AOP-R53.2 necessary product-compensation inequalities $P_-\ge\kappa P_+$ and $P_+\ge\kappa P_-$ hold, with $\kappa=(3M+8)/[576(27M+1)]$ on the common box $[M/8,9M]$.

These conditions hold **on one original word and one assigned integer vector**; no different witness supplies the moment, caps or compensating signs.

## 2. Building robust future/past integer cylinders and distinctness for either sign

For each non-singleton block $i$, choose an **integer** center $r_i^0$ satisfying

```math
r_i^0\equiv q_i\pmod{Q_i},\qquad
\theta_i:=r_i^0-q_i,\quad |\theta_i|\le Q_i/2.
\tag{B14-M10.9}
```

The congruence is well-defined because the rational denominator $D$ is coprime to 6. Let $J=\lceil100u\ell\rceil$ and choose a *single* integer $j_i\in[J,2J]$, defining two possible starts and histories:

```math
r_i^\pm=r_i^0\pm j_iQ_i,\qquad
x_{i,t}^\pm=q_{i,t}+a_{i,t}(\theta_i\pm j_iQ_i).
\tag{B14-M10.10}
```

Both starts lie in the required congruence class. Because

```math
Q_{\max}\le T2^{2\ell}\le u^{\,1/4+(\ln2)/2},
\qquad
2JQ_{\max}=O(u\ell\,T2^{2\ell})=o(u^2),
\tag{B14-M10.11}
```

both possible histories are positive and within all original caps on every phase, eventually beyond any fixed basin threshold. They are ordinary odd, 3-coprime and have every exact outgoing exponent: at each prefix (including the outgoing terminal), the error from the rational odd reference has $2$-adic depth at least $h_2$ and ternary depth at least $h_3$. The formal composite divides an integer by a power of two; 2-adic integrality makes it an ordinary integer, and 2-adic oddness certifies the exact valuation.

**Robust finite forbidden-value selection.** Choose the non-singleton $j_i$ successively while recording *both* possible sign histories. For either sign, equality of two phases in the same block is a nonconstant affine equation in $j_i$ because their slopes $3^a/2^{E_a}$ and $3^b/2^{E_b}$ cannot coincide for $a\ne b$. Equality of any new phase to any of the at most $2u$ previous possible-sign phase values is likewise a nonconstant affine equation in $j_i$. Together these forbid at most

```math
4u\ell+O(\ell^2)+O(1)<J
\tag{B14-M10.12}
```

integer values for all sufficiently large $u$. Also exclude both sign choices of each already-selected **adjacent** block seam, and if two long blocks meet over cyclic wrap, their last-to-first seam, at an additional constant number of excluded values. Thus one $j_i\in[J,2J]$ remains. After all such choices, **any later sign selection** produces pairwise distinct states, and all joins between consecutive non-singleton blocks are false. No unseen cross-block pair may be merged as a proof shortcut. The two reserved singleton joins and their state coincidences are enforced in section 4.

## 3. Two-dimensional sign balancing and the exact moment resource

Each non-singleton block's real affine slope obeys $0<c_i<8$ and $|c_i-1|<7$. Put

```math
v_i=\left((c_i-1)j_iQ_i,\ \frac{j_iQ_i S_i}{\ell}\right)\in\mathbb R^2,
\qquad \|v_i\|_\infty\le16JQ_{\max}.
\tag{B14-M10.13}
```

**Elementary two-dimensional rounding lemma.** Given finitely many vectors $v_i\in\mathbb R^2$ with $\|v_i\|_\infty\le V$, there are signs $\epsilon_i\in\{\pm1\}$ with

```math
\left\|\sum_i\epsilon_i v_i\right\|_\infty\le2V.
\tag{B14-M10.14}
```

Indeed start with all coefficients $t_i=0$ and $\sum t_iv_i=0$. While more than two coefficients lie strictly between $-1$ and $1$, the corresponding vectors have a nontrivial linear dependence. Vary those coefficients continuously along that dependence, preserving the zero vector sum, until at least one reaches $\pm1$. Repeat; at most two fractional coefficients remain. Rounding each remaining coefficient to its nearest endpoint changes that coefficient by at most one and each summed coordinate by at most $2V$. This constructive existential argument does not use probabilistic independence or numerical search.

Fix signs obtained from (M10.14); the chosen long block starts are $r_i=r_i^{\epsilon_i}$. The moment and signed displacement contributions obey

```math
\left|\sum_{\rm long}\epsilon_i(c_i-1)j_iQ_i\right|\le32JQ_{\max},\qquad
\left|\sum_{\rm long}\epsilon_i j_iQ_iS_i\right|
\le32\ell JQ_{\max}.
\tag{B14-M10.15}
```

Define $\mathcal Q=\sum_{\rm long}Q_i$ and positive unsigned lead mass

```math
\mathcal A=\sum_{\rm long}j_iQ_iS_i.
```

All but $O(1)$ long blocks have length $\ell$, exponent sum $N_i\ge\ell$, and together cover $u-O(\ell)$ phases. Since $S_i>\ell_i/16$,

```math
\boxed{\quad
\mathcal A\ge\frac J{16}\sum_{\rm long}\ell_iQ_i
\ge cJu\,2^\ell T\qquad(c>0\text{ fixed}),
\quad
\frac{\ell JQ_{\max}}{\mathcal A}
=O(\ell\,2^\ell/u)=o(1).
\quad}
\tag{B14-M10.16}
```

The center errors $\theta_i$ contribute at most $(7/2)\mathcal Q$ to the first-moment difference and $4\sum_{\rm long}\ell_iQ_i$ to the signed state displacement. Both are smaller than the leading mass by factors tending to zero.

## 4. Two **ordinary odd integer** singleton compensators: exact moment, caps and zero seam matches

Reserve the singleton with exponent $1$ (label +) and the singleton with exponent $2$ (label −). Pick baseline ordinary positive integers $a_0,b_0$ in the prescribed cylinders,

```math
0<a_0-q_+ \le2T,\quad a_0\equiv q_+\pmod{2T},\qquad
0<b_0-q_- \le4T,\quad b_0\equiv q_-\pmod{4T}.
\tag{B14-M10.17}
```

These are odd and have actual valuations $1$ and $2$, respectively. Together with all **fixed signed non-singleton blocks**, let the total integer successor first-moment defect be

```math
\Delta_0=\sum_i(z_i-r_i)\in\mathbb Z.
```

Reference moments telescope; for each block
$(z_i-r_i)-(q_i^+-q_i)=(c_i-1)(r_i-q_i)$.
Because $r_i-q_i\equiv0\pmod {2^{N_i}T}$ in the 2-/3-local rings and the final assigned states are ordinary integers, **the integer** $\Delta_0$ is divisible by $T$. By (M10.15) and the center bounds,

```math
|\Delta_0|\le(7/2)\mathcal Q+32JQ_{\max}+2T.
\tag{B14-M10.18}
```

Put $d=\Delta_0/T\in\mathbb Z$, $t_+=\max(-d,0)$, $t_-=\max(d,0)$.
For a further integer parameter $s\ge1$, define the **two actual singleton starts**

```math
\boxed{\quad
a(s)=a_0+2T(t_++s),\qquad
b(s)=b_0+4T(t_-+s).
\quad}
\tag{B14-M10.19}
```

Their actual odd successors are

```math
A(s)=\frac{3a(s)+1}{2},\qquad
B(s)=\frac{3b(s)+1}{4}.
```

Increasing $a$ by $2T$ increases the original successor-minus-start by $+T$; increasing $b$ by $4T$ **decreases** it by $T$. Therefore

```math
\sum_i(z_i-r_i)
=\Delta_0+T(t_+-t_-)+T(s-s)=0
\tag{B14-M10.20}
```

**as an exact ordinary integer equality for every $s$**. Their CRT root residues, positivity, oddness, three-free type and exact outgoing valuations are all preserved.

The new singleton displacements satisfy, for $1\le s\le4u+20$,

```math
0<a(s)-q_+,\ b(s)-q_-
=O(\mathcal Q+JQ_{\max}+uT)
=o(u^2).
\tag{B14-M10.21}
```

Thus their source-basin and original strict physical caps remain valid on the **same word**. No real or nonintegral slot has been inserted.

The previously chosen long blocks have $u-2$ states. For each of the two affine singleton roots $a(s),b(s)$, equality with a fixed long state excludes at most one $s$; equality $a(s)=b(s)$ excludes at most one more because their slopes are $2T$ and $4T$. Each singleton incoming/outgoing seam equals an adjacent assigned endpoint/start for at most one $s$; two adjacent singleton seams are excluded by their original nonadjacent selection. Thus fewer than $2u+O(1)$ values of $s$ are forbidden by **all** remaining distinctness and seam tests.

Let $R_{\rm long}=\prod_{\rm long}z_i,\ S_{\rm long}=\prod_{\rm long}r_i$. With long starts held fixed, the full ratio

```math
\frac{\prod_i z_i}{\prod_i r_i}
=\frac{R_{\rm long}}{S_{\rm long}}\,
\frac{3a(s)+1}{2a(s)}\,\frac{3b(s)+1}{4b(s)}
\tag{B14-M10.22}
```

is **strictly decreasing** in $s>0$, since both singleton starts increase and both factors $3+1/x$ decrease strictly. Consequently at most **one** real $s$ has exact product 1. Exclude also this possible single integer $s$ from $1,\ldots,4u+20$. At least one permissible $s$ remains. For it, the entire integer vector is pairwise distinct, all block joins false, first moment **exactly zero**, and exact product **not** equal to one. Every block start remains congruent to its reference modulo $2^{N_i}T$, so the original M8/M9 product-ratio argument gives

```math
T\mid \left(\prod_i z_i-\prod_i r_i\right);
```

our last exclusion proves this difference is not zero, establishing (M10.7). The chosen singleton parameters preserve a further free real root parameter **for testing** exact product, but do not claim a positive integral exact-product solution.

## 5. Both actual reference-displacement signs have asymptotically equal mass

At every long phase the displacement is $a_{i,j}(\theta_i+\epsilon_i j_iQ_i)$. Its sign is $\epsilon_i$, as $j_i\ge J\gg1$, and its unsigned mass differs from $j_iQ_iS_i$ by at most $Q_iS_i/2$. Therefore

```math
P_{+,\rm long}+P_{-,\rm long}
=\mathcal A+O\left(\sum\ell_iQ_i\right),
```


```math
P_{+,\rm long}-P_{-,\rm long}
=\sum_i\epsilon_i j_iQ_iS_i+
O\left(\sum\ell_iQ_i\right).
\tag{B14-M10.23}
```

Equation M10.15 bounds the first signed sum by $32\ell JQ_{\max}$. Equation M10.21 bounds the **positive** mass contributed by both singleton starts by
$O(\mathcal Q+JQ_{\max}+uT)$.
Divide all error terms by the lower bound M10.16:

```math
\frac{\ell JQ_{\max}}{\mathcal A}
=O(\ell\,2^\ell/u),\qquad
\frac{\sum\ell_iQ_i}{\mathcal A}=O(1/J),\qquad
\frac{\mathcal Q+JQ_{\max}+uT}{\mathcal A}=o(1).
\tag{B14-M10.24}
```

Both $\ell\,2^\ell/u\to0$ and $J\to\infty$; hence

```math
P_+=\left(\tfrac12+o(1)\right)\mathcal A,\qquad
P_-=\left(\tfrac12+o(1)\right)\mathcal A.
\tag{B14-M10.25}
```

All states $x_t,q_t$ lie in the uniform source box $[M/8,9M]$ for sufficiently large $u$ by $q_t\in[M/4,8M]$ and every error $o(u^2)=o(M)$. Thus (M10.25) implies both imported AOP-R53.2 compensation inequalities with $\kappa=(3M+8)/[576(27M+1)]<1/5000$ eventually. It does **not** imply exact log-product cancellation.

Finally, no assigned phase equals its rational reference: long displacements have $|\theta_i\pm j_iQ_i|>0$, and both singleton displacements are strictly positive. In particular the original assigned root $x_0\ne q_0$, yielding **by direct algebra** $Dx_0\ne\rho(e)$, not by an invalid inference from wrong seams.

### Complete source derivation: 2026-10-12-cr14-BOBCAT14-23-work

Source definitions and labels apply locally to this derivation; the adopted statement and corrections above govern its imported scope.

## Exact additional assertions

Let $q_t=\rho_t(e)/D$, $M=\rho_{\rm mech}/D$, $U_t=2^{L_t+1}M$, and $s_t$ be the least physical depth with $3^{s_t}\ge U_t$. On these fixed-height, sufficiently large source rows, the adopted polynomial mechanical-root bound gives $s_t=O(\log u)<u$, and $U_{t+1}\le2U_t$ gives $s_{t+1}\le s_t+1$. Hence the original IAQH-R13 physical PIN $\pi_t=\mathsf{Pin}_t(s_t)=[q_t]_{3^{s_t}}$ is licensed.

**Claim (conditional on M10):** M10's witness can additionally be selected to satisfy simultaneously

```math
\boxed{0<x_0<M,\qquad x_t\ne\pi_t\text{ for every original phase }t,\qquad
x_{i,j}\equiv q_{i,j}\pmod{3^{h_3+j}}\text{ in }\mathbb Z_3.}
\tag{B14-M11.1}
```

This is **zero** full occupied physical PINs, not merely an unoccupied receiving start. The congruence precision is partial; it does **not** identify an ordinary integer with its least full PIN. Exact product remains **nonzero** in the selected witness by M10's explicit product-root avoidance.

### Tighter original root cap

Since the selected word has more than $u/100$ positive ordinary heights, the mechanical numerator difference satisfies

```math
\rho_{\rm mech}-\rho(e)=\sum_{j<u}2^{m_j}3^{u-1-j}(1-2^{-L_j})
>\frac{\sigma}{4}3^{u-1}.
```

At positive-height phases $1-2^{-L_j}\ge1/2$ and $2^{m_j}>3^j/2$. The upper-convergent relation $0<\eta<1/u$ gives
$D=3^u(2^\eta-1)<2(\ln2)3^u/u$. Consequently

```math
\boxed{M-q_0>\frac{\sigma u}{24\ln2}>
\frac{u^2}{2400\ln2}.}
\tag{B14-M11.2}
```

Every phase displacement in M10 is $o(u^2)$, including the two corrected singleton roots. Thus $|x_0-q_0|<M-q_0$ eventually and $x_0<M$, without asserting the stronger numerical-minimum identity.

### Excluding every full PIN in the original block/root selector

In M10's robust two-sign long-block step, every original phase is a nonconstant affine function of the selected integer $j_i$:

```math
x_{i,t}^{\pm}=q_{i,t}+\frac{3^t}{2^{E_{i,t}}}(\theta_i\pm j_iQ_i).
```

Each equality $x_{i,t}^{\pm}=\pi_{i,t}$ therefore forbids at most **one** integer $j_i$ per sign/phase. To exclude **all** phase PIN occupations for both hypothetical sign paths costs at most $2\ell$ additional values, while M10 reserved $J=\lceil100u\ell\rceil$ choices and used fewer than $4u\ell+O(\ell^2)+O(1)$ for robust distinctness/seam tests. The selection still succeeds. Its two-dimensional sign balancing and subsequent bounds do not depend on the excluded values.

The two reserved singleton starts $a(s)=a_0+2T(t_++s)$, $b(s)=b_0+4T(t_-+s)$ are nonconstant in the common integer parameter $s$. Each possible equality with its own full physical PIN forbids at most one $s$. M10 used fewer than $2u+O(1)$ forbidden values for original distinctness/seam checks and at most one further $s$ for exact product; extending that finite list by two is still dominated by its $4u+20$ candidate values. Thus the selected witness has **no** full occupied PIN.

At each block start the exact ordinary CRT congruence $r_i-q_i\equiv0\pmod{3^{h_3}}$ remains unchanged. Exact true internal edges propagate the difference by $3^j/2^{E_{i,j}}$, so every assigned interior phase agrees with its rational reference modulo $3^{h_3+j}$. Both singleton correctors preserve their original ternary classes. This proves M11.1, *conditional on the source M10 theorem*.
<a id="iahs-r7"></a>

## IAHS-R7 — M12: a different integer family with positive curvature surplus and repair cost

**Status: Proved conditional.** Source/assembly reviews are retained in the adoption receipt.


**Sources and status:** BOBCAT M12, M13+ and RAVEN EDIT1; independent OTTER/17 and the peer receipts below.
For every sufficiently large R3 row and R2-good word, set

~~~math
\ell=\lfloor\ln u/4\rfloor,\quad
h_2=\left\lfloor\frac{\ln u}{8\ln2}\right\rfloor,\quad
h_3=\left\lfloor\frac{\ln u}{8\ln3}\right\rfloor,\quad
T=2^{h_2}3^{h_3},\quad J_0=\lceil100u\ell\rceil.
\tag{IAHS-R7.1}
~~~

Thus $u^{1/4}/6<T\le u^{1/4}$. There is a same-word ordinary integer vector with pairwise distinct positive odd three-unit phases, all actual outgoing valuations, original caps, $x_0<M$, all phases above $2^{71}$ eventually, $u-O(u/\ln u)$ true original indexed edges and false designated joins, exact first moment, growing product congruence, and $P_+/P_-\to1$. It lies in $[M/16,9M]$. For absolute positive constants independent of the sufficiently large row/word,

~~~math
V\ge c_1uJ_0^2\,9^\ell T^2,\qquad
|H|\le C_2\ell J_0\,3^\ell T/M^2,\qquad
L(x)\ge c_3uJ_0^2\,9^\ell T^2/M^3>0.
\tag{IAHS-R7.2}
~~~

**Bound Result.** Every repair to exact product by replacing $r$ original coordinates with **arbitrary positive real values** must satisfy

~~~math
r>\frac{3M}{16}L(x)
\ge c_4(\ln u)^2u^{(\ln3-1)/2}\longrightarrow\infty.
\tag{IAHS-R7.3}
~~~

The replacements need not obey caps, oddness, outgoing types, moment or genealogy. The old base and fixed original $n$ remain indispensable. The exponent $(\ln3-1)/2=0.049306\ldots$ is source-specific, not an algorithmic complexity bound.

**Proof.** Transfer the cap-margin identity, not R4's detuning assumption. The cyclic height formula gives $N_i=\ell_i n/u+O(3)$, hence $Q_i=2^{N_i}T\asymp3^\ell T$ on full blocks and the same upper bound on all remainders. The robust all-sign exclusions from D still fit fewer than $J_0$ choices. Balance the three coordinates consisting of moment, signed displacement mass and weighted derivative; dependence elimination leaves at most three fractional coefficients, and nearest-endpoint rounding bounds the error by three times the largest coordinate norm. The two ordinary singleton corrections restore moment exactly and preserve the derivative bound. Full blocks cover at least half the phases eventually and each carries displacement of size comparable to $J_0 3^\ell T$, giving the lower bound for $V$.

A.1 now makes curvature dominate the signed first variation by a factor tending to infinity, since
$uJ_0 3^\ell T/(\ell M)\gg3^\ell T$.
Apply A.3 with old lower bound $A=M/16$.
Finally $M<u^2$, $9^\ell\ge u^{(\ln9)/4}/9$ and $T>u^{1/4}/6$ give E3. Neither $M<u^2$ nor this exponent is inherited by D.

M11's optional zero-PIN extension is not part of this selected export; its changed-row argument is retained in OTTER/17. E2 already proves selected-profile nonattainment. It does not show that a genuine cycle shares the selected nonzero variance, nor force a proper fixed subset with A.2's rejecting envelope.


### Complete source derivation: 2026-10-12-cr14-BOBCAT14-26-work

Source definitions and labels apply locally to this derivation; the adopted statement and corrections above govern its imported scope.

## 1. Exact curvature identity and a necessary variance budget

For any positive word with $D=2^n-3^u>0$, write $q_t=\rho_t(e)/D$ for its **same-word** positive rational cyclic profile. It satisfies $\prod_t(3+1/q_t)=2^n$. For a positive assigned real or integer phase vector put

```math
\delta_t=x_t-q_t,\quad
f(v)=\log(3+1/v),\quad
w(v)=\frac1{v(3v+1)},\quad
\Pi(x)=2^{-n}\prod_t(3+1/x_t).
\tag{B14-M12.1}
```

Then

```math
f'(v)=-w(v),\qquad
f''(v)=\frac{6v+1}{v^2(3v+1)^2}>0.
```

For $v\ge1$, $3v+1\le4v$ yields $f''(v)\ge3/(8v^3)$. In particular if both $q_t,x_t\in[M/16,9M]$ with $M\ge16$, Taylor's theorem on the connecting interval gives

```math
\boxed{
\log\Pi(x)
=-\sum_t w(q_t)\delta_t+\mathcal C(x),\qquad
\mathcal C(x)\ge
\frac1{3888M^3}\sum_t\delta_t^2 .
}
\tag{B14-M12.2}
```

Here $\mathcal C(x)$ is the **exact** sum of positive integral remainders

```math
\mathcal C(x)=\sum_t \delta_t^2\int_0^1(1-s)
  f''(q_t+s\delta_t)\,ds,
\tag{B14-M12.3}
```

and $f''\ge 1/(1944M^3)$ because every connecting value is at most $9M$.
The displayed equality is valid for **both displacement signs**, with no endpoint or indexed assumption.

An exactly product-balanced vector $\Pi(x)=1$, if nonreference, therefore necessarily has

```math
\boxed{\quad
\sum_t w(q_t)\delta_t
=\mathcal C(x)\ge\frac{\sum_t\delta_t^2}{3888M^3}>0.
\quad}
\tag{B14-M12.4}
```

This strengthens a mere two-sided positive/negative mass test, but is another quantitative consequence of **the very same** AOP product law. It is a *conditional necessary inequality*, not a second arithmetic resource.

## 2. Nonempty hard-scale source and a high-amplitude 3D-balanced integer selector

Take the **infinitely many coprime IAHS-R3 row parameters**

```math
u\to\infty,\quad n=u+k,\quad 4/7<k/u<3/5,\quad
1/u\le\eta=n-u\log_2 3<6/u,\quad D>0,
\tag{B14-M12.5}
```

and **any one R2-good canonical height-two word on each row**, retaining $\sigma(L)>u/100$, $C_q>u/100$, the complete R2 short-factor distinctness and primitive binary word. We do **not** need to select R3's specifically *nonattaining* word: its numerical bounds and the original IAHS-R4 cap-difference argument hold uniformly for every such R2-good height-two word. Thus no endpoint membership is asserted for our chosen word; in particular the class is not defined by assuming $\rho(e)\not\equiv0\bmod D$.

Let $m_t=\lfloor tn/u\rfloor$, $L_t=m_t-E_t\in\{0,1,2\}$,
$M=\rho_{\rm mech}/D$, and $U_t=2^{L_t+1}M$.
The R3 proof and height-two cyclic prefix comparison give

```math
u^2/36<M<u^2,\qquad M/8\le q_t\le8M,\qquad
U_t-q_t>u^2/7200,\qquad M-q_0>u^2/7200 .
\tag{B14-M12.6}
```

For the last two, the IAHS-R4 common positive-height summand estimate is
$\sigma 3^{u-1}/(4D)>\sigma u/72>u^2/7200$ since $D<6\,3^u/u$.
No assertion that the rational states are ordinary integers is used.

Define

```math
\ell=\max(2,\lfloor(\ln u)/4\rfloor),\quad
h_2=\Bigl\lfloor\frac{\ln u}{8\ln2}\Bigr\rfloor,\quad
h_3=\Bigl\lfloor\frac{\ln u}{8\ln3}\Bigr\rfloor,\quad
T=2^{h_2}3^{h_3},\quad
J=\lceil100u\ell\rceil.
\tag{B14-M12.7}
```

For sufficiently large $u$, $h_2,h_3\ge1$ and

```math
\boxed{\frac16u^{1/4}<T\le u^{1/4},\qquad
3^\ell\asymp u^{(\ln3)/4}.}
\tag{B14-M12.8}
```

Reserve separated singleton phases with exponents 1 and 2.
Partition the remaining one or two intervals into length-$\ell$ blocks plus
at most two nonreserved short remainders. Hence all but $O(\ell)$ of the
$u-2$ nonreserved phases belong to full length-$\ell$ blocks,
and the number of blocks is $O(u/\ln u)$.

For each nonreserved block $i$, with original exponent sum $N_i$,
take $Q_i=2^{N_i}T$. The cyclic floor/height-two identity gives
$N_i=\ell_i n/u+O(3)$, and hence

```math
Q_i\le C\,3^\ell T=:Q_{\max},\qquad
Q_i\ge c\,3^\ell T=:Q_{\min}
\ \ \text{on every length-}\ell\text{ block},
\tag{B14-M12.9}
```

for absolute $c,C>0$. The $O(1)$ factor comes from
$n/u=\log_2 3+\eta/u$, $\eta<6/u$, and
$\ell=O(\ln u)$, so it is **uniform**, not a growing
$2^{2\ell}$ discrepancy.

Choose an ordinary residue-class center
$r_i^0\equiv q_{a_i}\pmod{Q_i}$ with
$\theta_i=r_i^0-q_{a_i}$, $|\theta_i|\le Q_i/2$.
As in reviewed B14-M10, choose each integer
$j_i\in[J,2J]$ so **both** prospective signed starts
$r_i^\pm=r_i^0\pm j_iQ_i$ generate legitimate odd,
three-coprime, outgoing-valuation-correct integer histories
without internal collisions or collisions with any previously
selected possible-sign history. A local/global equation forbids
at most one $j_i$; the M10 bound
$4u\ell+O(\ell^2)+O(1)<J$ remains valid.
All nonreserved within-block indexed edges are genuine.
The singleton collisions/seams are separately avoided after
the moment correction; this uses at most $2u+O(1)$ further
integer choices. If desired, the M11 additional $2\ell$
full-PIN exclusions per nonreserved block and two singleton
exclusions also fit the same reserves.

**New 3-coordinate signing.**
For each nonreserved block put

```math
a_{i,j}=\frac{3^j}{2^{E_{i,j}}},\quad
c_i=\frac{3^{\ell_i}}{2^{N_i}},\quad
S_i=\sum_{0\le j<\ell_i}a_{i,j},\quad
W_i=\sum_{0\le j<\ell_i}a_{i,j}w(q_{i,j}),
```

and the real vector

```math
\boxed{v_i=j_iQ_i
\left(c_i-1,\ \frac{S_i}{\ell},\
\frac{M^2W_i}{\ell}\right)\in\mathbb R^3.}
\tag{B14-M12.10}
```

Uniformly $1/16<a_{i,j}<8$, $0<c_i<8$,
and $q_{i,j}\ge M/8$, so
$\|v_i\|_\infty\le C_0JQ_{\max}$ for a fixed absolute $C_0$.
The elementary **three-dimensional linear-dependence rounding lemma**
chooses signs $\varepsilon_i\in\{\pm1\}$ with

```math
\boxed{\left\|\sum_i\varepsilon_iv_i\right\|_\infty
\le3C_0JQ_{\max}.}
\tag{B14-M12.11}
```

Proof: begin with zero fractional coefficients in $[-1,1]$;
while more than three remain fractional, move along a nonzero
linear dependence, preserving zero vector sum until an endpoint
is reached. Round the final at most three fractional coordinates
to their *nearest* endpoints, changing each by at most one and
hence the whole vector by at most $3C_0JQ_{\max}$.
This is the accepted M10 2D balancing argument with one genuinely
additional derivative coordinate, not a probabilistic assumption.

The first coordinate bounds the nonreserved **first-moment error**
by $O(JQ_{\max})$, including all center errors.
The second balances the actual positive and negative displacement
masses as in M10:
their difference is $O(\ell JQ_{\max}+uQ_{\max})$,
whereas their unsigned mass is
$\mathcal A\ge c_0Ju\,3^\ell T$.
Thus $P_+/P_-\to1$ after the two singleton repairs.
The third coordinate newly bounds the reference-weighted
**first variation** of all nonreserved phases,
including centers:

```math
\boxed{
\left|\sum_{\rm nonreserved}w(q_t)(x_t-q_t)\right|
\le \frac{C_1\ell J3^\ell T}{M^2}.
}
\tag{B14-M12.12}
```

Here $w(q_t)\le 64/(3M^2)$;
the total center contribution is
$O(uQ_{\max}/M^2)$, dominated by the displayed term.

The same reviewed M10 **two ordinary integer singleton corrections**
now make the successor first moment exactly zero.
The initial integral moment error is divisible by $T$.
An exponent-1 start shift $+2T$ raises $z-r$ by $+T$;
an exponent-2 start shift $+4T$ lowers it by $-T$.
The corrections plus the free common parameter
$1\le s\le4u+20$ have total size
$O(JQ_{\max}+uT)=o(u^2)$.
All original cap/basin/dyadic outgoing/ternary root gates and
the distinctness/seam exclusions of M10 remain intact.
The reference-weighted contribution of the two actual singleton
phases is also $O(JQ_{\max}/M^2)$; hence

```math
\boxed{
\left|H(x):=\sum_{t<u}w(q_t)(x_t-q_t)\right|
\le \frac{C_2\ell J3^\ell T}{M^2}.}
\tag{B14-M12.13}
```

As in M10, all assigned states are ordinary positive odd,
prime to three, **pairwise distinct**, above $2^{71}$
for large $u$, inside their original strict phase caps,
and $x_0<M$. They have exact first moment, a growing
product congruence modulo $T$, and $u-O(u/\ln u)$
genuine original indexed edges. Nonreserved displacements
have both signs; actual $P_\pm$ satisfy the AOP necessary
two-sided compensation inequalities.

## 3. Second-order surplus dominates every bounded-slot product adjustment

For each **full length-$\ell$ nonreserved block**,
$|r_i-q_{a_i}|\ge (J-\tfrac12)Q_i\ge JQ_i/2$
and $a_{i,j}>1/16$.
At least $u/2$ phases belong to these blocks for large $u$;
thus the signed displacements, whatever their signs, obey

```math
\boxed{
V(x):=\sum_{t<u}(x_t-q_t)^2
\ge c_1uJ^2\,9^\ell T^2.
}
\tag{B14-M12.14}
```

The source bounds and
$JQ_{\max}=O(u\ell\,3^\ell T)
=O((\ln u)u^{1+(\ln3+1)/4})=o(u^2)$
show all $q_t,x_t$ lie in the **same positive collar**

```math
M/16\le q_t,x_t\le9M
\tag{B14-M12.15}
```

for sufficiently large $u$.

Apply the exact convexity identity M12.2 to **all original phases**,
including the actual compensated singletons:

```math
\log\Pi(x)\ge
\frac{c_1uJ^2\,9^\ell T^2}{3888M^3}
-\frac{C_2\ell J3^\ell T}{M^2}.
\tag{B14-M12.16}
```

The ratio of its positive quadratic term to the magnitude
of the first-order term is bounded below by

```math
c\,\frac{uJ3^\ell T}{\ell M}
\ge c'\,3^\ell T\longrightarrow\infty,
\tag{B14-M12.17}
```

because $M<u^2$ and $J\ge100u\ell$.
Hence for an absolute constant $c_3>0$
and all sufficiently large source rows,

```math
\boxed{\qquad
\log\Pi(x)\ge
c_3\,\frac{uJ^2\,9^\ell T^2}{M^3}>0,
\qquad\Pi(x)>1.
\qquad}
\tag{B14-M12.18}
```

**Consequently the exact global product does not merely happen
to fail at a selected integer root: it is quantitatively
incompatible with the entire jointly balanced,
large-amplitude, reference-collar class just constructed.**
The assertion is restricted to this *chosen fixed-partial
outside profile and its controlled first-order cancellation*,
not all legal words or all product-balanced integer states.
The exact positive product defect retains
$T\mid(\prod_i z_i-\prod_i r_i)$ from the same local CRT
cylinders; the sign is now explicitly positive.

## 4. Quantitative physical-collar Hamming repair cost

Since every real $v\ge M/16$ obeys

```math
\ln3<f(v)=\ln3+\ln(1+1/(3v))
<\ln3+\frac{16}{3M},
\tag{B14-M12.19}
```

changing one assigned phase to **any other positive real value
within the collar** $[M/16,9M]$ changes
$\log\Pi$ by at most $16/(3M)$,
*even without retaining its exponent, internal edge or integer type*.

Suppose another vector $x'$ differs from the displayed
constructed $x$ in at most $r$ original indexed phases,
and every modified state remains in $[M/16,9M]$.
If it satisfies the exact global product $\Pi(x')=1$,
M12.18 and the per-edit bound force

```math
\boxed{\begin{aligned}
r&\ge\frac{3M}{16}\log\Pi(x)\\
 &\ge c_4\,\frac{uJ^2\,9^\ell T^2}{M^2}
 \ge c_5\,\frac{\ell^2\,9^\ell T^2}{u}\\
 &\ge c_6\,(\ln u)^2
      u^{\,(\ln3-1)/2}.
\end{aligned}}
\tag{B14-M12.20}
```

Constants are positive and absolute;
$(\ln3-1)/2=0.049306\ldots>0$.
The second inequality uses $M<u^2$,
the third $J\ge100u\ell$, and the last
$T>u^{1/4}/6$,
$9^\ell\ge u^{(\ln9)/4}/9$.
Thus a **diverging, indeed small positive-power number
of separate phase edits** is necessary merely to restore
the exact global product in the common physical collar.
In particular no fixed two (or fixed $r$) singleton
compensators can restore exact product to this
high-variance, first-variation-balanced profile while
keeping all other phases fixed and staying in the collar.
The quantitative claim is a **Hamming edit lower bound
within this explicitly constructed state family**,
*not* an algorithmic runtime/proof-complexity lower bound,
and certainly not an unconditional lower bound on every
method for excluding positive cycles.

This is stronger than the one-sided AOP-R53 automatic
rejection: $P_+/P_-\to1$ here, so **both** of R53's
necessary positive/negative mass inequalities hold.
The obstruction is the correlated quadratic curvature
remaining after the chosen *reference-weighted* first
variation has been balanced. It is nonetheless derived
from the same AOP product law, not a newly independent
conservation charge.
<a id="iahs-r8"></a>

## IAHS-R8 — Quantified original word cuts with both mixed slopes and a unit determinant

**Status: Proved conditional.** Source/assembly reviews are retained in the adoption receipt.


**Sources and status:** RAVEN TRC1/TRC2, independently accepted by FALCON/20; incorporate RAVEN/24's correction to the target-side depth bound. The exact final corrected compact is included in the independent assembly review.

For any cyclic binary word $b$ of length $u\ge4$, let $p_b(s)$ be its number of distinct cyclic length-$s$ factors, $3\le s<u$, and let $r$ count original centered occurrences of $010$ or $101$. With $F_0=0,F_1=1,F_{j+2}=F_{j+1}+F_j$,

~~~math
p_b(s)\le2F_{s+1}+(s-2)r,\qquad
p_b(s)=u\Longrightarrow
r\ge\max\left(0,\frac{u-2F_{s+1}}{s-2}\right).
\tag{IAHS-R8.1}
~~~

**Proof.** Binary strings avoiding both isolated triples have suffix counts
$A_{s+1}=A_s+B_s$, $B_{s+1}=A_s$, $A_2=B_2=2$, hence exactly $2F_{s+1}$ strings. Each forbidden triple belongs to at most $s-2$ cyclic length-$s$ windows. Count the remaining distinct windows to obtain G1.

On an original binary exponent word $e=1+b$, $D>0$, each such occurrence gives the adjacent singleton cut $(t,t+1)$, with remainder block of length $u-2$. Put $c_i=3/2^{e_i}$ and $\lambda_i=c_i/q_{i+1}-1/q_i$. Then

~~~math
(c_t-1)(c_{t+1}-1)<0,\qquad
\Delta=(c_{t+1}-1)\lambda_t-(c_t-1)\lambda_{t+1}
\equiv q_t^{-1}-q_{t+1}^{-1}\not\equiv0\pmod3.
\tag{IAHS-R8.2}
~~~

The reference residues are $q_i\equiv2^{-e_{i-1}}\pmod3$; the isolated pattern makes them opposite. Thus these are the **same cuts** with opposite real slopes and no extra singular ternary digit cost, not independently chosen slope and unit witnesses.

For an R2-good word, $s=s_0=\lfloor2\log_3u-5\rfloor$ and
$2F_{s+1}=O(u^{2\ln\varphi/\ln3})=o(u)$, $\varphi=(1+\sqrt5)/2$. Hence $r=\Omega(u/\ln u)$; after bounded exclusions near the canonical root, at least $(r-O(1))/3$ pairwise disjoint candidate singleton pairs remain by the degree-two conflict graph. These are alternative partitions of one word, not simultaneous independent PIN witnesses.

**Restricted actual-target variant.** Suppose a genuine positive odd integer cycle has least odd period $u$, a canonically rooted binary word of height at most two, and $\eta\ge1/u$. Set $s=\lceil\log_3(8M)\rceil$. The imported mechanical estimate yields only

~~~math
s\le2\log_3u+O(1)<u
\tag{IAHS-R8.3}
~~~

eventually, **not** the stronger equality stated in the original RAVEN/19 sentence. When $3\le s<u$, every actual state lies below $3^s$; equal length-$s$ past factors would give congruent and therefore equal integer states. Least-period distinctness gives $p_b(s)=u$. The upper bound G3 alone still implies $2F_{s+1}=o(u)$ and $r=\Omega(u/\ln u)$. If $s<3$, factor injection already contradicts unbounded $u$.

G2 is a supply of conditional reconstruction interfaces. It does not attach the third-block integer root, a separately justified labeled seed, or a rejecting receiving PIN. On a genuine cycle the corresponding valid gluing statement reconstructs that cycle, not a contradiction. The simpler claim of many unit determinants without the mixed-slope condition is absorbed by prior height-two run bounds. Broader nonbinary finite-transverse FALCON TR1 and its singular-depth theorem retain their wider domains; G does not supersede them.


## Source-falsifier and review boundary

The unused unrestricted all-legal population formula BOBCAT13/13 B13-R13.4 is
false: at $(u,k)=(17,10)$, 5832 legal height-one paths exceed the claimed
$\varphi^{18}<5778$ bound. R2 uses the independently accepted safe **binary-gap**
count, not that formula. IAHS-R1–R4 describe a product-blind observation class;
zero seam defects are allowed for target inclusion. Within R1–R4, no stronger all-outgoing,
common-root or growing-precision composite is imported; R5–R8 have their own
separately reviewed context and status above.


<a id="iahs-r9"></a>

## IAHS-R9 — Conditional selected same-polynomial local/global integer obstruction

**Status: Proved conditional.** **Bound Result.** Retain the explicitly widened source and inherited conditional word supply below; this is a selected method-class obstruction, with no unavoidable cycle-source inclusion.

### IAHS-R9.1 Exact sources and conditional source selection

**Selected source:** [2026-10-13-cr14-PUMA14-41-work.md](../coordination/rounds/cr14/2026-10-13-cr14-PUMA14-41-work.md), LG357, blob `5d91edf677f277569b748c670adf137646f492cf`; dependent rational height [2026-10-13-cr14-PUMA14-42-work.md](../coordination/rounds/cr14/2026-10-13-cr14-PUMA14-42-work.md), blob `8a0ccbceaa7067ba2d99908892979d8ec1f730d5`. **Independent receipt:** [2026-10-13-cr14-HERON14-41-rev.md](../coordination/rounds/cr14/2026-10-13-cr14-HERON14-41-rev.md), blob `8468c0cac5ba939176533bc4f03c150ac4971261`, ACCEPT/RESTRICT of that SAME widened-row family and both sources.

**Necessary source dependency, to retain alongside this IAHS entry rather than silently assume:** [2026-10-13-cr14-OTTER14-23-work.md](../coordination/rounds/cr14/2026-10-13-cr14-OTTER14-23-work.md), blob `6ae05404f048b8c784942dba405c94c0736108ae`; [2026-10-13-cr14-PUMA14-34-rev.md](../coordination/rounds/cr14/2026-10-13-cr14-PUMA14-34-rev.md), blob `a47f8d9f92ee41af111ea592c48bbcb748aa7b49`; correction uptake [2026-10-13-cr14-OTTER14-26-int.md](../coordination/rounds/cr14/2026-10-13-cr14-OTTER14-26-int.md), blob `138568f093b1de6994f3b210d9a8b6c207afe432`. Its source-transfer and nine-class selector are independently reviewed, not unconditional proof of the inherited conditional IAHS-R2 population. The construction is conditional on that inherited population and strengthened compatible selector; it does not establish the population independently.

On the source's unbounded coprime rows choose a single primitive canonically rooted R2-good binary height-two NONATTAINING word with

```math
k=n-u\text{ odd},\quad 1\le u\eta<12,\quad5\nmid D,
\quad D=2^n-3^u>0,\quad \eta=n-u\log_2 3.             (D1)
\tag{IAHS-R9.1}
```

R2-good retains all original factor-distinctness, occupation/support/change hypotheses of IAHS-R2. The reviewed selector provides nonroot nonadjacent singleton phases j of exponent1 and l of exponent2, with neighbor patterns(211;122) or(212;121); their reference starts AND singleton outputs are five-units and
`w(q_j)+2w(q_l) != 0 (mod5)`, where `w(v)=1/[v(3v+1)] (mod5)`. These labels are selected before integer starts.

Let q be the same rational periodic profile, M=rho_mech/D and original caps U_t=2^{L_t+1}M. The actually licensed bounds are

```math
u^2/72<M<u^2,\quad q_t>u^2/288,\quad
U_t-q_t>u^2/14400,\quad M-q_0>u^2/14400.             (D2)
\tag{IAHS-R9.2}
```

Do not use the unsupported stronger ratio q>=M/4 across the widened source. The safe relative comparison is q>=M/8; the stated numerical floor follows directly from rho_t>u3^{u-1}/8 and D<12*3^u/u. No infinite supply of five-coprime rows in the NARROW old1<=u eta<6 class or of prime D is asserted.

### IAHS-R9.2 Same outside histories and priced construction

Set b=floor(ln u/8), S=floor(log_6 u/8)>=2, k_7=floor(ln u/(4 ln7)) and Q_7=7^{k_7}. Partition the ordinary complement into original blocks of length at most b with five-unit reference endpoints. This is possible by cuts after b or b-1 steps because a zero residue at5 is immediately followed by a nonzero residue; the last shorter remainder has its prescribed unit endpoint. The number of blocks is B=(8+o(1))u/ln u. Phase zero need not be a cut and remains an ordinary internal phase.

For each binary block, with actual affine numerator B_i, exponent total N_i and length ell_i,

```math
0<B_i\le4^{\ell_i}-3^{\ell_i}<4^b<Q_7              (D3)
\tag{IAHS-R9.3}
```

eventually, since ln4/8<1/4 and u^{1/4}/7<Q_7<=u^{1/4}. This inequality does NOT assume the B_i are seven-units.

Fix epsilon_0 in(0,3/8), and any h>=1 with5^h<=u^{3/8-epsilon_0}. Choose the first ordinary integer r_i strictly above q at its original block start satisfying BOTH

```math
r_i\equiv q_{a_i}\pmod{2^{N_i+S}3^S5^h},\qquad Q_7\mid r_i.       (D4)
\tag{IAHS-R9.4}
```

The reference congruence is well-defined because D is coprime30; the7 condition needs no7-adic reference or7-coprimality of D. One CRT supplies one root, not separate field-specific outside histories. The height-two cyclic estimate2^{N_i}<=C3^{ell_i} yields a uniform displacement budget

```math
J:=\max_i Q_7 2^{N_i+S}3^S5^h
=O(u^{3/4+(\ln3)/8-\epsilon_0})=O(u^{1-\delta_0}),\qquad
\delta_0=(2-\ln3)/8+\epsilon_0>0.                   (D5)
\tag{IAHS-R9.5}
```

All true internal phases and terminals are ordinary positive odd three-units with the actual original outgoing exponents; endpoint five-unit labels persist. The same-word affine multiplier bounds give phase errorsO(J), so the original caps, ordinary canonical root below M and eventually every fixed numerical basin floor survive.

### IAHS-R9.3 One scalar polynomial: real and three local solutions

For THESE actual outside histories set A=prod r_i, Z=prod z_i, K=sum(z_i-r_i) even, and C_*=4K+3. The two scalar equations for exceptional s=x_j,t=x_l are

```math
t=2s+C_*,\qquad
P(s)=Z(3s+1)(3(2s+C_*)+1)-8As(2s+C_*)=0.           (D6)
\tag{IAHS-R9.6}
```

Outside log-product error isO(J/u^3), and the reference moment error inducesO(uJ) displacement. On the exact moment line, the remaining log-product derivative is
`-1/[s(3s+1)]-2/[t(3t+1)] = -Theta(u^{-4})`
in the source neighborhood. The intermediate-value argument of IAHS-R5, with (D2),(D5), supplies the positive cap-valid REAL two-scalar solution with exceptional errorsO(uJ)=o(u^2). All but those two assigned phases are ordinary integers; the exceptions are algebraic of degree at most two, not asserted ordinary.

The unchanged exact outside2^{N_i+S} and3^S congruences and the same compatible original singleton neighbor labels satisfy the adopted DYAD1/TWO4 correlated hypotheses; multiplying the CRT by5^h Q_7 does not change them. Thus THIS integer polynomial has the corresponding simple local roots in Q2 and Q3. Its coefficients agree with the reference aggregates modulo5^h, so P(q_j)=0 modulo5^h; the selected unit Jacobian makes its derivative nonzero modulo5. Simple lifting supplies a reference-compatible Q5 root and t5=2s5+C_*. These are local realizations of one polynomial, not a single rational/ordinary integer solution and not an assertion that the local root lies in the real physical interval.

### IAHS-R9.4 Global ordinary integer and dependent rational-height barrier

From2^{N_i}z_i=3^{ell_i}r_i+B_i, Q_7|r_i and0<B_i<Q_7,

```math
v_7(z_i)=v_7(B_i)<k_7,\qquad
E_7:=v_7(A)-v_7(Z)
\ge B(k_7-b\ln4/\ln7)
\ge ((2-\ln4)/\ln7+o(1))u.                         (D7)
\tag{IAHS-R9.7}
```

If s,t were positive ORDINARY INTEGERS inside the original caps, product equality alone would require

```math
7^{E_7}\mid(3s+1)(3t+1)<(24u^2+1)^2,              (D8)
\tag{IAHS-R9.8}
```

impossible eventually because the left logarithm is linear in u while the cap's logarithm isO(ln u). Therefore this same outside history has a positive real and Q2/Q3/Q5 scalar polynomial but NO joint positive capped integer completion, even before imposing exceptional outgoing types, moment or indexed joins on a putative integer pair.

**Dependent height clause:** conditionally on a positive reduced rational s=a/d solving both scalars, t=(2a+C_*d)/d. Clearing denominators gives

```math
Z(3a+d)(6a+(3C_*+1)d)=8A a(2a+C_*d).
\tag{IAHS-R9.9}
```

The positive left-factor product is divisible by7^{E_7} and is less than d^2(24u^2+1)^2. Hence

```math
d>7^{E_7/2}/(24u^2+1),\qquad
\ln d\ge(1-\ln2-o(1))u-O(\ln u).                  (D9)
\tag{IAHS-R9.10}
```

This does not assert rationality or rational-point attainment. It is the same product/seven-surplus argument, not another invariant.

**Exact scope losses:** D retains the conditional widened R2 source, a=1, original height2/root/caps, ordinary outside histories, both real scalar laws and the same three local fields. It does NOT retain PUMA38 LG7's additional long original physical past windows. Global distinctness, all occupied receiving PINs, least odd period, prime-D supply, nonbinary/high-height/absorbed a>1 strata and unavoidable selection of the imposed seven-loaded outside values are not proved. The later PUMA44-work Q7-root improvement, balanced-seven alternatives and HERON many-free/growing-prime extensions are HELD at their separate review states, not smuggled into D. A genuine cycle's outside inventory need not be this deliberately chosen one.

<a id="iahs-r10"></a>

## IAHS-R10 — Controlled actual loss and linear product-repair support

**Status: Proved conditional.** **Bound Result.**
Source: [reviewed export](../coordination/rounds/cr15/2026-10-19-cr15-OTTER15B-02-files/iahs-r7-export.md); [adoption](../coordination/rounds/cr15/2026-10-19-cr15-CPR1-11-int.md).

### Theorem (conditional on the adopted nonempty R3/R2 word source)

Use the canonical original height $L_j$ and the CR14 definitions above.
An R2-good word has all $u$ cyclic factors of length
$s_0=\lfloor2\log_3u-5\rfloor$ distinct, $\max L_j=2$,
$\#\{j:L_j=2\}>u/1000$, $\#\{j:L_j>0\}>u/100$, and
$\#\{j:L_j\ne L_{j+1}\}>u/100$. The licensed full physical PIN
at phase $j$ is $\pi_j=[q_j]_{3^{s_j}}$ with
$s_j=\lceil\log_3 U_j\rceil$; avoidance means $x'_j\ne\pi_j$.
These are the unchanged IAHS-R2/R6/R7 population and PIN conventions.

Let $u$ run through the coprime R3 rows
```math
n=u+k,\quad \gcd(u,k)=1,\quad 4/7<k/u<3/5,\quad
1/u\le\eta=n-u\log_2 3<6/u,\quad D=2^n-3^u>0.
```
On each sufficiently large row fix ANY R2-good canonical height-two binary word with $e_j\in\{1,2\}$, the R2 population guards and distinct cyclic short factors; do not assume its endpoint is nonintegral. Write $q_j=\rho_j(e)/D$, $M=\rho_{\rm mech}/D$, $U_j=2^{L_j+1}M$. Imported R7/M12 bounds give
```math
u^2/36<M<u^2,\quad M/8\le q_j\le8M,\quad
U_j-q_j>u^2/7200,\quad M-q_0>u^2/7200. \tag{IAHS-R10.1}
```
For integer $\ell=\ell(u)\to\infty$, $p=p(u)\ge1$, fix $h_2=1$ and set
```math
B=3^p,\quad T=2B,\quad Q=T3^\ell,\quad
J=\lceil100u\ell\rceil,\qquad \ell Q\le10^{-15}u. \tag{IAHS-R10.2}
```
For every integer $0\le K\le\ell-3$ there is one original-indexed ordinary integer vector $x'$, with $y'_j=(3x'_j+1)/2^{e_j}$, satisfying simultaneously:

* All assigned sources and native terminals are positive odd three-units, eventually above $2^{71}$ and under their OWN original phase caps. The numerical root satisfies $x'_0<M$ and $x'_0\ne q_0$. Assigned sources are pairwise distinct; terminal or reconstructed-past global distinctness is not claimed.
* The original first moment $\sum_j(y'_j-x'_j)=0$ exactly; $b=u/\ell+O(1)$ assigned joins are false (including the FIRST join) and $u-b$ are true. Every center has its original $p$-digit ternary incoming PIN; unchanged block interiors retain depth $p+j$ at offset $j$, and every assigned center has an individually genuine capped odd three-unit chronological past of length $p-1$. Every licensed full physical PIN is avoided. These pasts are NOT identified across false joins.
* The actual deterministic odd orbit from $x'_0$ follows exponents $e_0,\ldots,e_K$, then first disagrees at zero-based phase $K+1$ with exact outgoing exponent $3-e_{K+1}$. Every actual source through the wrong-exponent source stays in its original cap and hard basin. Nothing is asserted after that wrong transition.
* For $P_+=\sum_j(x'_j-q_j)_+$ and $P_-=\sum_j(q_j-x'_j)_+$, $P_+/P_-=1+o(1)$, paying both AOP-R53 necessary compensation inequalities. Let $f(v)=\log(3+1/v)$, $w(v)=1/[v(3v+1)]$, $\mathcal L=\sum_j f(x'_j)-n\log2=\log\Pi(x')$, $\mathcal H=\sum_j w(q_j)(x'_j-q_j)$ and $V=\sum_j(x'_j-q_j)^2$. Then for absolute positive $c,C$,
```math
V\ge cuJ^2Q^2,\qquad |\mathcal H|\le C\ell JQ/M^2,\qquad
\mathcal L\ge cuJ^2Q^2/M^3>0. \tag{IAHS-R10.3}
```
The ordinary block product defect is a positive integer multiple of $T$.
* For ANY positive-real $z$ with $\Pi(z)=1$ agreeing with $x'$ off $r$ ORIGINAL coordinates and keeping this $u,n$ and word,
```math
r>\frac{3M}{16}\mathcal L\ge c\frac{uJ^2Q^2}{M^2}
\ge c\frac{\ell^2Q^2}{u}. \tag{IAHS-R10.4}
```
No cap, native, integer, moment or joining restriction on the replacements is needed; (IAHS-R10.4) remains necessary with those requirements.

For fixed $0<\epsilon\le10^{-15}$, $0<\theta<1$, choose
```math
\ell=\lfloor\theta\log_3u\rfloor,\quad
p=\left\lfloor\log_3(\epsilon u/(2\ell))-\ell\right\rfloor,\quad
K=\ell-3.
```
Eventually $p\ge1$, and $\epsilon u/(3\ell)<Q\le\epsilon u/\ell$. The first actual wrong phase is $\theta\log_3u+O(1)$, the true-join fraction is $1-O(1/\log u)$, and every positive-real exact-product repair has support at least $c_\epsilon u$, while replacing all $u$ coordinates by the capped rational reference $q$ proves $r_{\min}\le u$. Thus $r_{\min}=\Theta(u)$ for unrestricted AND strictly capped positive-real repair. This proves neither existence of an ordinary integer repair nor $r_{\min}/u\to1$. Repairs confined to original false-boundary endpoints or to radius $o(\ell)$ around those boundaries touch $o(u)$ coordinates, so none can restore exact product even over positive reals.

### Proof

For a cyclic segment of length $a\le u$, height-two and floor balance give $-3<N-a\log_2 3<4$, so $3^a/8<2^N<16\cdot3^a$ and each prefix multiplier $3^a/2^N$ is in $(1/16,8)$. Begin with a full true block at phase zero; reserve the final exponent-two singleton and a separated exponent-one singleton. For each other block choose both signed full-native starts $a_i^\pm=a_i^0\pm j_iQ_i$, where $Q_i=2^{N_i}T$, $|a_i^0-q_i|\le Q_i/2$, and $J\le j_i\le2J$. All candidate-state errors are $<257JQ$. Each collision, undesired seam closure or full-PIN equality excludes at most one value of $j_i$; fewer than $4u\ell+O(\ell^2)+2\ell+O(1)<J$ values are forbidden. Native classes and pairwise distinctness survive subsequent sign choices.

Using $a_{i,t}=3^t/2^{E_{i,t}}$, $S_i=\sum_t a_{i,t}$, $c_i=3^{b_i}/2^{N_i}$ and $W_i=\sum_ta_{i,t}w(q_{i,t})$, apply the ADOPTED R7 three-coordinate sign balancing to $j_iQ_i(c_i-1,S_i/\ell,M^2W_i/\ell)$. Its infinity norm is below $6000JQ$. Dependence elimination and rounding at most three fractional coordinates bounds the signed sum by $18000JQ$. After choosing that BALANCED sign vector, the ordinary first moment $\Delta_0\in T\mathbb Z$ has $|\Delta_0|\le18002JQ$. Moving the reserved exponent-one and exponent-two singleton sources by $2T(\max(-d,0)+s)$ and $4T(\max(d,0)+s)$ for $d=\Delta_0/T$ cancels the moment exactly. The permitted $1\le s\le4u+20$ contains a value avoiding residual collisions, seams and PINs. Corrected singleton source errors are bounded by $36005JQ$, $72010JQ$, and terminal errors by $54008JQ$. All baseline assigned errors are below $8\cdot10^6u\ell Q$.

Set $E_K^+=e_1+\cdots+e_K$ and edit only the two exponent-one starts by $\delta=4B2^{E_K^+}t$: $x'_0=x_0+\delta$ and $x'_r=x_r-\delta$. Because $\delta$ is a multiple of four and $T$, both native exponents and $T$ residues persist, and the first-moment changes $\pm\delta/2$ cancel. The first assigned join becomes false. The actual perturbed root differs from the old true root block by binary valuation $E_K^++2$, so the native-cylinder calculation gives exactly $K+1$ matching exponents. At the next actual source the difference from the old receiver is $2\cdot3^{K+1}Bt$. If $e_{K+1}=2$ the exponent becomes one; if $e_{K+1}=1$, select the unique odd $t$-class modulo four that makes the exponent exactly two. The condition $K\le\ell-3$ keeps this source within the old true receiver block. In $1\le t\le16u+100$ the chosen residue class has at least $4u+24$ values, against at most $2u-3$ moving-state collisions, three old seam closures, two full-PIN equalities and one reference-root equality. No product-root exclusion is necessary because the curvature estimate below is uniformly positive.

The native multiplier bound yields $2^{E_K^+}<24\cdot3^K$ and $|\delta|<6000uQ$; terminal and actual-matching-prefix shifts are respectively $<9000uQ$ and $<48000uQ$. All final errors are $<10^7u\ell Q$, and separately reversed past errors are $<16\cdot10^7u\ell Q$. By (IAHS-R10.2), the latter is $\le1.6\cdot10^{-7}u^2<u^2/7200$ and $<M/16$ by (IAHS-R10.1). Thus the original root, all phase caps, odd/native states, hard basin and common Taylor collar $[M/16,9M]$ are paid on the SAME vector. Reverse histories are ordinary odd integers since the incoming residue pays each division by three; taking length $p-1$ retains one final ternary unit digit.

Full blocks cover $u-O(\ell)$ coordinates, so the leading unsigned mass $A=\sum_i j_iQ_iS_i$ is at least $cJuQ$. Signed error $O(\ell JQ)$, centers $O(uQ)$ and both singleton/root corrections $O(JQ+uQ)$ are $o(A)$; hence each displacement sign has $(1/2+o(1))A$ mass. At least a linear number of untouched full-block coordinates have $|x'_j-q_j|\ge cJQ$, giving $V\ge cuJ^2Q^2$. The third signed coordinate gives $|\mathcal H|\le C\ell JQ/M^2$; the two-source surgery changes it exactly by $[w(q_0)-w(q_r)]\delta$, within the same allowance.

On the paid collar, adopted AOP-R55.1–2 yields $\mathcal L=-\mathcal H+\mathcal C$ and $\mathcal C\ge V/(3888M^3)$. The quadratic-to-linear ratio is at least $c\,uJQ/(\ell M)\ge c'Q\to\infty$, since the R7 domain provides **$M<u^2$**. This proves (IAHS-R10.3) and a strictly positive ORDINARY phase-product defect. All native residues agree modulo $T$; canceling positive true interior factors, which are units modulo $T$, gives a positive block defect in $T\mathbb Z$. For any positive-real repair changing $r$ old coordinates, $f(z_j)>\log3$ and $x'_j\ge M/16$ imply $0=\mathcal L(z)>\mathcal L(x')-16r/(3M)$, proving (IAHS-R10.4). The saturated floor bounds yield $r>c_\epsilon u$. The capped positive-real reference $q$ gives the upper bound. Original seam neighborhoods touch $o(u)$ coordinates, completing the stated nonrepair consequence. QED.

**Scope restriction:** The starting assignment is deliberately nonclosing, with a false first join and strictly positive product defect. A genuine cycle must have all joins true and its own integer reference root. It need not occupy this selected curvature class. The theorem is a strong attained local-repair limitation, NOT positive-cycle exclusion or a universal proof-method complexity lower bound. The R7 detuning and its $M<u^2$ bound must never be transferred to the disjoint R6 upper-convergent sector. The change fixes dyadic precision $h_2=1$, unlike the older R7 construction with diverging binary precision.

## Source map

BOBCAT13/14 R1–R4, exact proposed text; independent IBEX13/07, with source
reviews named there. Stronger joins and absorbed/high-height transfers remain
at their explicit holds in OTTER13/19 and the integration receipt.

The 2026-10-14 additions retain the independently accepted OTTER14/30 r2
assembly: [FALCON14/44 final review](../coordination/rounds/cr14/2026-10-14-cr14-FALCON14-44-rev.md). Finite C1/Q27 checks
remain supporting evidence; no sample is assigned a new theorem identity.
