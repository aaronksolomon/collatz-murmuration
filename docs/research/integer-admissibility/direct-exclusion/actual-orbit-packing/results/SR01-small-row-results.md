# SR01 Small-Row Exclusion and Conditional Minimum Locking

Date: 2026-10-28.
Status: **Canonical; adopted 2026-10-28 after independent destination review
and reproduction of the fixed-row certificate.**
Integration and reproduction are recorded in [CPR1/05](../../../coordination/rounds/sr01/2026-10-28-sr01-CPR1-05-int.md).
This file follows the [results standard](../../../../results-file-standard.md).
The stable IDs **SRSM-R1–R5** are new; the historical labels SR01-CERT and
G1–G5 identify source units, not separate canonical authorities. The fixed
$(65,41)$ exclusion and the general conditional lemmas have different scopes.
No basin, external minimum period or local-minimum-count floor is imported.

## Common Result Context

For ordinary integers use $T(x)=x/2$ at an even source and $(3x+1)/2$ at an
odd source. A word of length $n$ has $u$ odd source positions
$0=p_0<p_1<\cdots<p_{u-1}<n$ and affine numerator

```math
\rho=\sum_{t=0}^{u-1}3^{u-1-t}2^{p_t},\qquad
2^n T_W(x)=3^ux+\rho,\qquad D=2^n-3^u.
```

A positive cyclic affine branch profile obeys these prescribed branch
equations at every phase; it need not be an ordinary integer cycle. Its
positive fixed root is $X=\rho/D$ when $D>0$. A canonical cut is a maximum
of the centered walk $uj-na_j$, where $a_j$ counts odd sources before boundary
$j$. Its odd positions satisfy $p_t\le c_t:=\lfloor nt/u\rfloor$. A
numerical minimum refers to the actual least value on the SAME profile,
not a minimum of a packet or a formal interval. Unless explicitly fixed in
R5, $n,u$ vary under the determinant-one hypotheses of R1.

<a id="srsm-r1"></a>
## SRSM-R1 — Conditional neighboring-fraction minimum lock

**Status:** Proved.

**Result Statement.**

**Bound Result.** Let $n>u\ge1$, $\lambda=\log_2 3$, and positive
integers $p,q$ satisfy

```math
p/q<\lambda<n/u,\qquad qn-pu=1.
\tag{SRSM-R1.1}
```

In ONE positive cyclic branch profile of these counts, its actual numerical
minimum is its unique canonical cut. Every nonempty proper prefix from that
minimum has expanding coefficient. Furthermore

```math
\lfloor t\lambda\rfloor=\lfloor nt/u\rfloor=c_t\quad(1\le t<u).
\tag{SRSM-R1.2}
```

Conversely, a word satisfying these canonical position caps has a positive
rational fixed profile whose displayed root is its actual numerical minimum.
For $u\ge2$, the hypotheses themselves imply $3/2<n/u<2$; this strip is
not a further independent hypothesis.

**Proof.** At the actual minimum $m$, the complementary suffix from any
proper state $x_j\ge m$ back to $m$ has coefficient strictly below one.
Thus $(n-j)-\lambda(u-a_j)>0$ and the integer
$q(n-j)-p(u-a_j)>0$. If also $qj-pa_j>0$, these two positive integers would
sum to $qn-pu=1$. Hence $qj-pa_j\le0$. A nonempty prefix then has
$a_j>0$ and $j/a_j\le p/q<\lambda<n/u$. Its coefficient expands and
its centered walk is strictly below its original value. The determinant
also implies $\gcd(n,u)=1$, so the canonical cut is unique.

If an integer $h$ lay strictly between $pt/q$ and $nt/u$ for $1\le t<u$,
then positive integers $A=qh-pt$, $B=nt-uh$ would satisfy
$t=uA+qB\ge u+q>t$, impossible. This proves the asserted floor equality
(the upper endpoint $nt/u$ is nonintegral for such $t$).

