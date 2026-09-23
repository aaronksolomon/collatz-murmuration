# Coherent finite-horizon integer transport and repayment

Date: 2026-09-23. Status: analytic proofs independently checked by CINT1; staged integration, not a main-branch promotion. Proposed labels DX-R19–DX-R23 remain subject to the Codex integration/index check. No new row exclusion or uniform zero-coverage theorem is asserted.

This file follows the [results standard](../../../../results-file-standard.md). Provenance: [CINT1 review](../../../coordination/cr01/2026-09-23-cr01-CINT1-01-work.md), [CFOX1 return](../../../coordination/cr01/2026-09-23-cr01-CFOX1-01-work.md), and [RABT1 proof return](../../../coordination/cr01/2026-09-23-cr01-RABT1-01-files/results/transport-budget.md). Existing [DX-R4–R9](DX-factor-results.md) supplies the unary and endpoint-width comparators. The elementary parity-cylinder identity, Hall theorem and monotone rearrangement principles are not claimed as new mathematics.

## Common Result Context

Use the shortcut Collatz map $T(x)=x/2$ on even integers and $T(x)=(3x+1)/2$ on odd integers. A physical observation length $\ell\ge1$ is common to all observed blocks, and $Q=2^\ell$ is local to this file. For a block $W_i$ put $r_i=\operatorname{ent}(W_i)$, $e_i=\operatorname{end}(W_i)$ and $q_i=|W_i|_1$. Then

```math
T^\ell(r_i+Qk)=e_i+3^{q_i}k.
\tag{DX-TC.1}
```

These must be actual cylinder data when applying the results to Collatz. General assignment statements explicitly say when arbitrary finite grids suffice. The reciprocal factor and its logarithm are local functions

```math
\operatorname{Cost}(x)=\frac{3x+1}{3x},\qquad
\operatorname{LogCost}(x)=\log\operatorname{Cost}(x),\quad x>0.
\tag{DX-TC.2}
```

On a positive integer cycle with $u$ odd states and physical length $n$, their complete product equals $\Lambda_{n,u}=2^n/3^u$. A proper subinventory has product strictly below $\Lambda_{n,u}$. This identity alone also holds on positive rational cyclic profiles and is not an integer obstruction. Primitive-cycle inventories must be nonmerging at every common physical horizon. Their odd-state inventory must also be permuted by $\operatorname{OddNext}(x)=(3x+1)/2^{\nu_2(3x+1)}$.

## DX-R19 — Transported Hall and common endpoint-fiber capacity

**Bound Result. Status: proved in the declared finite assignment model.** Let $D_i$ be finite positive integer domains in $r_i+Q\mathbb Z$, and let $E_i=T^\ell(D_i)$, retaining the same input/output witness. There is an assignment $x_i\in D_i$ with pairwise distinct endpoints iff

```math
\left|\bigcup_{i\in J}E_i\right|\ge |J|\quad\hbox{for every set of indices }J.
\tag{DX-R19.1}
```

Distinct endpoints also imply distinct starts and no merging at any earlier common physical time. Thus (DX-R19.1) is necessary for selected phases of a primitive cycle. It is not sufficient for their cyclic placement.

If all blocks have one common pair $(q_i,e_i)=(q,e)$, $0<r_i<Q$, and $D_i=\{r_i+Qk:0\le k\le K_i\}$, nonmerging means distinct quotients. For sorted caps $K_{(1)}\le\cdots\le K_{(N)}$, feasibility is exactly $K_{(j)}\ge j-1$. Every feasible assignment satisfies

```math
\sum_i x_i\ge\sum_i r_i+Q\binom N2.
\tag{DX-R19.2}
```

Relative to separate factor-group bounds, joining groups of sizes $N_V$ with the same endpoint pair adds $Q\sum_{V<W}N_VN_W$ to this sum floor.

**Proof.** The map in (DX-TC.1) is injective on each cylinder. Hall representatives in the image domains pull back uniquely; determinism prohibits any earlier collision. In a common endpoint fiber equality of outputs is exactly equality of quotients. Nested quotient domains have a matching precisely when the $j$th cap contains at least $j$ quotients. Distinct nonnegative quotients sum to at least $0+\cdots+(N-1)$, attained when the cap condition holds. Subtract the separate group sums for the last assertion. When $r_i=0$, positive starts require $k\ge1$ instead; the displayed zero-based specialization must not be used unchanged.

