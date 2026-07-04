# Floor-Phase Selector Work v2

Date: 2026-06-27  
Status: active — consolidated current proof direction

**Purpose.** This note replaces the long append-only working ledger in
`floor-phase-selector-work.md` with a concise, current theorem-facing version of
the floor-phase selector problem. The original note remains the historical
ledger for derivations, failed branches, and data details.

**Current focus.** The floor-phase selector problem is now best viewed as a
terminal 2-adic carry-avoidance problem for an AB/Sturmian Beatty defect path.
The empirical work has done its job: it shows candidate existence is common, but
long Hensel lift to the required depth does not occur. The next work is to find
an algebraic invariant explaining that bounded lift.

---

## 0. Global Integrality Context

For a fixed cyclic parity word `b` of length `n` and odd count `u`, the rational
cycle exists automatically. The integer problem is lattice membership.

The sparse matrix / Smith normal form viewpoint gives:

```math
\mathbb Z^n/A_b\mathbb Z^n\cong \mathbb Z/|2^n-3^u|\mathbb Z.
```

Thus fixed-word integrality is a single cyclic obstruction:

```math
D=2^n-3^u \mid \rho_k(b).
```

Equivalently, if one coordinate of the rational cycle is integral, all
coordinates are integral. Integrality is not an independent coordinate-by-
coordinate condition; it is membership in one cyclic quotient `Z/DZ`.

This is fundamental for the floor-phase selector problem. We are not trying to
repair one bad coordinate independently. We are testing whether the AB floor
phase can satisfy the same global cyclic obstruction that would force the whole
cycle into the integer lattice.

Reference context: `../archive/theoretical-overview-map.md` for historical
background; use `../abc-program-directions.md` for the current active framing.

---

## 1. Floor-Phase Problem

Let `p*` be the AB floor-minimum phase:

```math
A_{p^*}=m_A,
\qquad
h_A(p^*)=0.
```

At this phase, the D1/lower-band side is not the bottleneck. The problem is the
selector condition:

```math
H_{p^*}=\varnothing.
```

The theorem target is:

```text
For all theorem-scope rows (n,u), n>35, the AB floor phase p* has no harmful
selector hit.
```

This is a contained model of the broader IAP obstruction: AB/Sturmian real
structure supplies the best Archimedean phase, while integer admissibility
requires deep 2-adic alignment. The current evidence says shallow alignment can
occur, but deep alignment fails.

---

## 2. Normal Form

Define:

```math
D=2^n-3^u,
\qquad
N=m_A D=\rho_A^{\min},
```

```math
N=hD+r,
\qquad
h=\lfloor m_A\rfloor,
\qquad
0\le r<D.
```

Let:

```math
m=n-p^*,
\qquad
M=2^m,
\qquad
L=\left\lceil \frac{11h}{100n}\right\rceil.
```

The proved selector reduction is:

```math
H_{p^*}=\varnothing
\quad\Longleftrightarrow\quad
[r3^{-u}]_M\ge L.
```

Equivalently, failure is:

```math
\exists\,0\le s<L:
\qquad
r\equiv 3^u s\pmod M.
```

Using `3^u \equiv -D (mod M)`, this becomes:

```math
\exists\,0\le s<L:
\qquad
r+sD\equiv0\pmod {2^m}.
```

So the floor phase is safe iff:

```math
\boxed{
\forall\,0\le s<L,
\qquad
v_2(r+sD)<m.
}
```

The low-depth Hensel compression gives at most one candidate at the window scale.
Let:

```math
h_0=\lceil\log_2 L\rceil
\quad(L\le1\Rightarrow h_0=0),
\qquad
q=2^{h_0},
```

```math
s_h=[-rD^{-1}]_q.
```

Candidate-present condition:

```math
s_h<L.
```

If `s_h >= L`, the row is closed at low depth. If `s_h<L`, the only possible
failure is:

```math
v_2(r+s_hD)\ge m.
```

Thus the live theorem target is:

```math
\boxed{
s_h<L\Longrightarrow v_2(r+s_hD)<m.
}
```

---

## 3. Selector Lift Gap

Define:

```math
v_2^{\rm lift}=v_2(r+s_hD),
```

```math
\delta=v_2^{\rm lift}-h_0,
\qquad
\Delta=m-v_2^{\rm lift}.
```

Here:

- `delta` is valuation excess beyond the low-depth candidate scale;
- `Delta` is the selector lift gap;
- the floor theorem is exactly `Delta>0` for all candidate-present rows.

Current empirical picture from the consolidated runs:

```text
candidate absence occurs but is not the main mechanism;
one-bit failure is false;
candidate-present rows may lift several bits;
observed lift remains far below m;
tight slack appears confined to a finite small-m front.
```

