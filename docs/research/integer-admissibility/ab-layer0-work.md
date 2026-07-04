# AB Layer 0 — Off-Critical Row Exclusion

Date: 2026-06-29  
Status: preliminary algebraic work / hypothesis sharpening

Related notes:

- [`ab-sturmian-layer-direction.md`](./ab-sturmian-layer-direction.md)
- [`carry-lemma-f-explore.md`](./carry-lemma-f-explore.md)
- [`abc-program-directions.md`](./abc-program-directions.md)
- Result index: `theory-result-index.md` — source ledger for imported AB minimax, finite basin / Barina verification, and Lemma M results.
- Canonical cycle-bound proof: [`cycle-length-bound-standalone.md`](../cycle-length-bound-standalone.md) — source for the Direct AB Envelope, AB minimax, Lemma M, and Barina basin threshold used to discharge the Layer 0 theorem target.

Working vocabulary:

```text
Layer 0 = off-critical row exclusion by Archimedean / AB floor loss.
Layer 1 = AB/Sturmian support and factor language.
Layer 2 = phase atlas and forced corridor analysis.
Layer 3 = terminal Lemma F boundary repulsion.
Layer 4 = ABC / S-adic target-avoidance conceptual model.
```

The goal of Layer 0 is to exclude rows `(n,u)` whose odd-count density is sufficiently far from the critical cancellation line, using no 2-adic selector/carry machinery.

The preferred proof should use only:

```text
1. real/Archimedean affine dynamics;
2. the AB/Sturmian minimax structure;
3. finite-front or basin verification already available elsewhere.
```

No terminal carry, no selector residue, no Lemma F.

---

## 1. Critical scale

Let

```math
\alpha=\log_3 2=\frac{\log 2}{\log 3}.
```

For positive-denominator rows,

```math
D=2^n-3^u>0
```

is equivalent to

```math
\frac{u}{n}<\alpha.
```

The critical band is the region where `2^n` and `3^u` nearly cancel. A more useful distance from criticality is

```math
\varepsilon(n,u)=n-u\log_2 3.
```

Then

```math
\frac{3^u}{2^n}=2^{-\varepsilon(n,u)}.
```

Thus:

```text
near critical:
  epsilon is small;
  D = 2^n - 3^u is small relative to 2^n;
  AB floor scale may be large;
  delicate integer admissibility becomes relevant.

off critical:
  epsilon is larger;
  D is a large fraction of 2^n;
  the AB floor scale should collapse;
  the row should enter an already verified basin before 2-adic carry analysis is needed.
```

This note asks whether that off-critical collapse can be proved directly.

---

## 2. Broad Layer 0 hypothesis

### Hypothesis L0 — Off-critical Archimedean basin entry

There exists a sublinear threshold `E_basin(n)=o(n)`, perhaps `O(log n)` or even `O(1)`, such that if

```math
\varepsilon(n,u)=n-u\log_2 3\ge E_{\mathrm{basin}}(n),
```

then the AB minimax row already falls into the verified basin/barrier zone. Consequently every row with that `(n,u)` is excluded by Archimedean minimax routing plus finite-front/basin verification, without selector or 2-adic carry analysis.

Equivalent row-offset form:

```math
u_{\max}(n)=\lfloor n\log_3 2\rfloor.
```

If

```math
u_{\max}(n)-u\ge K(n),
```

for some sublinear `K(n)`, then the row is excluded by Layer 0.

Possible strengths:

```text
weak useful:   K(n)=o(n)
good:          K(n)=O(log n)
very good:     K(n)=O(1)
excellent:     only finitely many offsets below u_max remain hard
```

This would reduce the cycle-exclusion problem to a thin near-critical strip.

---

## 3. Narrower hypotheses

### Hypothesis L0A — AB floor collapse

Let `m_A(n,u)` denote the AB/Sturmian minimax floor scale for row `(n,u)`. There is an explicit upper bound depending only on the Archimedean drift:

```math
m_A(n,u)
\le
C\,\frac{n-u}{\varepsilon(n,u)}
\le
C\,\frac{n}{\varepsilon(n,u)}.
```

This is the current primary algebraic target.

