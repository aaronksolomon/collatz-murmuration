---
fingerprint: sha256:4d72f5e8723e7caa03872428a010593a67e63a415a88b32848666c97ff26cfaf
generated_at: '2026-06-23T19:18:58Z'
model: gpt-5.5
prompt_key: collatz_algebra_review
prompt_version: '1.0'
schema_version: '1.0'
tnh_scholar_generated: true
trace_id: 2bd9c776a6f047b68ac493122923b3b3
---

# L5 Selector Separation Equivalence

Tracked copy of the GPT-5.5 `tnh-gen` algebra review on the L5-main singleton
AB-floor separation target.  The original generated output is
`working_data/tnh_gen_l5_singleton_ab_floor_separation_equivalence_gpt55_128k_20260624.md`.
This copy preserves the generated conclusions while converting math delimiters
to the `docs/research` convention.

## 1. Smallest hard core in clean notation

Fix a positive-denominator row $(n,u)$, $D=2^n-3^u>0$. Let $a=w_{\mathrm{AB}}$ be the AB/Sturmian word and set

```math
\rho_*:=\rho^A_{\min}=D\,m_A,\qquad m_A=\min_t X_t(a).
```

After L1–L4 routing, the hard singleton datum is:

- a low-entry suffix with singleton entrance
  ```math
  Q:=Q_b=r_2(s)\in\mathbb Z;
```
- an active AB-near-floor phase $p$;
- the segment $v=w_p\cdots w_{b-1}$ from $p$ to entrance $b$, with
  ```math
  \ell=|v|,\qquad o=\#1(v),\qquad B=3^o,\qquad c=\rho(v).
```
The transported integer shadow is

```math
q_p(Q)=\frac{2^\ell Q-c}{3^o}=\frac{2^\ell Q-c}{B}.
```

Branch compatibility gives the mod-$B$ condition

```math
2^\ell Q\equiv c\pmod B,
\qquad
Q\equiv r_Q:=2^{-\ell}c\pmod B.
```

The desired singleton AB-floor separation is, for some fixed $c_0>0$,

```math
q_p(Q)\ge m_A+c_0\frac{m_A}{n}
```

unless one of the already-designated exits fires.

Equivalently, with the signed cleared floor gap

```math
\Delta_p(Q):=Dq_p(Q)-\rho_*,
```

the desired inequality is

```math
\Delta_p(Q)\ge c_0\frac{\rho_*}{n}.
```

Multiplying by $B=3^o$,

```math
D(2^\ell Q-c)-B\rho_*
\ge c_0\frac{B\rho_*}{n}.
```

The bad window is therefore

```math
0<\kappa_p(Q)\le K,
\qquad
\kappa_p(Q):=
n\,\frac{m_A-q_p(Q)}{m_A}
=
n\,\frac{B\rho_*-D(2^\ell Q-c)}{B\rho_*}.
```

Observed $\kappa_p<0$ is exactly $q_p>m_A$.

So the hard core is:

> A singleton integer $Q=r_2(s)$, fixed by a 2-adic suffix, is transported by $2^\ell/3^o$. One must show it does not land inside an $O(m_A/n)$ Archimedean floor window determined by the AB/Sturmian extremal profile.

That is the clean L5-main interface.

---

## 2. Useful eliminations and exact equivalent forms

### 2.1 Cap endpoint form

The upper AB-floor cap $q_p(Q)\le m_A$ is

```math
\frac{2^\ell Q-c}{B}\le m_A
```

or

```math
Q\le \widehat U_p
:=
\frac{B\rho_*+Dc}{D2^\ell}
=
\frac{B m_A+c}{2^\ell}.
```

Thus the tight integer upper cap is

```math
\beta_p=\left\lfloor \frac{B m_A+c}{2^\ell}\right\rfloor.
```

This already removes one nuisance: $D$ disappears from the cap formula except through $m_A=\rho_*/D$.

A $K/n$-width bad window below the floor is approximately

```math
\widehat U_p-\frac{K Bm_A}{n2^\ell}
\le Q\le \widehat U_p.
```

The D-route uses a lower endpoint $\alpha_p$, giving the integer cap interval

