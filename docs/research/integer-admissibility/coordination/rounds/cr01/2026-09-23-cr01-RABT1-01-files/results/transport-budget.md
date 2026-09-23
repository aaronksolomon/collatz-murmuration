# RABT1 — Exact nonmerging repayment budgets

Date: 2026-09-23. Status: candidate analytic statements, proved below; independent review and canonical promotion pending. This file follows the [results-file standard](../../../../../results-file-standard.md). No historical novelty claim or whole-row exclusion is asserted.

Scope: a discrete nonlinear optimization on CFOX1's common endpoint fibers. This is a stricter assignment model than unchanged entrance-domain Hall, not a claim to outperform the complete signed common-placement Green system. [Work/provenance](../../2026-09-23-cr01-RABT1-01-work.md); [CFOX1 transport interface](../../2026-09-23-cr01-CFOX1-01-work.md), Entry 2.

## Common context

A physical observation length $\ell\ge1$ fixes $Q=2^\ell$. Observed parity blocks $W_i$ have entrances $0<r_i<Q$. In a common endpoint fiber they have the same odd count $q$ and cylinder endpoint $e$, hence

```math
T^{\ell}(r_i+Qk)=e+3^qk.
\tag{RABT-T.1}
```

This identity is imported from CFOX1/01; actual cylinder words, not arbitrary $(r_i,q,e)$, are required when applying it to Collatz. For $N$ selected starts, nonmerging at this common physical depth is exactly distinctness of the $N$ chosen quotients. Let $G\subseteq\mathbb Z_{\ge0}$ be a COMMON allowed quotient grid with finite intersections below the supplied integer caps $K_i$:

```math
k_i\in G,\quad k_i\le K_i,\quad k_i\ne k_j\ (i\ne j),\qquad
x_i=r_i+Qk_i>0.
\tag{RABT-T.2}
```

The local objective is

```math
f(x)=\log\left(1+\frac1{3x}\right),\qquad
\operatorname{Prod}(k)=\prod_{i=1}^N\frac{3(r_i+Qk_i)+1}{3(r_i+Qk_i)}.
\tag{RABT-T.3}
```

On a positive integer cycle with row $(n,u)$, all $u$ odd states obey $\operatorname{Prod}=\Lambda_{n,u}=2^n/3^u$. For a proper selected subset the product is strictly smaller. These assertions also follow by telescoping the odd-state equations; their bare identity is not new arithmetic leverage.

## RABT-T1 — Exact minimum for capped common-grid nonmerging

**Status: proved candidate analytic statement.** **Bound Result.** Sort the caps increasingly. Form their maximal distinct quotient inventory $z_1<\cdots<z_N$ by backward greedy selection: choose the largest allowed grid member below the last cap, then the largest below the preceding cap and strictly below the previously chosen member. Failure means no assignment satisfies (RABT-T.2).

When this inventory exists, process $z_N,z_{N-1},\ldots,z_1$. At each step give that quotient to a remaining eligible index $i$ with $K_i\ge z_j$ having the smallest entrance $r_i$. This algorithm minimizes (RABT-T.3) exactly. It needs $O(N\log N)$ comparisons and grid predecessor queries, excluding bit complexity and the cost of constructing the grid.

**Proof.**

1. Every cost $f(r_i+Qk)$ is strictly decreasing in $k$. In an optimum, the largest grid member allowed by any cap must be used: otherwise an index eligible for it can increase its assigned quotient to that unused value. All indices eligible for that largest member have the same effective cap after the remaining grid is truncated below it. Removing whichever one uses that member therefore leaves the same multiset of effective caps. Induction forces the greedy maximal quotient inventory in every optimum. This argument depends only on strict decrease, not identical entrances.
2. Feasibility is the nested-domain matching condition. Removing an eligible index for the largest inventory element leaves a feasible matching for the remaining elements: exchange that element with the smaller element assigned to the chosen index in any existing matching.
3. Direct differentiation gives

```math
f'(x)=-\frac1{x(3x+1)},\qquad
f''(x)=\frac{6x+1}{x^2(3x+1)^2}>0.
\tag{RABT-T1.1}
```

