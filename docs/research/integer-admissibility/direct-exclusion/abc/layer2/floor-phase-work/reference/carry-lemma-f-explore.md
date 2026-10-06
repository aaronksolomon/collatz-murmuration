

# Lemma F Exploration Note — Terminal Carry Obstruction Mechanics

Date: 2026-06-28  
Status: exploratory program / proof-discovery roadmap

## 0. Purpose

This note collects possible exploration pathways for understanding **Lemma F**, the symbolic terminal-carry obstruction used in the terminal boundary exclusion proof.

The current proof route has reduced floor-selector failure to a very specific terminal event:

```text
selector failure
  -> terminal signed-window hit
  -> zero/top terminal boundary pair
  -> all-zero/all-maximal terminal block suffix
  -> agreement with forced branch Z or T
  -> full-bad mismatch-cylinder persistence
  -> Lemma F obstruction
```

The algebraic reductions before Lemma F are exact. The remaining problem is to understand why full-bad mismatch persistence is so severely obstructed.

The present certificate work shows that this obstruction is not vague. It is local, sharp, and visible in a small symbolic automaton. But the exact human-readable invariant is not yet isolated.

The goal of this note is to guide experiments and theory toward that invariant.

---

## 1. Current Known Structure

### 1.1 Terminal data

We work in the positive-defect branch

```math
D=2^n-3^u>0.
```

Let

```math
m=n-p^*,
\qquad
M=2^m,
```

and let the AB Beatty support be

```math
q_j=\lfloor jn/u\rfloor.
```

The terminal index `J` is defined by

```math
q_J<m\le q_{J+1}.
```

At terminal support index `i`, write

```math
A_i=[-h-P_i]_{2^m},
```

and decompose

```math
A_i=a_i+2^{q_i}\kappa_i,
\qquad
0\le a_i<2^{q_i}.
```

The terminal carry variable is `kappa_i`.

### 1.2 Exact carry transition

Let

```math
g_{i+1}=q_{i+1}-q_i\in\{1,2\},
```

and

```math
\beta_{i+1}=[3^{-2-i}]_{2^{m-q_{i+1}}}.
```

The exact carry transition is

```math
\kappa_{i+1}
=
\left[
\left\lfloor\frac{\kappa_i}{2^{g_{i+1}}}\right\rfloor
-\beta_{i+1}
\right]_{2^{m-q_{i+1}}}.
```

Equivalently, reversing the recurrence,

```math
\kappa_i
\equiv
b_i+2^{g_{i+1}}(\kappa_{i+1}+\beta_{i+1})
\pmod{2^{m-q_i}},
```

where

```math
b_i=\kappa_i\bmod 2^{g_{i+1}}.
```

### 1.3 Boundary branches

The terminal boundary localization gives two dangerous cases.

Zero boundary:

```math
\kappa_J=0,
\qquad
 a_J=0.
```

Top boundary:

```math
\kappa_J=2^{d_0}-1,
\qquad
c_J=2^{q_J}-a_J\le L-1,
\qquad
d_0=m-q_J.
```

Lemma E shows that these force terminal block patterns.

Zero branch:

```math
b_i=0.
```

Top branch:

```math
b_i=2^{g_{i+1}}-1
```

on all active high-scale suffix blocks.

Define forced branches `Z_i` and `T_i` by reversing from the terminal boundary endpoint with these forced digits.

Zero forced branch:

```math
Z_J=0,
```

```math
Z_i
\equiv
2^{g_{i+1}}(Z_{i+1}+\beta_{i+1})
\pmod{2^{m-q_i}}.
```

Top forced branch:

```math
T_J=2^{d_0}-1,
```

```math
T_i
\equiv
(2^{g_{i+1}}-1)
+2^{g_{i+1}}(T_{i+1}+\beta_{i+1})
\pmod{2^{m-q_i}}.
```

### 1.4 Difference cocycles

Define mismatches from forced boundary branches:

```math
\Delta_i^{(0)}=\kappa_i-Z_i,
```

and

```math
\Delta_i^{(-1)}=\kappa_i-T_i.
```

The exact cocycles are

```math
\Delta_i^{(0)}
\equiv
b_i+2^{g_{i+1}}\Delta_{i+1}^{(0)}
\pmod{2^{m-q_i}},
```