```math
I_p=[\alpha_p,\beta_p]\cap\mathbb Z,
\qquad
W_p=\beta_p-\alpha_p+1.
```

The harmful middle is

```math
H_p=I_p\cap(r_Q+B\mathbb Z).
```

Then

```math
H_p=\varnothing
```

is the exact cap-avoidance statement.

---

### 2.2 Reduced selector simplification

The packet gives

```math
\tau_p=[-d_p^{-1}r_p]_{B_p},
```

with

```math
d_p=D2^{\ell_p},\qquad B_p=3^{o_p},
```

```math
r_p=B_p\rho_*+Dc_p-d_p\beta_p.
```

Since $\gcd(D,B_p)=1$ and $\gcd(2^{\ell_p},B_p)=1$, this simplifies mod $B_p$ to

```math
d_p^{-1}r_p
\equiv
(D2^{\ell_p})^{-1}(Dc_p-D2^{\ell_p}\beta_p)
\equiv
2^{-\ell_p}c_p-\beta_p
\pmod{B_p}.
```

Therefore

```math
\tau_p
=
[\beta_p-2^{-\ell_p}c_p]_{B_p}
=
[\beta_p-r_Q]_{B_p}.
```

So the D2 selector-alignment problem is simply:

```math
H_p=\varnothing
\Longleftrightarrow
\tau_p\ge W_p,
```

where

```math
\tau_p=[\beta_p-r_Q]_{3^{o_p}}.
```

This is the cleanest algebraic formulation:

> The AB cap upper endpoint $\beta_p$ must not lie within the previous $W_p$ residues of the transported 3-adic admissibility class $r_Q\pmod{3^{o_p}}$.

Equivalently, no integer in the descending interval

```math
\beta_p,\ \beta_p-1,\ \dots,\ \beta_p-W_p+1
```

may be congruent to $r_Q\pmod{3^{o_p}}$.

This is a mixed Archimedean/modular Beatty avoidance problem.

---

### 2.3 Coordinate-near-floor version

The packet’s active coordinate near-miss is

```math
\Gamma_p
=
B\rho^A_p-D(2^\ell Q-c).
```

Since

```math
\rho^A_p=\rho_*+D h_A(p),
```

we have

```math
\Gamma_p
=
B\rho_*-D(2^\ell Q-c)+BDh_A(p).
```

Thus the coordinate window and the floor window differ only by

```math
BDh_A(p).
```

At an AB-near-floor active phase, $h_A(p)=O(m_A/n)$, so this correction is also $O(B\rho_*/n)$. Therefore the floor-gap formulation and the active-coordinate formulation are equivalent up to the same $1/n$-scale constants.

---

## 3. Classification as a known problem type

The hard core is not ordinary Collatz divisibility anymore. It is best classified as:

```math
\boxed{
\text{mixed Archimedean / 2-adic / Sturmian modular interval avoidance}
}
```

More concretely:

1. **Archimedean side:**  
   The AB word determines $m_A$, $\rho_*$, active phases, and cap endpoints
   ```math
   \beta_p=\left\lfloor\frac{3^{o_p}m_A+c_p}{2^{\ell_p}}\right\rfloor.
```
   These are Beatty/Sturmian-mechanical objects built from the extremal AB profile.

2. **2-adic singleton side:**  
   The suffix $s$ supplies one integer
   ```math
   Q=r_2(s),
```
   not an interval. Transporting it backward gives
   ```math
   q_p(Q)=\frac{2^\ell Q-c}{3^o}.
```
3. **3-adic/modular selector side:**  
   Integer transport forces
   ```math
   Q\equiv r_Q=2^{-\ell}c\pmod{3^o}.
```
   Hence the cap question is whether an Archimedean interval contains this one residue class:
   ```math
   [\alpha_p,\beta_p]\cap(r_Q+3^o\mathbb Z)=\varnothing.
```
4. **S-unit flavor:**  
   The near miss can be written as
   ```math
   \left|
   D(2^\ell r_2(s)-c)-3^o\rho_*
   \right|
   \le O\!\left(\frac{3^o\rho_*}{n}\right).
```
   This resembles an inhomogeneous S-unit inequality, but the terms $r_2(s)$, $c$, and $\rho_*$ are not free variables. They are structured combinatorial/exponential sums coming from suffix and AB/Sturmian data.

