# Integer-Supply Attrition Survey

Status: frozen historical cross-program empirical synthesis; no new theorem
or pooled statistic  
Date: 2026-07-27

Archived 2026-07-28 after Direction 05 absorbed the governing
pre-operator-wall interpretation and reporting boundary.

This survey makes precise a recurring repository observation: proposed
integer-supply restrictions usually leave very few candidates, no candidates,
or candidates separated from exact return by a substantial margin. The
underlying probes use different populations and are not pooled. “Empty” below
always means empty on the stated finite domain.

## 1. Reporting Coordinates

For exact predicates $P_1,\ldots,P_k$, define the nested finite filtration

```math
\Omega_0=\Omega,
\qquad
\Omega_i=\{x\in\Omega_{i-1}:P_i(x)\}.
```

record

```math
N_i=|\Omega_i|,
\qquad
s_i=\frac{N_i}{N_{i-1}},
\qquad
S_i=\frac{N_i}{N_0}.
```

For a sparse or empty gate, declare an exact nonnegative defect
$d_i:\Omega_{i-1}\to\mathbb R_{\ge0}$ satisfying

```math
P_i(x)\iff d_i(x)=0.
```

Then record the nearest-miss margin

```math
\delta_i=\min_{x\in\Omega_{i-1}}d_i(x).
```

in the natural exact or logarithmic coordinate. A useful scarcity claim must
state the starting population, whether the filters are genuinely nested, the
row/cap scaling variable, arithmetic model, and finite boundary. Counts from
different rows, samples, or incompatible roots are not combined into one
survival probability.

## 2. Reviewed Attrition Profile

| Program / result | Starting population | Restricted outcome | Margin or rate information | Evidence boundary |
|---|---:|---:|---|---|
| ER1 fixed-row $\rho\bmod D$ | Exact anchors plus 136 high-sample and 230 long-range rows | No reproducible special attraction or avoidance of residue zero | When $\binom nu/D\ll1$, the random-residue null itself predicts that most rows have no zero hit | Exact finite anchors and finite samples; no zero-fiber theorem |
| ER6-A matched integer windows | 15 nonempty historical near-critical rows | Supply rate fits $\log S_{\mathrm{match}}=2.999-0.03530n$ | Fitted half-life `19.6` rows; rate is numerically explained by the fixed-row large-deviation event | Legacy heterogeneous grid; overlapping windows mean the rate is not a probability |
| Historical active-interval progression gate | `1,452` nonempty row-$(89,56)$ intervals and `3,448` nonempty row-$(145,91)$ intervals | `0` legal progression hits on both fronts | Row-89 nearest interval miss: `16.560` bits; earlier low-prefix nearest misses: about `66.8`, `122.7`, `208.9` bits on rows $(89,56),(145,91),(233,147)$ | Exact/probe panels in the selector ledger; not an all-row theorem or a homogeneous canonical census |
| ER6-E candidate-scale gap | `23,295` and `3,765` accepted integer windows from a `250,000`-start panel | No exact scale match is reported | Median gaps `33.9` and `38.2` bits; top-1% closure-load conditioning reduces them only to `16.0` and `14.2` bits | Sampled rows $(317,184)$ and $(317,190)$ only |
| ER8 singleton Knight gate | `39,826` coprime rows and `11,501,261` legal singleton phases through $n\le1000$ | `0` congruence hits | Exact zero count; singleton closure is proved separately by CRF-R45 and the finite-front theorem | Exhaustive stated domain only |
| ER10 exact low-entry/shadow supply | Exhaustive $1\le x<2^B$ on the six declared row/cap panels | Accepted counts `3065, 191, 4, 13, 62, 189` | Near-AB-well counts can be zero or sparse, but vary strongly with cap | Exact cap populations; panels are not one monotone filtration |
| WU-E3 forced late-depth completion | One deterministic WU-R14 word on each of `26` positive-$D$ catalog rows with $505\le n\le10^6$ | `0/26` words have the required odd count | Odd-count deficits `146` through `29399`; all return defects are negative; address continuation at five caps has maximum `8` | Exact declared catalog panel; no rows above $10^6$ or missing row families |
| RT-E1 interval-transfer hull | All `5,874` records in the CBR-E2 structural population, including `22` negative-base-gap records | Every negative-base-gap record is excluded at radius at most six | Radius counts are `17, 2, 2, 1` at radii `1, 2, 4, 6`; the two hardest certified lower gaps are `0.0688118534...` and `0.2356300100...` | Exhaustive only on the declared structural population; no row-uniform radius |
| CTF-E1 cap-tower census | `1,552,622` legal bridges and `5,347,050` proper-cap tests on ten complete small-row languages | No proper cap zero and no full cap zero | The full-zero antecedent of CTF-C1 is unpopulated | Exhaustive only on the ten declared rows; neither proves nor refutes CTF-C1 |
| CTF-E2--CTF-E3 positive first return | Separate exact bounded graphs through state `2,000,000`; CTF-E3 uses `1,080,226` distinct freely mixable full-arc types | No directed cycle in either bounded graph | CTF-E3 remains empty after relaxing rowwise and bridgewise assembly | Finite state bound and ten-row arc catalog; paths may leave and re-enter the box |
| CTF-E4 low-rank full arcs | Every full-arc type in the CTF-E3 catalog and all `576` ordered multiplier-group pairs | No state-unbounded rank-one or rank-two positive circuit | Removes the state cutoff for ranks one and two | Finite ten-row arc language; no claim for rank at least three |