and

```math
\Delta_i^{(-1)}
\equiv
\bigl(b_i-(2^{g_{i+1}}-1)\bigr)
+2^{g_{i+1}}\Delta_{i+1}^{(-1)}
\pmod{2^{m-q_i}}.
```

Full-bad persistence through q-span

```math
s_i=q_J-q_i
```

means

```math
\Delta_i^{branch}\equiv0\pmod{2^{s_i}}.
```

Lemma F must show that such persistence cannot last long enough to sustain terminal boundary lock.

---

## 2. Current Certificate Picture

The symbolic automaton uses state quotient

```text
branch_type | s_clip | g_to_next | active_flag | beta_mod_k | Delta_mod_k
```

with typical `k=12`.

The full-bad predicate is

```math
v_2(\Delta_i^{branch})\ge s_i.
```

or, in clipped symbolic form,

```math
\Delta_i^{branch}\equiv0\pmod{2^{s_{clip}}}.
```

Important observed facts:

```text
1. Clipped-bad persistence can be very long.
2. Full-bad persistence is very short.
3. The bad graph is acyclic in the certified symbolic automaton.
4. Rank descent has remained very small in experiments.
5. New higher-envelope runs may add bad nodes/edges, but the descent structure appears severe.
```

Earlier runs showed a `26 bad node / 7 bad edge` structure. A later `max_n=20000` run showed a larger obstruction table, e.g. `42 bad nodes / 9 bad edges`, with the same qualitative phenomenon: full-bad paths exit quickly.

This suggests that the real structure is not a fixed seven-edge table, but a **local repulsion mechanism** that may generate additional finite bad states as the envelope grows while still preventing durable full-bad chains.

---

## 3. Core Interpretation

The obstruction is not that boundary branches fail to exist.

They always exist locally:

```text
Z_i is the formal zero-boundary preimage branch.
T_i is the formal top-boundary preimage branch.
```

The obstruction is that the **actual AB carry** cannot stay glued to these branches.

The governing mismatch is

```math
\Delta_i=\kappa_i-B_i,
```

where `B_i` is `Z_i` or `T_i`.

Full-bad means the mismatch has enough 2-adic divisibility to remain invisible at the required terminal depth:

```math
v_2(\Delta_i)\ge q_J-q_i.
```

Thus the likely pressure variable is the valuation deficit

```math
\operatorname{defect}_i
=
(q_J-q_i)-v_2(\Delta_i).
```

Full-bad is

```math
\operatorname{defect}_i\le0.
```

Boundary repulsion is the claim that this defect becomes positive quickly, or cannot remain nonpositive over the terminal suffix.

This explains the clipped/full contrast:

```text
Delta may remain 0 modulo 2^12 for a long time,
but full badness requires divisibility modulo 2^{q_J-q_i},
and that threshold grows with q-span.
```

---

## 4. Failed Hand-Proof Attempts and Lessons

### 4.1 Gap enumeration alone

Enumerating terminal gap patterns such as

```text
1111
112
121
211
22
```

cannot prove Lemma F.

Reason: the forced branches `Z` and `T` are defined precisely so that the required boundary digits are realized locally.

Zero lock requires `b_i=0`, and the reverse recurrence simply defines `Z_i`.

Top lock requires `b_i=2^g-1`, and the reverse recurrence simply defines `T_i`.

Thus pure gap/beta enumeration reconstructs the forced branch. It does not show that the actual AB carry avoids it.

### 4.2 Prefix-branch residue attempt

Define

```math
R_i^B=h+P_i+a_i+2^{q_i}B_i.
```

This looked like a possible independent prefix obstruction.

But since

```math
A_i=[-h-P_i]_{2^m}=a_i+2^{q_i}\kappa_i,
```

we get

```math
R_i^B
\equiv
2^{q_i}(B_i-\kappa_i)
\pmod{2^m}.
```

So

```math
v_2(R_i^B)-q_i=v_2(\Delta_i^B)
```

below the modulus ceiling.

Therefore this residue is only a restatement of the mismatch condition. It is not an independent invariant.

Lesson:

```text
A hand proof must explain Delta, not rename it.
```

