# QZALT2 — Independent review of the all-height support interface

Date: 2026-11-02 UTC. Internal reviewer QZALT2, noncoauthor of the incoming
gap table, proper-block boundary correction, finite-support/potential
certificate, and whole-range nonfiring comparison reviewed here.

**Exact reviewed source:** `qz04-capacity-draft.md`, SHA-256
`3a7505e854d4dd80138cc3f9350f168d043640a4bd7d9f0487fbc09768d76ffb`.

**Primary comparator read directly:**
`resume04-sources/aop-current.md`, SHA-256
`2ddf5346205402e59aed5d130a3ff8dd5adedfc6a0a95f0abb29b002e3661fd1`,
reported remote blob `3376cf34eddca6cef70a22285b5576c2111df4b4`.
Relevant clauses: AOP-R2/R3/R8/R13/R44--R46. The SRNP common context and
R1/R2/R8 were read directly earlier in this same wave and supply the
imported target/cap/first-hit facts.

**Independence boundary:** I materially authored the separately proposed
high-band-count mechanism. This review does **not** independently certify
the source's conditional premise `K=637`. It independently checks C7 as
an implication from any supplied high-band count and the displayed
whole-range comparison specialized conditionally to 637. The source does
not require my band proof to establish its other claims.

No research program, native trajectory, source-state inventory, parameter
optimization, formal check, or remote write was executed. The fixed
displayed arithmetic was checked analytically; this is not a numerical
reproduction receipt.

## 1. Disposition

**ACCEPT** the displayed inequalities C1--C10 in their stated actual-cycle
and connected-block domains. No mathematical repair is required.

**ACCEPT** the exact modulo-nine incoming table, the common incoming
budget, the signs of both boundary corrections, the all-height tail
payment, mandatory-source accounting, and the specified conditional
nonfiring comparison.

**RESTRICT** the interpretation as follows:

* The incoming function is a minimum over candidate predecessors. It does
  not assert that its minimizing predecessor belongs to the cycle.
* The potential certificate uses the SAME actual source set and successor
  closure. It is not an attained inventory or a connector construction.
* Its cutoff is not a peak cap. States above the cutoff remain paid.
* The outgoing-potential dominance uses a sufficiently flexible potential
  class. Its transformed potential need not be nonnegative or vanish
  above the cutoff, so dominance is not automatically internal to the
  original restricted parameter family.
* The AOP comparison is correct at the framework level. C9 is not a
  verbatim specialization of the bounded-carrier linear formula
  AOP-R44.7: its directly supplied tail proof and general potential
  telescoping are essential.
* No evaluated price, finite inventory, new root cap, or successful
  rejecting certificate is supplied or independently validated here.

## 2. Exact incoming minima and the modulo-nine table

For an odd three-unit endpoint `x`, the proposed predecessor is

\[
y=\frac{2^t x-1}{3}.
\]

If it is integral, it is odd, and `3y+1=2^t x` with `x` odd makes its
actual outgoing exponent exactly `t`. Thus the candidate's gap cost is
indeed `t-1`, not merely a bound on that cost.

Integrality requires even `t` for `x=1 mod 3` and odd `t` for
`x=2 mod 3`. Its three-freeness fails precisely when
`2^t x=1 mod 9`. The height condition is automatic for `t>=2`, since
`x>=m>1` gives `(4x-1)/3>=m`. At `t=1`, it is exactly
`x>=(3m+1)/2=H_0`.

The least admitted exponents are therefore:

| `x mod 9` | Least `t` for `m<=x<H_0` | Least `t` for `x>=H_0` | Resulting costs |
|---:|---:|---:|---|
| 1 | 2 | 2 | 1, 1 |
| 2 | 3 | 1 | 2, 0 |
| 4 | 2 | 2 | 1, 1 |
| 5 | 3 | 3 | 2, 2 |
| 7 | 4 | 4 | 3, 3 |
| 8 | 5 | 1 | 4, 0 |

For example, residue 7 forbids `t=2` because `4*7=1 mod 9` and admits
`t=4`. Residue 8 admits `t=1` above the threshold, but below it the
height guard removes that choice and `t=3` is also forbidden; `t=5`
works. These are the only delicate rows. Every table entry exists, and
`0<=h_m(x)<=4` on the carrier.

