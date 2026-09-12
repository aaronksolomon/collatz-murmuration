# Relative-Response Work Ledger

Date opened: 2026-09-06

Status: active append-only theory ledger. The current theorem layer is
[relative-response-results.md](./relative-response-results.md).

## Seed Context

Work on $n=u+z$, $0<z<u$, $\gcd(u,z)=1$, and $D=2^n-3^u>1$.
The canonical legal bridges satisfy $L_0=L_u=0$, $L_t\ge0$ and
$g_t(L)=a_t+L_t-L_{t+1}\ge0$, where
$a_t=\lfloor(t+1)z/u\rfloor-\lfloor tz/u\rfloor$.
Their roots are the unique maximum-walk roots (`CRF-R6a`). A full zero is
$D\mid\rho(w(L))$, with positive odd integral orbit states.

The incoming foundations are the canonical cyclic transfer (`IA-R1`,
`IA-R2.0`), the legal ideal order and exact OAC neutral-filter/rung laws
(`SDP-R18e`–`SDP-R18g`, `OAC-R2`, `OAC-R18`), and GES common-clock
comparison (`GES-R2`). The new object is the response to the relative
dyadic source $2^{L-K}-\mathbf1$ in the parent's odd transfer lattice.

This workspace records theorem content and proposals about that object.
No response-atom classification or universal neutral-descendant existence
statement is assumed.

## Entry 1: Relative-Response Theory Return

**Status: reviewed and integrated 2026-09-06; eight proved theorem groups;
proposed research directions remain unadopted.**

The user supplied a further GPT response following the preceding open
theory return, describing a generic request for hard theory with intervening
results. The exact submitted follow-up prompt/context packet was not
available. The [verbatim return](./snapshots/2026-09-06-RR-return.txt) has
SHA-256 `8889bdc3075ffd3adca8900c240659344b387618d6b81e2fa6082b924f91c48f`.
The [audit](./RR-return-audit.md) records the complete claim and notation map.

### Verified Mathematics

For a proposed contained child $K=L-\mathbf k$, legality is exactly

```math
\mathbf k\in\operatorname{Desc}(L)
\iff k_0=k_u=0,\quad0\le k_t\le L_t,\quad
k_{t+1}-k_t\ge-g_t(L),\quad\mathbf k\in\mathbb Z^{u+1}.
```

The source and response are

```math
\operatorname{DySrc}(\mathbf k)=2^{\mathbf k}-\mathbf1,
\qquad
\operatorname{Resp}_L(\mathbf k)
=(\mathsf A_{\mathbf g(L)}^{\mathrm{odd}})^{-1}\operatorname{DySrc}(\mathbf k).
```

`RR-R1`–`RR-R2` give an explicit scalar presentation of the cyclic
cokernel and the exact response denominator. Every nonzero legal source
has a strictly positive rational response; it is integral exactly when
parent and child have the same full-$D$ endpoint residue. With a zero
parent, this denominator is $\operatorname{Cof}_D(w(K))$.

`RR-R3` identifies the integral response with
$2^{k_t}X_t^{\mathrm{odd}}(K)-X_t^{\mathrm{odd}}(L)$, recovers $k_t$
as the valuation of parent state plus response, and gives the exact root
response $4(\operatorname{lev}_{4D}(L)-\operatorname{lev}_{4D}(K))$.
It also proves the response-only parametrization with legal dyadic source.
`RR-R4` gives semidirect composition through legal intermediate zeros and
shows that only a constant height difference leaves the raw state unchanged;
canonical normalization removes that constant gauge.

`RR-R5` extends the existing GES stochastic recurrence to real sources
and supplies explicit full-support averaging weights. `RR-R6` deduces
strict scaled order, raw-state differences of both signs, and at most one
appropriately oriented sign change on each monotone relative-height arc.
These properties do not test integrality because they hold for every
legal descendant.

`RR-R7` factors the numerator-polynomial difference into a positive sum of
proper contiguous block numerators over nested relative-height components.
Evaluation at two gives a dyadically weighted sum of exact orbit chords;
for zeros this equals four times determinant times rung drop. No individual
block need be neutral. `RR-R8` identifies containment with nonnegative
cumulative gap/valuation difference, and gives the order-reversing bijection
between integral source profiles and zero descendants.

### Corrections And Nonclaims

1. `OAC-R21` invalidates ambient legal exposure-only bottom sufficiency.
   Its parent is neither cycle-facing nor zero; it does not refute `BMC`
   or `MCC` on actual zeros. The source's closed-route labels are retained
   only as the theory agent's proposed priorities, with this correction.