If the verified basin excludes all rows with

```math
m_A(n,u)\le B_{\mathrm{basin}}(n),
```

then L0A implies exclusion whenever

```math
\varepsilon(n,u)
\ge
\frac{C n}{B_{\mathrm{basin}}(n)}.
```

This gives a direct bridge:

```text
Archimedean drift away from criticality
  -> AB floor upper bound
  -> verified basin entry
  -> row exclusion.
```

### Hypothesis L0B — non-AB profile loss

For non-AB or unstable words `w`, one might try to prove a quantitative centered loss from the AB profile:

```math
G_A^-(w)\ge L(n,\varepsilon).
```

This is probably not the first target. It may drag the project back into the complexity of arbitrary word comparison and, eventually, integer/carry constraints.

Layer 0 should first ask the easier question:

```text
Does the best possible AB/Sturmian profile already fall into the basin off critical?
```

If yes, non-AB words do not matter for those rows.

### Hypothesis L0C — active-window disappearance

A separate target is that, sufficiently off critical, harmful active windows disappear or acquire positive Archimedean margin:

```math
T_{\mathrm{act}}(n,u)=\varnothing
```

or all active phases are harmless.

This may be true and useful, but proving absence of active windows may require deeper AB/Sturmian factor control. Treat L0C as a secondary consequence or companion to L0A, not the first algebraic target.

---

## 4. Current primary algebraic target: Loss A

The immediate work should focus on L0A.

Target theorem:

```math
\boxed{
  m_A(n,u)
  \le
  C\,\frac{n-u}{n-u\log_2 3}
}
```

or in the simpler form

```math
\boxed{
  m_A(n,u)
  \le
  C\,\frac{n}{\varepsilon(n,u)}
}.
```

This would be a pure Archimedean/Sturmian floor-collapse theorem.

It should use no 2-adic carry.

### 4.1 Updated theorem target after first shape scan

A first shape scan strongly supports the Layer 0 target.

For AB-supported positive-D rows, define

```math
Q(n,u)=m_A(n,u)\frac{\varepsilon(n,u)}{n-u}.
```

The bound

```math
m_A(n,u)\le C\frac{n-u}{\varepsilon(n,u)}
```

is equivalent to

```math
Q(n,u)\le C.
```

The first scans reported:

```text
n <= 200 AB-supported rows:    Q_max = 0.614995162814...
n = 1024 AB-supported rows:    Q_max = 0.614995162814...
```

The same extremal value occurs on the primitive class `(8,5)` and its exact repeated rays, for example `(16,10)`, `(24,15)`, and `(1024,640)`. In this class,

```math
m_A=\frac{319}{13},
\qquad
Q=0.614995162814\dots
```

This suggests replacing the broad informal target by a sharper two-part theorem target.

#### Theorem target L0A.1 — Primitive AB floor constant

There exists an absolute constant `C_0` such that for every primitive AB-supported positive-D row `(n,u)`,

```math
Q(n,u)=m_A(n,u)\frac{\varepsilon(n,u)}{n-u}\le C_0.
```

Empirically, the sharp constant in the first scan is at most

```math
C_0\approx0.615,
```

with the visible maximizer `(8,5)`.

For theorem-facing work, it is enough to prove a comfortable explicit constant, for example

```math
C_0=1
```

or any other absolute constant independent of `(n,u)`.

#### Theorem target L0A.2 — Ray renormalization

If `(kn,ku)` is represented by the exact `k`-fold repetition of the primitive AB word for `(n,u)`, then

```math
m_A(kn,ku)=m_A(n,u),
```

and hence

```math
Q(kn,ku)=Q(n,u).
```

This explains high-row extremals that are merely repetitions of small primitive classes.

Together, L0A.1 and L0A.2 would prove the desired Layer 0 floor-collapse bound for all AB-supported rows generated by primitive classes and their exact rays.

The current proof task therefore splits into:

```text
1. prove the primitive constant bound;
2. prove exact ray renormalization;
3. separately route rows outside the AB-supported strip, where u < n-u, through the easier outer regime.
```

---

## 5. Algebraic route for L0A

Use the normalized affine profile

