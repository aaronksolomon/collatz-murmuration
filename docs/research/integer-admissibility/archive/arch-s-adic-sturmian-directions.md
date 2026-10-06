

# Archimedean - S-adic - Sturmian Directions

Date: 2026-06-25
Status: research directions / updated exploration brief after terminal-boundary and Lemma F work

## Purpose

This note isolates a possible new research space arising from the AB minimax program for integer admissibility in Collatz cycle exclusion.

The central object is not merely the AB word, nor merely the 2-adic parity cylinder, but their interaction:

\[
\boxed{
\text{Archimedean AB envelope}
\quad + \quad
\text{2-adic parity singleton}
\quad + \quad
\text{Sturmian / Beatty cap geometry}
}
\]

The working name for this space is the **Archimedean--S-adic--Sturmian selector space**, with

\[
S=\{2,3,\infty\}.
\]


The immediate proof-facing role is to understand why AB-like Archimedean stability and 2-adic integer admissibility are incompatible in the low-entry / lift-zero branch. The broader research goal is to understand whether this interaction has a clean intrinsic structure: a carry invariant, target-avoidance principle, cut-and-project description, or solenoidal / adelic lift.


## 0.1 Update after terminal-boundary / Lemma F work

Date: 2026-06-29  
Status: update / triage of original directions

Subsequent terminal-boundary work sharpened the original S-adic selector picture substantially.

The main updated conclusion is:

```text
The most useful current object is not a raw selector residue alone,
but a moving-depth carry mismatch against a forced boundary or corridor branch.
```

The terminal floor phase `p=p^*` has now become the worked model. In that model, selector failure reduces exactly to:

```text
terminal signed-window hit
  -> zero/top boundary pair
  -> all-zero/all-maximal terminal block suffix
  -> agreement with forced branch Z or T
  -> full-bad mismatch-cylinder persistence
  -> finite-state / symbolic descent obstruction.
```

The key dynamical variable is no longer simply the selector gap

```math
\Lambda_p-W_p,
```

but the branch mismatch

```math
\Delta_i=\kappa_i-B_i,
```

where `B_i` is a forced boundary/corridor branch. Full boundary danger requires

```math
v_2(\Delta_i)\ge q_J-q_i.
```

Thus the most promising invariant is the valuation deficit

```math
\operatorname{defect}_i=(q_J-q_i)-v_2(\Delta_i).
```

This does not replace the original Archimedean--S-adic--Sturmian framework. It refines it. The current picture is:

```text
Archimedean window/cap geometry
  identifies where integer alignment could occur;
Beatty/Sturmian support
  determines the carry-transition language;
2-adic carry dynamics
  tests whether the actual integer shadow can remain glued to the forced branch;
valuation deficit
  measures the failure of full-depth alignment.
```

Directions now considered lower priority or partially closed:

```text
1. Pure terminal gap enumeration is insufficient.
   It reconstructs the forced branch but does not prove the actual carry avoids it.

2. The naive prefix-branch residue
      R_i^B = h + P_i + a_i + 2^{q_i}B_i
   is tautological, because it is exactly 2^{q_i}(B_i-kappa_i) modulo 2^m.
   It renames Delta rather than explaining it.

3. A fixed low-modulus badness condition is misleading by itself.
   Clipped badness may persist for very long spans, while full badness exits quickly.
```

Directions strengthened by later work:

```text
1. Forced-branch / forced-corridor analysis.
2. Difference cocycles and valuation-deficit dynamics.
3. Finite-state certificates as proof objects and discovery tools.
4. Beatty/Sturmian terminal-language exhaustion as the main arbitrary-n issue.
5. Phase-atlas decomposition: outer Archimedean loss, middle carry-corridor loss, terminal boundary loss.
```

Current best big-picture research claim:

> AB/Sturmian candidate cycles are constrained simultaneously by real floor-window geometry, Beatty support language, and 2-adic carry alignment. The obstruction appears not as absence of formal boundary/corridor branches, but as rapid loss of full-depth 2-adic agreement between the actual carry and those forced branches.

This note should therefore be read as an exploration map, with the terminal-boundary Lemma F work serving as the first detailed local model.

