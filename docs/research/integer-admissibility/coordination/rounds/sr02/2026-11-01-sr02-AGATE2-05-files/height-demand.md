# A11 — Exact height demand still has a uniformly solvent integer-inventory relaxation

Owner/date: AGATE2, 2026-11-01. Parent: [AGATE2/05](../2026-11-01-sr02-AGATE2-05-work.md).
Status: **author-proved analytic candidate, noncoauthor review pending**. This is a quantified non-firing result for the specified demand/capacity pairing, not a limit on all connected methods and not an attained integer cycle.

## 1. One return resource and its exact occupancy projection

On one actual positive integer cycle of least period n=10456 and odd count u=6597, let m be the numerical minimum. Import only the canonical basin-free cap m<=960407. Put

```math
\eta=(2^n-3^u)/3^u,\quad E=\log(1+\eta),\qquad
\phi(x)=\log(1+1/(3x)).
```

The existing AOP product equation says sum over the actual odd states phi(x)=E. It is the same affine return condition, not an extra cost. Its odd-state two-level projection is

```math
E\le N_H\phi(m)+(u-N_H)\phi(H),\qquad
N_H=\#\{\text{odd cycle states }x\le H\},\quad H>m.
\tag{A11.1}
```

In particular the displayed lower bound on N_H has a positive numerator only when E>u phi(H). The zero of that numerator is

```math
H_*:=\frac1{3(\exp(E/u)-1)}.
\tag{A11.2}
```

Equality at H_* can be sharpened using strict high-state inequalities, but all comparisons below are separated from it by large strict margins. No rounding at that boundary is used.

More generally retain a set F of t distinct actual odd sources already paid by ONE native prefix, including any explicitly retained next odd source after its forced even run. Suppose t<=65. Let

```math
S_F=\sum_{x\in F}\phi(x),\qquad R=E-S_F>0,\qquad v=u-t\ge6532.
```

If R<=0 with future odd sources still required, that root is already rejected; it is outside the solvent case discussed here. The remaining count projection replaces (E,u) by (R,v). Its activation height is

```math
H_{F,*}=\frac1{3(\exp(R/v)-1)}.
\tag{A11.3}
```

Keeping the distinguished minimum alone actually raises this activation height: since m<=960407<H_*, one has phi(m)>E/u, so the average remaining credit (E-phi(m))/(u-1) is smaller than E/u. This does not mean that retaining a general head always weakens a test; it precisely identifies the comparison for that one observation.

## 2. Effective row constants, not an asymptotic import

The accepted SRNP scalar gives eta<1/604 and hence E<1/604. The first registered fixed-arithmetic run encloses E by12 alternating terms of log(1+eta), with the next term as error, obtaining

```text
0.0016515912685211321462339887921222378813762966437863
 < E <
0.0016515912685211321462339887921222379342759841555676.
```

The displayed decimals describe exact rational bounds saved in the receipt; they are not used as floating-point proof predicates. For z>0 with z<1,

```math
z<e^z-1<z/(1-z),
```

so the unconditioned exact activation differs from the old linearized u/(3E) by less than1/3:

```text
1331442.88867463270546 < H_* < 1331443.22200796603881.
```

Thus replacing log(1+1/(3x)) by its exact value cannot bridge the old E64 height mismatch. More robustly, for EVERY retained t<=65 and positive R as above,

```math
H_{F,*}>\frac{v}{3R}-\frac13
>\frac{604\cdot6532-1}{3}
=1315109.
\tag{A11.4}
```

This is an elementary finite-row bound. It neither imports Laurent/Rhin asymptotics nor assumes a bound on a later rebound.

## 3. Why changing the unconditioned minimum-safe horizon does not repair it

Consider specifically the **unconditioned first-short-contraction envelope** used in A8: every state below a chosen height is to acquire an expanding native history solely because a shorter contracting continuation would drop below the same global m. For ANY horizon h>=2, this envelope must account for the first-hit word10, whose map is

```math
T_{10}(x)=(3x+1)/4.
```

Its descending-below-m contradiction applies only for

```math
x<B_m:=(4m-1)/3.
```

Therefore this unconditioned envelope has upper height at most B_m, even before additional shorter-window obstructions are imposed. On the whole licensed row,

```math
B_m\le B_{960407}=3841627/3=1280542+1/3<1315109.
\tag{A11.5}
```

This is not a claim that no other global theorem or independently supplied source grammar can certify expansion higher up. For example a separately known11 prefix removes10 from the observation class. Such a restricted carrier also needs a genuine demand forcing the relevant visits into it; an all-odd-state demand cannot silently become a11-state demand.

The local issue is genuine, not an artifact of a nonnative formal word. For every integer j>=0,

```math
m=19+36j,\qquad x=25+48j=(4m-1)/3,
\qquad x\longmapsto2m\longmapsto m
```