For the converse, canonical caps imply $j\le\lfloor na_j/u\rfloor$ at
any nonempty proper boundary. If $0<a_j<u$, the floor equality gives
$j<a_j\lambda$; if $a_j=u$, the determinant hypothesis gives
$0<n-u\lambda<1/q\le1$, hence $j\le n-1<u\lambda$. Zero odd count is
impossible at a proper initial canonical boundary. All proper coefficients
therefore exceed one; their nonnegative affine offsets make every proper
state strictly greater than the positive fixed root. Thus it is the
numerical minimum. These are formal rational profiles, not integer admissions.

Finally $\lambda>3/2$ gives the strip's lower bound. Since $p/q<\lambda<2$,
$2q-p$ is a positive integer. If $n\ge2u$, then
$1=qn-pu\ge u(2q-p)\ge u\ge2$, a contradiction. Thus $n/u<2$.
The apparent $u=2$ subcase is empty because $3<n<4$. ∎

**Compute Support.** No numerical experiment is required; this is a conditional symbolic proof under the declared hypotheses, with [independent quantified review](../../../coordination/rounds/sr01/2026-10-23-sr01-QUARTZ1-02-rev.md). No general-row finite exclusion is imported.

<a id="srsm-r2"></a>
## SRSM-R2 — Guarded canonical-prefix completion and fixed terminal exponent

**Status:** Proved.

**Result Statement.**

**Bound Result.** Assume R1. For $0\le j\le n$, take a fixed prefix
with $s$ observed odd inputs, set $v=u-s$ and $r=n-j$. It has a canonical
completion precisely when its observed odd positions satisfy $p_t\le c_t$,
$0\le v\le r$, and, when $v>0$, $j\le c_s$. With $c_u=n$, the latter
condition can equivalently be included at $v=0$. The extreme future odd
positions are $j+(t-s)$ and $c_t$. For an ACTUAL integer prefix with endpoint
$x_j$ and proposed root $m$, a necessary return condition is

```math
3^v-2^v\le 2^rm-3^vx_j
\le\sum_{t=s}^{u-1}3^{u-1-t}2^{c_t-j}.
\tag{SRSM-R2.1}
```

For $v=0$ both bounds are zero; at $j=n$ this is exactly $m=x_n$.
At $j=0$ apply the interval without any nonempty-prefix restriction.

For $0\le j<n$, INCLUDING the empty prefix, $v>0$ and a prescribed last
odd exponent $e\ge2$, put $Q_0=n-e$. The fixed-terminal fiber is nonempty
precisely when the above prefix is feasible and

```math
j+v-1\le Q_0\le c_{u-1}.
\tag{SRSM-R2.2}
```

The last future position is $Q_0$. For $s\le t<u-1$, the extreme positions
are $j+(t-s)$ and $\min\{c_t,Q_0-(u-1-t)\}$. Thus for $v\ge1$ the
sharp suffix bounds are

```math
2^{Q_0-j}+\sum_{t=s}^{u-2}3^{u-1-t}2^{t-s}
\ \le\ \rho_{\rm suf}\ \le\
2^{Q_0-j}+\sum_{t=s}^{u-2}3^{u-1-t}
2^{\min(c_t,Q_0-(u-1-t))-j}.
```

For $v=1$ both sums are empty and the numerator is $2^{Q_0-j}$.
These endpoints are attained by formal rational periodic words with the
specified prefix; they need not continue that prefix from a prescribed
integer $m$, and interior interval values need not be attained. For $v=0$
the last odd input is already past; no last future exponent is imposed.

**Proof.** Necessity follows from count feasibility, ordered positions and
the next canonical deadline. The earliest future list is $j,j+1,\ldots$;
$j\le c_s$ and $c_{t+1}\ge c_t+1$ place it below all caps. The latest list
$c_s,\ldots,c_{u-1}$ is strictly increasing and starts at or after $j$.
Thus both lists are feasible and coordinatewise extremal. The affine weights
are positive, so the first interval follows. The recurrence at the actual
endpoint requires the suffix numerator to equal $2^rm-3^vx_j$.

