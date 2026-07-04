# Integer Cylinder Program: Session Summary

**Date:** 2026-06-08
**Branch:** main (commits 727189e, e2f52d7, 5893fbc)

This note summarises the state of the integer cylinder program after the current
build-out, records the key empirical findings and falsifications, and lists open
search directions with recommended experiments.  It is meant as a fast catch-up
document; every claim here is backed by the longer working logs linked in each
section.

---

## How This Fits Into The Broader Program

The overarching goal is to rule out nontrivial integer Collatz cycles by showing
that integer trajectories cannot supply the symbolic word classes that would be
required for a cycle.  The cylinder program is the current main attack.

For the broader strategic context see:

- [../priorities.md](../priorities.md) — ranked research queue; the cylinder program
  sits at rank 1 ("Tail/cap certification with integer-supply strata")
- [../thread-map.md](../thread-map.md) — finer-grained dependency map between tools,
  probes, and research notes
- [../archive/theoretical-overview-map.md](../archive/theoretical-overview-map.md) —
  archived one-page map of the older thread structure

---

## What The Program Is Trying To Do

A Collatz cycle must traverse a parity word $b \in \{0,1\}^n$ with exactly $u$
ones that satisfies the torus closure equation $\Xi(b) = R(n,u)$ (see
[../torus-analytic/torus-cycle-closure-equation.md](../torus-analytic/torus-cycle-closure-equation.md) for the
exact statement).  The correction sum $\Xi$ is large only when the trajectory
visits small odd values; those small-visit words also have high AB floor and low
Haar weighted loss.

The question is: **does the integer preimage tree actually supply those
dangerous words?**

The main log for this investigation is
[integer-tree-cylinder-program.md](integer-tree-cylinder-program.md).
The broader supply surveys that preceded it are in
[trajectory-structure-supply.md](trajectory-structure-supply.md).

---

## Layered Falsification Stack — What Has Been Established

### Layer 1: Row supply is Bernoulli-scale

The probability that a random integer seed produces a trajectory window with
exact row $(n,u)$ decays at the large-deviation rate $D(u/n \| 1/2)$, with
half-life about 19.6 rows.  The empirical slope is

```
log(match/seed) ≈ 2.999 − 0.03530 n
```

This matches the Bernoulli rate for $u/n \approx 0.63$.  The supply drop is
almost entirely explained by the row event itself; modular color, endpoint
return, and local-minimum count add only small corrections at this scale.