---

## 5. Main Hypotheses

### Hypothesis A — Valuation-deficit drift

There is a local drift law for

```math
\operatorname{defect}_i=s_i-v_2(\Delta_i)
```

showing that full-bad states cannot remain full-bad except through a small number of exceptional local transitions.

Possible formulation:

> Along every reachable positive-D AB terminal path, if `defect_i<=0`, then either the next backward terminal step exits full-bad immediately, or it enters a classified exceptional state that exits on the next step.

This would explain rank-one descent.

### Hypothesis B — Bad graph family stabilization

As `max_n` grows, new bad nodes may appear, but they belong to finitely many local families. The number of concrete residues grows, but the obstruction mechanisms do not.

Possible formulation:

> The full-bad transition graph may grow with the certified envelope, but all full-bad edges fall into a finite set of local templates, each with rank drop.

### Hypothesis C — Small-modulus explanation

The obstruction may be visible modulo a small power of 2, perhaps `2^4`, `2^6`, or `2^8`, once the state is expressed using the right variables.

The certificate state uses `Delta_mod_12`, but the bad-edge explain reports may show that exits are explained by smaller moduli.

Possible formulation:

> Full-bad exit is determined by `(branch, s, g, active, beta mod 2^k, Delta mod 2^k)` for a small fixed `k` independent of `n`.

### Hypothesis D — Sturmian/Beatty local-language obstruction

The terminal gap sequence is not arbitrary in `{1,2}`. It is a finite factor of a mechanical/Sturmian word determined by slope `n/u` in the positive-D AB floor-row region.

The obstruction may depend on forbidden or constrained local gap/beta patterns.

Possible formulation:

> The full-bad transition templates excluded by the automaton are precisely those incompatible with the AB Beatty terminal language.

### Hypothesis E — Endpoint pressure from `h`

Although the naive prefix residue is tautological, the integer floor

```math
h=\lfloor m_A\rfloor
```

may impose hidden congruence pressure on `kappa_i` or `Delta_i` through its quotient bits.

Possible formulation:

> The AB floor endpoint determines a prefix quotient class that prevents long agreement with either forced branch.

This may require a feature beyond the current automaton state.

### Hypothesis F — Carry automaton as synchronizing automaton

The terminal carry map may be a synchronizing or reset-like automaton near the boundary branches. Full-bad states may be transient because the map rapidly loses boundary alignment.

Possible formulation:

> The boundary branches are unstable fixed directions in a finite 2-adic transducer; reachable AB inputs are synchronizing away from them.

### Hypothesis G — Green-kernel / perturbation interpretation

The mismatch `Delta` may be expressible as the response to deviations from a perfectly locked boundary word. The boundary word is an extremal forcing pattern; AB/Sturmian balance introduces a perturbation that cannot vanish for long.

Possible formulation:

> Full-bad lock would require a perturbation kernel cancellation over a terminal suffix, but the AB balance constraints force a nonzero response within bounded q-span.

---

## 6. Priority Experimental Program

The most valuable program is not merely increasing `max_n`. It is explaining the obstruction mechanics.

### 6.1 Obstruction growth and stabilization

Report:

```text
--report lemma-f-obstruction-growth
--positive-d-only
--max-n-list 5000,10000,20000,40000,80000
--state-bits 12
--certificate-bound 12
--branch both
--terminal-language beatty-observed-factors
```

Emit:

```text
max_n
bad_nodes
bad_edges
new_bad_nodes
new_bad_edges
rank_values
max_rank
max_bad_path_length
max_bad_q_span
exceptional_nonterminal_edges
exit_reason_counts
minimal_uniform_modulus
```

Questions:

```text
1. Do bad nodes keep growing?
2. Do bad edges keep growing?
3. Does max rank remain <= 1?
4. Does max bad path length remain <= 1?
5. Do new bad edges create new mechanisms or only fill old families?
6. Does maximal q-span grow slowly, stabilize, or jump?
```

Interpretation:

```text
If bad nodes grow but max rank stays 1, the obstruction is structurally stable.
If max rank grows, we need a more general Lyapunov/rank invariant.
If new nonterminal exceptional families appear, classify them.
```

### 6.2 Bad-family classifier

Report:

```text
--report lemma-f-bad-family-classifier
--positive-d-only
--max-n 80000
--state-bits 12
--branch both
--terminal-language beatty-observed-factors
--family-mod-bits 2,4,6,8,12
```

Group by:

```text
branch_type
s_clip
g_to_next
active_flag
beta_mod_k
Delta_mod_k
Delta_v2
exit_reason
rank
```

Emit:

```text
family_id
branch
template
members
first_seen_n
last_seen_n
edge_count
bad_successor_count
rank
exit_reason
representative_nodes
representative_edges
```

Questions:

```text
1. Are new higher-n states members of existing families?
2. Are there finite templates explaining all bad nodes?
3. Does each family have a simple exit reason?
4. Can we state a family-level hand lemma?
```

### 6.3 Valuation-deficit dynamics

Report:

```text
--report lemma-f-valuation-deficit-dynamics
--positive-d-only
--max-n 80000
--state-bits 16
--branch both
--terminal-language beatty-observed-factors
--track-defect true
```

For every bad or near-bad state, emit:

```text
branch
s
g
active
beta
Delta
v2_Delta
defect = s - v2_Delta
next_s
next_Delta
next_v2_Delta
next_defect
defect_change
full_bad_before
full_bad_after
exit_reason
rank
```

Questions:

```text
1. Does defect usually increase after one step?
2. Are there neutral steps with defect_change = 0?
3. Are exceptional bad edges exactly neutral steps?
4. Does every neutral step force the next step to be positive-defect?
5. Can a Lyapunov function refine defect to prove descent?
```

Candidate Lyapunov functions:

```text
Phi_0 = s - v2(Delta)
Phi_1 = s - v2(Delta) + c(branch)
Phi_2 = s - v2(Delta) + c(branch,g,active)
Phi_3 = s - v2(Delta) + c(beta_mod_small,Delta_mod_small)
```

### 6.4 Near-bad pressure

Report:

```text
--report lemma-f-near-bad-pressure
--positive-d-only
--max-n 80000
--state-bits 16
--branch both
--terminal-language beatty-observed-factors
--near-bad-radius 4
```

Near-bad means

```math
s-v_2(\Delta)\le r
```

for `r=0,1,2,3,4`, with `r=0` equal to full-bad.

Emit:

```text
radius
branch
state_count
transition_count
max_run_length
defect_change_histogram
move_closer_count
move_farther_count
stay_neutral_count
family_templates
```

Questions:

```text
1. Is there repulsion before full badness occurs?
2. Do near-bad states drift away from the boundary branch?
3. Are full-bad states merely the visible boundary of a wider pressure field?
4. Does a drift theorem hold for defect <= r?
```

### 6.5 Bad-edge explanation table

Report:

```text
--report lemma-f-bad-edge-explain
--state-bits 12
--certificate-bound 12
--branch both
--terminal-language beatty-observed-factors
--max-n 80000
```

For each bad node:

```text
bad_node_id
rank
branch_type
s_clip
g_to_next
active_flag
beta_mod_12
Delta_mod_12
Delta_v2
bad_outgoing_count
bad_successor_ids
observed_support_count
example_rows
gap_pattern_context
terminal_language_mode
```

For each bad edge:

```text
edge_id
from_bad_node_id
to_bad_node_id
rank_from
rank_to
rank_decreases
branch_type
g
b_digit
active_flag_from
active_flag_to
beta_from_mod_12
beta_to_mod_12
Delta_from_mod_12
Delta_to_mod_12
Delta_from_v2
Delta_to_v2
s_clip_from
s_clip_to
full_bad_from
full_bad_to
next_bad_outgoing_count
exit_after_edge
exit_reason
minimal_modulus_explaining_exit
```

Exit reasons:

```text
delta_v2_too_small
s_clip_requirement_increases
beta_transition_forces_nonbad_delta
active_flag_exits_top_window
terminal_language_no_successor
no_certificate_valid_successor
rank_zero_sink
other
```

Questions:

```text
1. Are bad edges explainable by a few exit reasons?
2. Does a small modulus explain every exit?
3. Do new higher-n edges introduce new exit reasons?
4. Can the table be converted to a hand-checkable local proof?
```

---