With terminal position $Q_0$, enough sites exist iff $Q_0\ge j+v-1$.
Earlier future positions must leave $u-1-t$ places before that terminal,
forcing $p_t\le Q_0-(u-1-t)$ as well as $p_t\le c_t$. The minimum of
the two increasing cap lists increases by at least one, so the displayed
latest list is itself feasible. The earliest list followed by $Q_0$ is
also feasible. This proves sharpness and necessity/sufficiency. R1's converse
supplies a positive rational periodic profile for each full endpoint word.
It does not fix the starting root to an independently prescribed integer. ∎

**Compute Support.** No numerical experiment is required; this is a conditional symbolic proof under the declared hypotheses, with [independent quantified review](../../../coordination/rounds/sr01/2026-10-23-sr01-QUARTZ1-02-rev.md). No general-row finite exclusion is imported.

<a id="srsm-r3"></a>
## SRSM-R3 — Rational root residues and empty-fiber guards

**Status:** Proved.

**Result Statement.**

**Bound Result.** Under R1 with $u\ge2$, rational roots are reduced
modulo nine using their denominator, which is prime to three. Fix $e\ge2$,
$Q_0=n-e\le c_{u-1}$, and $R\in\{1,2,4,5,7,8\}$. A necessary condition
is $2^eR\equiv4$ or $7\pmod9$. Choose the largest integer $a_{e,R}$ with

```math
a_{e,R}\le\min(c_{u-2},Q_0-1),\qquad
1+3\,2^{a_{e,R}-Q_0}\equiv2^eR\pmod9.
```

If the congruence has no allowed gap parity or $a_{e,R}<u-2$, the fiber is
empty. Otherwise its largest rational root is

```math
\frac{U_{e,R}}D,\qquad
U_{e,R}=2^{Q_0}+\sum_{t=0}^{u-2}3^{u-1-t}
2^{\min(c_t,a_{e,R}-(u-2-t))}.
\tag{SRSM-R3.1}
```

The maximum is attained by one positive rational canonical-minimum profile
with the prescribed residue, not by an integer cycle.

**Proof.** All but the last two numerator terms vanish modulo nine, and
$D\equiv2^n\pmod9$. Hence, if $a=p_{u-2}$,

```math
2^eX\equiv1+3\,2^{a-Q_0}\pmod9.
```

Its two values are 4 and 7, according to the parity of $Q_0-a$. The largest
admissible penultimate site is therefore precisely $a_{e,R}$. It must have
at least $u-2$ earlier temporal sites, proving the empty-fiber condition.
When that guard holds, backward filling with
$\min(c_t,a_{e,R}-(u-2-t))$ is strictly increasing, starts at zero and meets
all caps. It is coordinatewise maximal. All numerator weights are positive,
so it maximizes the root. Its last two positions enforce the congruence on
that SAME word; R1 supplies actual rational minimum status. No expression
with a negative exponent is evaluated to invent an extremum of an empty
fiber. ∎

**Compute Support.** No numerical experiment is required; this is a conditional symbolic proof under the declared hypotheses, with [independent quantified review](../../../coordination/rounds/sr01/2026-10-23-sr01-QUARTZ1-02-rev.md). No general-row finite exclusion is imported.

<a id="srsm-r4"></a>
## SRSM-R4 — Six rational residue extrema on every neighboring-fraction row

**Status:** Proved.

**Result Statement.**

**Bound Result.** Under R1 with $u\ge2$, put $z=n-u$. Use the
residue-indexed table

| $R$ | 1 | 2 | 4 | 5 | 7 | 8 |
|---|---:|---:|---:|---:|---:|---:|
| $e_R$ | 2 | 3 | 2 | 3 | 4 | 5 |
| $\delta_R$ | 4 | 4 | 5 | 5 | 6 | 7 |

The rational canonical-minimum residue fiber is nonempty iff
$z\ge\delta_R-2$. In a nonempty fiber its largest root is $U_R/D$, where

```math
U_R=2^{n-e_R}+\sum_{t=0}^{u-2}3^{u-1-t}
2^{\min\{c_t,n-\delta_R-(u-2-t)\}}.
\tag{SRSM-R4.1}
```

