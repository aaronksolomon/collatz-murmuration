# MAPLE02 / 18 — independent audit of the FC3 phase-weight extension

- Review date: **2026-10-06, America/Los_Angeles (PDT, UTC−07)**.
- Receipt prepared: 2026-10-07 06:09 UTC / 2026-10-06 23:09 PDT.
- Reviewer: **internal MAPLE02 helper, independent noncoauthor reviewer**. No new FR02 identity, reservation, or claim is made.
- Owning lineage: MAPLE02; immutable token `MAPLE02-20261006T0246-U2XJHH801A`.
- Disposition: **accepted as a control retaining discrete source-phase occupancy and the exact canonical weight formula, with the ending convention and omissions stated below**.
- Resources: analytic reasoning and source inspection only. No enumeration, numerical research run, or remote mutation.
- This receipt supplements, and does not alter, the adjacent FC2 construction or its independent audit.

## 1. Inspected inputs and source pins

The local `fc2-construction.md` and `independent-audit-18.md` were read in full. Their counted representative families, one-code-one-slot convention, total capacity, local height proof, and full representative OE charge are the inputs extended here.

| Source | Blob | Direct inspection and role |
| --- | --- | --- |
| CR12 `2026-10-05-cr12-CEDAR12-01-rev.md` | `1cf8328e6c25df9115cec3f6add28e2d9aa793ad` | Directly read at `a4886433f530608560f10a9c507459b65c24efd4`; A1 gives the exact scalar root floor and certified product |
| FR02 `2026-10-06-fr02-WILLOW02-11-work.md` | `a2f0f814b1b42f5b826998a98c1ac8965e1d6b35` | Directly read at `c9a4b3ef0fe694209f9f5cdadef93e0a725593be`; RL1.1 and RL1.7 give $53z=31u+d$ and $331d<u$ |
| FR02 `2026-10-06-fr02-FIR02-20-work.md` | `e91723db503ead2f6ebd66521f751bcc2e7b08f2` | Previously directly read; owns the first-entry saturation quotient |
| FR02 `2026-10-06-fr02-MAPLE02-11-work.md` | `3221aadc05c17afb33c8d1525c7a60adcbe3989d` | Previously directly read; bulk mechanical-cell and actual capacity scope |
| FR02 `fr02-direct.md` | `c58ea2b48bbd69749294a8dd021af32f78776170` | Previously checked exact row, canonical phase and weight formulas, and seam |

FC3 does not claim new priority for the quotient or the full ordered-excess identity. Its additional object assigns distinct chronological phase indices to the already counted slots and uses the exact canonical weight formula at each assigned source height.

## 2. Fixed scalar root and exact normalization

Use the exact fixed row and set

```math
x=X_{\mathrm{lo}}=2^{71}+3,\qquad
\Lambda=2^n/3^u=1+\delta,\qquad
W=\frac{3\delta x}{\Lambda}.
```

CEDAR A1 supplies $\delta X_{\mathrm{lo}}>B=21218888209/10$, while $0<\delta<2^{-40}$. Therefore

```math
W>\frac{3B}{1+2^{-40}}
>3B-2^{-7}>6{,}365{,}666{,}462.
```

At this fixed scalar root one also has

```math
W<3\cdot2^{31}+9\cdot2^{-40}
<3\cdot2^{31}+1<6.6\cdot10^9.
```

This proves that the retained scalar normalization is nonempty for the actual fixed-row value of $\Lambda$. It does not prove a head attachment, source integer orbit, or cycle at this root.

## 3. Every exact mechanical55 cell has enough chronological slots

Put $d=414308493$. The exact relation is

```math
53z=31u+d,\qquad331d<u.
```

An incoming54 factor together with the outgoing mechanical bit has the 56 cuts supplied by 56 consecutive points of the rotation orbit. For example, in source-$q$ coordinates these are the multiples $kz$ for $-1\le k\le54$, reduced modulo $u$. Every difference between distinct cut indices has magnitude $1\le k\le55$.

For $k\ne53$, coprimality of 31 and 53 gives

```math
\left\|\frac{31k}{53}\right\|_{\mathbb R/\mathbb Z}\ge\frac1{53}.
```

The circular triangle inequality then implies

```math
\left\|\frac{kz}{u}\right\|_{\mathbb R/\mathbb Z}
\ge\frac1{53}-\frac{kd}{53u}
\ge\frac{u-55d}{53u}
>\frac du.
```

The last inequality only needs $u>108d$, which follows from the licensed stronger $u>331d$. For $k=53$, the circular distance is exactly $d/u$.

Thus any two cutpoints have circular separation at least $d$, and every adjacent-cell width is at least $d$. All cutpoints are integers. With the standard disjoint half-open cell convention, each cell contains at least $d$ integer values of $q$.

Since $\gcd(z,u)=1$, each $q\in\{0,\ldots,u-1\}$ corresponds to exactly one chronological phase index $t$ via $q=[zt]_u$.

### Ending convention

A 67-edge local word occupies states at $t,\ldots,t+67$. FC3 also retains the outgoing exponent-one edge at its terminal reset, as a local extension. In particular, it must avoid a terminal state at $u-1$, whose outgoing edge is the canonical positive seam.

Use the author's adopted buffered convention

```math
t\ge129,\qquad t+68<u.
```