### Selector-phase v4 funnel detail

The SP-ER2 promotion restores the early selector-phase funnel that was
previously scattered across lemma ledgers:

```math
\text{cap starts}
\to
\text{exact low entry}
\to
\text{floor gate}
\to
\text{centered hard band}
\to
\text{singleton/active interval}
\to
\text{exact hit}.
```

On rows $(89,56),(145,91),(233,147)$, `22,020,093` exact cap starts yield
`15,148` low-entry matches, `12,966` floor passes, and zero centered-gate
passes. Reversing the search direction produces `730` formal-hard H2 words
but zero singleton low-prefix hits. Active-interval fronts then produce
`4,900` nonempty intervals and zero progression hits. The nearest-miss scale
shrinks from `66.794`--`208.92` bits at the raw singleton window to `16.560`
bits at the row-89 active interval, showing why survivor counts and margins
must be recorded together.

The same historical round also contains counterweights: adversarial generation
does reach formal-hard candidates at rows 1024 and 4096, and short-suffix
controls recover low-window hits. The precise empirical claim is repeated
attrition under joint theorem-like filters, not special avoidance by every
individual coordinate.

The historical $H_p$ notation was overloaded. In this survey, the old
“$H_p$ candidate” search means the current harmful-middle/active-interval
progression gate, not the current canonical height or anchor symbols.

## 3. Nonempty Counterweights

The evidence does not support a blanket statement that integer supply is
uniformly empty.

- ER6-B/C finds large selected integer-cylinder lifts and same-cylinder
  low-loss ratios. Conditional integer supply can be strongly enriched even
  while the unconditional row event is scarce.
- ER5 finds `17` positive-cycle $q_0=1$ rotations among `8,032` primitive
  generalized $3x+q$ rotations through $n=12$. Exact fibers can be rare but
  nonempty.
- ER1 is consistent with an undifferentiated random-residue null. Scarcity of
  zero hits may come from low residue load rather than a special avoidance law.
- ER7 leaves five clumped catalog rows above the fixed $2^{71}$ basin. A
  finite verified basin does not scale into a terminal exclusion.

These counterweights locate the empirical wall more narrowly: scarcity is
most pronounced after a structural compression is intersected with exact
integer return, residue progression, row weight, or entry scale. Neither raw
cylinder occurrence nor aggregate residue statistics alone show the same
universal collapse.

## 4. Current Empirical Picture

The reviewed data support four bounded statements.

1. **Supply thins rapidly.** Some raw integer-window rates decay roughly
   exponentially with row length, although the observed first-order rate can
   be explained by the fixed-row parity event itself.
2. **Conditioning can enrich survivors.** Selected cylinders have large
   integer lifts and low-loss bias, so scarcity is not uniform across local
   languages.
