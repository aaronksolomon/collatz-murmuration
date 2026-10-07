# MAPLE02 / 18 — independent audit of FC2 r1

- Owning identity: MAPLE02; immutable claim token MAPLE02-20261006T0246-U2XJHH801A.
- Reviewer: internal event-structure helper, independent of the FC2 construction; no separate FR02 identity or reservation.
- Audited object: FC2 r1 in the adjacent `fc2-construction.md`.
- Disposition: accepted at its explicitly declared fractional, scalar and local-word scope.
- Resources: source inspection and analytic proof only. No research enumeration, numerical probe or data generation was performed.
- This receipt changes no claim, board row, canonical source or remote file.

## 1. Sources and scope

The construction was read in full before this receipt was written. The following exact source versions support the audit.

| Source | Blob | Scope used |
| --- | --- | --- |
| FIR02/18, PC1.6 | `8c35d2ac106a89b54dfd8e279b339ddfcbc7eed8` | Exact first-difference valuation |
| FIR02/20, PC2.1–2 | `e91723db503ead2f6ebd66521f751bcc2e7b08f2` | Saturation quotient and erasure of stopping overshoot/tails |
| MAPLE02/11 | `3221aadc05c17afb33c8d1525c7a60adcbe3989d` | Actual bulk-cell width and prefix-capacity transfer |
| MAPLE02/12 | `743cd044e94b14abcd50c8ad0423ae8f82b722b1` | Full ordered-excess charge and the one renewal-slack identity |
| MAPLE02/15 | `e428f4955327ef3273a21e20c98b273daee03f0f` | Selected mass requirement and positional-excess scope |
| ELM02/14, M32.11–12 | `32f10dcd19d3cd452528639f4d9a232a01839969` | Existing scalar slack floors |
| CEDAR12/01, A1 | `1cf8328e6c25df9115cec3f6add28e2d9aa793ad` | Exact fixed-row root floor and root-product bound |

CEDAR12/01 was directly fetched at commit `a4886433f530608560f10a9c507459b65c24efd4`, path `docs/research/integer-admissibility/coordination/rounds/cr12/2026-10-05-cr12-CEDAR12-01-rev.md`. Its A1 states $X_{\rm lo}=2^{71}+3$ and $\delta X_{\rm lo}>21218888209/10$. These are scalar restrictions and do not assert an actual head or cycle at that root.

The prior saturation quotient belongs to FIR02. FC2's new content is a feasible fractional allocation after retaining that stronger quotient together with representative-word OE cost, local word legality and the stated scalar normalization. This is stronger than the previous independent full-prefix-slot control. It remains weaker than actual same-root phase and pair realization.

## 2. The selected classes are distinct quotient classes

Fix $r=34$, $\ell=33$, $Q=12$, $H=h+70$ and $L=H-r$. At height 6, $L=42$; at height 7, $L=43$.

For each displayed family let $s$ be the sum of the exact entries before the stopping position $j$, put $d_j=12-s$, and put all later excesses equal to zero.

| Height | Stop | Prior length | Prior-sum bound | Prior endpoint bound | Terminal capture |
| --- | --- | --- | --- | --- | --- |
| 6 | 15 | 14 | $s\le12$ | $28+s\le40<42$ | $30+12=42$ |
| 6 | 16 | 15 | $s\le11$ | $30+s\le41<42$ | $32+12=44\ge42$ |
| 7 | 16 | 15 | $s\le12$ | $30+s\le42<43$ | $32+12=44\ge43$ |

Since $2i+K_i$ is strictly increasing, checking the final prior position also checks every earlier position. Thus every displayed code has exactly the claimed first stopping position, including the two disjoint height-6 families.

The congruence collapse holds directly for actual integer trajectories. If a code stops at $j$, let

```math
\tau=\max(0,L-2j-s),\qquad E_{\rm prev}=r+2(j-1)+s.
```

For any two realizations, their pre-edge odd states $U,U'$ satisfy $3U+1\equiv3U'+1\equiv0\pmod{2^{2+\tau}}$. Pulling this congruence through the shared preceding affine word gives

```math
2^{E_{\rm prev}+2+\tau}\mid X-X',\qquad
E_{\rm prev}+2+\tau=r+2j+s+\tau\ge H.
```

This includes equal stopping values and arbitrary different tails. Conversely, at the first difference between two distinct codes, the smaller entry is unsaturated. The exact first-difference valuation is then below $H$, so their residue classes modulo $2^H$ differ. The distinct-code argument also covers codes stopping at different positions. No new slot is created by choosing a representative with a larger stopping entry.

The full finite parity language realizes these formal cylinders; this does not assert occupancy in a licensed numerical root corridor. The latter predicate is expressly omitted by FC2.

## 3. Count and late-excess deletion

Stars and bars gives the three family counts

```math
\binom{26}{14},\qquad \binom{26}{15},\qquad \binom{27}{15}.
```

In the first and third families, a representative has no excess after position 3 exactly when all 12 units lie in the first three positions. There are $\binom{14}{2}=91$ such codes. In the second family $s\le11$, so $d_{16}\ge1$ and no code is removed. Thus each height has exactly