```math
X_{t+1}=\frac{(1+2w_t)X_t+w_t}{2},
```

so

```math
X_{t+1}=X_t/2
\quad\text{if }w_t=0,
```

and

```math
X_{t+1}=(3X_t+1)/2
\quad\text{if }w_t=1.
```

Over one period,

```math
\lambda=\frac{3^u}{2^n}=2^{-\varepsilon(n,u)}<1.
```

The AB minimax floor is

```math
m_A=\min_t X_A(t).
```

### 5.1 Zero-to-zero block map

Look at values immediately after zeros. Suppose between consecutive zeros there are `r` ones. Then the block map is exact:

```math
F_r(x)
=
\frac12\left((3/2)^r(x+1)-1\right)
=
\mu_r x+c_r,
```

where

```math
\mu_r=\frac{3^r}{2^{r+1}},
\qquad
c_r=\frac{3^r-2^r}{2^{r+1}}.
```

Examples:

```math
r=0:\quad \mu_0=\frac12,\quad c_0=0.
```

```math
r=1:\quad \mu_1=\frac34,\quad c_1=\frac14.
```

```math
r=2:\quad \mu_2=\frac98,\quad c_2=\frac58.
```

Let

```math
z=n-u
```

be the number of zeros. The zero-to-zero AB run sequence is

```math
r_0,r_1,\dots,r_{z-1},
\qquad
\sum_{k=0}^{z-1}r_k=u.
```

The full-period multiplier is

```math
\prod_{k=0}^{z-1}\mu_{r_k}
=
\frac{3^u}{2^n}
=
2^{-\varepsilon}.
```

### 5.2 Sturmian interval product bound

For the AB/Sturmian run sequence, balancedness should give, for every interval of `h` consecutive zero-blocks,

```math
\left|
\sum_{k=i}^{i+h-1}r_k
-
 h\frac{u}{z}
\right|
\le C_{\mathrm{bal}}.
```

Then

```math
\prod_{k=i}^{i+h-1}\mu_{r_k}
=
\frac{3^{\sum r_k}}{2^{h+\sum r_k}}
\le
C_0\,2^{-h\varepsilon/z}.
```

This is the main Layer 1 input needed for Layer 0.

### 5.3 Fixed orbit series bound

The zero-block recurrence is

```math
x_{k+1}=\mu_k x_k+c_k.
```

For the periodic attracting orbit, unwind backward:

```math
x_i
=
\sum_{h\ge1}
 c_{i-h}
 \prod_{s=1}^{h-1}\mu_{i-s}.
```

If the relevant AB run lengths have uniformly bounded `c_r`, or if `c_r` is controlled by the same balanced product estimate, then

```math
x_i
\le
C_1\sum_{h\ge0}2^{-h\varepsilon/z}
=
\frac{C_1}{1-2^{-\varepsilon/z}}.
```

For small `epsilon/z`,

```math
1-2^{-\varepsilon/z}\asymp \varepsilon/z.
```

Therefore

```math
x_i\le C\frac{z}{\varepsilon}.
```

Since

```math
m_A\le x_i,
```

we obtain the target bound

```math
m_A(n,u)\le C\frac{n-u}{\varepsilon(n,u)}.
```

### 5.4 Primitive/ray proof route

The first scan suggests an additional simplification: the Layer 0 proof should be organized over primitive AB classes, not raw rows.

Call `(n,u)` primitive if `gcd(n,u)=1`, or more precisely if the AB word is not an exact repetition of a shorter AB word. These notions should be checked against the implementation convention, but the proof-facing object is the primitive word class.

For a repeated row `(kn,ku)`, if the AB word is the exact `k`-fold repetition of the primitive AB word, then the normalized affine periodic orbit repeats exactly. Therefore the minimum floor scale is unchanged:

```math
m_A(kn,ku)=m_A(n,u).
```

Meanwhile,

```math
\varepsilon(kn,ku)=k\varepsilon(n,u),
\qquad
(kn-ku)=k(n-u).
```

Hence

```math
Q(kn,ku)
=
m_A(kn,ku)\frac{\varepsilon(kn,ku)}{kn-ku}
=
m_A(n,u)\frac{k\varepsilon(n,u)}{k(n-u)}
=
Q(n,u).
```