Therefore the proof direction is not candidate absence. It is bounded Hensel
lift:

```math
v_2(r+s_hD)=h_0+\delta
\quad\text{with}\quad
h_0+\delta<m.
```

The large-row theorem should explain why `delta` is controlled by AB/Sturmian /
Ostrowski carry structure and cannot grow on the scale of `m`.

---

## 4. Real Floor Versus 2-Adic Floor

The key algebraic rewrite is to compare two representatives of the same rational
quantity `N/D`.

Since `N=hD+r`, the failure congruence

```math
r+sD\equiv0\pmod {2^m}
```

is equivalent to:

```math
N+(s-h)D\equiv0\pmod {2^m}.
```

Let:

```math
\Theta_k=[ND^{-1}]_{2^k}.
```

Then floor failure is exactly:

```math
\boxed{
\Theta_m\in [h-L+1,\,h].
}
```

This is the clean phase-mismatch form:

```text
h is the ordinary real floor of N/D;
Theta_m is the 2-adic representative of N/D at depth m;
failure requires the 2-adic floor representative to land in the tiny real
window immediately below h.
```

Equivalently, define the defect path:

```math
\eta_k=[ND^{-1}-h]_{2^k}=[rD^{-1}]_{2^k}.
```

With signed representatives `eta_k^pm`, floor failure is:

```math
\boxed{
\eta_m^{\pm}\in[-L+1,0].
}
```

So the floor selector theorem becomes terminal short-interval avoidance for the
2-adic defect path.

---

## 5. AB Beatty Defect Path

For `k <= n`,

```math
D=2^n-3^u\equiv -3^u\pmod {2^k},
\qquad
D^{-1}\equiv -3^{-u}\pmod {2^k}.
```

Hence:

```math
\eta_k=[-N3^{-u}-h]_{2^k}.
```

The AB/Sturmian structure enters through the Beatty support positions:

```math
q_j=\left\lfloor \frac{jn}{u}\right\rfloor.
```

Using the AB Beatty expansion for `N3^{-u}`, the defect path has the form:

```math
\boxed{
\eta_k=
\left[
-h-
\sum_{q_j<k}2^{q_j}[3^{-1-j}]_{2^{k-q_j}}
\right]_{2^k}.
}
```

This is the current best algebraic object. It converts the floor selector
problem into a carry problem over AB/Sturmian Beatty support.

The theorem target is:

```math
\boxed{
\eta_m^{\pm}\notin[-L+1,0].
}
```

Interpretation:

```text
The AB/Sturmian Beatty carry path may shadow the terminal interval briefly, but
it cannot terminate inside the Archimedean floor window at depth m.
```

---

## 6. Terminal Carry / Final-Gap Focus

The full path `eta_k` is long, but terminal behavior should be controlled by the
last Beatty support positions below `m`.

Let `J=J(m)` be defined by:

```math
q_J<m\le q_{J+1}.
```

The terminal gap data is:

```math
m-q_J,
\qquad
q_J-q_{J-1},
\qquad
q_{J-1}-q_{J-2},
\dots
```

This final-gap pattern should be treated as the local Ostrowski/Christoffel
state controlling terminal carry.

Candidate carry invariants:

```text
J such that q_J < m <= q_{J+1}
last gap m - q_J
last 20 Beatty gaps below m
the signed terminal value eta_m^pm
signed distance from eta_m^pm to [-L+1,0]
first exit depth from the terminal branch
last re-entry depth, if any
carry parity at q_J and q_{J-1}
Ostrowski state of m relative to the q_j ladder
Christoffel parent / scaling-family label
```

The hoped-for large-row lemma is a terminal carry-exclusion statement:

```text
The final Beatty/Ostrowski gap pattern below m forces eta_m^pm outside
[-L+1,0].
```

---

## 7. Current Proof Architecture

The floor-phase proof should now be organized as:

```text
1. Algebraic equivalence:
   H_{p*} nonempty iff eta_m^pm lies in [-L+1,0].

2. Low-depth Hensel compression:
   failure has at most one candidate s_h at scale h0=ceil(log2 L).

3. Finite front:
   directly certify rows with small m or very small slack.

4. Large-row theorem:
   prove the AB Beatty defect path cannot terminate inside the short interval.

5. Optional generalization:
   identify the same selector lift gap mechanism for non-floor phases.
```

The large-row theorem should avoid relying on more sweeps. The data suggests the
right invariant; the proof must now explain it algebraically.

---

## 8. What Is Proved / Reduced / Open

### Proved or exact reductions

