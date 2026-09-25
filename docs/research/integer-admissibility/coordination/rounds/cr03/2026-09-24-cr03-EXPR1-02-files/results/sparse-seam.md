# Sparse-seam integer shadowing

Date: 2026-09-24. Owner: [cr03/EXPR1/02](../../2026-09-24-cr03-EXPR1-02-work.md). Status: candidate analytic theorem and scoped relaxation limit; complete proof below, independent mathematical and novelty review pending. Letters below are local anchors, not canonical theorem IDs. This candidate follows the [results standard](../../../../../../results-file-standard.md).

## Context and imports

Use the positive coprime IA domain and canonical maximum-walk root:

```math
n=u+z,\quad0<z<u,\quad\gcd(n,u)=1,\quad
D=2^n-3^u>1,\quad\Lambda=2^n/3^u\le2.
```

Let $L$ be ANY legal bridge, not an assumed zero, with $\max L\le H$, $H\ge1$, and $\sigma(L)\ge\delta u$, $0<\delta\le1$. Put $w=w(L)$, $M=m_{\mathrm{mech}}=\rho(w(0))/D$, and $X_j=\rho_j(w)/D$. These are positive rational physical states following $w$, with denominators prime to six. Their full target cofactor $q=\operatorname{Cof}_D(w)$ is NOT set to one. Use $m_t=\lfloor tn/u\rfloor$, $j_t=m_t-L_t$, $a_t=m_{t+1}-m_t-1$ and the usual $g_t$.

Imports: [TRA-PR.3/S105][TRA] gives the positive mechanical Green gauge; [DX-R7/R17][DX] supplies the mechanical odd-state ceilings and physical effective heights; [RR-R1/R18/R23][RR] gives cyclic transfer and parity-cylinder bijectivity in the odd-denominator localization. [RR-R42][COMMON] is the fixed-seam common-Green comparison, not a source for the theorem below. Its CRT construction and the current CFOX1 local-band constructions preserve a common source on a smaller observed domain; the present larger-domain statement does not dominate them.

Retain the real ceilings

```math
B_j^{\rm ph}=3\,2^{\operatorname{EffHt}_L(j)}M+1/2,
\qquad B_t^{\rm odd}=2^{L_t}X_t^{\rm odd}(0).
```

Here $\operatorname{EffHt}_L(j_t+r)=L_t$ for $r=0$ and $L_t+1-r$ for $1\le r\le g_t$. In particular $B_0^{\rm odd}=M$. Integer domains use these real bounds before rounding; do not replace a correctly scaled real bound by a cofactor times its earlier floor.

## A. Distortion and room for rounding

**Candidate setup lemma; explicit corollary of the imported gauge.** Put

```math
A_H=2^{H+3},\qquad \eta=\delta/2^{H+6}.
```

Every $X_j\ge M/2^H$. Every physical ceiling has slack greater than $6\eta M$, and every odd ceiling has slack greater than $\delta M/8$. A coordinatewise perturbation of size at most $\eta M$ therefore preserves positivity and both ceiling families, including the canonical root ceiling.

Every forward affine itinerary following $w$ has positive derivative less than $2^{H+2}$. Every inverse itinerary through at most $u$ odd steps has derivative less than $A_H$.

**Proof.** The mechanical odd Green entries are

```math
K_{t,r}=D^{-1}2^{m_{t+r}-m_t}3^{u-1-r},\quad0\le r<u,
\qquad C=3^{u-1}/D.
```

Arc balance gives $K_{t,r}>C/2$; RR-R21.1 gives $M<u\Lambda C$. The gauge and $X_t^{\rm odd}(0)\ge M$ yield

```math
X_t^{\rm odd}(L)\ge2^{-H}M,
\qquad B_t^{\rm odd}-X_t^{\rm odd}(L)
\ge\sigma C/4>\frac{\delta M}{4\Lambda}\ge\frac{\delta M}{8}.
```

An even intermediate state is an integer power of two times the next rational odd state, giving the physical lower bound. At an odd position the physical slack exceeds $M$. At $j_t+r$, $r\ge1$, use $X_{j_t+r}=(3X_t^{\rm odd}+1)/2^r$, $X_t^{\rm odd}(0)<2M$, and $r\le H+1$. The physical slack exceeds $3\delta M/2^{H+4}=12\eta M$. These bounds imply the stated weaker margin.

