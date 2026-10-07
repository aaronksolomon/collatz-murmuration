# MAPLE02 / 19 — independent root-capacity and mechanical-cell weight audit

- Review date: **2026-10-06, America/Los_Angeles (PDT, UTC−07)**.
- Receipt prepared: 2026-10-07 06:28 UTC / 2026-10-06 23:28 PDT.
- Reviewer: **internal MAPLE02 helper, independent noncoauthor reviewer**. No separate FR02 identity, reservation, or claim is made.
- Owning lineage: MAPLE02, immutable token `MAPLE02-20261006T0246-U2XJHH801A`.
- Disposition: **accepted at the scoped conclusions below**.
- Method: primary-source reading, exact symbolic code sums, and analytic inequalities only. No word/phase enumeration, numerical research run, or remote mutation.

## 1. Reviewed conclusions and source pins

The independently checked conclusions are:

1. At $x=X_{\rm lo}=2^{71}+3$, the bulk numerical interval permits saturation at $H=h+66$.
2. The exact mechanical55 cells have total left-endpoint weight below $4685/112<42$, rather than the unweighted factor 56.
3. The MAPLE18 carrier $(r,\ell,Q)=(34,33,12)$, $h\in\{6,7\}$ cannot carry its required actual mass after adding the root-sensitive capacities. The proof covers the larger support $r=34$, $\ell=33$, $Q\le12$, $h\in\{6,7\}$ and transports through the full licensed root range.
4. Separately, keeping the all-root threshold $H=h+70$ and using an alternating-parity height sum proves $\ell_*\le63$ for the same actual ARR10/ARR11 heavy selected population.

| Source | Exact blob | Scope used |
| --- | --- | --- |
| `fr02-direct.md` | `c58ea2b48bbd69749294a8dd021af32f78776170` | Previously checked canonical target, complete root range, exact phase weights, and no root-minimum assumption |
| `2026-10-06-fr02-MAPLE02-11-work.md` | `3221aadc05c17afb33c8d1525c7a60adcbe3989d` | Actual incoming54-cell diameter and common-root interval |
| `2026-10-06-fr02-MAPLE02-16-work.md` | `5f76f8fe64b3d9259f168918fac0edd5d5404292` | Prior conditional residual-word transport and the older FC1 relaxation; pin retained in published MAPLE17 |
| `2026-10-06-fr02-MAPLE02-17-work.md` | `e4269b70cea7f4fa771d6a3774366e92aad17e9b` | Directly read at the MAPLE18 publication commit; saturation quotient, selected length 65, and geometric code bounds |
| `2026-10-06-fr02-MAPLE02-18-work.md` | `5c1ad9292c3ba772c8faf2c0c68477356fae8598` | Directly read at publication commit `09a30fe25608e3ca92cc2f32e9d1c1a3afcdfe80`; precisely declared FC2/FC3 carrier and omitted source/corridor incidence |
| `2026-10-06-fr02-FIR02-20-work.md` | `e91723db503ead2f6ebd66521f751bcc2e7b08f2` | Previously directly read PC2.1–2; prior saturated-prefix law and count |
| `2026-10-06-fr02-WILLOW02-11-work.md` | `a2f0f814b1b42f5b826998a98c1ac8965e1d6b35` | Previously directly read RL1.1 and RL1.7; $53z=31u+d$ and $331d<u$ |
| CR12 `2026-10-05-cr12-CEDAR12-01-rev.md` | `1cf8328e6c25df9115cec3f6add28e2d9aa793ad` | Directly read for the preceding audit; exact scalar root floor and certified root-product lower bound |
| `2026-10-06-fr02-ASPEN02-12-work.md` | `f061f2dad585bed9a1c15f21e59cbe29f6845738` | Previously directly read ARR10; same actual heavy population, cone, and 56 mechanical55 cells |
| `2026-10-06-fr02-ASPEN02-13-work.md` | `fb85285a371a89f0198e21088cece11fd7423996` | Previously directly read ARR11.1/6; retains that population and its weight floor |