```text
- SNF/cyclic quotient: integrality is one Z/DZ obstruction.
- If one cycle coordinate is integral, all coordinates are integral.
- Floor selector reduction to [r3^{-u}]_M >= L.
- Failure equivalently exists s<L with r+sD == 0 mod 2^m.
- Low-depth Hensel compression to candidate s_h.
- Failure equivalently eta_m^pm in [-L+1,0].
- eta_k = [-N3^{-u}-h] mod 2^k for k<=n.
```

### Empirically supported

```text
- No floor selector violations in tested theorem-scope rows.
- Candidate-present rows are common.
- One-bit obstruction is false.
- Valuation excess delta is small in tested ranges.
- Small slack appears to belong to a finite small-m front.
- High-delta rows are not close to violation because m is much larger.
```

### Main open theorem target

```math
\eta_m^{\pm}\notin[-L+1,0]
```

or equivalently:

```math
s_h<L\Longrightarrow v_2(r+s_hD)<m.
```

### Main algebraic gap

Find a Beatty/Ostrowski carry invariant that forces terminal avoidance at
`k=m`.

---

## 9. Immediate Agent Tasks

### 9.1 Beatty defect-path extractor

Add a report mode to `tools/probe_floor_phase_selector.py` for selected rows:

```text
--report beatty-defect-path
--top-k 100
```

Run on:

```text
tight-slack rows
high-delta rows
candidate-absent rows
representative large rows
```

For each selected row, output:

```text
n,u,epsilon,p_star,m,h,L,h0,s_h
v2_lift,delta,slack
eta_m_unsigned
eta_m_signed
terminal_interval_left = -L+1
terminal_interval_right = 0
signed_distance_to_terminal_interval
J with q_J < m <= q_{J+1}
last_gap = m - q_J
last_20_q_values_below_m
last_20_gaps_below_m
first_exit_depth_from_terminal_branch
last_reentry_depth_if_any
```

If feasible, output partial carry states near terminal depth:

```text
k, eta_k_signed, in_terminal_interval, nearest_q_support, gap_to_previous_q
```

for:

```text
k in {q_J, q_J+1, ..., min(m, q_J+200)}
```

and for a short window ending at `m`:

```text
k in {max(0,m-200), ..., m}
```

Use exact integer arithmetic. Store very large residues as decimal strings.

### 9.2 Symbolic classification

For the same selected rows, extract if available:

```text
continued-fraction convergent / semiconvergent label
Ostrowski representation of m relative to the q_j ladder
Christoffel decomposition parent
whether row is a scaling multiple of an earlier high-delta row
local AB block around p*
```

Do not build a large symbolic system prematurely. First expose enough structure
to see whether terminal carry exclusion is controlled by the final gaps, by
Christoffel parentage, or by another small state.

---

## 10. Open Exploration Options To Preserve

The current focus is the AB Beatty defect path, but the following branches remain
potentially useful.

### 10.1 Candidate absence branch

Rows with `s_h>=L` are closed at low depth. This is not the main mechanism, but
candidate absence may correspond to clean Ostrowski states and could give a
secondary theorem branch.

### 10.2 Bounded-lift branch

Instead of terminal carry exclusion directly, prove:

```math
v_2(r+s_hD)\le h_0+B(\mathcal O(p^*))
```

with `B` controlled by local AB/Ostrowski state, then show
`h_0+B<m` outside a finite front.

### 10.3 Real / 2-adic phase coordinate

A tentative normalized 2-adic phase coordinate is:

```math
\phi^{(2)}_k=[rD^{-1}]_{2^k}/2^k.
```

This may be useful for visualization against AB/Sturmian phase, but it is not
currently the proof object. The proof object is the signed terminal defect
`eta_m^pm` and its distance from `[-L+1,0]`.

### 10.4 General phase lift gap

The likely IAP-level generalization is:

```math
\Delta_p=m_p-v_2(R_p+s_pD)>0.
```

The floor phase is the model case:

```math
R_{p^*}=r,
\qquad
s_{p^*}=s_h,
\qquad
m_{p^*}=m.
```

If the floor proof succeeds via terminal carry exclusion, try to identify the
corresponding `R_p`, `s_p`, and defect path for general phases.

---

## 11. Working Summary

The floor-phase selector problem is now reduced to a precise algebraic mismatch:

```text
AB/Sturmian real structure chooses h=floor(N/D).
Integer admissibility requires the 2-adic representative [ND^{-1}]_{2^m}
inside a tiny window below h.
The AB Beatty defect path eta_k describes this representative exactly.
The theorem is that eta_m does not terminate in the harmful window.
```

The current best proof direction is:

```text
finite-front certification
+
terminal Beatty/Ostrowski carry exclusion at depth m.
```

---