This is rational residue attainment; an integer minimum in that class must
satisfy the resulting ceiling but is not asserted to realize it.

**Proof.** R1 already proves $3/2<n/u<2$. It follows that
$c_{u-1}=n-2$ and $c_{u-2}=n-4$. For each residue, solving
$2^eR\equiv4,7\pmod9$ for the least $e\ge2$ gives the table. Its largest
penultimate site with the required gap parity is $a_R=n-\delta_R$.
R3's feasibility guard $a_R\ge u-2$ is exactly $z\ge\delta_R-2$.

For a fixed residue, subsequent permitted exponents differ by at least two.
When $e_R=2$, its penultimate cap is $n-4$ or $n-5$, and every subsequent
permitted exponent has cap at most $n-5$. When $e_R\ge3$, the cap is
$Q_0-1$ or $Q_0-2$, and every subsequent exponent lowers it. Thus later
exponents cannot improve any earlier coordinate and strictly lower the last
one. The least feasible exponent is the global maximum. If its penultimate
guard fails, no later exponent restores feasibility. R3 proves the attained
maximum and the residue attachment in every nonempty case. This proof uses
the strip that follows from R1; it asserts no such monotonicity for unrelated
near-critical rows. ∎

**Compute Support.** No numerical experiment is required; this is a conditional symbolic proof under the declared hypotheses, with [independent quantified review](../../../coordination/rounds/sr01/2026-10-23-sr01-QUARTZ1-02-rev.md). No general-row finite exclusion is imported.

<a id="srsm-r5"></a>
## SRSM-R5 — Complete 192-minimum, 28-transition exclusion of (65,41)

**Status:** Computer-assisted proved.

**Result Statement.**

**Bound Result.** There is no nontrivial positive integer cycle with
least shortcut period 65 and exactly 41 odd source inputs. Its complete
necessary minimum carrier is

```math
\mathcal C_{192}=\{12k+7,12k+11:0\le k\le95\}.
\tag{SRSM-R5.1}
```

For each of these 192 original minima, its actual prefix violates R2's
necessary count/canonical-completion conditions by boundary 28. Neither
this carrier nor this horizon transfers to a different row.

**Proof of coverage.** The numerical minimum $m>1$ is odd. If
$m\equiv1\pmod4$, then $T^2(m)=(3m+1)/4<m$, impossible. Every cycle
state is prime to three: after an odd input its successor is a three-unit,
and neither branch can return that orbit to a multiple of three. Thus
$m\equiv7$ or $11\pmod{12}$.

Let the $u$ distinct odd states be $x_{(0)}<\cdots<x_{(u-1)}$.
Multiplying all cycle equations gives

```math
\Lambda:=2^n/3^u=\prod_{x\text{ odd source}}(1+1/(3x)),\qquad
x_{(t)}\ge m+2t.
```

Using $\log(1+y)<y$ and convexity of $t\mapsto(m+2t)^{-1}$,

```math
\log\Lambda<\frac13\sum_{t=0}^{u-1}\frac1{m+2t}
\le\frac13\int_{-1/2}^{u-1/2}\frac{dt}{m+2t}
=\frac16\log\frac{m+2u-1}{m-1}.
```

Consequently $\Lambda^6<1+2u/(m-1)$. At $(65,41)$ the exact rational
inequality yields $m\le1152$. Together with the native residues this is
exactly $\mathcal C_{192}$ (whose largest member is 1151). This derivation
uses only the standalone odd-product/spacing proof, not the broad AOP
file's basin or local-minimum hypotheses.

Here $19/12<\lambda<65/41$ and $12\cdot65-19\cdot41=1$, so R1 locks
this SAME actual minimum to its canonical cut. Take each actual prefix
of length $j$, odd count $s$, endpoint $x_j$, with $v=41-s$ and $r=65-j$.
Check $0\le v\le r$, every observed odd deadline $p_t\le\lfloor65t/41\rfloor$,
and, when $v>0$, $j\le c_s$. If these guards hold, require