## 7. Proof Directions

### 7.1 Conditional finite local proof

State Lemma F as a finite local classification theorem:

> Every full-bad symbolic edge in the certified positive-D AB terminal language belongs to one of the listed bad-edge templates. Each template strictly decreases rank. Therefore no full-bad path persists beyond the certified bound.

This is already valid certificate-style proof if supported by machine-checkable artifacts.

The hand work is then concentrated on proving the classification/exhaustion lemma.

### 7.2 Exhaustion lemma for arbitrary `n`

Target:

> Every arbitrary positive-D AB terminal full-bad state projects to one of the finite bad-state families found by the classifier.

Possible ingredients:

```text
1. Beatty/Sturmian local factor classification.
2. Periodicity of beta modulo 2^k.
3. Restriction of positive-D AB floor rows to a narrow slope band.
4. Active-window constraints from L and q_J.
5. Endpoint floor constraints through h.
```

A possible theorem shape:

```text
For fixed state precision k and certificate bound B,
all possible terminal full-bad states are determined by:
  branch,
  s <= B,
  local gap factor of length <= B,
  beta phase modulo 2^k,
  one endpoint class.
The set of such states is finite and equal to the certified family table.
```

### 7.3 Rank-one descent theorem

If experiments continue showing max rank `1`, aim for:

> Every full-bad state is either a sink or has a single full-bad successor which is a sink.

This is stronger and more transparent than a general finite automaton descent.

Potential proof decomposition:

```text
1. Classify full-bad nodes by branch and s.
2. Show all zero-branch bad nodes have no bad successor except listed sink-drop cases.
3. Show all top-branch bad nodes have no bad successor except listed exceptional cases.
4. Show exceptional targets have no bad successor.
```

### 7.4 Valuation-deficit Lyapunov proof

Try to define a function

```math
\Phi_i=s_i-v_2(\Delta_i)+C(state_i)
```

such that along reachable full-bad transitions,

```math
\Phi_{i-1}>\Phi_i
```

or at least such that full-bad continuation forces `Phi` to increase until contradiction.

This would turn the automaton rank into a human-readable Lyapunov argument.

Candidate correction terms:

```text
C(branch)
C(branch,g)
C(branch,active)
C(beta mod 4)
C(beta mod 8)
C(Delta/2^{v2} mod 4)
```

### 7.5 Minimal modulus theorem

If bad-edge explain shows all exits are determined modulo `2^k` for small `k`, prove:

> Full-bad exit is a modulo-`2^k` local fact.

This could lead to a compact table in the paper.

Structure:

```text
1. Define projected state modulo 2^k.
2. List allowed full-bad projected states.
3. List allowed bad transitions.
4. Verify all transitions descend.
5. Prove arbitrary-n paths project to allowed states.
```

### 7.6 Sturmian local factor proof

The terminal gap sequence comes from the Beatty word

```math
q_j=\lfloor jn/u\rfloor.
```

For positive-D AB rows, the slope lies near the critical logarithmic ratio. Local factors of the gap word may be highly constrained.

Explore:

```text
1. Enumerate all length-r factors for the relevant slope window.
2. Compare with factors appearing in bad states.
3. Identify forbidden factors that would be needed for long full-bad persistence.
4. Express the obstruction as a Sturmian balance contradiction.
```

Possible theorem:

> A full-bad chain of length > B would require a terminal gap factor outside the AB Sturmian language.

### 7.7 Beta phase / multiplicative-period proof

The beta phase evolves by

```math
\beta_{i+1}\equiv3^{-1}\beta_i\pmod{2^k}.
```

Modulo small powers of 2, this is periodic.

Explore whether bad continuation requires beta to enter a forbidden cycle.

Tasks:

```text
1. For each bad edge family, compute beta phase requirement.
2. Express allowed beta phases as J modulo period.
3. Check whether long bad persistence imposes contradictory beta phase conditions.
4. Try to prove no beta phase can satisfy the required sequence beyond bounded length.
```

Possible theorem:

> Full-bad persistence of q-span > B requires beta_J to satisfy two incompatible congruences modulo `2^k`.

### 7.8 Endpoint/floor quotient proof

The AB endpoint contributes