---

## 1. Core ingredients

Fix a row \((n,u)\), with positive denominator

\[
D=2^n-3^u>0.
\]

Let \(w_A\) denote the AB minimax word for the row, with rational fixed profile

\[
X_A(t)=\frac{\rho_A(t)}{D},
\]

minimum

\[
m_A=\min_t X_A(t),
\]

and centered height profile

\[
h_A(t)=X_A(t)-m_A.
\]

For a candidate word \(w\), define similarly

\[
m(w)=\min_t X_w(t),
\qquad
h_w(t)=X_w(t)-m(w).
\]

The current Archimedean stability defect is

\[
G_A^-(w)
=
\frac{1}{m_A}\max_t \bigl(h_A(t)-h_w(t)\bigr)_+.
\]

Interpretation:

- \(G_A^-\) is a **one-sided Archimedean envelope defect**.
- It measures how far the centered profile of \(w\) dips below the AB floor-envelope.
- It is not a complete distance from AB.
- It does not directly encode 2-adic integer admissibility.

The stability branch is approximately

\[
m(w)\ge f m_A,
\qquad
G_A^-(w)\le \sigma,
\]

where typically \(\sigma=C_{\mathrm{AB}}/n\).

This gives the AB lower fence

\[
X_t(w)
\ge
f m_A+h_A(t)-\sigma m_A.
\]

---

## 2. Low-entry / shadow formulation

For a rooted integer candidate, let \(R\in[0,2^n)\) be the parity-cylinder residue, and let \(q_t\) be the integer shadow obtained by following the branch word from \(R\).

The cycle-lift form is

\[
X_t=q_t+A_tE,
\]

where \(A_t>0\) is the homogeneous multiplier from the root to time \(t\), and \(E\) is the lift.

In the low-entry / zero-tail branch, the integer cycle structure forces

\[
E=0.
\]

The AB lower fence, however, may force

\[
E>0.
\]

This gives the central contradiction template:

\[
\boxed{
\text{AB-like Archimedean profile}
+ 
\text{2-adic integer shadow}
\Longrightarrow
E>0,
\quad
\text{but low-entry integer cycle gives }E=0.
}
\]

A natural mixed obstruction is the pullback AB deficit

\[
\Theta_A(w,R;f,\sigma)
=
\max_t
\frac{(f+h_A(t)/m_A-\sigma)m_A-q_t}{A_t}.
\]

Equivalently,

\[
\Theta_A>0
\quad\Longrightarrow\quad
E>0.
\]

Research interpretation:

- \(G_A^-\) licenses the AB lower fence.
- \(\Theta_A\) exposes the Archimedean--2-adic mismatch.
- The selector problem is a finite, phase-local certificate for \(\Theta_A>0\).

---

## 3. Selector-cell formulation

For active phases \(p\), transport the suffix singleton into a cap coordinate \(Q_b\).

Segment data:

\[
(\ell_p,o_p,c_p),
\qquad
\Pi_p=3^{o_p}.
\]

The transported shadow has the form

\[
q_p(Q_b)=\frac{2^{\ell_p}Q_b-c_p}{\Pi_p}.
\]

The cap endpoint is

\[
\beta_p
=
\left\lfloor
\frac{\Pi_p m_A+c_p}{2^{\ell_p}}
\right\rfloor.
\]

The 3-adic compatibility residue is

\[
r_Q
\equiv
2^{-\ell_p}c_p
\pmod{\Pi_p}.
\]

The harmful middle cell is

\[
H_p
=
[\alpha_p,\beta_p]\cap(r_Q+\Pi_p\mathbb Z),
\]

with integer width

\[
W_p=\beta_p-\alpha_p+1.
\]

The selector alignment criterion is

\[
H_p=\varnothing
\quad\Longleftrightarrow\quad
\tau_p\ge W_p,
\]

where

\[
\tau_p=[\beta_p-r_Q]_{\Pi_p}.
\]

Thus the local selector gap is

\[
\operatorname{gap}_p=\tau_p-W_p.
\]

The global selector gap is

\[
\operatorname{SelGap}_A(w)
=
\min_{p\in T_{\mathrm{act}}}(\tau_p-W_p),
\]