So repeated high-row examples do not create new Layer 0 difficulty. They are renormalized copies of primitive classes.

This suggests a theorem-facing reduction:

```text
All AB-supported rows reduce to primitive AB classes plus exact ray renormalization.
```

The remaining algebraic challenge is to prove a uniform bound for primitive classes.

A plausible route is to combine:

```text
1. zero-to-zero block recurrence;
2. balanced run-length interval product bounds;
3. primitive-word non-periodicity;
4. a worst-case finite or symbolic Sturmian extremal argument.
```

The visible top primitive classes from the first scan are:

```text
(8,5):    Q = 0.614995162814...
(27,17):  Q = 0.600954...
(46,29):  Q = 0.598509...
(65,41):  Q = 0.597512...
(149,94): Q = 0.595018...
```

This pattern suggests that near-critical primitive classes may approach a limiting envelope below the `(8,5)` extremal, rather than producing unbounded `Q`.

---

## 6. What this would prove

Assume L0A.1/L0A.2 and a verified basin threshold `B_basin(n)`.

If

```math
C\frac{n-u}{\varepsilon(n,u)}
\le
B_{\mathrm{basin}}(n),
```

then the AB minimax profile is already in the verified basin. Since AB is the best Archimedean/minimax candidate in the row, the row is excluded without selector or 2-adic carry analysis.

Thus all possible cycles must lie in the residual strip

```math
\varepsilon(n,u)
<
C\frac{n-u}{B_{\mathrm{basin}}(n)}.
```

This would be a genuine off-critical reduction.

---

## 7. Potential regimes

### Easy outer regime

If

```math
\frac{u}{n}\le\frac12,
```

then average run length between zeros satisfies

```math
\frac{u}{n-u}\le1.
```

Runs are mostly `0` and `1`. Since

```math
\mu_0=1/2,
\qquad
\mu_1=3/4,
```

both are contractive. In this regime, `m_A` may be uniformly bounded, not merely `O(n/epsilon)`.

This should be checked first as a sanity case.

### Main off-critical regime

For

```math
1/2<\frac{u}{n}<\log_3 2,
```

balanced runs are mostly `1` and `2`. Here

```math
\mu_1=3/4<1,
\qquad
\mu_2=9/8>1.
```

The difficulty is controlling expanding `r=2` blocks. The AB/Sturmian balance should prevent expanding intervals from persisting without enough contraction elsewhere.

This is the main algebraic content of L0A.

### Near-critical strip

When `epsilon` is small, the bound

```math
m_A\lesssim n/\epsilon
```

becomes weak. This is expected. Near criticality is where phase/corridor and terminal Lemma F machinery are needed.

---

## 8. How to falsify quickly in a small-row regime

Before building broad reports, test the algebraic shape in small rows.

For each positive-D row `(n,u)`, compute exactly or with high precision:

```text
m_A(n,u)
epsilon(n,u)
z = n-u
Q(n,u) = m_A(n,u) * epsilon(n,u) / z
```

If L0A is true with absolute constant `C`, then

```math
Q(n,u)\le C
```

outside finite front and within the intended AB regime.

Small-row falsification test:

```text
Search for rows where Q(n,u) grows with n.
Group by u/n regime and by u_max(n)-u.
```

Possible outcomes:

```text
1. Q stays bounded:
   L0A is plausible.

2. Q grows slowly, e.g. log n:
   modify target to m_A <= C (n-u) log n / epsilon.

3. Q grows in specific continued-fraction classes:
   Layer 1 needs Ostrowski refinements.

4. Q blows up near epsilon small only:
   acceptable; Layer 0 is only off-critical.

5. Q blows up far off critical:
   the zero-block product argument is missing a forcing-term issue.
```

A very small test range is enough to falsify the naive bound shape:

```text
n <= 200
all positive-D u
AB word only
exact rational profile preferred
```