So the closest standard families are:

- inhomogeneous Diophantine approximation;
- mixed $p$-adic/Archimedean approximation;
- Beatty/Sturmian interval avoidance;
- modular avoidance of moving intervals;
- structured S-unit near-miss inequalities.

But the exact object is more specialized than any one of these.

---

## 4. Connection to rational approximation of $\log_2 3$

Let

```math
\alpha=\log_2 3.
```

Then

```math
D=2^n-3^u
=
2^n-2^{\alpha u}.
```

Write

```math
\varepsilon=n-\alpha u.
```

The positive-denominator condition is

```math
D>0
\Longleftrightarrow
n/u>\alpha
\Longleftrightarrow
\varepsilon>0.
```

Also

```math
D
=
2^n(1-2^{-\varepsilon}).
```

When $\varepsilon\ll1$,

```math
D\sim (\log 2)\,\varepsilon\,2^n.
```

Thus the hard rows are those where $n/u$ is an especially good upper rational approximation to $\log_2 3$. These are expected among:

- continued-fraction convergents to $\log_2 3$ lying above $\log_2 3$;
- semiconvergents / intermediate approximants lying above;
- more generally, rows minimizing
  ```math
  n-u\log_2 3>0
```
  at a given scale.

For ordinary best approximants one expects

```math
\varepsilon\asymp \frac1u,
```

so

```math
D\asymp \frac{2^n}{u}.
```

For non-near-collision rows, $\varepsilon$ is bounded away from $0$, and

```math
D\asymp 2^n.
```

The near-collision rows are hard because $D$ controls the scale

```math
m_A=\frac{\rho_*}{D}.
```

Small $D$ inflates the rational AB floor and makes the cap endpoints

```math
\beta_p=\left\lfloor\frac{3^{o_p}m_A+c_p}{2^{\ell_p}}\right\rfloor
```

highly sensitive. The active AB phases are also tied to the same row slope, since the AB word is mechanical/Sturmian for that row.

So the difficult regime is exactly:

```math
n/u\approx \log_2 3\quad\text{from above}.
```

A theorem should probably be organized by the small parameter

```math
\varepsilon=n-u\log_2 3
```

or equivalently

```math
\delta=\frac{D}{2^n}=1-2^{-\varepsilon},
```

not only by $n$.

---

## 5. Where the current proof needs a new invariant

After the selector simplification, the unresolved D2 statement is:

```math
\tau_p=[\beta_p-r_Q]_{3^{o_p}}\ge W_p.
```

Here

```math
\beta_p=\left\lfloor\frac{3^{o_p}m_A+c_p}{2^{\ell_p}}\right\rfloor,
\qquad
r_Q=2^{-\ell_p}c_p\pmod{3^{o_p}}.
```

This is the exact alignment obstruction.

The existing inequalities control sizes and orderings, but not the residue position of $\beta_p$ relative to $r_Q\pmod{3^{o_p}}$. The modular inverse can move a small Archimedean error anywhere mod $3^{o_p}$. Thus size estimates alone do not prove

```math
[\beta_p-r_Q]_{3^{o_p}}\ge W_p.
```

The missing invariant must relate the AB floor phase to the transported suffix residue. Possible forms:

1. **Selector phase separation:**  
   A direct lower bound
   ```math
   [\beta_p-r_Q]_{3^{o_p}}\ge W_p
```
   for all theorem-scope active cells.

2. **Signed kernel lower bound:**  
   A lower bound on
   ```math
   D(2^\ell Q-c)-3^o\rho_*
```
   showing it is not merely positive but at least $c\,3^o\rho_*/n$.

3. **Cap dominance plus no-alignment:**  
   D1 proves $\beta_p$ is the true endpoint; D2 proves that endpoint misses the residue class.

Without such an invariant, the proof stalls exactly at:

```math
\boxed{
\text{Why can the AB cap endpoint not align with the singleton residue class?}
}
```

That is not supplied by parity agreement, local recurrence, lower-bound lifting, or generic divisibility.

---

## 6. Existing theorem plausibility

Existing theorem families seem insufficient by themselves.

### Linear forms in logarithms / S-unit bounds

They can control how small

```math
2^n-3^u
```