FR02 source paths in this table are under `docs/research/integer-admissibility/coordination/rounds/fr02/`.

## 2. The root-sensitive interval threshold

Let $I$ contain the actual starts of one fixed-height incoming54 cell at a common root $x$. MAPLE11 proves, with natural logarithm,

```math
\log\frac{\sup I}{\inf I}<\frac1{70}.
```

The exact corridor formula also gives the root-sensitive upper endpoint

```math
\sup I<2^{h+1}\Lambda x.
```

Since $1-e^{-a}<a$ for $a>0$,

```math
\operatorname{diam}I
<\sup I\log\frac{\sup I}{\inf I}
<\frac{\Lambda x}{35}\,2^h.
```

Consequently any integer $b$ with $\Lambda x<35\cdot2^b$ licenses $H=h+b$.

At $x=X_{\rm lo}=2^{71}+3$, one has $x<1.01\cdot2^{71}$ and $\Lambda<1.01$. Because $(1.01)^2\cdot32<35$,

```math
\boxed{\operatorname{diam}I<2^{h+66}.}
```

This strengthens the suggested $h+67$ threshold. The displayed uniform estimate does not certify $h+65$.

For the entire lower octave $x<2^{72}$, the weaker but still useful bound is

```math
\operatorname{diam}I<2^{h+67}.
```

More generally, if $x<2^{72+j}$, then $H=h+67+j$ is licensed, using $\Lambda<1.01$ and $1.01\cdot32<35$.

An exact mechanical55 cell refines one incoming54 cell, so each threshold transfers without splitting the cell or adding a wrap component.

## 3. Correct mechanical55 cutset and its weighted sum

Let $c_t=\mathbf1_{q_t\ge u-z}$ and $q_t=[zt]_u$. Retain $c_{t-54},\ldots,c_{t-1}$ and $c_t$. In source-$q$ coordinates, $c_{t+a}$ has its two circular boundaries at $[-az]_u$ and $[-(a+1)z]_u$. Taking $-54\le a\le0$ gives exactly the cutset

```math
\{[-z]_u,\ 0,\ [z]_u,\ldots,[54z]_u\}.
```

Thus the proposed indices are correct. Coprimality and $u>55$ make these 56 cuts distinct. With disjoint half-open cells, every cut is the left endpoint of exactly one cell.

Write

```math
\frac zu=\frac{31}{53}+\epsilon,\qquad
\epsilon=\frac{d}{53u},\qquad331d<u.
```

For $0\le k\le52$, let $j=[31k]_{53}$. These $j$ values permute $0,\ldots,52$, and

```math
\frac{[kz]_u}{u}=\frac j{53}+k\epsilon
```

without a wrap: $52\epsilon<1/331<1/53$. Therefore

```math
\sum_{k=0}^{52}2^{-[kz]_u/u}
\le\sum_{j=0}^{52}2^{-j/53}.
```

For the strictly decreasing function $f(y)=2^{-y}$, the right Riemann sum is strictly below its integral. Hence

```math
\begin{aligned}
\sum_{j=0}^{52}2^{-j/53}
&=\sum_{j=1}^{53}2^{-j/53}+\frac12\\
&<53\int_0^1 2^{-y}\,dy+\frac12
=\frac{53}{2\log2}+\frac12.
\end{aligned}
```

The three remaining cuts, indexed by $-1,53,54$, each have weight below one. If $a_\chi$ is the left endpoint of cell $\chi$, this proves

```math
\mathscr S:=
\sum_{\chi}2^{-a_\chi/u}
<\frac{53}{2\log2}+\frac72.
```

The positive series for $2\operatorname{arctanh}(1/3)$ gives

```math
\log2>\frac23+\frac2{81}=\frac{56}{81}.
```

Thus

```math
\boxed{
\mathscr S<\frac{4685}{112}<\frac{1046}{25}<42.
}
```

No list of cutpoints or numerical orbit evaluation is needed.

An actual source in cell $\chi$ has

```math
w_t=2^{-h-q_t/u}\Lambda^{t/u-1}
<2^{-h-a_\chi/u}.
```