```math
h=\lfloor m_A\rfloor.
```

The prefix carry is determined by

```math
A_i=[-h-P_i]_{2^m}.
```

The naive residue with `a_i` was tautological, but quotient bits of `h` or `A_i` may still carry independent information.

Explore features:

```text
h mod 2^k
floor(h/2^{q_i}) mod 2^k
P_i mod 2^{q_i+k}
A_i mod 2^{q_i+k}
lambda_i=(h+P_i+a_i)/2^{q_i} mod 2^k
```

Goal:

```text
Find whether Delta is predictable from a simpler endpoint quotient feature.
```

Possible theorem:

> The endpoint floor quotient has a residue class incompatible with forced boundary branch agreement beyond bounded q-span.

### 7.9 Transducer/synchronization viewpoint

Interpret the carry recurrence as a finite transducer driven by terminal gap/digit input.

States:

```text
(beta_mod_k, Delta_mod_k, branch, active)
```

Inputs:

```text
g in {1,2}
b digit class
active update
```

Full-bad states are a target set. Boundary lock corresponds to staying in the target set.

Explore:

```text
1. Is the target set transient for all admissible inputs?
2. Is there a synchronizing word that forces exit?
3. Are AB terminal words avoiding the few words that would preserve full-badness?
4. Can automata minimization reveal a smaller quotient?
```

Possible theorem:

> The full-bad set is a transient set in the minimal admissible carry transducer.

### 7.10 Graph-theoretic proof compression

Given a certificate graph, minimize it.

Tasks:

```text
1. Compute bisimulation/minimal DFA quotient of bad and near-bad graph.
2. Compute SCC condensation.
3. Extract minimal rank function.
4. Find smallest separating labels for rank levels.
5. Print a human-checkable transition table.
```

Possible result:

> The full automaton reduces to a small graph with a transparent rank function.

### 7.11 SAT/SMT proof of exhaustion

Encode a hypothetical long full-bad path as constraints:

```text
branch variables
gap variables
beta recurrence
Delta recurrence
full-bad divisibility constraints
Beatty/Sturmian factor constraints
active constraints
endpoint constraints
```

Ask a solver for paths of length > B.

If UNSAT, extract unsat cores.

Why useful:

```text
Unsat cores may reveal the real obstruction variables.
```

Possible theorem:

> No assignment satisfying local AB terminal constraints can maintain full-bad persistence beyond B.

### 7.12 Abstract all-gap vs Beatty-language split

Separate two questions:

```text
1. Is full-bad impossible for all gap words in {1,2}?
2. If not, is it impossible specifically for Beatty/AB words?
```

Experiments:

```text
--terminal-language all-gap-words-complete
--terminal-language sturmian-slope-window
--terminal-language beatty-observed-factors
```

Interpretation:

```text
If all-gap fails but Beatty passes, the obstruction is Sturmian.
If all-gap passes, the obstruction is purely carry-theoretic.
If only beatty-observed passes, exhaustion remains the main issue.
```

---

## 8. Out-of-the-Box Directions

### 8.1 2-adic dynamical stability

Treat the forced branch as an unstable manifold in a 2-adic dynamical system. The actual AB carry path is another orbit. Lemma F says their difference cannot remain too small 2-adically.

Explore whether a 2-adic derivative/expansion statement exists for the mismatch recurrence.

### 8.2 Error-correcting code analogy

The terminal forced branch is a codeword. The actual AB carry is another codeword generated by the prefix. Full-bad means the two codewords agree to high 2-adic precision. Lemma F says the code has a local distance property.

Potential invariant:

```text
minimum local 2-adic distance between AB carry code and boundary code
```

### 8.3 Spectral graph / transfer matrix

Build transfer matrices for bad, near-bad, and all reachable states. Study spectral radius of the bad subgraph.

If spectral radius is zero, bad paths are nilpotent. If near-bad spectral radius is positive but full-bad spectral radius zero, this formalizes the clipped/full distinction.

### 8.4 Entropy comparison

Long boundary lock requires low-entropy digit choices:

```text
zero branch: all b_i=0
top branch: all b_i=maximal
```

AB/Sturmian terminal words may not have enough entropy/freedom to support this while also satisfying endpoint congruences.

Possible direction:

```text
Compare entropy of allowed boundary-lock cylinders with entropy of AB terminal factor language.
```

### 8.5 Tropical / max-plus valuation dynamics

The valuation recurrence may admit a tropicalized form tracking only

```math
v_2(\Delta_i),
\quad
s_i,
\quad
v_2(\beta_i),
\quad
v_2(b_i-c_i).
```

Since beta is odd, cancellation structure matters. But a tropical-plus-residue model may reveal the drift law.

### 8.6 Walsh/Haar martingale interpretation

The terminal carry bits define a dyadic martingale. Boundary lock means the martingale remains inside an extreme cylinder. Lemma F says the AB-driven martingale exits this cylinder quickly.

Potential invariant:

```text
conditional expectation / martingale increment forced by AB balance
```

### 8.7 Green-kernel perturbation expansion

Represent `Delta` as a linear response to deviations from the forced boundary digit word. Boundary lock requires all deviations vanish in the active suffix. AB constraints force a nonzero perturbation whose Green response cannot cancel.

This connects to the earlier recurrence/Green-kernel viewpoint.

### 8.8 Automaton learning / rule induction

Use the bad-node/edge table as data and induce simple rules.

Methods:

```text
decision tree
minimal DNF/CNF
SAT-based rule minimization
integer linear rule search
symbolic regression over valuation features
```

Target:

```text
Find a human-readable predicate for rank 0 vs rank 1.
```

### 8.9 Proof mining from certificates

Generate certificates at increasing `max_n`, then mine invariants that remain constant:

```text
features always present in rank-1 states
features never present in bad successors
features distinguishing exit reasons
minimal feature sets for all exits
```

This may reveal the human invariant faster than pure reasoning.

### 8.10 Adversarial generator

Instead of enumerating real rows, generate adversarial terminal states satisfying all local constraints except one, then see which missing constraint permits long bad chains.

Constraint toggles:

```text
all-gap only
Sturmian only
beta recurrence only
active only
endpoint h only
positive-D slope only
full AB row only
```

This identifies which constraint actually kills bad persistence.

---

## 9. Recommended Immediate Sequence

### Step 1: Growth/stabilization table

Run obstruction growth for increasing envelopes.

Goal:

```text
Determine whether rank remains <= 1 and whether bad path length remains <= 1.
```

### Step 2: Family classifier

Group all bad states/edges into templates.

Goal:

```text
See whether 20k new bad edges are new mechanisms or existing family completions.
```

### Step 3: Valuation-deficit dynamics

Track

```math
s-v_2(\Delta).
```

Goal:

```text
Test whether there is a stable repulsion/drift law.
```

### Step 4: Near-bad pressure

Inspect states close to full-bad.

Goal:

```text
Understand whether boundary repulsion begins before full-badness.
```

### Step 5: Rule induction on rank

Use bad and near-bad tables to learn a compact rule for rank/exits.

Goal:

```text
Translate the automaton certificate into a human invariant.
```

### Step 6: Exhaustion split

Test complete all-gap, Sturmian-window, and Beatty-observed languages separately.

Goal:

```text
Identify whether obstruction is carry-theoretic, Sturmian, or endpoint-specific.
```

---

## 10. Candidate Final Proof Forms

### Form A: Certificate-backed finite-state proof

This is already the safest proof form.

Statement:

> The exact algebraic reductions turn selector failure into full-bad terminal persistence. The certified symbolic automaton over the theorem envelope has a rank function decreasing along every full-bad edge. Therefore selector failure is impossible in the certified envelope.

Pros:

```text
Already supported.
Precise.
Machine-checkable.
```

Cons:

```text
Envelope/certificate dependent.
Not a closed-form arbitrary-n proof.
```

### Form B: Family-template proof

Statement:

> Every full-bad edge belongs to one of finitely many local templates. Each template exits by a direct congruence check.

Pros:

```text
Human-checkable if template list stabilizes.
May generalize arbitrary n if exhaustion lemma is proved.
```

Cons:

```text
Requires proving template exhaustion.
```

### Form C: Valuation-deficit Lyapunov proof

Statement:

> A corrected valuation-deficit function strictly increases out of the full-bad region, except for classified exceptional one-step transitions.