can be. That helps classify hard rows, but it does not control the residue

```math
\left[
\left\lfloor\frac{3^om_A+c}{2^\ell}\right\rfloor
-
2^{-\ell}c
\right]_{3^o}.
```

So linear-forms technology addresses $D$, not the selector alignment.

### Sturmian discrepancy

Sturmian balance can control the distribution of AB blocks and active phases. It can help with D1-style endpoint dominance and active-set geometry. But it does not by itself control the 2-adic singleton $r_2(s)$ or the class $r_Q\pmod{3^o}$.

### Inhomogeneous Diophantine approximation

The near miss

```math
0<
3^o\rho_* -D(2^\ell Q-c)
\le O\!\left(\frac{3^o\rho_*}{n}\right)
```

has the shape of an inhomogeneous approximation problem. But $Q$ is not variable over a dense set; it is pinned by a 2-adic suffix singleton. The target $\rho_*$ is also not arbitrary; it is an AB/Sturmian exponential sum.

### Mixed $p$-adic/Archimedean approximation

This is the closest conceptual match. But standard mixed approximation results are usually metric or asymptotic. L5-main needs a uniform, deterministic, one-sided exclusion at width $O(m_A/n)$ for a structured moving family.

So the honest assessment is:

```math
\boxed{
\text{No standard theorem appears to prove the required }O(m_A/n)\text{ separation directly.}
}
```

A new theorem is likely needed: a deterministic selector-separation theorem for AB/Sturmian caps versus transported 2-adic singleton residue classes.

---

## 7. Recommended normalized invariants

The following variables expose the hard problem cleanly.

### A. Signed normalized floor gap

```math
\kappa_p
=
n\frac{m_A-q_p}{m_A}
=
n\frac{3^o\rho_* -D(2^\ell Q-c)}{3^o\rho_*}.
```

Interpretation:

- $\kappa_p>0$: singleton lies below AB floor;
- $0<\kappa_p\le K$: dangerous near-floor bad window;
- $\kappa_p<0$: singleton lies above AB floor, as currently observed.

### B. Integer signed gap

```math
\Delta_p=Dq_p-\rho_*.
```

This is denominator-free once $q_p\in\mathbb Z$. Separation is

```math
\Delta_p\ge c\frac{\rho_*}{n}.
```

### C. Fully cleared cone gap

```math
\Lambda_p
=
D(2^\ell Q-c)-3^o\rho_*.
```

Then

```math
\Lambda_p=3^o\Delta_p.
```

Separation is

```math
\Lambda_p\ge c\frac{3^o\rho_*}{n}.
```

Bad cap membership is

```math
\Lambda_p\le 0.
```

### D. AB-coordinate near-miss

```math
\Gamma_p
=
3^o\rho^A_p-D(2^\ell Q-c).
```

Since

```math
\rho^A_p=\rho_*+Dh_A(p),
```

this relates to $\Lambda_p$ by

```math
\Gamma_p=-\Lambda_p+3^oDh_A(p).
```

This is useful when active phases are defined by $\rho^A_p$, not $\rho_*$.

### E. Cap endpoint and selector

```math
\beta_p=\left\lfloor\frac{3^om_A+c}{2^\ell}\right\rfloor,
```

```math
r_Q=2^{-\ell}c\pmod{3^o},
```

```math
\tau_p=[\beta_p-r_Q]_{3^o}.
```

Then

```math
H_p=\varnothing
\Longleftrightarrow
\tau_p\ge W_p.
```

This is probably the most theorem-facing invariant for D2.

### F. Row hardness parameter

```math
\varepsilon=n-u\log_2 3,
\qquad
\delta=\frac{D}{2^n}=1-2^{-\varepsilon}.
```

Worst rows should be ranked by small positive $\varepsilon$, not merely by $n$.

---

## 8. Tractability estimate

### Routine / algebraic

These look routine or already close:

1. Deriving the cap endpoint
   ```math
   \beta_p=\left\lfloor\frac{3^om_A+c}{2^\ell}\right\rfloor.
```
2. Proving the selector identity
   ```math
   \tau_p=[\beta_p-r_Q]_{3^o}.
```
3. Converting between
   ```math
   \kappa_p,\quad \Delta_p,\quad \Lambda_p,\quad \Gamma_p.
```
4. Showing that active-coordinate and floor-coordinate windows differ by only $O(m_A/n)$ at AB-near-floor phases.