There are 129 excluded initial indices and 68 excluded terminal indices, hence at most 197 exclusions in total. Every cell retains **at least** $d-197$ integer phase slots. This keeps the source out of the initial 129 phase indices and keeps the full local block and its outgoing reset edge away from the root.

The buffer does not attach an actual head or incoming word, and does not assert global root-prefix height compatibility. Those predicates remain omitted. The available room is still ample:

```math
d-197>2N,\qquad N=17{,}383{,}769.
```

There is consequently room, in each of the 56 cells, for $N$ distinct source indices at height six and another $N$ at height seven, with no source phase used twice.

Choose the first $N$ eligible $q$ values for height six, the next $N$ for height seven, and pair them with a fixed lexicographic ordering of the corresponding finite code families. This is a mathematical definition of a bijection; no list or enumeration is required.

## 4. Exact selected phase weights replace fractional masses

At each selected source index set the partial source height $L_t=h$, where $h=6$ or 7, and assign

```math
w_t=2^{-h-q_t/u}\Lambda^{t/u-1}
=\frac1{\Lambda A_t},
\qquad
A_t=2^{h+q_t/u}\Lambda^{-t/u}.
```

These are exact values of the canonical formula at the assigned phase and source height. They are not freely rescaled fractional masses.

Since $0\le q_t<u$ and $0<t<u$,

```math
\frac{2^{-h}}{2\Lambda}<w_t<2^{-h}.
```

FC2 provides exactly $N$ retained saturated codes per selected height per cell and total slot capacity

```math
\mathcal C=56N(2^{-6}+2^{-7})
=\frac{21N}{16}
=22{,}816{,}196.8125.
```

Occupy every such code exactly once, using the distinct assigned phase index. The resulting selected mass satisfies

```math
\frac{\mathcal C}{2\Lambda}<M:=\sum_{\rm selected}w_t<\mathcal C.
```

As $\mathcal C>22.8\cdot10^6$ and $\Lambda<101/100$,

```math
M>11\cdot10^6>\frac W{600}
>\frac{7781}{5440000}W.
```

The last step uses $7781\cdot600=4668600<5440000$. The selected mass therefore exceeds the required threshold without allowing an arbitrarily small nonzero slot occupancy.

## 5. Local representatives and the retained charge

Every selected code keeps its FC2 representative with

```math
r=34,\qquad\ell=33,\qquad Q=12.
```

Its 67 edges have gap sum 45 and exponent sum 112. At its assigned actual rotation index, $39<67z/u<40$ gives the uniquely determined mechanical carry

```math
C_{67}(q)=\left\lfloor\frac{q+67z}{u}\right\rfloor\in\{39,40\}.
```

Its terminal height is $h+C_{67}(q)-45$, namely $h-6$ or $h-5$. This is nonnegative for $h=6,7$. The initial exponent-one run has nondecreasing height; the subsequent positive run has nonincreasing height. Thus the representative is locally height-legal at every assigned phase. The retained terminal outgoing edge has exponent one and gap zero, so it increases height by the mechanical bit and also preserves nonnegativity. The buffered ending convention keeps this local extension away from the root.

All excess occurs by positive position 16. The FC2 full ordered-excess calculation yields a representative charge coefficient $\eta_\gamma<1/2$. Hence

```math
\sum_{\gamma}\eta_\gamma w_{t(\gamma)}
<\frac M2<\frac{\mathcal C}{2}
<11.5\cdot10^6
<\Delta_{\rm formal}:=\frac W{10}.
```

The last budget is above $600\cdot10^6$. This pays the full chosen representative charge once, not multiple charges or capacities for completions of one merged slot.

The same formal scalar relation as FC2 remains available:

```math
V=\Delta_{\rm formal}
+\frac W6(1+1/x)-1.
```

It preserves the stated identity and its scalar floors. It does not determine the actual slack or valley mass of an unconstructed full orbit.

As an optional gross length check, the 67-edge word lengths summed with multiplicity are

```math
67\cdot112N
=130{,}447{,}802{,}576
<u=137{,}528{,}045{,}312.
```

Here $112=56\cdot2$ is the number of cell-height families. This arithmetic does not establish disjoint intervals or compatible local paths, and is unnecessary for the phase-slot assignment.

## 6. Exact acceptance boundary

The extension retains distinct chronological source indices, source-height labels, occupancy one per selected saturated class, and the exact canonical source-weight formula. It therefore goes beyond FC2's arbitrarily fractional occupancy.

It still omits:

- an odd integer representative of a selected parity class inside that phase's precise common-root corridor;
- incoming genealogy, root-prefix feasibility, surviving-head attachment, and a complete root word;
- a common extension of the separately assigned local height paths;
- agreement when two local intervals overlap, including when an interior state coincides with another selected source;
- the actual mandatory inversion matching, repeated labels on one paired carrier, or any pair-accommodation theorem;
- the full-cycle canonical weight sum and closure conditions beyond the explicitly retained scalar identities.

In particular, the lexicographic assignment can make different local words demand incompatible heights or exponents at a shared phase. The present control intentionally does not enforce that compatibility. Calling its assigned source indices “actual occupied orbit states” would overstate the result; they are chronological indices of the exact mechanical row with the declared partial heights and weights.

The accepted conclusion is that the declared saturation-capacity/full-OE relaxation can retain exact selected phase weights and discrete nonzero occupancy at a nonempty fixed scalar-root normalization. Those additions alone do not exclude this control. The result does not accommodate the genuine target, a matched pair family, or a globally consistent cycle.