```math
3^v-2^v\le E_j:=2^rm-3^vx_j
\le\sum_{t=s}^{40}3^{40-t}2^{c_t-j}.
```

The endpoint conventions at the empty prefix, no remaining odds and full
return are those of R2. All these are necessary for a true cycle.

**Essential finite certificate.** For every $m\in\mathcal C_{192}$, replay
exactly $m,T(m),\ldots,T^{28}(m)$ and its source parities. Apply the guards
and interval at every $0\le j\le28$. The accepted complete table has 5376
native transitions; all 192 starts first fail by 28, 62 at boundary zero.
The unique last first failure is

```math
m=223,\ j=28,\ s=18,\ x_{28}=325,\qquad
E_{28}=52353505481<94134790219=3^{23}-2^{23}.
```

Upper-side witnesses include $m=703,j=15$ with
$E_j=7702971418490890>7475922081024736$, and $m=671,j=27$ with
$E_j=1460116979345>1452771370984$. These examples do not replace the
complete 192-way check. The independently authored synthesis verifier linked
below checks every actual edge, independently constructs the canonical
interval, and verifies each saved first failure, including the unique last
one. A hypothetical target would pass all these necessary tests, a
contradiction. Finally any 65-step return with 41 odd sources cannot repeat
a shorter period: the repetition factor would divide both 65 and 41.
Thus the complete return/count formulation has no missing shorter-period
case. ∎

**Compute Support.** Complete original 192-minimum carrier, actual prefixes through boundary 28: [independently authored synthesis verifier](../../../coordination/rounds/sr01/2026-10-23-sr01-AGATE1-01-files/sr01_synthesis_verify.py) and [receipt](../../../coordination/rounds/sr01/2026-10-23-sr01-AGATE1-01-files/sr01_synthesis_verification.json). The source run uses preserved fixed-row prefix evidence; no larger-row scope follows.

## Source and exact evidence boundary

The corrected source is [AGATE1/03](../../../coordination/rounds/sr01/2026-10-23-sr01-AGATE1-03-prop.md)
(blob `0f0c205e231c6fa9af9a2375a680ef3a8de45c81`), with the independent
[QUARTZ1/02 review](../../../coordination/rounds/sr01/2026-10-23-sr01-QUARTZ1-02-rev.md)
applying the G3 empty-prefix correction and proving the ratio strip from G1.
R1–R4 restate G1–G5 with complete conditional derivations, including nonempty
residue fibers. Their general mathematical acceptance is distinct from the
fixed-row computer-assisted certificate.

The original prefix source is [ONYX1/01 Entry 3](../../../coordination/rounds/sr01/2026-10-23-sr01-ONYX1-01-work.md).
The independent complete synthesis proof/evidence checks are
[review](../../../coordination/rounds/sr01/2026-10-23-sr01-AGATE1-01-files/sr01_synthesis_review.md),
[checker](../../../coordination/rounds/sr01/2026-10-23-sr01-AGATE1-01-files/sr01_synthesis_verify.py),
and [receipt](../../../coordination/rounds/sr01/2026-10-23-sr01-AGATE1-01-files/sr01_synthesis_verification.json).
The original per-start evidence and its provenance remain at their source;
this file claims no new run. Additional incoming-exponent and fixed-row
residue refinements are explanatory source companions, not new exclusions
needed for R5. The current (10456,6597) row fails R1's neighboring-fraction
hypothesis; none of R1–R4 is automatically transferred to it.

<a id="srsm-r6"></a>
## SRSM-R6 — Complete basin-free exclusions of (485,306) and (1539,971)

**Status:** Computer-assisted proved; adopted 2026-11-15 after independent
semantic review and producer-free complete certificate verification.

**Result Statement.** There is no nontrivial positive integer cycle with
shortcut return/count pair $(n,u)=(485,306)$ or $(1539,971)$.
This excludes these two count pairs, not all periods up to 1539 or all nearby
rows. No external basin, period floor or local-minimum-count bound is used.

