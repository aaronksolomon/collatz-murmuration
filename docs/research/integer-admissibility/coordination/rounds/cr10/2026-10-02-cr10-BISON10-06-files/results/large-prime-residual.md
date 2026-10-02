# BISON10 LP/R0 — Large-prime residual incidence gate

Created 2026-10-02 13:54 -0700 (America/Los_Angeles).
Owner: BISON10/06. Status: author proof, independent review pending; supporting coupling result, not canonical promotion.
Closest exact prior: [AOP-R44.4–R44.6](../../../../../direct-exclusion/actual-orbit-packing/results/actual-orbit-packing-results.md) for one common selected set, forced successors and exact product; [AOP-R46](../../../../../direct-exclusion/actual-orbit-packing/results/actual-orbit-packing-results.md#aop-r46-product-absorption-and-successor-histogram-closure) for stronger residue/first-moment and histogram closure criteria.
No repository search located an existing named large-prime/smoothness version; this does not certify external or exhaustive internal novelty.

## Object and scope

Let (S) and (Y) be finite multisets of the same cardinality, representing selected positive odd source states and their forced odd successors. Assume:

1. every element of (Scup Y) is positive, odd and not divisible by (3);
2. every element is at most one common bound (B);
3. exact product holds on this same selection:
   [
   prod_{xin S}x=prod_{yin Y}y.
   ]

For AOP/J2 take (Y=f(S)). For a genuine odd cycle all hypotheses hold after supplying the licensed common state ceiling; the result below is mainly a restriction on a nonclosed exact-product relaxation.

Let (C=Scap Y) be the multiset intersection and cancel it:
[
S_0=Ssetminus C,qquad Y_0=Ysetminus C.
]
Then (S_0,Y_0) are disjoint multisets, have equal cardinality and retain equal product.

<a id="lp1"></a>
## LP1 — unmatched residuals are (B/5)-smooth

**Claim.**
Every prime divisor of every element of (S_0cup Y_0) is at most (B/5).

**Proof.**
Suppose a prime (p>B/5) divides an element (vin S_0cup Y_0). Since (v) is odd and 3-free, (p
e2,3), and writing (v=pm), the multiplier (m) is also positive, odd and 3-free. If (m>1), its smallest possible value is (5), giving
[
vge5p>B,
]
contrary to the common bound. Hence (m=1) and (v=p).

Exact product gives equality of total (p)-adic valuations on (S_0) and (Y_0). Every carrier of (p) on either side is, by the same argument, the literal state (p). Thus the two residual multisets contain the same positive multiplicity of (p), contradicting that their multiset intersection is empty. Therefore no such (p) exists. (square)

Equivalently, every prime (p>B/5) occurring before cancellation forces the same state (p) to occur with equal multiplicity on both sides. Large primes create genuine source/successor incidences; they cannot be hidden by multiplicative regrouping.

<a id="lp2"></a>
## LP2 — exact-product nonincidence forces full smoothness

If (Scap Y=arnothing), then every source and every successor is (B/5)-smooth.

In particular, BISON TF/R0's stronger adverse property of zero selected-anchor successor incidence can coexist with exact product only if **all** selected sources and their forced successors satisfy this normalized smoothness condition. This is a new coupling predicate on that relaxation, not a claim that TF/R0 already attains exact product.

The statement is scale-normalized: changing (B) rescales the threshold proportionally. It uses one common product and one common carrier; no prime equation is counted as an independent additive resource.

<a id="lp3"></a>
## LP3 — the constant 5 is sharp for the declared information

Let (pge7) be prime and set (B=5p). The disjoint two-element sets
[
S_0={p,25},qquad Y_0={5p,5}
]
are positive, odd and 3-free, lie in ([1,B]), and have equal product (25p). The prime (p=B/5) occurs in the residual.

Thus LP1's strict threshold (p>B/5) cannot be changed to (pge B/5), and no uniformly smaller smoothness cutoff follows from only oddness, 3-freeness, the common bound and exact product.

<a id="control"></a>
## Exact Collatz-affine adverse control

FALC10's preserved exact-product control on row ((n,u,z)=(8,5,3)) has

[
S=(11,17,247,371,557),
quad
Y=(17,13,371,557,209).
]

Canceling the three common states (17,371,557) leaves
[
S_0={11,247},qquad Y_0={13,209},
]
and
[
11cdot247=13cdot209=2717=11cdot13cdot19.
]

With residual maximum (B=247), every residual prime factor is at most (19<247/5). Hence the exact connected-trace, exact-product, depth-two incoming control survives LP1. As recorded by FALC10, it fails known same-root height ceilings, the depth-three incoming gate and the imported basin floor. LP/R0 therefore does **not** secretly prove closure or strictness over the full prior stack.

## Prior relationship and route to a useful connector

AOP-R44 already distinguishes exact product (mathsf J_2) from successor multiset closure (mathsf M). AOP-R46 gives different sufficient routes from exact product to first-moment/histogram closure using incoming residue arithmetic or one-sided cumulative dominance. LP1 is a proper intermediate gate: a single sufficiently large prime factor forces one actual source/successor identification without reconstructing the whole multiset.

A plausible route toward a stronger original-parent connector is therefore:

[
	ext{local trace / state ceilings}
+	ext{exact product}
+	ext{forced large-prime carrier}
Longrightarrow
	ext{actual successor incidence}.
]

Iteration could create connected blocks to which FALC's seam restrictions apply. The missing theorem is **forced large-prime occurrence** (or another way to make the prime carrier unique) on every relevant positive-zero/relaxation survivor. No such theorem is asserted here. Generic smooth numbers and the FALC control are explicit escapes, so LP/R0 is supporting until that missing forcing is supplied.

No numerical experiment is used in LP/R0.