The subsequent local-minimum sentence is correct when “odd predecessor”
means the **immediate shortcut predecessor**. An immediate odd predecessor
of `x<H_0` would be `(2x-1)/3<m`; hence the actual immediate predecessor
is even, and the odd state `x` is the bottom of an even descent. This must
not be read as saying that every accelerated incoming odd predecessor is
below `m`: the table explicitly supplies admissible higher-exponent
predecessors. Likewise, the residue-two minimum cost of two in that
sentence is restricted to `x<H_0`, as the table shows.

## 3. One budget and its exact proper-block boundary

Every actual cycle predecessor is among the candidates defining `h_m`.
The actual incoming gaps are a permutation of the outgoing gaps, whose
sum is `z`. Consequently

\[
\sum_{x\in S}h_m(x)\le z
\]

is valid on the SAME cycle. It is a projection of the one actual gap
budget, not another independently available amount.

For an actual first-hit block `v -> w`, its `A` odd sources are distinct
and its accelerated edges give the multiset identity

\[
f(S_P)=(S_P\setminus\{v\})\cup\{w\}.
\]

The last odd-to-odd transition ends exactly at `w`, so the sum of the
outgoing gaps in the block is `N-A`. Since its actual edge also gives
`h_m(f(x))<=g(x)`,

\[
\sum_{x\in S_P}h_m(x)-h_m(v)+h_m(w)\le N-A.
\]

This is exactly C4, including its sign. It applies to the two actual
proper blocks and to the full first hit; their source sets are disjoint
in the proper decomposition. The two boundary terms cancel on the pair.
An arbitrary repeating path would require source multiplicities rather
than a set of `A` distinct sources; no such extension is asserted here.

The block product gives

\[
\frac wv=\frac{3^A}{2^N}\exp\left(\sum_{x\in S_P}\phi(x)\right),
\]

which proves C5 with its positive `log(w/v)` sign. Its two proper-block
demands sum to the full `E`. This is exact endpoint accounting, not a
second correction demand.

## 4. Coarse pressure ceilings and the specified nonfiring comparison

The pointwise inequality behind C6 is valid. If `h_m(x)=0`, the table
gives `x>=H_0`; otherwise its right side is at least `phi(m)`. Since
`phi(m)-phi(H_0)>0`, summing and applying C3 gives C6.

The identity

\[
\phi(m)+\phi(H_0)=\log\left(1+\frac5{9m}\right)
\]

checks exactly. Thus the coefficients 1121 and 2738 in the one-/two-run
expression are correct. The same coarse expression follows from
AOP-R3: the run correction at minimum `m` is a concave increasing
function of run length, splitting increases its sum, there are at most
`z` runs, and the maximizing integer lengths at `u/z` are one and two.
The source is right not to claim a new resource for C6.

For C7, put `B=phi(H_0)-phi(2m)>0`. Subtracting
`B*1_{x>=2m}` from the C6 pointwise majorant remains valid. At a high
state with `h_m=0`, it becomes exactly `phi(2m)`; with `h_m>=1`, it is
still at least `phi(2m)`. Summing once and using the actual lower count
`K` gives C7. There is no double use of separate source sets.

The whole-range comparison is correct **for the displayed conditional
specialization `K=637`**. The imported ceiling 605 implies
`E<eta<1/604`. For all retained `m<10^6`,

\[
\phi(m)>\frac3{9000009},\qquad
\phi(H_0)>\frac2{9000009}.
\]

The coefficient `u-z-637=2101` is positive, and the omitted tail term is
positive. Thus

\[
G_{637}(m)>
\frac{3\cdot3859+2\cdot2101}{9000009}
=\frac{15779}{9000009}>\frac1{604}>E,
\]

with `15779*604=9530516>9000009`. The older `m_0=68059` comparison is
also valid and is weaker than this entire-range statement.

This proves that the particular displayed ceiling cannot reject a
retained minimum. It proves neither a feasible actual source set nor
failure of every richer support certificate. Later changed high-band
counts or prices are outside this exact specialization's review.

## 5. The tail sign and finite positive support

On the minimum-compatible carrier, `f(x)` is an odd three-unit at least
`m`, so every potential value in C8 is defined. For `x>H`,

\[
\frac1{3x}\le a,\qquad V(x)=0,
\qquad b h_m(x)\ge0,
\qquad V(f(x))\ge0.
\]

It follows that `s(x)<=0`. This is the needed all-height argument.
The cutoff is not being substituted for a bound on the orbit's peak,
and no positive occupancy below the cutoff is presupposed.