The first scan has now passed this shape check in the AB-supported domain: `Q` remained bounded by approximately `0.615` through `n<=200`, and the same maximum reappeared at `n=1024` as an exact repeated ray of `(8,5)`. The next falsification step is not a broad scan but an algebraic stress test of the primitive/ray split: verify exact ray invariance, identify primitive classes, and search specifically for primitive classes whose `Q` grows with denominator.

---

## 8.1 First empirical result and revised theorem posture

The first Layer 0 result is stronger than a generic trend check.

Summary:

```text
AB-supported rows, n <= 200: Q_max = 0.614995162814...
AB-supported rows, n = 1024: Q_max = 0.614995162814...
visible maximizer: repeated ray of primitive class (8,5)
```

The probe also split the row domain honestly:

```text
n <= 200 positive-D rows total: 12581
AB-supported rows:              2681
outside AB strip u < n-u:        9900
```

At `n=1024`:

```text
positive-D rows total: 646
AB-supported rows:     135
outside AB strip:      511
```

Thus Layer 0 has two subproblems:

```text
1. AB-supported strip:
   prove the primitive constant bound and ray renormalization.

2. Easy outer strip u < n-u:
   prove separate uniform contraction / basin entry, likely easier because zero-to-zero blocks are mostly contractive.
```

Current theorem posture:

> We should now try to prove an actual Layer 0 theorem for the AB-supported strip. The working target is not merely that `Q` is bounded in data, but that primitive AB-supported positive-D rows satisfy an absolute `Q` bound, and all repeated rays preserve `Q` exactly.

If successful, this gives the first real off-critical exclusion region after comparison with the verified basin threshold.

---

## 9. Current working conclusion

Layer 0 should begin with a direct algebraic attempt at AB floor collapse.

The best first theorem target is now the primitive/ray form:

```math
Q(n,u)=m_A(n,u)\frac{n-u\log_2 3}{n-u}\le C_0
```

for primitive AB-supported positive-D rows, together with exact ray invariance

```math
Q(kn,ku)=Q(n,u)
```

for repeated AB words. Equivalently,

```math
m_A(n,u)
\le
C_0\frac{n-u}{n-u\log_2 3}.
```

This target is attractive because it is:

```text
purely Archimedean/Sturmian,
independent of 2-adic carry,
falsifiable in small rows,
and directly useful for excluding off-critical rows via verified basin entry.
```

Loss B should remain secondary for now. Loss C may follow later, but proving active-window absence directly is likely harder than proving AB floor collapse.

---

## 10. Imported verified results

The following results are now treated as verified inputs for Layer 0. They should be cited through `theory-result-index.md` rather than reproved here.

### Imported Result I — AB Minimax

For a fixed row `(n,u)` in the AB-supported regime, the AB/Sturmian word gives the Archimedean minimax profile among row words in scope. Therefore, for Layer 0 purposes, it is enough to upper-bound the AB minimax floor `m_A(n,u)`: if the AB floor is already below the verified basin/barrier threshold, then no less favorable word in that row can avoid the Archimedean basin route.

Layer 0 use:

```text
bound m_A(n,u)
  -> bound best possible row floor
  -> route whole row by Archimedean minimax exclusion.
```

### Imported Result II — finite basin / Barina verification

There is an already verified basin/barrier zone, including finite-front verification, such that rows whose minimax floor falls below the relevant basin threshold are excluded.

Layer 0 use:

```text
m_A(n,u) <= B_basin(n)
  -> row enters verified basin/barrier zone
  -> no cycle in that row.
```

The exact form of `B_basin(n)` should be imported from the verified basin ledger when converting this note into a theorem-facing proof.

### Imported Result III — Lemma M / monotonic AB envelope input

Lemma M and the direct AB envelope results are available as supporting monotonicity/envelope facts. They are not currently the main engine for L0A, but they can be used to compare off-critical rows to top-row AB envelopes or to simplify row-ordering arguments.

Layer 0 use:

```text
optional support for row monotonicity / envelope comparison;
not needed for the core zero-block proof unless a comparison step is introduced.
```

---

## 11. Theorem-facing Layer 0 statement

The current theorem target should be stated in two levels: a pure AB floor-collapse theorem and a basin-entry corollary.

### Theorem L0A — AB-supported Archimedean floor collapse