and a normalized ratio is

\[
\operatorname{SelRatio}_A(w)
=
\min_{p\in T_{\mathrm{act}}}\frac{\tau_p}{W_p}.
\]

The theorem-facing selector target is

\[
\operatorname{SelGap}_A(w)\ge 0.
\]

---

## 4. The central mixed formula

Define

\[
\Lambda_p
=
\left[
\left\lfloor
\frac{3^{o_p}m_A+c_p}{2^{\ell_p}}
\right\rfloor
-
2^{-\ell_p}c_p
\right]_{3^{o_p}}.
\]

Then

\[
\Lambda_p=\tau_p.
\]

The harmful-middle condition is

\[
\Lambda_p\in\{0,1,\ldots,W_p-1\}.
\]

The selector exclusion is

\[
\boxed{
\Lambda_p\notin\{0,1,\ldots,W_p-1\}
\quad
\text{for every active phase }p.
}
\]

This formula displays the new space explicitly:

- \(m_A\): Archimedean AB extremal scale.
- \(c_p\): affine segment / Sturmian data.
- \(2^{-\ell_p}\): inverse power of 2 in a 3-adic modulus.
- \(3^{o_p}\): 3-adic selector modulus.
- floor: Archimedean discretization.
- active phase \(p\): Sturmian / Beatty cap geometry.

Research question:

\[
\boxed{
\text{Is }\Lambda_p-W_p\text{ a hidden carry invariant?}
}
\]

---

## 5. Mathematical adjacencies

### 5.1 Sturmian / Beatty / Ostrowski theory

The AB word should be treated as a mechanical / balanced / Sturmian-type object.

Study active phases via:

- continued fractions of the row slope,
- Ostrowski numeration,
- Beatty partitions,
- balanced gap orderings,
- rotation codings.

Target:

\[
p\in T_{\mathrm{act}}
\quad\Longleftrightarrow\quad
\text{Ostrowski digits of }p\text{ satisfy a finite carry condition.}
\]

Potential theorem:

> Active AB valleys are exactly those phases whose rotation coordinate lies in a small cut window determined by the row convergent data.

### 5.2 2-adic Collatz parity coding

The parity word determines a 2-adic cylinder. The suffix singleton

\[
s\mapsto r_2(s)
\]

should be studied as a triangular map or finite transducer.

Key object:

\[
s\mapsto r_2(s)\bmod 3^o.
\]

Research question:

> For AB-like / Sturmian suffixes, does the transducer output have a constrained carry structure modulo powers of 3?

### 5.3 Inhomogeneous modular avoidance

The selector condition is an interval-avoidance condition in a growing 3-adic modulus:

\[
[\beta_p-r_Q]_{\Pi_p}\ge W_p.
\]

This resembles inhomogeneous Diophantine approximation and modular interval avoidance, but with an important self-coupling: the interval endpoint and the residue are generated by the same segment data.

### 5.4 Cut-and-project viewpoint

Active phases may be viewed as a cut window in a rotation model.

Potential lift:

\[
p
\longmapsto
\left(
 p\alpha\bmod 1,
 r_2(s),
 r_Q\bmod 3^{o_p}
\right).
\]

The harmful middle is then a target window in a mixed real / p-adic space.

### 5.5 S-adic / solenoidal / adelic lift

The natural ambient space is

\[
\mathbb R/\mathbb Z
\times
\mathbb Z_2
\times
\mathbb Z_3,
\]

or an \(S\)-adic solenoid for

\[
S=\{2,3,\infty\}.
\]

The L5-main selector theorem can be viewed as target avoidance in this space.

---

## 6. Proposed research layers

### Layer 0: Off-critical Archimedean regime

Before the mixed selector/carry layers, isolate the rows where the problem is
already essentially Archimedean.

Working interpretation:

```text
critical row space
  = positive-D Diophantine near-miss rows
    with n/u close to log_2 3 from above,
    i.e. the convergent / semiconvergent stress regime

Layer 0
  = rows with u far outside that critical regime
```

This should be the first proof-facing step of the program.

Reason:

```text
the AB minimax theorem is a fixed-row result;
the current repo-level global claim away from near-miss rows is
  AB minimax + known verification,
not the newer selector/carry machinery.
```

So Layer 0 should make explicit what the AB proof and row-envelope work already
buy us before entering the hard near-critical domain.

Tasks:

1. State a clean off-critical row domain in row parameters, using one or more
   of:
   - distance of `n/u` from `log_2 3`,
   - lower bounds on `D = 2^n - 3^u`,
   - non-membership in the convergent / semiconvergent stress families.
2. Record exactly what AB minimax gives there:
   fixed-row minimax, outer reduction to AB rows, and the row envelope for
   `m_A`.
3. Separate the already-discharged cold-row consequence
   `m_A < 2^71 -> AB minimax + Barina excludes cycles`
   from the genuinely open hot-row domain.
4. Test whether a stronger theorem is available in this off-critical region:
   a direct Archimedean floor-loss or centered-defect statement of size `C/n`
   without invoking carry corridors.
5. Define the handoff boundary:

   ```text
   Layer 0 handles off-critical rows;
   Layer 1+ begins only when the row is close enough to the critical
   Diophantine window that AB-envelope arguments stop being decisive.
   ```

Deliverable:

\[
\text{Off-critical row theorem / cold-row-handoff theorem.}
\]

### Layer 1: Pure AB/Sturmian geometry

Study \(w_A\), \(X_A(t)\), \(h_A(t)\), \(m_A\), and \(T_{\mathrm{act}}\) independently of integer admissibility.

Tasks:

1. Express \(w_A\) as a mechanical / Sturmian word in row parameters.
2. Express \(h_A(t)\) as a rotation cocycle or weighted Birkhoff sum.
3. Classify active phases \(T_{\mathrm{act}}\) in Ostrowski coordinates.
4. Relate the rho local ladder lemma to majorization of binary gap vectors.
5. Identify whether active phases lie at block boundaries, long gaps, return times, or special carries.

Deliverable:

\[
\text{AB active-phase theorem.}
\]

### Layer 2: 2-adic singleton transducer

Study the suffix map

\[
s\mapsto r_2(s),
\]

especially modulo powers of 3:

\[
r_2(s)\bmod 3^o.
\]

Tasks:

1. Build exact bit-recursive formulas for \(r_2(s)\).
2. Build a finite transducer for \(r_2(s)\bmod 3^o\).
3. Restrict inputs to AB / near-AB / HSE suffixes.
4. Record output complexity, periods, carries, and residue gaps.
5. Determine whether AB-like suffixes force modular avoidance patterns.

Deliverable:

\[
\text{Transducer model for }r_2(s)\bmod 3^o\text{ on AB-like suffixes.}
\]

### Layer 3: Selector-gap analysis

Study

\[
\Lambda_p-W_p
\]

as the primary mixed invariant.

Tasks:

1. Compute \(\Lambda_p\), \(W_p\), \(\tau_p\), and \(\tau_p-W_p\) across active phases.
2. Add local AB descriptors: block type, valley rank, gap index, neighboring gaps.
3. Add Ostrowski descriptors of \(p\).
4. Search for exact symbolic formulas for \(\Lambda_p-W_p\).
5. Identify whether first-contact always jumps over the harmful window.
6. Separate structural positivity from finite-front exceptions.

Deliverable:

\[
\text{Selector-gap carry invariant, if present.}
\]

### Layer 4: S-adic target-avoidance formulation

Embed active phase data in

\[
\mathbb R/\mathbb Z\times\mathbb Z_2\times\mathbb Z_3.
\]

Tasks:

1. Define a lifted point \(\mathcal P_p\) for each active phase.
2. Define the harmful target window \(\mathcal H_p\).
3. Rephrase selector exclusion as

\[
\mathcal P_p\notin\mathcal H_p.
\]

4. Determine whether the lifted orbit has a cut-and-project or cocycle structure.
5. Look for compactness / limiting-row statements.

Deliverable:

\[
\text{S-adic Sturmian target-avoidance model.}
\]

---

## 7. High-value computational experiments

### Experiment 1: Active-phase table

For each stress row, compute:

\[
p,
\quad
h_A(p),
\quad
m_A,
\quad
\ell_p,
\quad
o_p,
\quad
c_p,
\quad
\Pi_p,
\quad
\alpha_p,
\quad
\beta_p,
\quad
W_p,
\quad
r_Q,
\quad
\tau_p,
\quad
\tau_p-W_p.
\]

Add AB descriptors:

- block index,
- local word window,
- A/B block type,
- preceding and following gap lengths,
- active valley rank,
- Ostrowski digits of \(p\).

Goal:

\[
\text{Find exact predictors of }\tau_p-W_p.
\]

### Experiment 2: Stress rows

Focus on near-critical rows where

\[
\frac{u}{n}\approx\frac{1}{\log_2 3}
\]

from the positive-denominator side.

Prioritize:

- continued-fraction convergents,
- semiconvergents,
- upper near-critical rows,
- rows where \(D=2^n-3^u\) is anomalously small relative to \(2^n\).

Track:

\[
\min_p(\tau_p-W_p),
\quad
\min_p\frac{\tau_p}{W_p},
\quad
\#T_{\mathrm{act}},
\quad
\max_p W_p.
\]

### Experiment 3: First-contact law

As cap depth varies, track the first time the 2-adic singleton approaches an active cap interval.

Question:

> Does first contact always skip over the harmful interval by a positive carry amount?

Record:

\[
\beta_p,
\quad
r_Q,
\quad
\Lambda_p,
\quad
W_p,
\quad
\Lambda_p-W_p,
\quad
\text{local carry data}.
\]

### Experiment 4: D1 residual distribution

For competing upper endpoints \(V_{p,j}=N_{p,j}/Q_{p,j}\), compute exact residuals

\[
N_{p,j}-m_pQ_{p,j}.
\]

Study:

- minimum residual by row,
- which endpoint family is closest,
- relation to active phases,
- relation to AB valley rank,
- relation to continued-fraction carries.

Goal:

\[
\text{Discover the proof mechanism behind D1 endpoint dominance.}
\]

### Experiment 5: Survivor funnel

For large rows, count candidates surviving each routing stage:

\[
\text{low-entry records}
\to
\text{floor gate}
\to
\text{stability gate}
\to
\text{HSE}
\to
\text{terminal-deficit-1}
\to
\text{no absorber}
\to
\text{no ridge}
\to
\text{harmful middle}
\to
\text{selector failure}.
\]

Goal:

> Determine whether routing constraints bypass L5-main in practice.

### Experiment 6: Synthetic complement generation

Generate words deliberately violating the stability branch:

\[
m(w)<f m_A
\]

or

\[
G_A^-(w)>C_{\mathrm{AB}}/n.
\]

Ask:

- Do they force low entries?
- Do they create centered damage?
- Do they fail parity realization?
- Do they trigger local absorbers or ridge damage?
- Can they ever approach selector danger?

Goal:

\[
\text{Clarify L1B complement routing.}
\]

---

## 8. Candidate theorem targets

### Target A: AB active-phase theorem

Describe \(T_{\mathrm{act}}\) explicitly in continued-fraction / Ostrowski coordinates.

Potential form:

\[
p\in T_{\mathrm{act}}
\Longleftrightarrow
\text{a bounded carry condition holds in the Ostrowski expansion of }p.
\]

### Target B: Rho local ladder theorem

Formalize the gap-ordering structure on binary words:

\[
\text{binary gap order}
\Longrightarrow
\rho\text{-profile order},
\]

with AB as the maximizer of the row floor.

Potential connection:

\[
G_A^-(w)
\quad\text{is controlled by first ladder descent from }w_A.
\]

### Target C: Selector-gap positivity theorem

For all active phases in the theorem regime,

\[
\tau_p-W_p\ge 0.
\]

Stronger possible form:

\[
\tau_p-W_p
=
\text{positive carry term}
+
\text{finite-front error}.
\]

### Target D: Transducer avoidance theorem

For AB-like suffixes \(s\), the transducer output

\[
r_2(s)\bmod 3^o
\]

avoids the harmful modular interval determined by the same segment.

### Target E: S-adic target-avoidance theorem

Define a lifted active-phase point