## 12. Carry-Test Comparison and Proof Direction

The recent carry-testing work sharpens the proof object beyond what is already
captured in the selector-window reduction above.

### 12.1 What the carry tests add

The strongest new evidence is in the selector-transition grid and adversarial
cap-residue probes, especially on the near-convergent rows `(485,306)` and
`(1539,971)`.

- In `working_data/l5_selector_transition_grid_2row_summary_20260624.md`, the
  tested cap range `12..24` has `0` selector hits, `288/288` exact selector
  certificates, `288/288` prefix residue identities, and `288/288` corrected
  beta carry checks.
- In `working_data/l5_selector_transition_grid_2row_B20_20260624.md`, the
  closest outside records are still far from the harmful middle. The relevant
  rows stay on the outside/right side, not inside the interval.
- In the adversarial cap-residue probes on the same rows, the same shape
  persists: zero selector hits, no harmful-middle membership, and positive
  gap margins throughout the tested cap range.

This is not yet a theorem, but it is more specific than the older "candidate
presence" story. The transition-grid work shows that the relevant carry
certificate is stable under cap-bit variation, and that the endpoint correction
is encoded by a persistent prefix residue class.

### 12.2 Comparison with the existing explorations

- `docs/research/l5-selector-separation-equivalence.md` isolates the exact
  interval-residue mismatch at the active cap endpoint.
- `docs/research/d1-d3-pivot-and-selector-crux.md` shows the same selector
  obstruction from the L5-main routing side.
- The new carry work adds a stronger lens: the endpoint mismatch is not just an
  interval fact, it is a carry-stable prefix identity.

So the proof object should now be viewed as:

```text
AB Beatty defect path
+
terminal carry state
+
stable prefix/corrected-beta identity
```

This is the narrowest formulation that matches both the algebra and the data.

### 12.3 Highest-leverage next steps

1. Add a dedicated carry-state extractor for the floor probe that reports
   `eta_k`, the terminal gap ladder below `m`, and the signed distance of
   `eta_m^pm` from `[-L+1, 0]`.
2. Run that extractor on the current floor-phase stress set and the near-
   convergent rows used in the transition-grid work, so the same terminal state
   language can be compared directly.
3. Test whether the final Beatty/Ostrowski gap pattern below `m` determines the
   corrected beta carry class or the side of `eta_m^pm`.
4. If that relation is stable, formalize a small-state terminal carry lemma
   before trying to prove a broad bounded-lift bound.

---

## 13. First Terminal Carry Extraction Run

Date: 2026-06-27  
Artifact: `working_data/floor_phase_selector_20260627_beatty_defect_path_n500.md`

The new extractor was run on the current stress rows `(89,56)`, `(145,91)`,
`(233,147)`, `(485,306)`, and `(1539,971)`.

Observed shape:

- every row stayed outside the terminal interval in the sampled window;
- the sampled terminal interval was `[0,0]` for the small-front rows and
  `[-2,0]`, `[-16,0]`, `[-17,0]` for the deeper rows;
- the last Beatty support gaps below `m` settled into the same local pattern
  ending in alternating `1,2`-type spacing;
- no sampled row showed a re-entry into the terminal interval near `m`.

This is weaker than a proof, but it is useful because it narrows the likely
invariant:

```text
terminal carry exclusion should be phrased as a local Beatty-gap state
statement, not just as a one-shot low-bit Hensel candidate test.
```

The immediate next proof-friendly refinement is to compute the same terminal
window for the near-convergent rows already used in the selector-transition grid
and see whether the final gap state correlates with the corrected beta carry
class.

---

## 14. Canonical Positive-D Row in the 10^3 Range

The canonical convergent table shows that the nearest usable positive-D row in
the `10^3` range is actually the semiconvergent `(1539,971)`:

- `(1054,665)` is the true convergent near this scale, but `D_positive=False`;
- `(1539,971)` is the first nearby positive-D row and is already the clean
  stress row used in the earlier selector-transition work.

That makes `(1539,971)` the right deep-exploration target for the current line
of attack.

### 14.1 What the deep run shows

Artifact: `working_data/floor_phase_selector_1539_971_beatty_defect_path_n500.md`

- terminal interval: `[-17, 0]`
- `eta_m` signed: a large negative residue, far outside the terminal window
- last 20 Beatty gaps below `m`: the same local `1,2,1,2,2,...` pattern seen in
  the smaller stress rows
- no exit/re-entry event near the terminal depth

So the deep row does not change the qualitative picture. It only confirms that
the terminal-state pattern is stable at a much larger depth:

```text
same final Beatty-gap state
+
same no-reentry behavior
+
much larger distance from the terminal interval
```