Pros:

```text
Most conceptual.
Likely closest to true mechanics.
Could generalize elegantly.
```

Cons:

```text
Invariant not yet known.
```

### Form D: Sturmian-language contradiction

Statement:

> Long boundary lock requires a terminal factor forbidden by the AB Beatty/Sturmian language.

Pros:

```text
Connects to word structure.
Potentially elegant.
```

Cons:

```text
May be false if obstruction is mostly carry/beta/endpoint rather than gap language.
```

### Form E: Endpoint quotient obstruction

Statement:

> The floor endpoint quotient cannot align with forced boundary branches beyond bounded q-span.

Pros:

```text
Directly explains integer admissibility.
```

Cons:

```text
The obvious residue formulation was tautological; a subtler quotient invariant is needed.
```

---

## 11. Working Conjectures

### Conjecture 1 — Full-bad rank remains tiny

For all positive-D AB terminal rows, the full-bad graph has bounded rank, possibly rank `1` after the correct quotient.

### Conjecture 2 — Clipped badness is irrelevant to boundary danger

Long clipped-bad runs reflect fixed-modulus aliasing, not genuine terminal boundary risk.

### Conjecture 3 — Valuation threshold growth is the main obstruction

The moving threshold

```math
s_i=q_J-q_i
```

grows faster than reachable `Delta` divisibility can remain aligned with forced branches.

### Conjecture 4 — Higher rows are more constrained, not less

Higher rows may generate more apparent bad states, but full-depth boundary lock becomes harder because required divisibility depth increases.

### Conjecture 5 — The final invariant is a corrected valuation deficit

The proof will likely use

```math
s_i-v_2(\Delta_i)+C(state_i)
```

for a small correction term `C` depending on branch and low residue data.

---

## 12. Notes for Agents

When exploring, avoid treating the automaton as a black box. Always emit data that can become a human lemma.

Preferred output style:

```text
small tables
rank rules
exit reasons
family templates
minimal moduli
counterexample-like witnesses
```

Avoid output style:

```text
large raw transition dumps without grouping
large CSVs without summary
unexplained pass/fail flags
```

Every report should answer at least one of these:

```text
1. What invariant explains exit?
2. What new obstruction family appeared?
3. What old family did it extend?
4. What modulus is necessary?
5. What language constraint is being used?
6. What would fail if we removed Beatty/Sturmian/endpoint constraints?
```

---

## 13. Compact TODO List

```text
[ ] Run obstruction growth: 5k, 10k, 20k, 40k, 80k.
[ ] Group bad nodes/edges into family templates.
[ ] Track valuation deficit dynamics for bad and near-bad states.
[ ] Identify minimal modulus explaining each exit family.
[ ] Compare all-gap, Sturmian-window, and Beatty-observed languages.
[ ] Search for corrected valuation-deficit Lyapunov function.
[ ] Try SAT/SMT encoding for long full-bad paths and mine UNSAT cores.
[ ] Build minimal automaton/bisimulation quotient of bad graph.
[ ] Try decision-tree/rule induction for rank and exit reasons.
[ ] Convert the best family table into a hand-checkable Lemma F supplement.
```

---

## 14. Current Best Summary

The proof work has exposed a precise obstruction zone.

Terminal boundary danger is not broadly distributed. It collapses to forced agreement with one of two formal boundary branches. Those branches are locally valid, but the actual AB carry cannot remain 2-adically glued to them at full terminal depth.

The automaton certificate shows that the full-bad region is extremely transient, while clipped badness can persist for very long spans. This strongly suggests that the core mechanism is a moving valuation-threshold obstruction:

```math
v_2(\Delta_i)\not\ge q_J-q_i
```

for more than a short terminal interval.

The next goal is to turn this from a certificate-backed fact into a structural lemma. The most promising route is to understand the dynamics of

```math
\operatorname{defect}_i=(q_J-q_i)-v_2(\Delta_i)
```

and to classify the exceptional local transitions where full-badness survives for one step.

If the rank-one descent pattern persists under larger envelopes and admits a finite family explanation, Lemma F may become a compact hand-checkable local obstruction theorem. If not, the finite-state certificate remains a valid and informative proof object for the certified theorem envelope.