**Actual strictness family.** The two nine-bit blocks $101000110$ and $110010010$ have entrances $305,307$, common odd count four and endpoint $49$. Hence

```math
T^9(305+1536k)=T^9(307+1536k)=49+243k\quad(k\ge0).
\tag{DX-R19.3}
```

More generally use the full cylinders $305+512k$, $307+512k$ with $0\le k\le3m$, deleting starts divisible by three. Each contains $2m+1$ starts. The two allowed quotient sets are respectively $k\equiv0,1$ and $k\equiv0,2\pmod3$; their endpoint union has only $3m+1$ members. Demanding all $4m+2$ starts passes entrance-only matching and fails transported Hall by $m+1$. Direct branch iteration verifies the base cylinder data; (DX-TC.1) and these congruences prove the family. It consists of actual integer segments, not a simultaneously realized legal cycle carrier.

## DX-R20 — Maximal inventory and exact first repayment gap

**Bound Result. Status: proved for disjoint ordered grids with nested individual caps.** On each positive integer grid, sort the assigned caps increasingly. Backward greedy selection chooses the largest grid point under the last cap, then the largest under the preceding cap strictly below the point already selected. Failure is equivalent to infeasibility. The resulting sorted inventory $z$ dominates every feasible sorted inventory coordinatewise. Applying this independently on disjoint grids gives

```math
P_0=\prod_{a\in z}\operatorname{Cost}(a)
\le\prod_i\operatorname{Cost}(x_i).
\tag{DX-R20.1}
```

It is the exact minimum, and its numerical inventory is unique. To find the next distinct product, consider each $a\in z$ whose immediate grid predecessor $a^-$ exists and is not already the preceding inventory value. Replacing just that $a$ is feasible. The next product, when any alternative exists, is

```math
P_1=P_0\min_a\frac{\operatorname{Cost}(a^-)}{\operatorname{Cost}(a)},\qquad
\frac{\operatorname{Cost}(a^-)}{\operatorname{Cost}(a)}
=1+\frac{a-a^-}{a^-(3a+1)}>1.
\tag{DX-R20.2}
```

If no move exists, there is only one feasible numerical inventory.

**Proof.** Sorting a feasible matching pairs its ordered values with ordered caps: the first $j$ caps require $j$ values at most the $j$th cap. Descending induction shows that every sorted feasible inventory lies below the greedy one. Strict decrease of Cost proves the minimum and uniqueness. Increase any different sorted feasible inventory toward $z$ by immediate grid successors, keeping strict order. Such moves preserve the cap bounds and eventually reach $z$. The last move reverses one of the displayed feasible predecessor moves; all earlier products are larger. Consequently every nonminimum product is at least one listed neighbor, and every listed neighbor is attained. Disjoint grids combine independently.

For all $u$ odd phases, $P_0>\Lambda_{n,u}$ or $P_0<\Lambda_{n,u}<P_1$ excludes the declared model. At $P_0=\Lambda_{n,u}$ the inventory must be $z$; it still needs OddNext closure as one cycle and actual carrier alignment. For a proper subset only comparison of its lower bound with the total budget is licensed, not the interior-gap test. Grid holes, including deletion of multiples of three, use the actual allowed predecessor rather than a fixed arithmetic decrement.

## DX-R21 — Exact capped common-fiber optimization

**Bound Result. Status: proved for a COMMON quotient grid.** Suppose $0<r_i<Q$, all $(q_i,e_i)$ agree, and choose distinct $k_i\in G\subseteq\mathbb Z_{\ge0}$ under caps $K_i$, where the finite portion of the ordered grid below the caps is given. First form the maximal distinct quotient inventory by the greedy rule. Then process its quotients from largest to smallest, assigning each to a remaining eligible index of smallest entrance $r_i$. This minimizes

```math
\prod_i\operatorname{Cost}(r_i+Qk_i)
\tag{DX-R21.1}
```