### 14.2 Comparison with the selector-transition grid

This row is the same row family that showed:

- zero selector hits across the tested cap-bit range;
- `288/288` corrected beta carry checks and prefix residue identities in the
  summarized transition-grid run;
- stable outside/right-side placement rather than harmful-middle membership.

The new floor extractor is therefore consistent with the earlier carry-testing
evidence. The remaining unknown is not whether the row is locally stable. The
unknown is the structural reason that this stable terminal state cannot flip
into a harmful interval at depth `m`.

---

## 15. Mixed-Sign Three-Row Run

Date: 2026-06-27  
Artifact: `working_data/floor_phase_selector_1054_1539_2593_beatty_defect_path_n500.md`

This run used three canonical rows from the convergent table:

- `(1054,665)` as the negative-denominator case
- `(1539,971)` as the first nearby positive-D row
- `(2593,1636)` as the next positive-D row in the same family

### 15.1 Negative branch

Row `(1054,665)` is the first convergent in this neighborhood, but it has
`D_positive=False`. The probe now classifies it as the `negative-denominator
branch` and keeps the signed defect-path record without forcing it through the
positive-window Hensel story.

The useful point is not that the positive-regime terminal interval applies
unchanged. The useful point is that the same local Beatty gap state can still be
recorded, and the branch is visibly separate.

### 15.2 Positive rows

Rows `(1539,971)` and `(2593,1636)` both behave like the earlier stress rows:

- the Beatty gap tail below `m` is again the same `1,2,1,2,2,...` local pattern;
- no exit/re-entry event appears near the terminal depth;
- the signed terminal defect stays far outside the forbidden window.

For `(2593,1636)`, the terminal defect is much larger in absolute size, which is
what we want from a deeper row. The qualitative state is unchanged, but the
terminal distance is not drifting toward the interval.

### 15.3 Working inference

The mixed-sign run suggests the next proof object should be a sign-aware
terminal-state lemma:

```text
negative branch: separate, sign-flipped bookkeeping
positive branch: same Beatty-gap tail, same no-reentry behavior, same carry class
```

That is the best compact form for continuing the proof work across both cycle
signs outside the current scale window.

---

## 16. Final Comparison Pair

Date: 2026-06-27  
Artifact: `working_data/floor_phase_selector_569_3647_beatty_defect_path_n500.md`

This run paired:

- `(569,359)` as a nearby negative-D canonical row
- `(3647,2301)` as the next positive-D semiconvergent in the same family

### 16.1 Negative row

Row `(569,359)` is now explicitly separated as the negative branch. The probe
does not force the positive-window Hensel story onto it. That is the correct
behavior for the branch-comparison work.

The useful data is that the same local Beatty gap tail still appears:

- last 20 gaps below `m`: `1,2,1,2,2,1,2,1,2,1,2,2,1,2,1,2,2,1,2,1`
- no exit/re-entry event near the terminal depth

So the branch split is clean, but the tail pattern is still the same.

### 16.2 Positive row

Row `(3647,2301)` again shows:

- the same terminal gap tail below `m`;
- no re-entry into the terminal window;
- a very large signed terminal defect far outside the forbidden interval.

This is the strongest confirmation so far that the local terminal state is not
an accident of one row family. The sign regime changes, but the gap tail and the
no-reentry shape persist.


### 16.3 Working inference

The comparison now points to a more precise invariant candidate:

```text
branch sign controls bookkeeping
Beatty terminal gap state controls the carry geometry
```

That is the form the next proof push should try to isolate and prove.

---

## 17. Proposed Theoretical Push: Terminal Carry Rigidity

Date: 2026-06-27  
Status: conjectural proof route / agent-facing lemma chain

The current data suggests the floor-selector obstruction should be pushed as a terminal carry rigidity theorem, not as another numerical bounded-lift claim.

Working principle:

```text
branch sign controls bookkeeping;
Beatty terminal gap state controls carry geometry;
corrected-beta/prefix carry class may be the finite-state witness;
terminal defect stays outside the harmful window.
```

### 17.1 The theorem target

Recall:

```math
\eta_k=[ND^{-1}-h]_{2^k}=[rD^{-1}]_{2^k}.
```

For `k <= n`:

```math
\eta_k=[-N3^{-u}-h]_{2^k}.
```

Using the AB Beatty expansion:

```math
\eta_k=
\left[
-h-
\sum_{q_j<k}2^{q_j}[3^{-1-j}]_{2^{k-q_j}}
\right]_{2^k},
\qquad
q_j=\left\lfloor \frac{jn}{u}\right\rfloor.
```

Floor failure is exactly:

```math
\eta_m^{\pm}\in[-L+1,0],
\qquad
m=n-p^*.
```