Let `(n,u)` be an AB-supported positive-denominator row. Set

```math
z=n-u,
\qquad
\varepsilon(n,u)=n-u\log_2 3>0.
```

Assume the AB zero-to-zero run sequence is balanced in the sense that for every interval of `h` consecutive zero-blocks,

```math
\left|
\sum_{k=i}^{i+h-1}r_k
-
h\frac{u}{z}
\right|
\le C_{\mathrm{bal}}.
```

Then there is an absolute constant `C_A`, depending only on the balance constant and the AB-supported run-length regime, such that

```math
m_A(n,u)
\le
C_A\frac{z}{\varepsilon(n,u)}
=
C_A\frac{n-u}{n-u\log_2 3}.
```

Equivalently,

```math
Q(n,u)
=
m_A(n,u)\frac{\varepsilon(n,u)}{n-u}
\le C_A.
```

The empirical first scan suggests a much smaller sharp constant, with visible value

```math
Q_{\max}\approx0.614995162814\dots
```

on the primitive class `(8,5)` and exact repeated rays. The proof-facing theorem only needs an explicit comfortable constant.

### Corollary L0Basin — off-critical basin entry

Assume the imported AB Minimax result and the verified basin / Barina finite-front result.

If

```math
C_A\frac{n-u}{\varepsilon(n,u)}
\le
B_{\mathrm{basin}}(n),
```

then the row `(n,u)` is excluded by pure Archimedean Layer 0 reasoning, without selector, 2-adic carry, forced-corridor, or Lemma F analysis.

Equivalently, only rows satisfying

```math
\varepsilon(n,u)
<
C_A\frac{n-u}{B_{\mathrm{basin}}(n)}
```

remain for higher layers.

This is the intended first exclusion region:

```text
off-critical rows
  -> AB floor collapse
  -> verified basin entry
  -> row excluded.
```

---

## 12. Derivation of Theorem L0A

This section records the algebraic derivation to be polished into lemmas.

### 12.1 Zero-block recurrence

Let `r_k` be the number of consecutive ones between the `k`-th and `(k+1)`-st zero in the AB word. At zero-to-zero checkpoints, the normalized real affine dynamics is

```math
x_{k+1}=\mu_{r_k}x_k+c_{r_k},
```

where

```math
\mu_r=\frac{3^r}{2^{r+1}},
\qquad
c_r=\frac{3^r-2^r}{2^{r+1}}.
```

The full-period multiplier is

```math
\prod_{k=0}^{z-1}\mu_{r_k}
=
\frac{3^u}{2^n}
=
2^{-\varepsilon}.
```

### 12.2 Interval multiplier estimate

For an interval of `h` consecutive zero-blocks,

```math
P_{i,h}
=
\prod_{k=i}^{i+h-1}\mu_{r_k}
=
\frac{3^{R_{i,h}}}{2^{h+R_{i,h}}},
```

where

```math
R_{i,h}=\sum_{k=i}^{i+h-1}r_k.
```

Taking base-2 logarithms gives

```math
\log_2 P_{i,h}
=
R_{i,h}\log_2 3-h-R_{i,h}.
```

Using the balanced estimate

```math
R_{i,h}=h\frac{u}{z}+O(C_{\mathrm{bal}}),
```

we obtain

```math
\log_2 P_{i,h}
\le
-h\frac{\varepsilon}{z}+C_{\mathrm{bal}}(\log_2 3-1).
```

Thus

```math
P_{i,h}
\le
C_{\mu}\,2^{-h\varepsilon/z},
```

where one may take, for example,

```math
C_{\mu}=2^{C_{\mathrm{bal}}(\log_2 3-1)}.
```

A comfortable constant is sufficient.

### 12.3 Affine forcing bound

The attracting periodic orbit can be unwound backward:

```math
x_i
=
\sum_{h\ge1}
 c_{i-h}
 \prod_{s=1}^{h-1}\mu_{i-s}.
```

In the AB-supported strip `z <= u < 2z`, the run lengths are `r in {1,2}`. Therefore

```math
c_r\le c_2=\frac58.
```

Using the interval multiplier estimate,