For $r\le s$ and $k\ge h$, integration of the increasing derivative gives

```math
f(r+Qk)+f(s+Qh)\le f(r+Qh)+f(s+Qk).
\tag{RABT-T1.2}
```

At the largest quotient, exchange its assigned index with the eligible index of smallest entrance. Both caps remain satisfied, and (RABT-T1.2) does not increase cost. Induct. Sorting and a heap implement the choices.

**Scope.** Arbitrary individual caps are allowed, but the quotient grid must be COMMON. Forbidding starts divisible by three generally makes the grid depend on $r_i$. The displayed algorithm is then not justified. It applies with a common such grid when the entrances have the same residue modulo three; otherwise omitting this restriction is sound, or a different matching problem is required. No formula here identifies which endpoint fibers a hypothetical zero must populate.

## RABT-T2 — Exact first product gap at a common cap

**Status: proved candidate analytic statement.** **Bound Result.** Suppose $K_i=K$ for all $i$. Let $k_1>\cdots>k_N$ be the $N$ largest members of $G$ at most $K$, and arrange $r_1\le\cdots\le r_N$. Put

```math
x_i=r_i+Qk_i,\qquad P_0=\prod_i\frac{3x_i+1}{3x_i}.
\tag{RABT-T2.1}
```

The exact second DISTINCT product, when one exists, is the least of:

- the product obtained by replacing $k_N$ by its predecessor in $G$, if that predecessor exists;
- for each $i$ with $r_i<r_{i+1}$, the product obtained by interchanging $k_i,k_{i+1}$ between those two entrances.

Call this least alternative $P_1$. All listed alternatives exceed $P_0$. If the list is empty, every feasible assignment has the same product.

**Proof.** For any fixed quotient inventory, (RABT-T1.2) makes the increasing-entrance/decreasing-quotient assignment optimal. If the inventory differs from the top $N$ consecutive grid members, its sorted coordinates are bounded above by the inventory obtained by decreasing the bottom top member to its immediate predecessor: once a nonbottom top member is decreased, strict ordering forces all smaller members down as necessary, in particular the bottom one. Thus the first listed alternative bounds every changed-inventory cost from below.

For the unchanged top inventory, sort any nonoptimal assignment by adjacent exchanges of inverted entrances. Each exchange of unequal entrances strictly lowers cost by (RABT-T1.2). The last strict exchange before reaching an optimum starts at one of the listed adjacent-swap neighbors of the ordered multiset; exchanges of equal entrances do not change numerical states or cost. Thus every nonminimum same-inventory product is bounded below by a listed neighbor. All listed neighbors are feasible. Taking their minimum proves the claim.

**Consequence.** A complete collection of all odd-state groups with independent declared quotient constraints has minimum product equal to the product of group minima. Its exact next product is obtained by changing one group to its next product, if every group has the common-cap form above. Therefore

```math
P_0<\Lambda_{n,u}<P_1
\quad\Longrightarrow\quad\text{no cycle realizes that declared assignment model}.
\tag{RABT-T2.2}
```

If no alternative exists, any target other than $P_0$ is impossible. The missing cross-group constraints can only strengthen rejection. For a PROPER subset of odd phases, only the lower-bound comparison with the total budget is licensed; an interior subset product gap alone does not reject the full cycle. The second-product formula is not claimed for unequal labeled caps.

## RABT-T3 — A parameterized pair of actual odd-start coalescing cylinders

**Status: proved candidate analytic construction.** For every integer $h\ge1$, set

```math
\ell=18h+2,\quad Q=2^\ell,\quad
W_A=11\,0^{\ell-2},\quad W_B=1\,0^{\ell-2}1,
```

```math
r_A=\frac{8Q-5}{9},\qquad r_B=\frac{5Q-2}{6}.
\tag{RABT-T3.1}
```

Both are odd integers strictly between zero and $Q$, with $r_B<r_A$ and $r_A\equiv r_B\equiv0\pmod3$. Both cylinders have two odd steps and endpoint eight:

```math
T^\ell(r_A+Qk)=T^\ell(r_B+Qk)=8+9k\qquad(k\ge0).
\tag{RABT-T3.2}
```

In particular the two families have a COMMON unit-mod-three entrance quotient grid $G=\{k\ge0:k\not\equiv0\pmod3\}$.

**Proof.** Since $2^{18}\equiv1\pmod{27}$, $Q\equiv4\pmod{27}$. The numerators satisfy $\rho(W_A)=5$ and $\rho(W_B)=3+Q/2$. Hence $9r_A+5=9r_B+3+Q/2=8Q$. Their formulas give the claimed integer, odd, residue and range conditions; $r_A-r_B=(Q-4)/18>0$. The endpoint congruence forces the actual parity cylinder (CREV1-D1, or the prefix divisibility proof). Finally $Q\equiv1\pmod3$, so $r_i+Qk$ is a multiple of three exactly when $k$ is.

For common quotient cap $K=2$ and this grid, entrance-only assignment independently chooses $k=2$ for both factors. Nonmerging instead uses $\{1,2\}$, and RABT-T1 gives the unique numerical minimum

```math
(x_B,x_A)=(r_B+2Q,r_A+Q).
\tag{RABT-T3.3}
```

The other assignment $(r_B+Q,r_A+2Q)$ has a strictly larger product by strict convexity. No smaller quotient in the allowed grid exists. This is a two-point product spectrum and a strict repayment increase over entrance-only assignment, for every $h\ge1$.

**Scope.** These are real positive integer trajectory segments with odd starts and no multiples of three at the selected starts. They are not claimed to coexist as phases in a canonical legal cycle or to pass GC/PS/DX as a whole parent. This proves a scalable strictness witness for the DECLARED transport relaxation, not strongest-baseline superiority or row exclusion.

## RABT-T4 — Necessary unit grid and equality realization

**Status: proved candidate analytic statement.** A positive integer cycle's odd inventory contains no multiple of three, since

```math
\prod_{t=0}^{u-1}(3X_t^{\mathrm{odd}}+1)
=2^n\prod_{t=0}^{u-1}X_t^{\mathrm{odd}}
\tag{RABT-T4.1}
```

has left side one modulo three. Thus the ordered-grid minimum/first-gap arguments in RABT1-B/C extend to each fixed residue progression with multiples of three deleted: replace $a-Q$ by the immediate allowed predecessor $b$. A one-member decrease has exact product ratio

```math
\frac{a(3b+1)}{b(3a+1)}=1+\frac{a-b}{b(3a+1)}.
\tag{RABT-T4.2}
```

The proofs use only the grid order and nested caps, not equal grid spacing. State one remains allowed, preserving the trivial positive cycle.

If a complete-row product minimum fixes a unique distinct odd inventory $S$, it remains necessary to check the deterministic map

```math
U(x)=\frac{3x+1}{2^{\nu_2(3x+1)}}
\tag{RABT-T4.3}
```

on $S$. It must preserve $S$ and form the required single cycle; carrier-specific labels, observed factors and canonical root constraints must then agree along one of its rotations. This avoids permutation enumeration. Product equality by itself does not enforce these edges or the carrier placement.

## Open boundary and source map

The discrete transport cost is genuinely stronger than entrance-only inventory cost, as T3 shows. It is not established that any proposed current legal multi-height carrier survives the full licensed GC/DX/RR comparator yet is rejected here. No theorem forces every zero into a sufficiently congested endpoint fiber. Complete signed anchored Green witnesses already imply the corresponding anchored partial repayment inequality (RABT1-A), so that route is explicitly saturated.

Sources actually used: CFOX1/01 Entry 2 (common endpoint fiber/nonmerging); RABT1/01 Entry 2 (Green saturation and nested inventory proofs); CREV1/01 D1/D3 (endpoint integrality and unary baseline). Their full paths are linked from the owning work file. All new labels in this candidate file are lane-local, not canonical theorem IDs. Numerical checks, if delivered, are corroboration rather than premises of these analytic proofs.