5. Per-cell computational certification of $H_p=\varnothing$, because once $(\alpha,\beta,r_Q,3^o)$ are known, the check is just modular arithmetic.

### Hard

These are genuinely hard:

1. Uniformly proving
   ```math
   [\beta_p-r_Q]_{3^o}\ge W_p
```
   for all theorem-scope active cells.

2. Proving D1 endpoint dominance for all competing endpoint families, especially center-family endpoints.

3. Relating the AB/Sturmian active cap phase to the 2-adic singleton residue without using a randomness heuristic.

4. Handling near-convergent rows where $D/2^n$ is small and $m_A$ is inflated.

### What would falsify this route quickly

A serious counterexample would be a theorem-scope active cell with

```math
\tau_p<W_p,
```

i.e.

```math
H_p\neq\varnothing,
```

that does not trigger D3/L5B, finite/front, terminal shield, lower-side damage, or multiplier-collapse exits.

A softer warning sign would be a sequence of near-convergent rows with

```math
\min_p \kappa_p\to 0
```

from either side inside theorem scope, especially with $\tau_p/W_p$ bounded.

---

## 9. Two best blackboard moves

### Blackboard move 1: Prove the exact L5-main ⇔ selector-avoidance lemma

Write a theorem with hypotheses:

- L1–L4 singleton low-entry routing;
- active phase $p$;
- D1 endpoint dominance;
- no local/dynamical exit.

Then prove:

```math
\Theta_{\mathrm{all}}\le 0
\Longrightarrow
\exists p:\ H_p\neq\varnothing
\Longleftrightarrow
\exists p:\ \tau_p<W_p.
```

Use the simplified selector

```math
\tau_p=[\beta_p-2^{-\ell_p}c_p]_{3^{o_p}}.
```

This would isolate the exact remaining theorem as one line:

```math
[\beta_p-r_Q]_{3^{o_p}}\ge W_p.
```

### Blackboard move 2: Express $\beta_p$ in pure AB/Sturmian gap coordinates

Take

```math
\beta_p=\left\lfloor\frac{3^{o_p}m_A+c_p}{2^{\ell_p}}\right\rfloor
```

and rewrite $m_A$, $c_p$, and $o_p,\ell_p$ using AB block/gap coordinates. The goal is to expose whether

```math
\beta_p-r_Q
```

has monotonicity, bounded carry structure, or a Sturmian phase interpretation.

The needed invariant likely lives in the carry structure of

```math
\left\lfloor\frac{3^om_A+c}{2^\ell}\right\rfloor
-
2^{-\ell}c
\pmod{3^o}.
```

That is the object to put on the board.

---

## 10. Two best computational experiments

### Experiment 1: Direct selector-gap census on worst rows

For upper convergent and semiconvergent rows $n/u>\log_2 3$, compute every theorem-scope active cell and record:

```math
\varepsilon=n-u\log_2 3,
\qquad
D,
\qquad
m_A,
\qquad
\beta_p,
\qquad
r_Q,
\qquad
B_p=3^{o_p},
\qquad
W_p,
\qquad
\tau_p=[\beta_p-r_Q]_{B_p},
```

plus

```math
\kappa_p
=
n\frac{m_A-q_p}{m_A}.
```

Primary plots:

```math
\min_p \kappa_p
\quad\text{versus}\quad
\varepsilon,
```

```math
\min_p \log_2\frac{\tau_p+1}{W_p}
\quad\text{versus}\quad
n,
```

```math
\min_p \frac{\tau_p}{W_p}
\quad\text{versus}\quad
D/2^n.
```

This directly tests AB cap versus 2-adic supply. No absorber/reset classifier is needed.

### Experiment 2: Phase-randomization / structure test

For the same rows and active cells, compare the real selector gap

```math
\tau_p=[\beta_p-r_Q]_{3^o}
```

against two controls:

1. Keep AB caps $\beta_p,W_p$ fixed, replace $r_Q$ by random residues mod $3^o$.
2. Keep suffix residues $r_Q$ fixed, replace AB caps by caps from rotated AB words, lower mechanical words, or balanced non-AB controls.