See [trajectory-structure-supply.md § Row Supply](trajectory-structure-supply.md)
and [integer-tree-cylinder-program.md § Broad Survey Results / Row Supply](integer-tree-cylinder-program.md#broad-survey-results).

### Layer 2: Conditional m is fixed-row-like, not AB-like

Given row $(n,u)$, the local-minimum count $m$ in supplied windows tracks the
random fixed-row cyclic run-count law.  There is no hidden supply of
AB-alternation-level $m$.  Representative rows confirm this at the 0.001-level.

See [integer-tree-cylinder-program.md § Local-Minimum Count](integer-tree-cylinder-program.md#local-minimum-count).

**Why this matters:** AB-level $m \approx n(1-u/n)$ is much larger than the
typical $m \approx n \cdot p(1-p)$.  If integer supply stayed at typical $m$,
no AB-shaped words could be a cycle candidate coming from an actual trajectory.
But the current evidence only says $m$ is fixed-row-like, not that it is
strictly below AB-level — so this is a necessary but not sufficient result.

### Layer 3: High AB floor = low Haar weighted loss (symbolic lemma)

High AB floor is primarily a low-Haar-loss event, not a high-$m$ event.  For
row $(317,200)$ with 100k symbolic samples:

| cohort | count | floor top | loss top |
|---|---:|---:|---:|
| all | 100000 | 0.342 | 5.574 |
| floor ≥ 0.25 | 49 | 0.342 | 2.000 |
| loss ≤ 2 | 49 | same | same |

This is a **symbolic** lemma — it does not depend on integer supply.  It
redirects the search: instead of looking for high-$m$ suppression, look for
low-loss suppression.

See [integer-tree-cylinder-program.md § Floor And Haar Loss](integer-tree-cylinder-program.md#floor-and-haar-loss)
and [trajectory-structure-supply.md § Partial Combinatorial Model](trajectory-structure-supply.md#partial-combinatorial-model).

### Layer 4: Endpoint return is weakly coupled to floor/loss

For rows $(317,200)$ and $(360,227)$ with 1M seeds each:

```
corr(floor, Q) ≈ −0.016 to −0.043
corr(loss,  Q) ≈ −0.005 to −0.052
```

Dropping return from the analysis made the structural layers cleaner.  The
tree-supply theorem should isolate the floor/loss mechanism first; return is a
later endpoint tail.

See [integer-tree-cylinder-program.md § Endpoint Return](integer-tree-cylinder-program.md#endpoint-return).

### Layer 5: One-sided prefix continuation was falsified

The first positive result — that integer-supplied words concentrate in certain
outgoing prefixes after Haar-rotation — led to a natural hypothesis: seed from
those lifted prefixes and get unusually rich forward continuation.  This was
tested and **failed**: forcing the lifted prefix cylinder did not produce richer
forward suffix completion than random same-$(k,v)$ prefixes.

See [integer-tree-cylinder-program.md § Failed Simple Model: One-Sided Prefix Continuation](integer-tree-cylinder-program.md#failed-simple-model-one-sided-prefix-continuation).

### Layer 6: Two-sided Haar-rooted cylinders show large lift — but named-tail is not proof-sized

H6 probes (6-bit incoming, 10-bit outgoing, rooted at Haar minimum) give
integer-vs-symbolic lift up to 2016x.  Representative examples from $(317,190)$:

| cohort | cylinder | integer share | symbolic share | lift |
|---|---|---:|---:|---:|
| loss ≤ 3 | `in=100000 → out=1100101010` | 0.290 | 0.00014 | 2016.6 |
| all | `in=101000 → out=1011100001` | 0.024 | 0.00002 | 1435.0 |

**However:** the named-cylinder tail channel has been narrowed.  Raw visible
cylinder bits do not create a proof-sized symbolic low-loss/high-floor tail.
Root-visible matched controls can carry as much dangerous tail as the named
cylinders.

See [integer-tree-cylinder-program.md § Current Positive Model: Two-Sided Rooted Cylinders](integer-tree-cylinder-program.md#current-positive-model-two-sided-rooted-cylinders)
and [priorities.md § Latest integer-cylinder update](priorities.md#current-ranking-and-session-policy).

### Layer 7: The robust signal is the scale/cap obstruction

The strongest current result is not the cylinder lift itself, but the
correction-budget obstruction it exposes.  Dangerous high-floor/low-loss cohorts
have:

- **Profile slack ≈ 2.2–2.4 bits** — the gap between the actual correction
  budget and the budget required for $\Xi = R$
- **Xi/R cap near 0.02** after a +8 bit scale gap

The algebraic machinery for this is in `collatz/correction_budget.py`.  The
key functions are `run_profile_minimum_cap`, `run_profile_max_fraction`, and
`row_min_odd_cap`.

See [integer-tree-cylinder-program.md § Candidate Lemmas / Lemma C and D](integer-tree-cylinder-program.md#candidate-lemmas)
and [../torus-analytic/torus-cycle-closure-equation.md](../torus-analytic/torus-cycle-closure-equation.md).

---

## Three Active Gaps

### Gap A — Why are high-lift cylinders high-lift?

**Hypothesis:** root-residue supply.  A two-sided cylinder `in=a → out=c`
forces $x_r$ modulo $2^K \cdot 3^{u_a}$.  High-lift cylinders should have more
admissible residue classes in that modulus.

**Status:** the tool `tools/probe_cylinder_residue_supply.py` is built and
tested but not yet run at scale.  The algebraic spike is the first scheduled
experiment.

See [integer-tree-cylinder-program.md § Log: Lemma D Algebraic Spike (2026-06-05)](integer-tree-cylinder-program.md#log-lemma-d-algebraic-spike-2026-06-05).

### Gap B — Do favored cylinders suppress the low-loss extension tail?

This is **Lemma E** — the hard target.  The question is whether high-lift
cylinders, when their symbolic completions are sampled, produce *fewer*
low-loss/high-floor completions than matched controls (same incoming ones count)
or random baselines.

**Status:** untested.  `tools/probe_cylinder_extension_tail.py` is built for
this.  The integer-bias companion (`tools/probe_cylinder_integer_bias.py`) is
also built and compares integer-supplied vs. symbolic completions side by side.

See [integer-tree-cylinder-program.md § Lemma E: Favored Integer Cylinders Do Not Support Enough Low Loss](integer-tree-cylinder-program.md#lemma-e-favored-integer-cylinders-do-not-support-enough-low-loss).

### Gap C — Can the scale/cap obstruction be certified as an exponential bound?

The 2.2–2.4 bit profile slack is an empirical observation from sampled symbolic
words.  To turn it into a bound it needs:
1. A certified Pareto frontier (exact for small rows, extrapolated for large ones)
2. A cross-domain test: do any integer trajectory windows land inside the
   certified dangerous stratum?

**Status:** `tools/probe_correction_budget_bounds.py` and
`tools/probe_symbolic_scale_cap_frontier.py` are built.  The certified frontier
and integer cross-reference are not yet run at the required scale.

See [integer-tree-cylinder-program.md § Proposed Study Plan / Phase 4](integer-tree-cylinder-program.md#phase-4-tree-supply-bound-attempt).

---

## Open Search Directions — Recommended Experiments

The five experiments below address the three gaps in priority order.

### Experiment 1: Residue supply vs. lift rank (Gap A)

**What:** Run `tools/probe_cylinder_residue_supply.py` for the top 30 H6
cylinders on rows $(317,184)$ and $(317,190)$.  Report admissible residue count
(mod $2^K \cdot 3^{u_a}$) for each cylinder and compute Spearman rank
correlation with observed lift.

**Expected result:** monotone relationship with correlation ≥ 0.7.  If so,
the high-lift phenomenon has an algebraic account and Lemma D is confirmed.

**Cost:** fast — pure residue enumeration, no trajectory simulation.

**Falsification:** if high-lift cylinders do not have larger residue supply,
the mechanism is not root-residue count and Phase 2 needs a new framing.

### Experiment 2: H4/H6/H8 depth scaling (Gap A)

**What:** Run `tools/probe_two_sided_cylinder_lift.py` at depths H4, H6, and H8
on row $(317,184)$, ~50k seeds per depth.  Plot peak lift vs. depth.

**Expected result:** lift grows exponentially with H if the mechanism is
algebraic (each additional odd incoming step multiplies residue supply by $\sim
1/3$).  A plateau or decay suggests the lift is a finite-window artifact.

**Why novel:** currently only H6 exists.  Depth scaling is the cleanest
single test of whether the phenomenon is asymptotic or not.

### Experiment 3: Conditional extension tail survey — Lemma E test (Gap B)

**What:** Fix the top 10 H6 cylinders for rows $(317,184)$ and $(317,190)$.
For each, sample 200k symbolic completions at the same row.  Compute loss CDF
at thresholds 2.0, 2.5, 3.0, 3.5, 4.0 and floor CDF at 0.10, 0.15, 0.20,
0.25.  Repeat for (a) matched controls with the same incoming ones count and
(b) random same-row cylinders.  Use `tools/probe_cylinder_extension_tail.py`.

**Expected result (if Lemma E is true):** high-lift cylinders have a *worse*
low-loss tail than matched controls.  Even a 2x suppression at loss ≤ 2 would
be a meaningful first bound mechanism.

**This is the most important single experiment** — it directly tests the
cylinder program's core claim that integer-favored cylinders suppress dangerous
completions.

### Experiment 4: One-run profile bias inside high-lift cylinders (Gap B, novel)

**What:** For high-lift H6 cylinders, measure the conditional distribution of
max one-run length and one-run profile in symbolic completions.  Compare against
matched controls.  (No dedicated tool yet — can be added to
`tools/probe_cylinder_extension_tail.py`.)

**Why:** `collatz/correction_budget.py` shows that dangerous words require large
max one-run (concentrated correction budget via `run_profile_minimum_cap`).  If
high-lift cylinders are biased *away* from large max one-runs, that connects the
cylinder lift to the scale/cap obstruction through a single observable.  This
bridges Gap B and Gap C simultaneously.

**Expected result:** high-lift cylinders have smaller median max one-run than
matched controls.

### Experiment 5: Certified dangerous stratum and integer cross-reference (Gap C)

**What (part 1):** For rows $(65,41)$ through $(120,76)$, enumerate all valid
parity words and compute the exact Pareto frontier of {floor ratio, weighted
loss, profile slack, candidate min bits} using
`tools/probe_symbolic_scale_cap_frontier.py`.  Find the minimum profile slack
achievable at floor ≥ 0.15.

**What (part 2):** Run 10M+ seeds for rows $(233,147)$ and $(317,184)$.  For
each eligible window, check whether it lands inside the certified dangerous
stratum (profile slack ≤ 2.5 bits AND floor ≥ 0.15).  Use
`tools/probe_correction_budget_bounds.py`.

**Expected result:** zero or near-zero integer windows in the certified dangerous
stratum.  This would be the strongest empirical statement of the whole program —
integer supply empirically avoids the certified dangerous stratum.

---

## Supporting Research Threads

These threads inform the cylinder program but are not the main proof path:

| Thread | Doc | Status |
|---|---|---|
| AB minimax cycle bound | [../ab-minimax/ab-minimax-proof.md](../ab-minimax/ab-minimax-proof.md) | Stable infrastructure; parked unless floor mechanism is understood first |
| Rho dyadic affine cascade | [../rho-cascade/rho-dyadic-affine-cascade.md](../rho-cascade/rho-dyadic-affine-cascade.md) | Active rank-2 thread; may supply martingale/tail machinery for Lemma D |
| Hercher local minimum affine | [../hercher/hercher-local-minimum-affine-program.md](../hercher/hercher-local-minimum-affine-program.md) | First affine probe done; load-spread separates from random but doesn't improve residual density alone |
| Torus cycle closure equation | [../torus-analytic/torus-cycle-closure-equation.md](../torus-analytic/torus-cycle-closure-equation.md) | Now active; provides the Xi = R target and exponential squeeze language |
| Latin affine ordering | [../generalized-cycles/latin-affine-ordering.md](../generalized-cycles/latin-affine-ordering.md) | New; affine structure of Haar-rooted cylinders for algebraic classification |
| Integer supply cross-domain | [integer-supply-cross-domain-program.md](integer-supply-cross-domain-program.md) | Supporting dashboard; feeds cylinder atlas and cumulative concentration tables |
| Generalized mx+q cycles | [../generalized-cycles/generalized-cycle-row-guided-hits.md](../generalized-cycles/generalized-cycle-row-guided-hits.md) | Comparison laboratory; m=5 (7,3) key finding in tmp/row_guided_hits/ |
| Torus directions | [../torus-analytic/torus-directions.md](../torus-analytic/torus-directions.md) | Speculative geometric support; feeds torus closure equation framing |
| Analytic residue bridge | [../torus-analytic/analytic-residue-bridge.md](../torus-analytic/analytic-residue-bridge.md) | Parked unless integer-admissibility work exposes a concrete residue distribution question |

---

## Key Tools

| Tool | Purpose |
|---|---|
| `tools/probe_two_sided_cylinder_lift.py` | H-depth cylinder lift vs. symbolic baseline |
| `tools/probe_cylinder_residue_supply.py` | Admissible residue count per cylinder |
| `tools/probe_cylinder_extension_tail.py` | Low-loss/high-floor tail rates per cylinder |
| `tools/probe_cylinder_integer_bias.py` | Integer vs. symbolic metric comparison inside cylinders |
| `tools/probe_cylinder_scale_cap_tail.py` | Scale/cap diagnostics inside fixed cylinders |
| `tools/probe_symbolic_scale_cap_frontier.py` | Scale/cap Pareto frontier for fixed rows |
| `tools/probe_correction_budget_bounds.py` | Algebraic budget caps vs. integer windows |
| `tools/probe_candidate_lorenz_frontier.py` | Lorenz prefix distribution of correction terms |
| `collatz/correction_budget.py` | Algebraic module: Xi/R bounds, run-profile caps, candidate coordinates |

---

## Working Data

Current data reports (under `working_data/`):

- `two_sided_cylinder_lift_317_184_H6_30k_seed20260605.md` — H6 lift, row $(317,184)$
- `two_sided_cylinder_lift_317_190_H6_50k_seed20260605.md` — H6 lift, row $(317,190)$
- `prefix_cylinder_nonconcentration_317_184_190_k6_10_seed20260605.md` — one-sided falsification
- `integer_tail_coupling_317_200_1m_seed20260605.md` — return vs. floor/loss correlations
- `integer_tail_coupling_360_227_1m_seed20260605.md` — return vs. floor/loss correlations
- `symbolic_floor_structure_317_200_100k_seed20260604.md` — Layer 3 symbolic lemma data
- `symbolic_floor_structure_401_252_75k_seed20260604.md` — Layer 3 at larger row

---

## What To Do Next Session

The immediate actionable sequence is:

1. **Run Experiment 1** (residue supply vs. lift rank) — fast, answers Gap A.
2. **Run Experiment 3** (extension tail survey) — the most important single
   test; answers Gap B.
3. Based on results: either confirm Lemma E and proceed to Experiment 5
   (certified frontier + integer cross-reference), or pivot to Experiment 4
   (one-run profile bias) if the extension tail result is ambiguous.

Do not start Experiment 5 before knowing the Experiment 3 result — if Lemma E
fails, the entire framing of the cylinder program needs revision.