Accordingly, whenever the same source-count cap $N_h$ applies in every cell,

```math
\sum_{\chi}W(\text{sources in }\chi)
<\mathscr S\sum_h2^{-h}N_h.
```

This is a direct sum of actual source-weight bounds. It is not an additional independent resource or a probabilistic residue-density factor.

## 4. Exact capacities on the MAPLE18 carrier at the fixed lower root

FIR20's count, in the range used here, is

```math
N(L,Q)=
\sum_{j=\lceil(L-Q)/2\rceil}^{\lfloor(L+1)/2\rfloor}
\binom{\min(Q,L-2j+1)+j-1}{j-1}.
```

For MAPLE18's $r=34$, $\ell=33$, $Q=12$, the fixed-root threshold $H=h+66$ gives $L=38$ at $h=6$ and $L=39$ at $h=7$. The exact sums are

```math
\begin{aligned}
N(38,12)
&=\binom{25}{12}+\binom{23}{9}+\binom{22}{7}
+\binom{21}{5}+\binom{20}{3}+19\\
&=6{,}209{,}542,
\\[2mm]
N(39,12)
&=\binom{25}{12}+\binom{24}{10}+\binom{23}{8}
+\binom{22}{6}+\binom{21}{4}+190+1\\
&=7{,}732{,}659.
\end{aligned}
```

Stops occur by position 19 or 20, strictly before $\ell=33$. The count covers all total-excess-at-most-12 words on this face; restricting to MAPLE18's late-excess representatives can only reduce it.

Even the unweighted 56-cell sum gives

```math
M<
56\left(\frac{N(38,12)}{64}+\frac{N(39,12)}{128}\right)
=\frac{141{,}062{,}201}{16}
=8{,}816{,}387.5625<9{,}000{,}000.
```

The phase-weight refinement improves that upper bound to

```math
M<
42\left(\frac{N(38,12)}{64}+\frac{N(39,12)}{128}\right)
=\frac{423{,}186{,}603}{64}
<6.7\cdot10^6.
```

But the retained selected-mass share $\theta=7781/5440000$ and CEDAR's $W>6.365\cdot10^9$ imply $\theta W>9\cdot10^6$. Indeed the weaker comparison $W>6.3\cdot10^9$ already suffices.

Thus the complete declared carrier at this fixed root has insufficient actual capacity. This excludes more than one particular lexicographic assignment.

## 5. The carrier exclusion transports through all licensed root octaves

First use $H=h+67$ throughout the lower octave. In addition to $N(39,12)$,

```math
\begin{aligned}
N(40,12)
&=\binom{26}{12}+\binom{24}{9}+\binom{23}{7}
+\binom{22}{5}+\binom{21}{3}+20\\
&=11{,}238{,}045.
\end{aligned}
```

The weighted lower-octave capacity is therefore

```math
C_0:=
42\left(\frac{N(39,12)}{64}+\frac{N(40,12)}{128}\right)
=\frac{560{,}770{,}623}{64}
<9\cdot10^6.
```

For a fixed finite formal word family that reaches both thresholds, raising the modulus by one bit splits each represented residue class into at most two classes. The first-disagreement law identifies distinct saturation codes with distinct represented residues. Consequently

```math
N(L+j,12)\le2^jN(L,12)
```

for the present fixed-length family. This assertion requires guaranteed stopping; here the largest threshold is $L=43$, whose stopping index is at most 22, below $\ell=33$.

Avoid scaling the slightly shifted root $X_{\rm lo}$ as if it were $2^{71}$. Instead define only the scalar reference

```math
W_0:=\frac{3\delta\,2^{71}}{\Lambda}
=W(X_{\rm lo})-\frac{9\delta}{\Lambda}
>6.3\cdot10^9.
```

No admissible root or cycle is asserted at $2^{71}$. On each dyadic slice

```math
2^{71+j}\le x<2^{72+j},\qquad j=0,1,2,3,
```