Measure whether real AB data has systematically larger separation than random controls.

If real AB consistently gives much larger $\tau_p/W_p$, the obstruction is structural AB-vs-2-adic separation. If real data behaves like random but still has huge slack, then a probabilistic-style finite certificate strategy may be viable. If real data produces small $\tau_p/W_p$ under near-convergent stress, D3/L5B must be the main fallback.

#### Smoke Result: Residue-Randomized Controls (2026-06-24)

First quick control over the selector-gap census
`working_data/l5_selector_gap_census_upper_rows_smoke_B24_20260624_rerun.csv`.
For each theorem-scope active record, keep the observed $\beta_p$ and $W_p$
fixed and compare the real selector gap against two randomized residues:

- `uniform`: random residue modulo the full selector modulus $3^{o_p}$;
- `small-residue`: random residue on the observed prefix-residue scale for the
  row.

Detailed output:
`working_data/l5_selector_phase_randomized_controls_smoke_20260624.md` and
`working_data/l5_selector_phase_randomized_controls_smoke_20260624.csv`.

| row | records | real $\log_2(\tau/W)$ min/median/max | uniform percentile min/median/max | small-residue percentile min/median/max | small fail rate max |
|---:|---:|---:|---:|---:|---:|
| $(485,306)$ | $30$ | $10.72/13.67/15.2$ | $0/0/0$ | $0.07475/0.5745/0.9875$ | $0.0003$ |
| $(1539,971)$ | $10$ | $12.15/13.57/13.57$ | $0/0/0$ | $0.3646/0.9755/0.9782$ | $0.0002$ |
| $(2593,1636)$ | $5$ | $13.48/13.48/13.51$ | $0/0/0$ | $0.9546/0.9551/0.9573$ | $0.0002$ |

Interpretation:

- Against a uniform residue modulo $3^{o_p}$, the real gaps are at the extreme
  lower tail.  This is expected: the true singleton residues live on a tiny
  low-residue scale compared with the full selector modulus.
- Against the small-residue control, the signal is mixed but still separated
  from failure.  Row $(485,306)$ contains low-percentile stress cases, while
  the two larger upper rows put the real gaps near the high side of the
  small-residue distribution.
- The first control therefore does **not** prove structural AB-vs-$2$-adic
  separation.  It says the relevant baseline must condition on the small
  prefix-residue scale; uniform modulo $3^{o_p}$ is too coarse.  Within that
  conditioned baseline, the real selector gaps remain safely positive, with
  observed small-control failure probability at most about $3\cdot10^{-4}$ in
  this smoke panel.

#### Smoke Result: Low-Entry Cap $B$ Sweep (2026-06-24)

Next quick check: hold a small fixed source set and rows $(485,306)$,
$(1539,971)$, but vary the low-entry cap parameter $B$.  This tests whether
the apparent selector separation is an artifact of choosing $B=24$.

Detailed output:
`working_data/l5_selector_gap_B_sweep_upper_rows_2row_summary_20260624.md`.

Signed gap below means $Q_b-\beta_p$ in ordinary integer order.  Positive gap
places the singleton to the right of the AB cap endpoint; negative gap places
it to the left, where selector avoidance occurs by modular wrap rather than by
ordinary right-side separation.

| $B$ | row | records | selector hits | signed gap min/median | median $W_p$ | positive records | min positive gap/$W_p$ |
|---:|---:|---:|---:|---:|---:|---:|---:|
| $12$ | $(485,306)$ | $11$ | $0$ | $-455511/-148455$ | $1586$ | $0/11$ | - |
| $12$ | $(1539,971)$ | $4$ | $0$ | $-504282/-504282$ | $1657$ | $0/4$ | - |
| $16$ | $(485,306)$ | $11$ | $0$ | $-204557/-31838$ | $892$ | $0/11$ | - |
| $16$ | $(1539,971)$ | $4$ | $0$ | $-231990/-231990$ | $932$ | $0/4$ | - |
| $20$ | $(485,306)$ | $11$ | $0$ | $53391/344855$ | $1505$ | $11/11$ | $11.76$ |
| $20$ | $(1539,971)$ | $4$ | $0$ | $7097/7097$ | $1572$ | $4/4$ | $4.515$ |
| $24$ | $(485,306)$ | $11$ | $0$ | $1389738/10955661$ | $847$ | $11/11$ | $1685$ |
| $24$ | $(1539,971)$ | $4$ | $0$ | $10765672/10765672$ | $885$ | $4/4$ | $1.216\cdot10^4$ |
| $28$ | $(485,306)$ | $11$ | $0$ | $99200305/357480606$ | $1429$ | $11/11$ | $7.126\cdot10^4$ |
| $28$ | $(1539,971)$ | $4$ | $0$ | $357160000/357160000$ | $1493$ | $4/4$ | $2.392\cdot10^5$ |