```math
x_i
\le
\frac58 C_{\mu}
\sum_{h\ge0}2^{-h\varepsilon/z}
=
\frac58 C_{\mu}\frac{1}{1-2^{-\varepsilon/z}}.
```

For the AB-supported positive-D range, `0 < epsilon/z <= 1` after finite-front adjustment. Hence there is an absolute constant `C_den` such that

```math
\frac{1}{1-2^{-\varepsilon/z}}
\le
C_{\mathrm{den}}\frac{z}{\varepsilon}.
```

Therefore

```math
x_i\le C_A\frac{z}{\varepsilon}.
```

Since the AB floor satisfies

```math
m_A\le x_i,
```

we get

```math
m_A(n,u)\le C_A\frac{n-u}{n-u\log_2 3}.
```

This completes the proof skeleton for Theorem L0A, modulo the explicit AB/Sturmian balance lemma and finite-front regime checks.

---

## 13. Ray renormalization lemma

The observed extremal `(1024,640)` is explained by exact repetition of `(8,5)`. This should be recorded as a separate lemma, but it is not necessary for the rough constant proof.

### Lemma L0Ray — exact repeated-word invariance

Suppose the AB word for `(kn,ku)` is exactly the `k`-fold repetition of the AB word for `(n,u)`. Then the normalized affine orbit repeats exactly, so

```math
m_A(kn,ku)=m_A(n,u).
```

Since

```math
\varepsilon(kn,ku)=k\varepsilon(n,u),
\qquad
kn-ku=k(n-u),
```

we have

```math
Q(kn,ku)=Q(n,u).
```

This explains why repeated high-row examples do not create new Layer 0 difficulty.

---

## 14. Remaining algebraic debts

The core Layer 0 theorem is now reduced to a small list of explicit debts.

```text
[ ] State the AB-supported strip precisely: likely z <= u < 2z.
[ ] Prove or import the zero-block run alphabet r in {1,2} for that strip.
[ ] Prove the balanced interval discrepancy for AB zero-block runs.
[ ] Fix explicit constants C_bal, C_mu, C_den, hence C_A.
[ ] State finite-front exceptions for epsilon/z bounds.
[ ] Link B_basin(n) from the verified basin / Barina ledger.
[ ] Prove exact repeated-word/ray invariance.
[ ] Separate the easy outer strip u < z, where all or most blocks are contractive.
```

These are mostly Layer 1 / Sturmian-interface debts, not 2-adic debts.

---

## 15. Current focus decision

Layer 0 is now advanced enough to state a theorem skeleton and a plausible proof. Further Layer 0 mechanics are useful only to close the listed algebraic debts and constants.

Recommended focus:

```text
Short Layer 0 wrap-up:
  polish Theorem L0A,
  prove the zero-block balance lemma,
  fix constants,
  connect to B_basin(n).

Then move to Layer 1 / 1.5:
  AB/Sturmian support convention,
  local factor language,
  terminal factor exhaustion,
  active phase descriptors,
  interface to carry/corridor automata.
```

Reason:

```text
The remaining Layer 0 debts are really AB/Sturmian debts.
A stronger Layer 1 foundation will support both the Layer 0 theorem and the later Lemma F / phase-atlas machinery.
```

So the best next move is not to explore Layer 0 much more broadly. It is to use Layer 0 as the first application of the true Layer 1.5 foundation.

---

## 16. Resolution: Layer 0 theorem largely supplied by the canonical cycle-bound proof

After comparing this Layer 0 work note with the standalone cycle-length proof, the main conclusion is:

```text
The floor-collapse theorem we were attempting here is essentially already present in the canonical cycle-bound proof, under the Direct AB Envelope and associated AB minimax / Lemma M / Barina verification framework.
```

Therefore this document should be kept as a reference note explaining the Layer 0 motivation, the off-critical interpretation, and the relation to later AB/Sturmian/carry layers. The theorem-facing source should be the canonical cycle-bound proof:

```text
cycle-length-bound-standalone.md
```

### 16.1 Direct AB Envelope input

The canonical proof gives, for positive AB rows with

```math
D(n,u)=2^n-3^u>0
```

and

```math
\frac{n}{u}\in(3/2,2),
```