The desired theorem is therefore:

```math
\boxed{\eta_m^{\pm}\notin[-L+1,0].}
```

The strengthened large-row form suggested by the tests is:

```math
\operatorname{dist}(\eta_m^{\pm},[-L+1,0])\gg L
```

outside a finite front, at least on the positive-`D` branch.

### 17.2 Terminal Beatty state

Let `J=J(m)` be defined by:

```math
q_J<m\le q_{J+1}.
```

Define the terminal Beatty state at radius `R`:

```math
\mathcal T_R(m)
=
\left(
  m-q_J,
  q_J-q_{J-1},
  q_{J-1}-q_{J-2},
  \dots,
  q_{J-R+1}-q_{J-R}
\right).
```

The repeated observed terminal tail

```text
1,2,1,2,2,1,2,1,2,1,2,2,...
```

should be treated as a Sturmian/Ostrowski cylinder, not as row-specific noise.

Conjectural role:

```text
terminal Beatty state T_R(m)
  -> corrected-beta / prefix carry class
  -> signed side of eta_m^pm
  -> exclusion from [-L+1,0]
```

### 17.3 Lemma chain to attempt

#### Lemma A — signed-window equivalence

Prove with all sign conventions explicit:

```math
H_{p^*}\ne\varnothing
\quad\Longleftrightarrow\quad
\eta_m^{\pm}\in[-L+1,0].
```

This is the exact floor-selector equivalence and must be the foundation of the proof.

#### Lemma B — terminal Beatty decomposition

Split the Beatty defect path into old support plus terminal support. For fixed `R`, with `J` as above:

```math
\eta_m
=
\left[
-h
-
\sum_{q_j\le q_{J-R}}2^{q_j}[3^{-1-j}]_{2^{m-q_j}}
-
\sum_{i=0}^{R-1}2^{q_{J-i}}[3^{-1-(J-i)}]_{2^{m-q_{J-i}}}
\right]_{2^m}.
```

The second sum is controlled by the terminal gap word. The proof task is to identify what part of the first sum survives as a small carry state rather than as uncontrolled history.

#### Lemma C — finite carry transition

Define a terminal carry state `C_i` advanced by the Beatty gap

```math
g_i=q_i-q_{i-1}\in\{1,2\}.
```

Seek transition maps:

```math
C_{i+1}=T_{g_i}(C_i),
\qquad g_i\in\{1,2\}.
```

Only two transitions should be needed. The observed terminal word then gives a finite composition:

```math
T_1T_2T_1T_2T_2\cdots.
```

The corrected-beta carry class from earlier selector-transition work is the likely compressed version of `C_i`.

#### Lemma D — terminal-state avoidance

Show that allowed AB/Sturmian terminal states never map into the harmful signed interval:

```math
C_{\rm terminal}\in\mathcal S_{\rm safe}
\quad\Longrightarrow\quad
\eta_m^{\pm}\notin[-L+1,0].
```

If `S_safe` is finite and all theorem-scope terminal states land in it, the floor-selector theorem becomes a finite-state carry exclusion plus finite-front certification.

### 17.4 Branch sign bookkeeping

The sign of `D=2^n-3^u` should be split before proving terminal avoidance.

Positive branch:

```math
D>0,
\qquad
D^{-1}\equiv-3^{-u}\pmod{2^k},
\qquad
\eta_m^{\pm}\notin[-L+1,0].
```

Negative branch:

```text
Do not force the positive-window Hensel story unchanged.
Keep the same Beatty terminal gap record, but use sign-flipped or separately transported interval bookkeeping.
```

Current mixed-sign runs suggest:

```text
branch sign controls orientation/bookkeeping;
terminal Beatty gap state persists across branches.
```

### 17.5 Candidate invariant

Define a reduced terminal carry state:

```math
\Gamma_R(n,u)
=
\left(
  m-q_J,
  g_J,g_{J-1},\dots,g_{J-R+1},
  \beta_{\rm corr}
\right),
```

where `beta_corr` is the corrected-beta carry class from the selector-transition work, if available.

Target theorem:

```math
\Gamma_R(n,u)\in\mathcal S_{\rm safe}
\quad\Longrightarrow\quad
\eta_m^{\pm}\notin[-L+1,0].
```

Agent task: identify the smallest `R` and smallest carry class data needed so that the implication is stable on the known stress rows.

### 17.6 Proof strategy summary

```text
1. Prove exact signed-window equivalence.
2. Derive terminal Beatty decomposition.
3. Compress terminal updates into two gap transitions T_1,T_2.
4. Relate the resulting state to corrected-beta/prefix carry identities.
5. Prove safe terminal states avoid [-L+1,0].
6. Certify finite front and handle D<0 branch separately.
```