2. The source's strict response inequality excludes $\mathbf k=0$.
   Its “descendant cone” is a bounded integer difference-constraint set.
   Its bijection reverses coordinatewise profile order.
3. Canonical maximum-walk roots cannot be replaced by minimum-state roots
   without a proved locking premise. `RR-R8` records the sufficient
   `IA-R2.22` threshold; no such threshold is inferred merely from zero
   membership or a quoted basin bound.
4. The stochastic recurrence and multiplier already occur in `GES-R2`.
   The gauge response is the common-clock difference divided by
   $2^{\mathfrak p_t(L)}$. The new normal form retains the full determinant
   obstruction; it does not create a new independent invariant.
5. Prime $D$ permits no proper denominator layer and no proper nontrivial
   homomorphic quotient. This does not settle nonlinear, legality-sensitive
   decision versus reconstruction. Successive dyadic precision reconstructs
   an integral response's relative-height levels, not a claimed universal
   lower bound for every possible decision state.

### Theory-Agent Proposals Preserved For Later Review

**Open proposal: integral-response closure.** For a cycle-facing zero
parent, exposure is
$E(I)=S_+(I)-s_{+,\min}^{\mathrm{bot}}(I)\ge D$. The proposed theorem
would force

```math
\operatorname{DySrc}(\operatorname{Desc}(L)\setminus\{0\})
\cap\mathsf A_{\mathbf g(L)}^{\mathrm{odd}}\mathbb Z^u\ne\varnothing.
```

This is exactly the existence branch of neutral descent on this coprime
domain. The full `OAC-R6` criterion also permits direct exclusion and
covers other gcd branches; neither is supplied by this return.

**Open proposal: response-atom classification.** The return favors
classification of zero-poset covers using the nested block factorization.
Its proposed alternatives are to force a cover below every exposed zero,
or to show every possible cover violates canonical rooting. The missing
theorem in either alternative is arithmetic control of the *whole* laminar
sum modulo $D$. Positivity does not localize that congruence to one block.
No classification, localization lemma, or complete outcome tree is supplied.

**Open proposal: root synchronization.** The second-zero-to-comparable-pair
question becomes: among distinct canonical zeros, does one aligned
cumulative valuation walk have its global minimum or maximum at phase
zero? Common rotation at a walk minimum always orders the raw gap paths,
but need not leave either path in its unique canonical legal section.
The proposed minimum-state correlation formulation is conditional on
minimum-root locking for the pair. This is a reformulation of the missing
connector, not a theorem producing a pair.

**Proposed decision boundary.** A complete integral response reconstructs
the descendant; its first parity layer is only relative support. The theory
agent asks for a lossy decision rule for integrality between these extremes.
No such rule, complexity bound, or obstruction to all nonlinear rules is
proved. The return recommends moving attention away from larger bottom
subsets, generic run-count bounds, and deeper target games toward the
dyadic-source/lattice/legal-profile intersection. That recommendation is
recorded here without changing the accepted program direction.

### Integration And Validation

The new workspace owns this return because its response, composition, and
lamination framework crosses OAC, GES, and polynomial-block scopes. The
results file provides the complete normalized formulas and proofs; the
theory index records all eight named results. Verification is symbolic:
cyclic boundary signs, gauge orientation, coefficient normalization,
valuation/parity hypotheses, block endpoints, order orientation, and source
overlap were checked. No new probe, empirical promotion, or test-suite run
was required. Existing user changes were preserved.

No canonical direction, state packet/delta, manuscript, high-level summary,
or heuristics document was reconciled. This entry is the durable record of
the received theory proposals pending a separately requested synthesis.

## Entry 2: Dyadic Information Boundary And Response Boxes

**Status: proved local symbolic push, 2026-09-06; `RR-R9`–`RR-R10`.**

The user requested a hard local push incorporating the newly integrated
theory return. The fixed-parent response object gives the exact condition

```math
\exists\mathbf y\in\mathbb Z^u:\quad
\mathsf A_{\mathbf g(L)}^{\mathrm{odd}}\mathbf y
\equiv\operatorname{DySrc}(\mathbf k)\pmod m
\iff\gcd(D,m)\mid\rho(w(L-\mathbf k))-\rho(w(L)).
```

Thus dyadic congruence solvability is automatic; for prime $D$ every
modulus supplies either no condition or the whole relative-neutral test.
More precisely,