3. **Joint exact gates are much harsher.** Progression, singleton Knight,
   forced row-weight, and entry-scale intersections repeatedly have zero
   survivors on large declared finite populations.
4. **Margins matter.** Some failures are far from admissibility (tens of bits
   or thousands of odd steps); others have much smaller nearest misses. Empty
   finite panels without a stable normalized margin do not yet imply a
   scalable theorem.

This is empirical evidence for a severe integer-supply wall, not proof that a
single universal wall coordinate exists.

## 5. Pre-Operator Wall Caution

The strategy-level phrase **pre-operator wall** refers to the local condition

```math
|\Omega_{i-1}|>0,
\qquad
|\Omega_i|=0,
```

when $\Omega_i$ is the intended antecedent of a downstream implication. It is
not the selected-root normalized closure error $\mathfrak e_0(L)$. The
wall-assessment alias $W(L)=r(L)-h(L)=\mathfrak e_0(L)$ is a theorem-local
reformulation and does not define a new invariant or canonical symbol.

The logical consequence

```math
\Omega_i=\varnothing
\quad\Longrightarrow\quad
(\forall x\in\Omega_i)\,Q(x)
\text{ is vacuous}
```

prevents an empty antecedent from being counted as support for the downstream
mechanism. A finite pre-operator wall may instead motivate the upstream
theorem

```math
(\forall x\in\Omega_{i-1})\,\neg P_i(x).
```

It excludes hypothetical admissible objects only after a proved coverage map
places them in $\Omega_{i-1}$ and a proved necessity statement forces them to
satisfy $P_i$.

Accordingly, **severity** means joint attrition, normalized defect margin,
stability under declared relaxations, and scale stability. It does not mean
that every individual coordinate is scarce, that one universal wall
coordinate exists, or that the downstream conjecture has been tested.
[`IA Directions 05`](../../integer-admissibility/directions/ia-directions-05.md)
gives the governing
strategy interpretation.

## 6. Minimum Schema For Future Probes

Every future integer-supply probe should emit one attrition table with:

1. exact definition and size of $\Omega_0$;
2. ordered filter names and survivor counts $N_i$;
3. conditional and cumulative rates $s_i,S_i$ where meaningful;
4. exact defect predicate, nearest-miss witness, and normalized margin at each
   empty or sparse stage;
5. row, cap, root, arithmetic model, seed, and stopping boundary;
6. a flag distinguishing exhaustive, deterministic-catalog, sampled, and
   selected-top-$k$ populations;
7. raw artifact and reproduction-command links.

This schema allows future work to ask whether scarcity is stable under scale,
which filter supplies the actual loss, and whether a zero-survivor result has
a growing deterministic margin.

## 7. Sources

- [`empirical-result-index.md`](../../empirical-result-index.md) — ER1,
  ER5--ER6, ER8, ER10, and ER11/WU-E3.
- [`wall-unification-emp-results.md`](../../integer-admissibility/wall-unification/wall-unification-emp-results.md)
  — corrected forced-completion and address panel.
- [`resonant-transfer-emp-results.md`](../../integer-admissibility/resonant-transfer/resonant-transfer-emp-results.md)
  — finite interval-hull and lifted-cylinder panels.
- [`cap-tower-first-return-emp-results.md`](../../integer-admissibility/cap-tower-first-return/cap-tower-first-return-emp-results.md)
  — complete small-row cap towers and bounded or low-rank first-return graphs.
- [`selector-phase-emp-results.md`](../../integer-admissibility/selector-phase/selector-phase-emp-results.md)
  — SP-ER1--SP-ER2 canonical finite panels and provenance.
- [`lemma5-crux-ledger.md`](../../integer-admissibility/selector-phase/lemma5-work/lemma5-crux-ledger.md)
  — historical active-interval counts and nearest misses.
- [`d3-bridge-harmful-middle.md`](../../integer-admissibility/abc/layer2/d1-d3-work/d3-bridge-harmful-middle.md)
  — historical $H_p$/harmful-middle pivot and row-1024 regression boundary.
- [`integer-tree-cylinder-program.md`](./integer-tree-cylinder-program.md)
  — legacy cylinder-supply provenance.