This is the preferred theoretical route from current numerical evidence to a large-row theorem.

### 17.7 Terminal-carry run statistics

Two `terminal-carry` probe runs were executed on the previously tested rows
`(89,56)`, `(145,91)`, `(233,147)`, `(485,306)`, `(1539,971)`, `(1054,665)`,
and the additional higher row `(2593,1636)`.

#### Core category counts

```text
total rows tested: 7
positive-D rows: 6
negative-D rows: 1
candidate-present rows: 3
candidate-absent rows: 3
signed-window-ok rows: 6
FC violations observed: 0
```

#### Terminal-side outcomes

```text
eta_side counts across all runs:
  inside: 1
  left_negative: 4
  right_positive: 2
```

#### Candidate-present rows

```text
(89,56):      D_sign=1,  s_h=0,  v2_lift=0,  delta=0,  slack=60,   eta_side=left_negative
(145,91):     D_sign=1,  s_h=0,  v2_lift=1,  delta=1,  slack=48,   eta_side=left_negative
(2593,1636):  D_sign=1,  s_h=14, v2_lift=5,  delta=0,  slack=1532, eta_side=right_positive
```

#### Candidate-absent rows

```text
(233,147):    D_sign=1,  s_h=3,  candidate_present=0, eta_side=left_negative
(485,306):    D_sign=1,  s_h=31, candidate_present=0, eta_side=right_positive
(1539,971):   D_sign=1,  s_h=19, candidate_present=0, eta_side=left_negative
```

#### Negative-denominator row

```text
(1054,665):   D_sign=-1, L=-382, candidate_present=0, eta_side=inside
```

#### Takeaway

The tested positive-D stress rows all satisfy the terminal-carry exclusion
condition with no observed harmful-window hit. The terminal defect state splits
cleanly into the same three coarse categories used in the proof notes:

```text
candidate present + safe terminal distance
candidate absent
negative-D bookkeeping branch
```

The higher positive-D row `(2593,1636)` behaves like the cleaner large-row
cases: candidate present, large slack, and a very large positive signed
distance to the harmful interval. The only inside-classified row in this set is
the negative-denominator branch `(1054,665)`, which remains a bookkeeping case
rather than a positive-D obstruction.

### 17.8 Immediate carry-check addendum

The terminal-carry probe now reports the additional large-state checks requested
in Lemma D form:

```text
d0 = m - q_J
q_J
finite_front_flag
kappa_J_unsigned
sigma_J_signed
a_J = eta_m_unsigned mod 2^q_J
extreme_carry_flag
top_extreme_flag
zero_extreme_flag
```

Quick verification on the positive-D row `(233,147)` produced:

```text
finite_front_flag = false
kappa_J_unsigned = 2
sigma_J_signed = 2
a_J = 19844580357341076535819298009839091981371645
extreme_carry_flag = false
top_extreme_flag = false
zero_extreme_flag = false
```

This is the intended large-row shape for the new report fields: a non-extreme
terminal carry class with the finite-front condition already absent, and the
higher-row extension confirms that the same shape persists through the next
canonical block.

### 17.9 Positive-D sweep with extreme-carry checks through 6809

A positive-D-only `terminal-carry` sweep was run on the canonical row block
through `(6809,4296)`, merging the original 7-row sample with the next 3-row
extension. Negative rows were excluded as requested.

```text
(89,56), (145,91), (233,147), (485,306), (1539,971), (2593,1636), (3647,2301),
(4701,2966), (5755,3631), (6809,4296)
```

#### Core counts

```text
total rows tested: 10
positive-D rows: 10
candidate-present rows: 6
candidate-absent rows: 4
finite_front_flag true: 0
top_extreme_flag true: 2
zero_extreme_flag true: 0
extreme_carry_flag true: 4
FC violations observed: 0
```

#### Row-level outcome

```text
(89,56):     sigma_J_signed=-1, finite_front_flag=0, top_extreme_flag=true
(145,91):    sigma_J_signed=-1, finite_front_flag=0, top_extreme_flag=true
(233,147):   sigma_J_signed=2,  finite_front_flag=0, extreme_carry_flag=false
(485,306):   sigma_J_signed=1,  finite_front_flag=0, extreme_carry_flag=false
(1539,971):  sigma_J_signed=2,  finite_front_flag=0, extreme_carry_flag=false
(2593,1636): sigma_J_signed=0,  finite_front_flag=0, extreme_carry_flag=true
(3647,2301): sigma_J_signed=0,  finite_front_flag=0, extreme_carry_flag=true
(4701,2966): sigma_J_signed=0,  finite_front_flag=0, extreme_carry_flag=false
(5755,3631): sigma_J_signed=2,  finite_front_flag=0, extreme_carry_flag=false
(6809,4296): sigma_J_signed=0,  finite_front_flag=0, extreme_carry_flag=false
```