For distortion, extend the word periodically and define the local balance potential

```math
\operatorname{Bal}_L(j)=\frac nu|w[0:j]|_1-j,
\qquad\operatorname{Bal}_L(j+n)=\operatorname{Bal}_L(j).
```

At an odd position this is $L_t+\{tn/u\}$. At $j_t+r$, $r\ge1$, it is $\operatorname{EffHt}_L(j_t+r)+(n/u-1)+\{tn/u\}$. Thus $0\le\operatorname{Bal}_L(j)<H+2$. An arc of $d$ physical steps and $v$ odd steps has multiplier

```math
3^v2^{-d}=\Lambda^{-v/u}
2^{\operatorname{Bal}_L(j+d)-\operatorname{Bal}_L(j)}.
```

This is less than $2^{H+2}$ for $v\ge0$, and its inverse is less than $\Lambda2^{H+2}\le A_H$ when $v\le u$. No integer-parent assumption is used. QED.

## B. One block and one mixed-prime progression

Partition the physical phases cyclically into consecutive owned blocks of lengths $d_i\le k$, with $1\le k\le n$. The outgoing edge of every block is called a seam. Choose $b\ge1$ and $1\le s\le u$. At the block starting at $j$, choose an integer entrance $v$ satisfying

```math
v\equiv X_j\pmod {2^{d_i+b}},\qquad
v\equiv X_j\pmod {3^{s+1}}.
\tag{B1}
```

Rational residues invert the denominator. CRT gives ONE progression of step $Q_i=2^{d_i+b}3^{s+1}$. No independence among different phases is assumed.

**Candidate arithmetic lemma.** The entrance has the prescribed next $d_i+b$ parity bits and an integer realization of the prescribed past containing $s$ odd steps. Every state in that extended past/future itinerary is a ternary unit. If $|v-X_j|\le r$, every such state differs from its rational counterpart by at most $A_Hr$.

**Proof.** The binary congruence is parity-prefix bijectivity. Let the past word be $V$, of length $a$ and weight $s$, and set

```math
v_-=(2^a v-\rho(V))/3^s,
\qquad X_-=(2^a X_j-\rho(V))/3^s.
```

The ternary congruence makes $v_-$ integral and $v_--X_-$ divisible by three in the localization. Each rational cyclic state is a ternary unit: the last-one term of its numerator is the unique term nonzero modulo three. Hence $v_-$ is a unit. The endpoint equation reduced modulo $2^a$ gives precisely the entrance cylinder of $V$, so its actual trajectory has that word. All its states and the forward continuation are integers and ternary units. Lemma A bounds backward and forward deviations. Each owned phase's $s$-odd-step past and $b$-bit future lie in this extended itinerary. QED.

Extended traces from different blocks are NOT identified where their phase labels overlap. Owned coordinates are single-valued, but auxiliary copies are deliberately unglued.

## C. All-state distinctness with sparse transfer defects

Define

```math
Q=2^{k+b}3^{s+1},\qquad
E=\frac{A_H}{2}Q(nk+1).
\tag{C1}
```

**Candidate theorem. Bound Result.** If

```math
E\le\eta M,
\tag{C2}
```

there is ONE tuple $(Y_j)_{j\bmod n}$ of pairwise distinct positive integers with the following properties:

- Every $Y_j$ is prime to three, has parity $w_j$, and satisfies $|Y_j-X_j|\le E$.
- $Y_j<B_j^{\rm ph}$ at every physical phase, $Y_{j_t}<B_t^{\rm odd}$ at every odd phase, and $0<Y_0<M$.
- The actual Collatz recurrence holds on every internal block edge. At most $\lceil n/k\rceil$ edges may fail when the partition uses full length-$k$ blocks and one final shorter block.
- Each phase has the specified $b$-bit future and an integer, ternary-unit realization of the specified $s$-odd-step past. These extended traces remain within $E$ of the corresponding rational profile and obey its positive state ceilings.
- At every phase,

```math
Y_j\equiv X_j\pmod {2^b},\qquad
Y_j\equiv X_j\pmod {3^{s+1}}.
\tag{C3}
```

The theorem is uniform over legal parents and their rise locations under the displayed hypotheses; it does not fix rise before taking large rows.