```math
[\operatorname{Resp}_L(\mathbf k)]_{2^b}
=[\operatorname{Resp}_L(\mathbf k')]_{2^b}
\iff\min(\mathbf k,b)=\min(\mathbf k',b).
```

Full-domain injectivity starts exactly at $b=\operatorname{ht}(L)$.
Below that threshold the legal sources $L$ and $\min(L,b)$ are aliases;
$b=0$ and $L=0$ are included. Response parity and valuation identities hold
for rational as well as integral responses. Each precision class is a legal
child interval specified by ordinary included/excluded cells. This supplies
an exact connection to cell-query games without asserting an unrestricted
decision lower bound.

`RR-R10` adds an arithmetic test on such an interval: the positive Green
inverse gives attained coordinate response bounds from its two endpoints.
Intersect each bound with its known dyadic residue progression. An empty
coordinate rejects relative neutrality throughout the interval. If every
coordinate has one candidate, the unique candidate response decides the
interval exactly after its source is checked for powers of two, legality,
and containment. This does not by itself reconstruct every hidden child;
several nonintegral responses may share the transcript.

**Proposed compute connector.** Refine selected fixed-parent descendant
families by truncated relative heights and compare response-box decisions
with transcript population and known relative-neutral controls. Preserve
early nonsingleton rejections; if rejection appears only at singleton
transcripts, retain the worst surviving proper interval; if multiple box
candidates persist, export their exact correlated lattice/source instance.
A rejected certified neutral child is a validation failure. Prime rows
without positive controls retain that explicit limitation. No local test
of nonzero endpoint fibers is promoted to an absolute-zero theorem.

The two groups were derived from `RR-R1`–`RR-R3`, positive Green order,
and the legal ideal lattice. Their proofs check the sharp truncation
witness, odd rational denominators, attained extrema, zero-source exception,
and distinction between candidate uniqueness and transcript reconstruction.
This theory push performs no computation and leaves prior entries intact.

## Entry 3: Response Boxes As Positive Weighted Filter Tests

**Status: proved local symbolic connector, 2026-09-06; `RR-R11`.**

For each removed cell $g(\ell,h)$ of a contained pair $K\le L$,
the dyadic source decomposes by

```math
2^{L_\ell-K_\ell}-1
=\sum_{h=K_\ell+1}^{L_\ell}2^{L_\ell-h}.
```

Multiplication by the positive integer Green matrix
$D(\mathsf A_{\mathbf g(L)}^{\mathrm{odd}})^{-1}$ gives one additive
positive cell-mass presentation for every response coordinate. The temporal
zero presentation is exactly $4S_+(I(L)\setminus I(K))$, independent
of the parent. The other coordinates satisfy exact prefix transport and
are unit multiples of that same obstruction modulo $D$.

Consequently every empty-coordinate response-box certificate is exactly a
positive weighted interval-mass miss against its specified arithmetic
progression. This connects the response-space test to the established
legal-interval game framework. Different coordinate envelopes can have
different rejection power, but the theorem introduces no independent
full-$D$ obstruction. The unchanged debts are uniform certificate firing,
transcript nonreconstruction, and an absolute-zero parent or direct-zero
interface. No computation or global complexity conclusion is part of this
symbolic entry.

## Entry 4: Coarse Root Dominance Fails On A Two-Child Class

**Status: proved analytic counterexample, 2026-09-06; `RR-R12`.**

On $(n,u,z)=(13,8,5)$ take
$L=(0,0,0,0,0,1,1,2,0)$ and precision one. The full transcript
$(0,0,0,0,0,1,1,1,0)$ contains exactly the empty child and the child
whose only positive bridge coordinate is $K_7=1$. Their root response
numerators are $3456$ and $2432$, over $D=1631$; the shared root
residue is zero modulo two. The root interval therefore admits response
$2$. Yet $g_0(L)=k_0=0$ forces the next response to be $3/2$ times
the root response, and its interval
$[3648/1631,5184/1631]$ contains no integer in the required even class.
This rejects a nonsingleton transcript and disproves the proposed coarse
root-box dominance implication.

The precise scope is essential: the scalar root numerator varies by the
single cell weight $1024$. Intersecting its interval with
$2432+1024\mathbb Z$ leaves just the two nonneutral endpoints, so a
stronger scalar mass-lattice test already rejects. The example separates
the declared coordinate boxes, not multicoordinate response geometry from
every scalar congruence method. Its derivation uses only legal coordinates,
four explicit positive cell weights, and one transfer equation; no finite
census or absence-of-observation premise enters the theorem.