#### Immediate interpretation

The finite-front condition is absent on every tested positive-D row. The two
small rows `(89,56)` and `(145,91)` still hit the top extreme carry
`sigma_J=-1`, while the rows `(2593,1636)` and `(3647,2301)` hit the
zero-signed carry class `sigma_J=0` without triggering the `zero_extreme_flag`
because their `a_J` values are nonzero. The higher rows
`(4701,2966)`, `(5755,3631)`, and `(6809,4296)` stayed non-extreme as well,
giving a clean extension of the positive-D sample through the next canonical
row block.

So the current data do **not** yet support the stronger statement
`extreme_carry_flag = false outside finite front`. What it does support is a
clean separation between:

```text
top extreme: sigma_J = -1
zero-signed carry: sigma_J = 0 with a_J != 0
ordinary interior carry: sigma_J not in {-1,0}
```

That makes `sigma_J` the right terminal-state discriminator, but the zero-signed
class still survives on larger positive-D rows and needs a finer exclusion
argument if the stronger Lemma D target is to hold.

#### Positive-D extension through 17349

A second positive-D-only `terminal-carry` pass extended the same canonical row
sequence through `(17349,10946)`. The next ten positive-D rows after
`(6809,4296)` were:

```text
(7863,4961), (8917,5626), (9971,6291), (11025,6956), (12079,7621),
(13133,8286), (14187,8951), (15241,9616), (16295,10281), (17349,10946)
```

#### Core counts

```text
total rows tested: 10
positive-D rows: 10
candidate-present rows: 6
candidate-absent rows: 4
finite_front_flag true: 0
top_extreme_flag true: 2
zero_extreme_flag true: 0
extreme_carry_flag true: 7
FC violations observed: 0
```

#### Row-level outcome

```text
(7863,4961):  sigma_J_signed=0,  finite_front_flag=0, extreme_carry_flag=true
(8917,5626):  sigma_J_signed=0,  finite_front_flag=0, extreme_carry_flag=true
(9971,6291):  sigma_J_signed=2,  finite_front_flag=0, extreme_carry_flag=false
(11025,6956): sigma_J_signed=0,  finite_front_flag=0, extreme_carry_flag=true
(12079,7621): sigma_J_signed=0,  finite_front_flag=0, extreme_carry_flag=true
(13133,8286): sigma_J_signed=2,  finite_front_flag=0, extreme_carry_flag=false
(14187,8951): sigma_J_signed=0,  finite_front_flag=0, extreme_carry_flag=true
(15241,9616): sigma_J_signed=1,  finite_front_flag=0, extreme_carry_flag=false
(16295,10281): sigma_J_signed=-1, finite_front_flag=0, extreme_carry_flag=true
(17349,10946): sigma_J_signed=-1, finite_front_flag=0, extreme_carry_flag=true
```

#### Update

The extension keeps the same exact-arithmetic behavior and did not surface any
numerical precision issues. The float diagnostics remained incidental; no
fallback to higher-precision floating arithmetic was needed. The main new signal
is that the `sigma_J_signed = 0` class continues to recur at larger rows, while
the top extreme `sigma_J_signed = -1` also reappears near the end of the block.

### 17.11 Boundary-lock falsification run

The new `boundary-lock-falsification` report mode was run on the canonical
positive-D theorem-scope rows with `--max-n 50000`.

```text
rows tested: 33
positive-D rows: 33
boundary flags: 0
```

Output files:

```text
working_data/floor_phase_boundary_lock_falsification_n50000.csv
working_data/floor_phase_boundary_lock_extremes_n50000.csv
```

Interpretation:

```text
No zero_boundary_flag or top_boundary_flag occurred in the tested sample.
The current canonical data therefore falsify neither boundary branch.
The ranked extreme table is nonempty, but every selected row remains boundary-safe.
```

#### Collected summary data

```text
rows tested: 33
candidate-present rows: 23
candidate-absent rows: 10
finite_front_flag true: 0
sigma_J == 0 rows: 15
sigma_J == -1 rows: 6
zero_boundary_flag: 0
top_boundary_flag: 0
max zero_suffix_q_span: 8
max top_suffix_q_span: 4
min zero_margin: 1
min top_margin: 1
```

Representative boundary-nearest rows:

```text
largest zero_suffix_q_span: (4701,2966)
largest top_suffix_q_span: (17349,10946)
smallest zero_margin: (5,3)
smallest top_margin: (46,29)
```