Interpretation:

- There is a visible side transition between $B=16$ and $B=20$ in this panel.
  For $B=12,16$, the singleton is left of the cap interval in ordinary order,
  and selector avoidance is a large modular wrap.
- $B=20$ is the stress point: the singleton has crossed to the right, but the
  smaller row $(1539,971)$ still has only about $4.5W_p$ ordinary slack at the
  closest observed cell.
- By $B=24,28$, right-side slack grows quickly.  In this bounded source set,
  increasing $B$ strengthens selector separation rather than pushing it toward
  failure.
- The next useful test is therefore not just larger $B$, but locating the
  side-transition threshold as a function of row and active phase, then
  expressing that threshold in AB/Sturmian carry coordinates.

#### Quick Falsification Attempt Near The Transition (2026-06-24)

Follow-up search targeted the transition band $B=17,18,19,20$ for selector hits
or ordinary positive gap/$W_p<1$.  Detailed output:
`working_data/l5_selector_transition_falsify_summary_20260624.md`.

| $B$ | row | records | selector hits | signed gap min/median/max | positive records | min positive gap/$W_p$ |
|---:|---:|---:|---:|---:|---:|---:|
| $17$ | $(485,306)$ | $17$ | $0$ | $-306835/-47756/-47173$ | $0/17$ | - |
| $17$ | $(1539,971)$ | $5$ | $0$ | $-347986/-347986/-347986$ | $0/5$ | - |
| $17$ | $(2593,1636)$ | $4$ | $0$ | $-676250/-676250/-676226$ | $0/4$ | - |
| $18$ | $(485,306)$ | $17$ | $0$ | $-460253/-71621/-51934$ | $0/17$ | - |
| $18$ | $(1539,971)$ | $5$ | $0$ | $-521979/-521979/-521979$ | $0/5$ | - |
| $18$ | $(2593,1636)$ | $4$ | $0$ | $-1014375/-1014375/-1014339$ | $0/4$ | - |
| $19$ | $(485,306)$ | $17$ | $0$ | $-25967/229903/230341$ | $16/17$ | $11.73$ |
| $19$ | $(1539,971)$ | $5$ | $0$ | $4731/4731/4731$ | $5/5$ | $4.51$ |
| $20$ | $(485,306)$ | $11$ | $0$ | $53391/344855/345512$ | $11/11$ | $11.76$ |
| $20$ | $(1539,971)$ | $4$ | $0$ | $7097/7097/7097$ | $4/4$ | $4.515$ |

No selector hit was found.  The closest ordinary positive stress remained row
$(1539,971)$ at $B=19$, with gap/$W_p\approx4.51$.  Row $(485,306)$ transitions
inside the sampled source set at $B=19$: one record is still left of the cap
endpoint, while the others have already crossed to the right with gap/$W_p$
above $11$.

This does not prove the carry route, but it weakens the fastest falsification:
the side transition is visible, yet in this panel it crosses with a finite
buffer rather than sliding through the active selector interval.

#### Adversarial Transition Grid (2026-06-24)

Follow-up adversarial sweep repeated the transition search for every
$B=12,\ldots,24$ on rows $(485,306)$ and $(1539,971)$, using a larger retained
frontier than the quick falsification run.  The run was launched detached as
screen session `l5_selector_transition_grid_2row_20260624`; the per-$B$ reports
and CSVs are under:
`working_data/l5_selector_transition_grid_2row_B*_20260624.*`.

Summary output:
`working_data/l5_selector_transition_grid_2row_summary_20260624.md`.