**Proof.** Both pairs are coprime. Their strict lower neighbors are $84/53$
and $1054/665$, respectively. Exact powers check
$2^{84}<3^{53}$, $3^{306}<2^{485}$,
$2^{1054}<3^{665}$ and $3^{971}<2^{1539}$; the two neighboring determinants
are one. R1 therefore identifies an actual cycle minimum with its unique
canonical cut. The odd-product/integer-spacing argument in R5 gives

```math
m<1+\frac{2u\,3^{6u}}{2^{6n}-3^{6u}}.
```

Hence every hypothetical target minimum lies in the following complete carrier:

| $(n,u)$ | Product-bound ceiling $M$ | Carrier $\{m:3\le m\le M,\ m\equiv7,11\pmod{12}\}$ | Rejected at empty prefix | Remaining |
|---|---:|---:|---:|---:|
| $(485,306)$ | 99476 | 16579 | 4732 | 11847 |
| $(1539,971)$ | 329780 | 54963 | 15355 | 39608 |

The residue restriction is the same minimum/three-unit argument as R5.
The exact empty-prefix R2 interval implies $978\le m\le72058$ and
$1022\le m\le238670$, respectively; its rejected carrier rows are explicitly
included in the certificates, not silently omitted.

For each original minimum, replay its actual shortcut prefix. At each boundary
$j$ with odd count $s$ and state $x_j$, check R2's count feasibility,
observed odd-position caps and next canonical deadline. If feasible, require

```math
3^{u-s}-2^{u-s}
\le 2^{n-j}m-3^{u-s}x_j
\le \sum_{t=s}^{u-1}3^{u-1-t}2^{\lfloor nt/u\rfloor-j}.
```

Every original minimum first fails by boundary129. Both carriers have the same
unique last first-failure witness:

```math
m=45127,\qquad j=129,\qquad s=81,\qquad x_{129}=29405<m.
```

There is no canonical completion at this boundary: $ns<uj$ on both rows.
The entire certificate counts, including step-zero failures, are

| $(n,u)$ | Geometry/count rejection | Required numerator below lower bound | Required numerator above upper bound |
|---|---:|---:|---:|
| $(485,306)$ | 11647 | 282 | 4650 |
| $(1539,971)$ | 39399 | 294 | 15270 |

The CSVs supply each original minimum, first failing boundary, actual odd count,
endpoint, exact observed word and rejection type. The independent checker
reconstructs the full carrier, replays every saved parity, checks every prior
boundary passed, and independently constructs the suffix extrema by direct
sums. It imports no producer code and checks all 505973 recorded transitions.
Thus no target minimum remains. A shorter repeated period would require its
repetition count to divide both $n$ and $u$, impossible for these coprime rows. ∎

**Compute Support.** Portable exact certificates:
[485/306](../../../../../../data/sr-locked-rows/certificate-485.csv.gz),
[1539/971](../../../../../../data/sr-locked-rows/certificate-1539.csv.gz),
[independent checker](../../../../../../tools/verify_locked_rows.py) and
[verification receipt](../../../../../../data/sr-locked-rows/verification.json).
Reproduce with `.venv/bin/python tools/verify_locked_rows.py data/sr-locked-rows --output /tmp/locked-verification.json`.
[Preregistration](../preregistrations/locked-rows-prereg.md) fixes the carriers,
512-step horizon and budgets; collection terminated with complete rejection at129.

**Novelty and transfer boundary.** This is a new finite application/certificate
of R1/R2 and the existing spacing bound, not a new analytic exclusion mechanism.
It gives no near-return impossibility for open paths. On $(10456,6597)$ the
neighbor $1054/665$ gives determinant two, so the minimum-lock and these canonical
prefix deadlines cannot be imported unchanged. Independent semantic review by `/root/sr03_scientific_review`: **ACCEPT**
on 2026-11-15, including complete coverage, checker and exact draft statement;
reviewed source identities and adoption are recorded in the
[work ledger](../work/actual-orbit-packing-work.md).