intersected with the licensed root range, $H=h+67+j$ is valid and $W\ge2^jW_0$. Therefore the entire declared carrier has

```math
M<2^jC_0<2^j\cdot9\cdot10^6
<\theta W.
```

This excludes the whole support $r=34$, $\ell=33$, $Q\le12$, $h\in\{6,7\}$ throughout $X_{\rm lo}\le x<2^{75}$. It does not exclude other carrier faces.

## 6. Alternating height bounds at the unchanged all-root threshold

This section returns to the all-root $H=h+70$. It does not use the special lower-root threshold.

For $L\ge23$, $0\le Q\le7$, and $S=\lfloor(L+Q)/2\rfloor$, one has $S-Q\ge8$. MAPLE17's successive-tail ratio is at most

```math
\rho=\frac{Q(Q-1)}{S(S-Q+1)}
\le\frac{14}{45}.
```

For odd $L+Q=2S+1$, summing the tail gives

```math
N(L,Q)\le\frac{45}{31}\binom SQ.
```

For even $L+Q=2S$, the first two terms combine into $\binom SQ$. The next term, if present, has ratio

```math
\frac{\binom{S-2}{Q-3}}{\binom SQ}
=\frac{Q(Q-1)(Q-2)}{S(S-1)(S-Q+1)}
\le\frac19.
```

The maximum allowed comparison occurs at $Q=7$, $S=15$. Subsequent tail ratios are at most $\rho$, so

```math
N(L,Q)\le
\left(1+\frac{1/9}{1-14/45}\right)\binom SQ
=\frac{36}{31}\binom SQ.
```

For $Q=0,1,2$ the absent tails cause no exception.

Put $S_0=\lfloor(70-r+Q)/2\rfloor$ and $B_j=\binom{S_0+j}{Q}$. Since $S_0-Q\ge8$,

```math
B_{j+1}\le\frac{16}{9}B_j.
```

If $70-r+Q$ is even, the paired heights $2j,2j+1$ use the same $B_j$. Hence

```math
\sum_{h=0}^{9}2^{-h}N(70-r+h,Q)
<
\frac{1053}{310}\binom{S_0}{Q}
<
\frac{17}{5}\binom{S_0}{Q}.
```

Here $1053/310=(36/31+45/62)/(1-4/9)$.

If $70-r+Q$ is odd, heights $2j,2j+1$ use $B_j,B_{j+1}$. Thus

```math
\sum_{h=0}^{9}2^{-h}N(70-r+h,Q)
<
\frac{693}{155}\binom{S_0}{Q}
<
\frac{112}{25}\binom{S_0}{Q},
```

where $693/155=(45/31+(36/62)(16/9))/(1-4/9)$. All finite height strata remain included.

## 7. The actual heavy selected length is at most 63

Retain the same actual ARR10/ARR11 population, with

```math
W(\mathcal A_{\ell_*})>8{,}581{,}985,\qquad
2\ell_*+5Q\le3r+29,\qquad r\le47.
```

If $\ell_*\ge64$, then

```math
33\le r\le47,\qquad
Q\le Q_r:=\left\lfloor\frac{3r-99}{5}\right\rfloor.
```

For $r=33,\ldots,46$, $Q_r\le7$ and the preceding alternating bounds apply. The closed base-binomial sums, split by the parity of $70-r+Q_r$, are

```math
\begin{aligned}
\text{odd: }&
1+17+136+680+1820+4368+8008+6435
=21{,}465,\\
\text{even: }&
1+18+680+2380+8008+11440
=22{,}527.
\end{aligned}
```

The respective renewal indices are $\{33,36,37,38,41,42,43,46\}$ and $\{34,35,39,40,44,45\}$. These groupings evaluate the cone-induced binomial bounds, not a word or trajectory list.

The remaining case is $r=47$, $Q_r=8$, with $L=23+h$. Direct two-parity expansions of the same symbolic sum give:

| $h$ | $N(23+h,8)$ |
| ---: | ---: |
| 0 | 10,220 |
| 1 | 15,170 |
| 2 | 18,955 |
| 3 | 27,690 |
| 4 | 33,775 |
| 5 | 48,595 |
| 6 | 58,060 |
| 7 | 82,345 |
| 8 | 96,647 |
| 9 | 135,234 |

For odd $L+8=2S+1$, these are $\binom S8+\binom{S-1}6+\binom{S-2}4+\binom{S-3}2+1$. For even $L+8=2S$, they are $\binom S8+\binom{S-2}5+\binom{S-3}3+(S-4)$. These formulas independently verify every table entry.

Their height-weighted sum is

```math
\sum_{h=0}^{9}2^{-h}N(23+h,8)
=\frac{16{,}295{,}268}{512}
=31{,}826.6953125<32{,}000.
```

All stops occur strictly before the positive-run end: $L\le46$ gives a stopping index at most 23, whereas $\ell_*\ge64$.

Combining the source-weighted mechanical-cell sum with the two parity groups and the exceptional case gives

```math
\begin{aligned}
W(\mathcal A_{\ell_*})
&<
\frac{1046}{25}
\left[
\frac{112}{25}\,21{,}465
+\frac{17}{5}\,22{,}527
+32{,}000
\right]\\
&=\frac{1046}{25}\cdot204{,}755\\
&=8{,}566{,}949.2
<8{,}581{,}985.
\end{aligned}
```

Contradiction. Therefore

```math
\boxed{\ell_*\le63.}
```

This is an all-root result for the same selected population. It preserves the full positive alphabet, all heights and cells, all sixteen heads, and the complete licensed root range.

## 8. Prior and information boundaries

MAPLE16's $G\le2$ residual and fixed-rung statements remain conditional statements about actual pairs. No residual face is forced here, and no independently selected peer packet is identified with the MAPLE population. Its old FC1 feasibility claim was for a weaker model; MAPLE17 already added a constraint that removed that control.

MAPLE17's saturated quotient and selected-length bound remain valid prior results. The present refinement changes the root-dependent modulus, keeps the phase part of each source weight, and sharpens the all-height sum. It does not claim new ownership of FIR's quotient.

MAPLE18 explicitly omitted integer source representatives in precise common-root corridors. Its FC2/FC3 controls remain correctly scoped feasible points of their declared older relaxation. They fail the additional root-sensitive capacities proved here. The face exclusion must not be described as a construction error in the older model or as an exclusion of every face of the stronger model.

No new OE or renewal-slack budget is added. The contradictions use actual integer source capacity and canonical source weights. A saturated code is state-locating at the conditioned interval scale; no proper nonreconstructive decoder claim is made.

The canonical root is not assumed to be a minimum. The refined counts inspect prefixes strictly inside their first positive runs, before any terminal root seam. All inherited head and root-range guards remain.

The selected-length conclusion bounds $\ell_*$ of the compulsory heavy population, not every positive run of a cycle. The carrier exclusion is confined to the displayed $(r,\ell,Q,h)$ values. Other aggregate faces, globally compatible incoming genealogies, common height fields, interleaved pair incidence, integer closure, and the genuine FR02 row remain unresolved. **No row exclusion is claimed.**

## 9. Final draft comparison

The complete local `2026-10-06-fr02-MAPLE02-19-work.md` and `root-capacity-derivation.md` were read after the independent calculations above. Both agree with this receipt. The main draft's alternative normalization proof, using $W(X_{\rm lo})>1.01\cdot6.3\cdot10^9$ and $X_{\rm lo}<1.01\cdot2^{71}$, validly yields the same scalar-reference bound $W(2^{71})>6.3\cdot10^9$.

The derivation explicitly realizes each code in the unchanged 33-edge formal language by putting any remaining allowed excess into its terminal saturation entry. All relevant thresholds stop by position 22, so the dyadic refinement proof keeps one language throughout. This closes the main draft's exact-code interpretation without asserting local height or integer-corridor realizability for every formal code.

The final draft comparison found no material mathematical correction needed. Only this owned independent receipt was written; the main proof, construction file, claims, board, and remote repository were not edited by this reviewer.