```math
N=\binom{26}{14}+\binom{26}{15}-91
 =\binom{27}{15}-91
 =17,383,769
```

retained codes. Every representative has $Q=12\ge3$ and at least one excess unit at a position in $\{4,\ldots,16\}$. The older MAPLE capture indices are $k=20$ at height 6 and $k=21$ at height 7, so this also retains the earlier positional condition $4\le i\le k$.

## 4. Capacity and normalized lower-octave nonvacuity

Across the 56 mechanical55 cells, the stated capacity is

```math
\mathcal C=56N(2^{-6}+2^{-7})
 =\frac{21N}{16}
 =22,816,196.8125.
```

The strict comparison can be checked without any type enumeration. Since $N>2^{24}$ and $21>512/25$,

```math
\mathcal C>\frac{2^{29}}{25}
 =\frac{3\cdot2^{32}}{600}.
```

For every scalar $X_{\rm lo}\le x<2^{72}$, the exact fixed-row parameters give

```math
W=3\delta x/\Lambda<3\cdot2^{32}.
```

Consequently $M=W/600<\mathcal C$. Taking $\theta=M/\mathcal C$ and $m_\gamma=\theta2^{-h(\gamma)}$ gives positive strict-capacity allocations summing exactly to $M$. The demanded mass inequality follows from $7781\cdot600=4,668,600<5,440,000$.

The normalized scalar slice is nonempty for the actual fixed-row value of $\delta$. Put $B=21218888209/10$. At $x=X_{\rm lo}$, CEDAR A1 and $\Lambda<1+2^{-40}$ give

```math
W>\frac{3B}{1+2^{-40}}
 >3B-2^{-7}
 >6,365,666,462.
```

Here $3B=6,365,666,462.7<2^{33}$. The same lower bound holds for every scalar root in the specified slice. This confirms scalar nonvacuity only. In particular, no surviving-head attachment is inferred from selecting $x=X_{\rm lo}$.

## 5. Local height legality, scale and cone

Each representative has renewal length 67, gap sum 45 and exponent sum 112. The exact row has $7/12<\beta=z/u<24/41$, so $39<67\beta<40$. At any phase its mechanical carry is therefore 39 or 40, giving endpoint height $h-6$ or $h-5$.

These endpoint heights are nonnegative for both selected heights. The first 34 exponent-one edges make height nondecreasing, while the following positive-gap edges make height nonincreasing. Thus every intermediate height is nonnegative, for every selected representative and every phase in its mechanical cell. The carry is determined by the phase and is not an extra capacity label.

Also

```math
c_1=\frac{3^{67}}{2^{112}}>2^{-6},\qquad
2\ell+5Q=126\le131=3r+29.
```

The scale inequality follows from $67=5\cdot12+7$, $3^{12}>2^{19}$ and $3^7>2^{11}$. This is local formal height legality, not a common global height-field construction.

## 6. Full representative-word charge

All excess occurs by position 16. Since $K_{33}=12$,

```math
\sum_i(2^{K_i}-2^{K_{i-1}})=2^{12}-1.
```

The full OE coefficient therefore satisfies

```math
\eta_\gamma\le\frac12\left(\frac23\right)^{34}
\left[2+\left(\frac43\right)^{16}(2^{12}-1)\right]<\frac12.
```

The final strict bound is sound: $3^{34}>2^{53}$ and $3^{16}>2^{25}$ imply

```math
\left(\frac23\right)^{34}<2^{-19},\qquad
\left(\frac43\right)^{16}<2^7,
```

and $2+2^7(2^{12}-1)=2^{19}-126<2^{19}$. Thus the charge of the explicit full representatives obeys

```math
\sum_\gamma\eta_\gamma m_\gamma<M/2=W/1200<W/10.
```

If a quotient slot instead uses the minimum charge among its possible completions, its charge is at most that of this explicit representative. Hence the same allocation satisfies that version of the quotient LP as well. This implication does not permit assigning distinct capacities to several completions of one slot.

## 7. Scalar identity, prior floors and exact acceptance boundary

With $\Delta_{\rm formal}=W/10$, define

```math
V=\Delta_{\rm formal}+\frac W6(1+1/x)-1.
```

This enforces the displayed renewal identity exactly. The source lower bound on $W$ and $x>1$ imply $0<V<W/2$. The scalar floors $\Delta_{\rm formal}/W>1/4,190,000,000$ and $\Delta_{\rm formal}>600/419$ are also satisfied. They use the same resource and are not added as independent budgets.

FC2 is therefore an accepted feasible point of its declared saturated-prefix fractional capacity/OE relaxation on a nonempty lower-octave scalar slice. It does not establish actual integer occupation of its slots, allowed phase-dependent weights, full integer word images, incoming genealogy, a matched inversion graph, repeated actual labels, shared-phase agreement, head attachment, a common global height field or full cycle closure. Its assigned slack is a formal feasible scalar, not a computed slack of an actual cycle.

The exact next missing test is a retained integer-image, phase-placement, genealogy or paired-carrier restriction that excludes this fractional point. The present audit gives no all-root-window accommodation theorem and no conclusion that the genuine target is feasible.