exactly in $O(N\log N)$ comparisons and predecessor queries, excluding grid construction and integer bit complexity.

**Proof.** Any unused largest allowed quotient can replace the smaller quotient of an eligible index, strictly reducing cost. After using it, all indices eligible for it have the same effective cap on the remaining smaller grid. Induction forces the maximal quotient inventory. Assigning its largest member to any eligible index preserves matching feasibility by exchanging that index with its current owner in a feasible matching. Finally

```math
\operatorname{LogCost}'(x)=-\frac1{x(3x+1)},\quad
\operatorname{LogCost}''(x)=\frac{6x+1}{x^2(3x+1)^2}>0
\tag{DX-R21.2}
```

implies, for $r\le s$ and $k\ge h$, that
$\operatorname{LogCost}(r+Qk)+\operatorname{LogCost}(s+Qh)
\le\operatorname{LogCost}(r+Qh)+\operatorname{LogCost}(s+Qk)$.
Exchange the largest quotient onto the smallest eligible entrance and induct. Sorting and a heap give the comparison count.

**Bound Result. Exact common-cap first gap.** When all $K_i=K$, pair increasing entrances with the top $N$ grid points in decreasing order. The exact second DISTINCT product is the least of the feasible bottom-quotient predecessor move and the swaps of adjacent quotients across unequal adjacent entrances. If neither is possible, all feasible assignments have the same product. To prove this, every changed sorted quotient inventory is coordinatewise below the inventory with only the bottom top-grid point decreased once. On the unchanged inventory, adjacent exchanges sort any nonoptimal assignment; its last strict exchange starts at one listed neighbor. Every listed alternative is feasible and strictly more costly.

The common-grid requirement matters: deleting starts divisible by three generally creates entrance-dependent quotient grids, outside this optimizer. Nor is the first-gap formula asserted for unequal labeled caps.

**Actual two-point strictness family.** For $h\ge1$, put $\ell=18h+2$, $Q=2^\ell$, and

```math
r_A=(8Q-5)/9,\quad r_B=(5Q-2)/6,\quad
W_A=11\,0^{\ell-2},\quad W_B=1\,0^{\ell-2}1.
\tag{DX-R21.3}
```

Both entrances are odd, are zero modulo three and lie strictly between zero and $Q$, with $r_B<r_A$. Both words have two ones and endpoint eight. Indeed $Q\equiv4\pmod{27}$, $\rho(W_A)=5$, $\rho(W_B)=3+Q/2$, and $9r_i+\rho(W_i)=8Q$; prefix divisibility forces the indicated actual parity word. Unit starts have the common grid $k\not\equiv0\pmod3$. At cap two, nonmerging therefore forces quotients one and two; the minimum is $(r_B+2Q,r_A+Q)$, strictly above the entrance-only choice using quotient two twice. The other assignment is strictly more costly by (DX-R21.2). These are integer segments, not an assertion of legal-cycle coexistence.

## DX-R22 — Collision repair and two-map retained matching

**Bound Result. Status: proved as a cost lower bound, not exact realization.** Let $z$ be DX-R20's maximal inventory. For every value $a\in z$ with a grid predecessor define $\gamma_a=\operatorname{Cost}(a^-)/\operatorname{Cost}(a)>1$. A value without a predecessor is forced. For any feasible replacement inventory $x$, let $A$ be the old values absent from it. Then

```math
\prod_i\operatorname{Cost}(x_i)\ge P_0\prod_{a\in A}\gamma_a.
\tag{DX-R22.1}
```

If a map $F$ must be injective on $x$, at most one old value may remain in each fiber of $F|_z$. Two forced values in a fiber make realization impossible. Otherwise multiply all $\gamma_a$ in that fiber except the forced value, if present, or the largest $\gamma_a$. The product of these fiber charges is a valid repair factor $C_F$ in the bound $P_0C_F$.

For two maps $F,G$ separately required to be injective, draw the bipartite multigraph whose edge $a$ joins the typed vertices $F(a)$ and $G(a)$. Retained old values must form a matching containing all forced edges. Therefore the valid joint repair factor is