the Direct AB Envelope bound

```math
M(n,u)
\le
\frac{1}{3\left(2^{n/u}/3-1\right)}.
```

Set

```math
z=n-u,
\qquad
\varepsilon(n,u)=n-u\log_2 3.
```

Since

```math
\frac{n}{u}-\log_2 3=\frac{\varepsilon(n,u)}{u},
```

we have

```math
2^{n/u}/3
=
2^{n/u-\log_2 3}
=
2^{\varepsilon/u}.
```

Thus

```math
M(n,u)
\le
\frac{1}{3\left(2^{\varepsilon/u}-1\right)}.
```

Using

```math
2^t-1\ge (\log 2)t
\qquad (t>0),
```

we obtain

```math
M(n,u)
\le
\frac{u}{3(\log 2)\varepsilon(n,u)}.
```

In the AB-supported strip

```math
z\le u<2z,
```

so

```math
M(n,u)
\le
\frac{2}{3\log 2}\frac{z}{\varepsilon(n,u)}.
```

Since

```math
\frac{2}{3\log 2}<1,
```

we may state the clean Layer 0 bound

```math
\boxed{
M(n,u)
<
\frac{z}{\varepsilon(n,u)}
}
```

for the AB-supported positive-D strip, with the endpoint conventions handled by the canonical proof.

This is stronger and cleaner than the exploratory zero-block bound developed earlier in this note.

### 16.2 Layer 0 exclusion criterion

The Barina / finite-basin verification used in the canonical proof gives the threshold

```math
B_{\mathrm{basin}}=2^{71}.
```

Therefore, in the AB-supported positive-D strip, if

```math
\frac{z}{\varepsilon(n,u)}<2^{71},
```

then

```math
M(n,u)<2^{71},
```

so the row enters the verified basin/barrier zone and is excluded.

Equivalently, Layer 0 excludes AB-supported rows satisfying

```math
\boxed{
\varepsilon(n,u)>\frac{z}{2^{71}}
}
```

using only Archimedean / AB minimax / finite-basin reasoning.

No selector residues, no 2-adic carry, no forced corridors, and no Lemma F are needed for this exclusion region.

### 16.3 Debt status update

The Section 14 debts are now mostly discharged or demoted:

```text
[✓] AB-supported strip:
    supplied by the canonical AB row setup, z <= u < 2z / n/u in (3/2,2).

[✓] Run alphabet r in {1,2}:
    supplied by the AB block structure A=10, B=110 in the canonical proof.

[~] Balanced interval discrepancy:
    available from the mechanical/Sturmian AB structure, but not needed for the direct Layer 0 bound.

[✓] Explicit constant:
    Direct AB Envelope gives C_A = 2/(3 log 2) < 1, so the clean bound C_A=1 is valid.

[✓] Finite-front epsilon/z denominator issue:
    avoided by using the direct inequality 2^t-1 >= (log 2)t.

[✓] Basin threshold:
    B_basin = 2^71 from the Barina / finite-basin verification in the canonical proof.

[~] Ray invariance:
    useful for explaining empirical repeated-ray maxima, but not needed for the Layer 0 exclusion theorem.

[~] Easy outer strip u < z:
    handled by the canonical proof's monotonic / envelope framework; may be written separately if needed, but it is no longer the bottleneck.
```

### 16.4 Final Layer 0 interpretation

Layer 0 should now be viewed as an interpretation and extraction of an existing canonical proof component:

```text
Direct AB Envelope
  -> off-critical AB floor collapse
  -> Barina basin entry
  -> row exclusion outside an extremely thin critical strip.
```

The key remaining value of this note is architectural. It clarifies that the later Layer 1/1.5 and Lemma F/carry work should not spend energy on rows already handled by the Direct AB Envelope / finite-basin mechanism.

The next research focus should therefore move to true Layer 1 / 1.5:

```text
AB/Sturmian support convention,
local factor language,
terminal factor exhaustion,
active phase descriptors,
interface to carry/corridor automata.
```

Layer 0 has produced its main usable exclusion statement. Further work here should be limited to polishing citations and aligning notation with `cycle-length-bound-standalone.md`.