**Proof.** Process the blocks starting at zero. In the real interval of radius $r=Q(nk+1)/2$ around its rational entrance, B1 supplies at least $nk+1$ integer candidates, since $Q_i\le Q$. Every coordinate owned by a block is an affine function of its entrance with positive slope.

A collision with a previously assigned coordinate forbids at most one entrance. An internal collision also forbids at most one: slopes at distinct physical times cannot agree, because $3^a/2^d\ne1$ for any nonempty intervening block. For a block of length $d\le k$ and $N_{\rm old}$ previously assigned states, the number of forbidden entrances is at most

```math
dN_{\rm old}+\binom d2
\le d(n-d)+d(d-1)/2<nk.
```

Choose a candidate avoiding them all, assign its actual $d$-state trajectory, and continue. This gives a single globally distinct tuple, not separate witnesses for different inequalities. Lemma B supplies integrality, units, traces and error at most $A_Hr=E$. Lemma A and C2 supply the windows. Internal recurrences hold by construction; at each owned phase at least $b$ binary bits remain, and forward maps do not lose ternary precision. This proves C3. Only the declared seam equalities have been omitted. QED.

**Scope.** Distinctness concerns the $n$ owned states, not all auxiliary trace copies. A virtual local endpoint is not another block's owned state merely because their phase labels agree. These identifications are precisely the absent gluing equations. C2 is sufficient, not necessary; failure gives no impossibility or universal precision lower bound.

## D. Three parameters growing simultaneously

**Candidate corollary. Bound Result.** Fix $H\ge1$, $\delta>0$, and $c_0,c_2,c_3>0$ with $\theta=c_0+c_2+c_3<1$. On all sufficiently far upper continued-fraction convergent rows $n/u$ of $\log_2 3$, every legal $L$ with $\max L\le H$ and $\sigma\ge\delta u$ admits C with

```math
k=\lfloor c_0\log_2u\rfloor,\qquad
b=\lfloor c_2\log_2u\rfloor,\qquad
s=\lfloor c_3\log_3u\rfloor.
\tag{D1}
```

Thus

```math
\#\{\text{possibly defective edges}\}=O(u/\log u),\qquad
\max_j|Y_j-X_j|=O(u^{1+\theta}\log u)=o(M).
\tag{D2}
```

**Proof.** Upper convergents satisfy $0<n-u\log_2 3<1/u$, so $D<3^u/u$. Mechanical weights exceed $3^u/6$, giving $M>u^2/6$. Eventually $\Lambda\le2$ and $D>1$; the last assertion uses the already imported logarithmic-form lower bound. Since $Q\le3u^\theta$ and $nk=O(u\log u)$, C1 is $o(u^2)$ and C2 holds uniformly over $L$. The seam count is $\lceil n/k\rceil=O(u/\log u)$. QED.

Equivalently, the sufficient precision budget is $k+b+(s+1)\log_2 3\le(1-\epsilon)\log_2u$, with fixed $\epsilon>0$ and $k$ comparable to $\log u$. No optimality is claimed.

## E. Nonvacuity with growing rise and named global gates

Reuse the accepted [EXPR1/01 spacer family][SPACER], its D high-rise subfamily and its selected zero-free terminal pattern, unchanged. It has $H\le2$, $\sigma=u-O(\log u)$, $R\ge z/4-O(\log u)$, and $g_{u-1}=2$. Hence $R/n\ge1/16$ eventually. Its selected high-precision terminal root window is empty, so no member is a full zero. The NEW assertion is the existence of C-D's integer shadows, not the old minimality or family size.