```math
C_{F,G}=\min_{K\text{ such a matching}}\prod_{a\in z\setminus K}\gamma_a.
\tag{DX-R22.2}
```

No such matching implies impossibility. This is equivalent to a maximum-weight retained matching with weights $\log\gamma_a$; no exact-log bit-complexity claim is made.

**Proof.** In each sorted grid the new value at the index of an absent $a$ lies strictly below $a$, hence at most $a^-$. Its factor ratio is at least $\gamma_a$. Every other coordinate has ratio at least one. Absent values occupy different sorted indices, proving (DX-R22.1) without double charging. Injectivity restricts retained values to one per fiber, or to a matching for two maps. Minimizing the required deletion product proves the formulas. New values may have further collisions; ignoring these is a sound relaxation, not a sufficiency claim.

On odd cycle inventories one may take $F=T^\ell$ and $G=\operatorname{OddNext}$. Two physical horizons are nested: the longer nonmerging requirement subsumes the shorter. Distinct ordered pairs $(F(a),G(a))$ alone do not enforce separate injectivity. Different repair lower bounds on the SAME inventory must not be multiplied without disjoint charging or a new joint optimization; their maximum is always safe. The formula does not supply a forced population in any particular fiber.

## DX-R23 — Ternary-atom compression and the wide-domain boundary

**Bound Result. Status: proved for the specified image-domain representation.** Suppose each image domain is a positive residue cylinder modulo $3^{q_i}$ cut off at an integer ceiling, optionally with one child cylinder modulo $3^{q_i+1}$ deleted. Collect its at most $2N$ selected cylinders and add the root cylinder. They form a laminar forest: two ternary cylinders are nested or disjoint. Subtract the immediate selected children from each selected node, obtaining at most $M\le2N+1$ disjoint atoms. Split each atom at the sorted ceiling breakpoints.

The cardinality of a node below any ceiling is its exact arithmetic-progression floor count. Subtract immediate-child counts to get atom counts and difference at consecutive breakpoints to get bin capacities. Connect each demand-one index to every bin wholly in its domain and each bin to a sink with that capacity. Integral maximum flow of value $N$ is equivalent to (DX-R19.1). There are $O(NM+N)$ vertices and $O(N^2M)$ edges, independent of the expanded number of integer endpoints; exact arithmetic still depends on the bit lengths of the supplied moduli and ceilings.

**Proof.** Laminar differences partition the union into sets with constant cylinder-membership signatures. Cutting at all ceilings makes full domain membership constant on every bin. A distinct representative assignment gives a flow. Conversely an integral flow never requests more than a bin's number of integers, so choose that many distinct integers within each bin and assign them to its incident demands. Different bins are disjoint. The finite integral max-flow/min-cut theorem gives the Hall equivalence and a deficient-cut certificate. This is exact compression of feasibility, not of the nonlinear repayment objective.

Actual least binary cylinder pairs satisfy $0\le e_i<3^{q_i}$: extending a prefix picks one of the two entrance lifts and then divides the appropriate affine branch by two, preserving this bound inductively. Thus positive cap-only starts give exactly the stated positive endpoint cylinder; deleting multiples of three in the entrance deletes one ternary child. More general disconnected input grids require a different representation.

**Bound Result. Wide domains.** If every exact $E_i$ contains at least $N$ elements, representatives can be chosen greedily, since at most $N-1$ previous endpoints are forbidden. Thus this finite-horizon nonmerging model cannot reject such domains. The conclusion neither preserves an independent repayment budget nor constructs a cyclic legal placement.

## Integration boundary

These results improve declared unary or finite-horizon relaxations and provide exact cost/capacity formulas. The supplied trajectory families prove strictness there. No CR-01 theorem proves that every zero must enter a sufficiently congested fiber, that a current legal carrier surviving the full simultaneous GC/DX/RR comparator is rejected, or that all rows are covered. Full-profile floor and signed-Green absorption are recorded separately in [GC repayment boundaries](../../geometric-complexity/results/GC-repayment-boundary-results.md). Stationary block cycles require the distinct hypotheses in [RR cycle kernel](../../../descent-completion/relative-response/results/relative-response-cycle-kernel-results.md).