is a positive native10 segment. Its three states are prime to3, m=7 mod12, and its earlier states are above m. Thus a local global-floor test alone admits this first contraction at its boundary. This is a finite-path control, not a target cycle or an assertion that every numerical m has that exact inverse.

Equations A11.4–A11.5 show that the two-level odd-count demand cannot force an additional unknown low visit anywhere in this whole family of unconditioned minimum-safe intervals, even after subtracting up to65 already paid odd credits. At the old E64 height68052 the mismatch is larger still. A shorter horizon by itself is not the missing remedy.

## 4. A stronger adverse control: distinct ordinary integer supply above the same height

The preceding argument could be dismissed as an overly generous continuous bound. The following explicit construction shows that **integer values, three-freeness and cross-distinctness from the retained prefix do not remove this particular excess capacity**.

Fix ANY m<=960407, ANY actual prefix odd-state set F of size t<=65 with S_F<E, and ANY real H satisfying

```math
m\le H\le(4m-1)/3.
```

Take the first u=6597 integers greater than H that are odd and prime to3. Every interval of length6 contains two such integers, so all selected values lie at most at

```math
Z=H+6\lceil u/2\rceil=H+3u+3.
```

Delete every selected value occurring in F. At most t are deleted, leaving at least v=u-t; choose exactly v of the remaining values. Call them z_1,...,z_v. They are distinct ordinary positive integers, all greater than H>=m, all prime to3, and disjoint from every retained odd state. The fixed native prefix and its numerical root have not been changed.

Using log(1+w)>w/(1+w), their correction supply satisfies

```math
\sum_{i=1}^v\phi(z_i)>\frac{v}{3Z+1}.
```

But

```math
3Z+1\le4m+9u+9\le3901010,
\qquad604v\ge604\cdot6532=3945328>3901010.
```

Consequently

```math
\boxed{\sum_{i=1}^v\phi(z_i)>1/604>E>R.}
\tag{A11.6}
```

The strict integer slack in the decisive comparison is44318. Thus the remaining correction-capacity test has an explicit solvent ordinary-integer inventory **uniformly over the stated minimum/height/prefix class**. No root scan or probabilistic independence is used.

Conversely, choosing v distinct odd three-units above a sufficiently large bound T>v/(3R), avoiding F, gives total credit <R. The required scalar credit is therefore bracketed by two genuinely integer inventories. This does NOT prove that a discrete intermediate inventory attains equality; no intermediate-value argument is applied to integers.

### Exact paid/unpaid boundary

Paid: one unchanged native prefix at its exact root, its actual credit S_F, correct remaining ODD cardinality v, ordinary integrality, positivity, three-freeness, global distinctness of the combined odd inventory, minimum floor, and a remaining supply greater than the needed R at heights above H. No below-m valley is inserted.

Not paid: ordered native edges among the selected future values, their incoming/outgoing exponent labels, the fixed even-count quota3859, both actual first-hit numerator conditions, exact product equality, or a full cycle. The future values may exceed the canonical-cut cap; that cap is NOT a cap on every cycle state and cannot be used to reject them without an additional theorem.

This complements, rather than completely dominates, A8's continuous exact-pressure control: the present construction gains ordinary integer/cross-distinctness information but asserts capacity straddling, not exact pressure attainment. It also differs from ONYX's fixed-row native-pair construction, which pays more internal edges on a different selected-block/threshold domain. Neither supplies the other's omitted joins.

## 5. Strongest-prior disposition and next necessary information

AOP-R14 already owns the two-level product-demand projection; AOP-R16/R26 already supply independent-cylinder matching and its survival mechanisms. AOP-R44/R45 require the SAME selected states for gap, product, moment and mandatory packet costs, and retain successor compatibility. A11 is a **fixed-row effective comparison and explicit non-firing control**, not a new product identity or a new general matching theorem.

The actual changes relative to A8 are: exact rather than linearized activation; a uniform statement over retained prefix odd counts through65; the depth-two obstruction to the entire unconditioned history-transfer pairing; and a concrete ordinary-integer, cross-distinct capacity assignment at those SAME heights. It does not refute a method that retains actual successor labels or cyclic joins. Those omitted data are exactly where a genuinely binding bound must improve the supply.

Sources: SRNP blob `94c51247dee8be2cc1463d585cac57c8612497fb`; AOP R14/R26/R44/R45 blob `3376cf34eddca6cef70a22285b5576c2111df4b4`; prior AGATE2/03 A8 at returned blob `8744f5dbb1a9b6fa677f8b4055e806f5dcf5817d`. The newer QUARTZ2/02 cap933143 is unnecessary here; using it would only lower B_m and strengthen this mismatch. Its scalar-feasible endpoints are not claimed as actual integer paths by A11.

Noncoauthor challenge requested: check the strict series/exponential bound, distinction between the unconditioned10 envelope and independently given11 information, deletion of fixed-prefix collisions, all integer constants, and the capacity-versus-exact-attainment boundary. No author reread or finite check counts as independent acceptance.