Summing the definition of `s` over the actual source set, successor
closure cancels the potential terms. The strict reciprocal bound gives

\[
E<\sum_{x\in S}\frac1{3x}
=ua+b\sum_{x\in S}h_m(x)+\sum_{x\in S}s(x)
\le ua+bz+\sum_{x\in S}s(x).
\]

Now preserve the exact scores of the mandatory set `M`. The other
`u-|M|` sources are distinct, outside `M`, and any source above `H`
has nonpositive score. Replacing their scores by the largest available
positive scores in the finite carrier, padded with zeros, is therefore
a valid upper bound. This proves C9.

Negative mandatory scores must remain; clipping them would discard paid
information. The source correctly retains them, including mandatory
sources that happen to lie above `H`.

The proposed mandatory examples are licensed by SRNP-R1: `m` and, on
a proper pair, `y` are actual odd entrances with initial `11`; their
next values `(3m+1)/2` and `(3y+1)/2` are therefore actual odd sources.
Least period and the proper-block lengths make their occurrences distinct.
They are counted once on the actual word, not once in each independently
optimized inventory. An arbitrary longer head needs its own actual
inclusion premise, exactly as the source states.

## 6. Branch potential and outgoing-score dominance

On the actual block, potential telescoping gives

\[
E_P< Aa+b\sum_{x\in S_P}h_m(x)
+V(w)-V(v)+\sum_{x\in S_P}s(x).
\]

Substituting C4 and defining `Psi=V-b h_m` produces C10 with
`Psi(w)-Psi(v)`. Thus its sign is correct. Those terms cancel on the
proper pair only when the same prices and potential are used. Separate
positive-slot bounds cannot reuse a physical source; the source's warning
is essential and correct.

For every carrier point, `x` itself is an admitted candidate predecessor
of `f(x)`, so `h_m(f(x))<=g(x)`. Direct expansion of `V'=V-b h_m` gives

\[
s_{\rm out}(x)
=s(x)-b\bigl(g(x)-h_m(f(x))\bigr)\le s(x).
\]

This proves the stated outgoing-score dominance in a sufficiently
flexible formulation. However, `V'` need not be nonnegative, and above
`H` it equals `-b h_m`, which need not vanish. It is therefore generally
outside the original restricted class of potentials. The comparison is
valid because its score has a direct tail certificate `s_out<=s<=0`,
not because `V'` automatically satisfies the original sign/support
conditions. This limitation is compatible with the source's explicit
“sufficiently flexible” qualification.

## 7. Exact prior classification and unexecuted interface

AOP-R44 supplies one physical selection, forced outgoing labels,
successor multiset closure, and finite-carrier support inequalities.
AOP-R45 supplies the same-root mandatory-packet and injective-assignment
logic. AOP-R46 retains the difference between scalar product conditions
and actual successor closure. The incoming table is an explicit
minimum-conditioned projection of those local compatibility data.

C9 is best described as a directly proved **all-height finite-positive-
support extension of that common-selection framework**. AOP-R44.7 itself
has a finite common height bound and a linear first-moment coordinate;
it does not literally state arbitrary nonlinear potentials on an
unbounded carrier. Here arbitrary potential telescoping follows from
the stronger retained equality `f(S)=S`, and C8 separately proves that
the infinite tail contributes no positive remainder. Those steps should
not be omitted under the word “specialization.”

The proposed arithmetic-cell implementation is sound in principle. For
`x<=H` and `f(x)>=m`, the outgoing exponent obeys
`2^(g+1)m<=3H+1`, giving finitely many gap labels. Each exact label is a
binary class modulo `2^(g+2)`; CRT with a unit class modulo nine gives
one progression. After fixing the source and successor potential bins
and the `H_0` side, the score is `1/(3x)` plus a constant and decreases
along that progression. This is an interface, not an executed inventory
or a certified set of effective prices.

Finally,

\[
\frac{D}{2^n}<E<\frac{D}{3^u}
\]

is the standard strict pair `eta/(1+eta)<log(1+eta)<eta`. An exact C9
ceiling at most `D/2^n` would indeed suffice for rejection. No such
ceiling has been supplied. The alternative is therefore a valid scoped
certificate interface with one proved nonfiring coarse specialization,
not a new cycle exclusion or an attained compensation claim.