\[
\mathcal P_p\in\mathbb R/\mathbb Z\times\mathbb Z_2\times\mathbb Z_3.
\]

Define a harmful target \(\mathcal H_p\). Prove

\[
\mathcal P_p\notin\mathcal H_p
\]

for all sufficiently large theorem-regime rows, outside a finite certificate set.

---

## 9. Working interpretation

The AB minimax program appears to generate a coherent mixed arithmetic object.

The structure is not simply:

\[
\text{Collatz cycles are hard.}
\]

It is more specifically:

\[
\text{A single finite parity word must simultaneously satisfy}
\]

\[
\boxed{
\text{real AB-envelope stability},
\quad
\text{2-adic parity-cylinder integrality},
\quad
\text{3-adic transported selector compatibility}.
}
\]

The obstruction is concentrated in the mismatch between these coordinates.

The most compact formulation is:

\[
\boxed{
\Lambda_p
=
\left[
\left\lfloor
\frac{3^{o_p}m_A+c_p}{2^{\ell_p}}
\right\rfloor
-
2^{-\ell_p}c_p
\right]_{3^{o_p}}
\notin
[0,W_p-1]
}
\]

for all active phases \(p\).

This suggests the central research question:

\[
\boxed{
\text{Is the Archimedean--S-adic--Sturmian selector gap governed by a hidden carry law?}
}
\]


---

## 10. Selector Lift Gap Framework

Date: 2026-06-27  
Status: conjectural layout / working objects

The floor-phase selector work gives a contained model of the full Archimedean--2-adic--Sturmian obstruction. The useful abstraction is not candidate absence, but bounded Hensel lift.

### 10.1 Core working objects

For each active phase `p`, define:

```math
W_p = \text{harmful window width},
\qquad
h_p \simeq \lceil \log_2 W_p\rceil,
```

```math
R_p = \text{phase AB remainder},
\qquad
s_p = \text{low-depth selector candidate},
```

```math
m_p = \text{required 2-adic modulus depth},
\qquad
D=2^n-3^u.
```

The main invariant is the selector lift gap:

```math
\boxed{
\Delta_p := m_p-v_2(R_p+s_pD).
}
```

The desired obstruction is:

```math
\boxed{\Delta_p>0.}
```

Candidate existence is cheap; long Hensel lift is the obstruction.

### 10.2 Model case: floor phase

The floor phase `p=p^*` is the worked model. See `floor-phase-selector-work.md` for details.

In that case:

```math
R_{p^*}=r,
\qquad
W_{p^*}=L,
\qquad
m_{p^*}=m=n-p^*,
```

and the low-depth candidate is:

```math
s_h=[-rD^{-1}]_{2^{h_0}},
\qquad
h_0=\lceil\log_2 L\rceil.
```

The floor obstruction is:

```math
\Delta_{p^*}=m-v_2(r+s_hD)>0.
```

Empirically, candidate-present cases may lift several bits, but remain far below the required depth `m`.

### 10.3 Conjectural general form

**AB/Sturmian Selector Lift Gap Conjecture.** For every theorem-scope row and every active AB phase `p`, every harmful selector candidate satisfies:

```math
v_2(R_p+s_pD)<m_p.
```

More strongly, the excess lift depth should be controlled by local AB / Ostrowski / Christoffel data:

```math
v_2(R_p+s_pD)-h_p
\leq
B(\mathcal O(p)),
```

where `\mathcal O(p)` is the local symbolic state of the AB phase. The bound should remain far below `m_p-h_p` outside a finite front.

Thus the theoretical hierarchy is:

```text
AB/Sturmian symbolic state O(p)
  -> harmful window W_p and depth h_p
  -> phase remainder R_p and candidate s_p
  -> lift depth v2(R_p+s_pD)
  -> selector lift gap Delta_p
```

### 10.4 Computational object


```text
row n,u
phase p
Ostrowski / Christoffel state O(p)
W_p, h_p
R_p, s_p
candidate_present
v2_lift = v2(R_p+s_pD)
valuation_excess = v2_lift - h_p
Delta_p = m_p - v2_lift
tau_p - W_p
branch status
```

Priority cases are:

```text
smallest Delta_p
largest valuation_excess
candidate-present phases with long lift
tight finite-front cases
```

This reframes the S-adic selector problem as a valuation-bounding problem over AB / Ostrowski states.


---

## 11. Updated Direction: Phase Atlas for General AB Floor Loss

Date: 2026-06-29  
Status: recommended next global program

The terminal floor phase appears to be the most cycle-conducive local region: the Archimedean geometry is tightest, the harmful window is narrow, and the AB candidate is closest to satisfying floor alignment. The later terminal-boundary work suggests this region is nevertheless strongly obstructed by full-depth 2-adic carry repulsion.

This motivates a broader **AB floor-loss phase atlas**.

For each phase `p`, define:

```math
m_p=n-p,
\qquad
M_p=2^{m_p},
```

and identify the dangerous residue or carry window `W_p` for integer floor alignment.

The proposed phase decomposition is:

```text
Outer phases:
  Archimedean floor loss dominates.

Middle phases:
  formal harmful windows may exist, but carry-corridor preimages exit.

Terminal/floor-minimum phase:
  the corridor collapses to zero/top boundary branches, excluded by Lemma F.
```

Suggested report:

```text
--report ab-floor-loss-phase-atlas
--positive-d-only
--max-n 20000
--phase-window full
--phase-center p_star
--phase-radius auto
--state-bits 12
--emit archimedean_bounds,windows,carry_corridors,hit_attempts,loss_reason
```

Per phase, emit:

```text
n,u,p
phase_offset = p-p_star
m = n-p
window_width
window_location
archimedean_margin
residue_eta
distance_to_window
hit_possible_archimedean
hit_possible_2adic
carry_corridor_width
forced_branch_count
max_corridor_persistence
loss_reason
```

Loss reasons:

```text
archimedean_window_empty
archimedean_margin_too_large
2adic_window_miss
carry_corridor_exits
terminal_boundary_repel
finite_front
other
```

The purpose is to determine whether the terminal Lemma F obstruction is the hard endpoint of a larger gradient:

```text
far from p*: real window already lost;
near p*: 2-adic carry corridor lost;
at p*: terminal boundary branch repelled.
```

---

## 12. Updated Direction: Forced Corridor Generalization

The terminal Lemma F branch structure is specific to a boundary window. Outside the terminal floor phase, the harmful window may be internal rather than bottom/top. Therefore the correct generalization is probably not two forced branches `Z/T`, but a finite **forced corridor**.

General template:

```text
dangerous phase window W_p
  -> terminal carry interval I_p
  -> preimage corridor under the carry recurrence
  -> actual carry must remain inside corridor
  -> mismatch or distance-to-corridor cocycle
  -> valuation-depth or corridor-exit obstruction.
```

For a branch/corridor representative `B_i`, define

```math
\Delta_i=\kappa_i-B_i.
```

For a true interval corridor `C_i`, define either

```math
\operatorname{dist}_{2}(\kappa_i,C_i)
```

or a finite family of branch mismatches

```math
\Delta_i^{(r)}=\kappa_i-B_i^{(r)}.
```

The expected obstruction is still moving-depth failure:

```math
v_2(\Delta_i)\not\ge \text{required phase depth}.
```

This makes the terminal-boundary proof a model case of the more general carry-corridor program.

Recommended report:

```text
--report phase-carry-corridor-analysis
--positive-d-only
--max-n 20000
--phase-window around-p-star
--state-bits 12
--corridor-mode interval-preimage
```

Emit:

```text
phase p
window W_p
terminal carry interval I_p
corridor_width_by_depth
branch_count_by_depth
max_corridor_persistence
exit_depth
exit_reason
nearest_forced_branch
Delta_or_distance_profile
```

Key question:

```text
Does every nonterminal phase corridor exit faster than the terminal boundary corridor?
```

If yes, then Lemma F is the hardest local case.

---

## 13. Updated Direction: Lemma F as Local Model

The terminal-boundary work supplies a precise local model of the S-adic obstruction.

Known structure from the model:

```text
1. Boundary danger forces formal branch agreement.
2. Formal branches exist locally; their existence is not the obstruction.
3. The actual carry must shadow the forced branch to growing 2-adic depth.
4. The mismatch Delta satisfies an exact cocycle.
5. Full-bad persistence is short in the certified automaton.
6. Clipped-bad persistence can be long and is not the relevant danger.
7. The key distinction is moving-depth full badness, not fixed-modulus badness.
```

This suggests the following reusable diagnostic for any selector/corridor problem:

```text
1. Identify the formal branch/corridor created by a harmful Archimedean window.
2. Define actual-minus-forced mismatch Delta.
3. Define required depth s_i.
4. Track defect_i = s_i - v2(Delta_i).
5. Prove/certify that defect becomes positive before the harmful lift completes.
```

Candidate general invariant:

```math
\Phi_i=s_i-v_2(\Delta_i)+C(\text{local state}),
```

where `C` is a small correction depending on branch, gap, active flag, beta phase, or residue class.

This updates the earlier question

```text
Is Lambda_p-W_p a hidden carry invariant?
```

to the sharper question:

```text
Is the selector/corridor lift gap governed by a corrected valuation-deficit law?
```

---

## 14. Updated Triage of Earlier Directions

### Still high value

```text
1. AB/Sturmian active-phase geometry.
2. Ostrowski description of active phases.
3. 2-adic carry transducer for AB suffixes.
4. Selector/corridor lift gap analysis.
5. S-adic target-avoidance formulation.
6. Cut-and-project model for active phase data.
7. Finite-state certificates with proof-mining output.
8. Near-bad / full-bad valuation-deficit dynamics.
```

### Needs refinement

```text
1. Selector gap Lambda_p-W_p:
   Still useful, but probably not sufficient alone. It should be paired with lift depth and branch/corridor mismatch.

2. Transducer r_2(s) mod 3^o:
   Still relevant for the older 3-adic selector formulation, but the terminal-boundary work suggests the 2-adic carry-depth version may be more proof-facing.

3. S-adic solenoid:
   Still conceptually natural, but should be grounded in explicit finite carry/corridor objects before abstracting.

4. Synthetic complement generation:
   Still useful, but secondary to phase-atlas and corridor-exit mechanics.
```

### Lower priority / likely insufficient alone

```text
1. Pure terminal gap-pattern enumeration.
2. Pure beta-phase enumeration without actual carry mismatch.
3. Fixed low-modulus badness statistics without full-depth valuation threshold.
4. The naive prefix-branch residue R_i^B, which collapses to Delta.
```

### New high-priority directions

```text
1. Phase atlas: classify floor loss by phase offset.
2. Forced corridor generalization beyond terminal zero/top branches.
3. Valuation-deficit dynamics and Lyapunov/rank mining.
4. Obstruction growth/stabilization across increasing max_n.
5. Family-template classification of bad nodes/edges.
6. Exhaustion theorem for Beatty/Sturmian terminal language.
7. All-gap vs Sturmian-window vs Beatty-observed comparison.
8. SAT/SMT or automaton-minimization proof mining for long bad paths.
```

---

## 15. Revised Working Interpretation

The AB minimax program appears to reveal a coherent mixed arithmetic obstruction.

The original formulation emphasized the simultaneous interaction of

```text
Archimedean AB envelope,
2-adic parity singleton,
Sturmian / Beatty cap geometry,
3-adic transported selector compatibility.
```

The updated formulation is slightly sharper:

```text
Archimedean geometry identifies harmful floor windows.
Beatty/Sturmian geometry controls the support/carry language.
2-adic carry dynamics determines whether the actual integer shadow can remain inside the forced lift corridor.
The obstruction is measured by moving-depth valuation failure against a forced branch or corridor.
```

In compact form:

```text
formal harmful branch/corridor exists
  but
actual AB carry cannot remain glued to it at full required 2-adic depth.
```

This is the current best description of the mechanism exposed by the terminal-boundary work.

It is not yet a full Collatz cycle exclusion proof. It is a structured admissibility framework with a detailed certificate-backed local model in the most cycle-conducive terminal phase.

The next broad goal is to determine whether the same branch/corridor repulsion mechanism explains AB floor loss across the whole phase atlas.