These parents eventually pass the numeric source gates G1/G17/G18/G25 in [RABT1's frozen CR03-R1 receipt][R1]:

1. For G1, $\chi\ge R$, so the right side is at least $\ell_H R\ge n$ eventually, unless the horizon is already vacuous.
2. For G17, the right side is at least $(b_{\rm base}-1)R\ge n$, whereas every physical count is at most $n$.
3. For G18, $R/N_h\ge1/16$ and

```math
\operatorname{EditEnt}(1/16)
=1/2+(7/8)\log_2(8/7)>1/2.
```

Also $2^{b_{\rm base}}>u^2/2$. Its right side therefore grows faster than $u$, uniformly in $h\le H$. Inactive horizons need no argument.
4. G25's two-edge table is INAPPLICABLE because the terminal gap is two. The ordinary one-edge terminal root pin is retained by the shadow's past congruence for $s\ge1$.

The original DX-R18 zero-height specialization also eventually passes: $N_0=O(\log u)$, $R/N_0>1/3$ eventually, and its separating length has $2^{\ell_0}\ge2M>u^2/3$. No assertion covers every other scalar clause, full factor injectivity, the exact PS stratum interval, or specialized TRA/DX exclusions.

**Not a CR03-R1 witness.** The parents pass the named source statistics; one shadow tuple passes the declared integer/trace constraints. No source $y$ in the screened hull has been supplied with its Green response equal to this tuple. Independent block entrance choices generally violate common-source and cross-block equations. The known high-precision terminal restriction still rejects these controls. This does not strengthen or refute CFOX1's genuine common-source survivor constructions.

## F. Method boundary and full-determinant interface

Define the relaxation to retain the same legal parent/word, all physical integer/unit/distinctness/ceiling constraints, all $b$-future and $s$-past conditions, and every internal block transition. Omit seam equalities and agreement of auxiliary overlapping traces across blocks. C-D prove that this precisely specified relaxation is nonempty, including on E's zero-free controls.

No sound rule using only that relaxation can reject those parents. In particular its pairwise mixed-prime divisibility, exact CRT capacity and Vandermonde/factorial consequences are simultaneously satisfiable. This is not a lower bound for arbitrary certificates, adaptive observations, full precision or CR03-R1. Other parent-specific restrictions can reject the controls.

The omitted equations are explicit. Define

```math
e_j=2Y_{j+1}-3^{w_j}Y_j-w_j.
```

Then $e_j=0$ off the seams, $e_j\in2\mathbb Z$, and $|e_j|\le5E$. The imported cyclic telescope gives

```math
DY_0-\rho(w)
=\sum_{j=0}^{n-1}2^j3^{u-|w[0:j+1]|_1}e_j.
\tag{F1}
```

This is the old full-determinant obstruction applied to localized defects, not another independent congruence. If every defect vanished, the assignment would be an actual positive integer cycle. On E's zero-free controls at least one defect is therefore nonzero. Merely reducing F1 modulo $D$, or renaming the demand that all defects vanish, is absorbed by the endpoint criterion.

**Zero-facing successor.** A new argument must force incompatible seam values under ONE common legal source/port tuple, bound their jointly attainable signed support nontrivially, or use a parent restriction outside this relaxation. TIGR1's two-corridor port matrix is such an omitted coupling, not a construction defeated here. The precise exported question is whether comparable integer shadowing exists INSIDE a prescribed screened common-Green image rather than the larger coordinatewise state tube. Neither its existence nor its impossibility is proved here.

## Prior comparison and proof boundary

| Claim | Strongest prior | Relationship / disposition |
|---|---|---|
| Positivity, ceilings, bounded distortion | TRA-PR.3/S105; DX-R7/R17; RR transfer | imported/corollary; A is setup |
| One two-sided CRT itinerary | RR-R42.4-5; RR-R18/R23; RWZ-R2 | arithmetic composition; B alone is absorbed |
| Many-block/all-distinct shadowing, growing precision and $n-O(n/\log n)$ exact transitions | Same imports; CFOX1 fixed/slow-growing local-band constructions | candidate orthogonal extension: arbitrary bounded-height dense parents and all physical phases, but omits common Green/seam gluing retained by those stronger smaller-domain models |
| High-rise minimal zero-free controls | EXPR1/01; accepted REX1/04, proposed RR-R46 | imported unchanged; E adds shadowing and explicit named numeric-gate compatibility |
| Uniform exclusion or R1 nonemptiness | None asserted | C-D do not establish either claim |

No canonical ID, worldwide priority claim, new row exclusion or strategy adoption is made. This proof is analytic; the bounded mixed-prime probe is not a premise.

[TRA]: ../../../../../shared-research/tractable-row-atlas/results/tra-phase-rejection-results.md
[DX]: ../../../../../direct-exclusion/preimage-cover/results/DX-factor-results.md
[RR]: ../../../../../descent-completion/relative-response/results/relative-response-results.md
[COMMON]: ../../../../../descent-completion/relative-response/results/RR-common-carrier-results.md
[SPACER]: ../../2026-09-24-cr03-EXPR1-01-files/results/spacer-proof.md
[R1]: ../../2026-09-24-cr03-RABT1-03-work.md