The sweep collected $288$ theorem-scope selector candidates.  All $288$ had:

- no selector hit;
- corrected beta-carry identity certified;
- prefix residue identity certified;
- empty harmful middle count in the retained active interval.

By cap bits:

| $B$ | records | left | inside | right | selector hits | min outside gap/$W_p$ | min right gap/$W_p$ |
|---:|---:|---:|---:|---:|---:|---:|---:|
| $12$ | $22$ | $22$ | $0$ | $0$ | $0$ | $92.43$ | - |
| $13$ | $22$ | $22$ | $0$ | $0$ | $0$ | $92.37$ | - |
| $14$ | $22$ | $22$ | $0$ | $0$ | $0$ | $84.15$ | - |
| $15$ | $22$ | $22$ | $0$ | $0$ | $0$ | $67.64$ | - |
| $16$ | $22$ | $22$ | $0$ | $0$ | $0$ | $34.62$ | - |
| $17$ | $22$ | $22$ | $0$ | $0$ | $0$ | $34.61$ | - |
| $18$ | $22$ | $22$ | $0$ | $0$ | $0$ | $24.75$ | - |
| $19$ | $22$ | $1$ | $0$ | $21$ | $0$ | $4.510$ | $4.510$ |
| $20$ | $22$ | $0$ | $0$ | $22$ | $0$ | $4.515$ | $4.515$ |
| $21$ | $22$ | $0$ | $0$ | $22$ | $0$ | $4.515$ | $4.515$ |
| $22$ | $22$ | $0$ | $0$ | $22$ | $0$ | $4.515$ | $4.515$ |
| $23$ | $23$ | $0$ | $0$ | $23$ | $0$ | $1412$ | $1412$ |
| $24$ | $23$ | $0$ | $0$ | $23$ | $0$ | $1685$ | $1685$ |

By row:

| row | first right $B$ | first all-right $B$ | inside records | min outside gap/$W_p$ | min right gap/$W_p$ |
|---:|---:|---:|---:|---:|---:|
| $(485,306)$ | $19$ | $20$ | $0$ | $11.73$ | $11.73$ |
| $(1539,971)$ | $19$ | $19$ | $0$ | $4.510$ | $4.510$ |

Interpretation:

- The adversarial sweep did not falsify clean splitting.  It found no inside
  active selector records and no selector hits.
- The stress point remains the side-transition at $B=19$ for row
  $(1539,971)$, where the first right-side records jump to about $4.51W_p$.
  Row $(485,306)$ has a larger first right-side buffer, about $11.73W_p$.
- The data is consistent with a discrete transition law rather than a grazing
  crossing.  The visible theorem target is now: explain why the first
  right-side crossing of the cap endpoint has a forced positive buffer in
  units of $W_p$, or identify the exact exceptional condition where this can
  fail and route it to an existing L5 exit.
- The corrected carry fields are stable across the sweep; the raw beta
  high-block is not the right object, but the carry-corrected beta block and
  prefix residue identity are repeatedly exact.  This is the natural object to
  send to an independent algebraic review.

---

## Bottom-line classification

L5-main has been reduced, modulo D1 and routing/exits, to a deterministic modular interval avoidance problem:

```math
\boxed{
[\beta_p-r_Q]_{3^{o_p}}\ge W_p
}
```

with

```math
\beta_p=
\left\lfloor\frac{3^{o_p}m_A+c_p}{2^{\ell_p}}\right\rfloor,
\qquad
r_Q=2^{-\ell_p}c_p\pmod{3^{o_p}}.
```

This is a mixed Archimedean / 2-adic / Sturmian selector-separation problem. Its row difficulty is governed by upper rational approximations

```math
n/u\approx\log_2 3,
```

because those make

```math
D=2^n-3^u
```

small relative to $2^n$.

I would not expect existing generic Diophantine, Sturmian, or S-unit theorems to prove the required $O(m_A/n)$ separation directly. The missing object is a new selector-alignment invariant tying the AB floor endpoint to the transported singleton residue class. Strong evidence for the equivalence would be: every potential L5 failure is exactly a $\tau<W$ selector failure, and every observed $\tau<W$ case is discharged by the named local exits.
