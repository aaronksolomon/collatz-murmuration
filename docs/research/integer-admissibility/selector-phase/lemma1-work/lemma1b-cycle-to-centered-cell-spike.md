# Lemma 1B Cycle-To-Centered-Cell Spike

Date: 2026-06-18

Purpose: active workspace for L1B in
`integer-admissibility-proof-outline-v2.md`.  The current lesson is that L1B
should not remain a single opaque import lemma.  Existing AB minimax and
AB/Green work supports useful conditional branches, but it does not yet prove
that every large integer cycle survivor lies in the centered AB cell.

## Starting Point

The v2 outline currently uses the centered AB cell

```math
\mathcal D_{\mathrm{AB}}(f,C_{\mathrm{AB}})
=
\{w:m(w)\ge f m_A,\ G_A^-(w)\le C_{\mathrm{AB}}/n\}.
```

Inside this cell, the lower fence

```math
X_t(w)\ge f m_A+h_A(t)-C_{\mathrm{AB}}m_A/n
```

is exact and feeds L5/L5B.  The open L1B import was:

```math
\text{large surviving integer cycle}
\Longrightarrow
w\in\mathcal D_{\mathrm{AB}}(f,C_{\mathrm{AB}}).
```

That formulation is too monolithic for the current proof state.

Reviewer consensus from this round agrees: AB minimax and AB/Green stability
do not currently assemble into an unconditional cycle-to-cell import.  L1B
should be treated as a complement-exclusion theorem.  The centered cell is the
stable branch; the complement must be discharged by separate low-floor,
large-defect, or integer-contact arguments.

## What AB/Green Already Gives

### AB Minimax

For every fixed-row word in the positive-denominator AB strip,

```math
m(w)\le m_A.
```

This is the AB minimax theorem.  It is the upper-scale input used by L2B:
choose a cap $B$ with $m_A<2^B$, and an actual cycle minimum has a lift-zero
root below the cap.

AB minimax does not prove the lower floor gate $m(w)\ge f m_A$.

### Local AB/Green Floor Loss

The H2 and template work supports a row-scaled local symbolic loss:

```math
M(A)-M(w)\ge c/n
```

for covered AB-local residual words.  The correct coordinates are signed
defects and the AB Green kernel, not Hamming distance itself.

This is a local symbolic stability theorem.  It does not yet imply that an
arbitrary integer cycle survivor has small centered defect, nor does it prove
that an integer survivor enters the AB-local shell.

### Centered Defect Stability

Small centered defect implies AB lower-envelope localization.  In schematic
form,

```math
G_A^-(w)<\Gamma_A(\eta)/m_A\asymp C_\eta/n
\Longrightarrow
\text{the word minima lie near AB wells}.
```

This direction is useful after a small-defect hypothesis is available.  It is
not the L1B import direction.

## Clean Split

Replace the monolithic L1B with a branch reduction.

### L1B-Floor: High-Floor Dangerous Branch

Target:

```math
\text{survivor not excluded by the low-floor branch}
\Longrightarrow
m(w)\ge f m_A.
```

Status: open.  This is not supplied by AB minimax.  It needs either:

- a cycle-bound finite-front comparison showing the low-floor branch is already
  below the verified cycle threshold; or
- an integer-supply theorem proving that low AB-normalized floor cannot still
  satisfy the near-return/cycle constraints at large rows.

The constant $f=0.15$ is a working calibration, not yet a theorem constant.

### L1B-Stable: Centered Stability Branch

Definition:

```math
m(w)\ge f m_A,\qquad G_A^-(w)\le C_{\mathrm{AB}}/n.
```

Status: exact as a branch hypothesis.  It immediately gives the global AB
lower fence used by L5:

```math
X_t(w)\ge f m_A+h_A(t)-C_{\mathrm{AB}}m_A/n.
```

### L1B-Unstable: Large Centered-Defect Branch

Target:

```math
m(w)\ge f m_A,\qquad G_A^-(w)>C_{\mathrm{AB}}/n
\Longrightarrow
\text{excluded by separate closure/floor-loss theorem}.
```

Status: open as a global theorem.  L5B and the Step 4 shifted-margin machinery
produce large centered defect under additional zero-address / upper-contact
hypotheses, but those arguments use the stable branch as the contradiction
target.  They are not by themselves an import proof.

### L1B-Contact: Integer Survivor Enters A Branch

Target:

```math
\text{integer survivor near the high-floor frontier}
\Longrightarrow
\text{AB/Green-local, or undersupplied, or already low-floor}.
```

Status: open.  This is the integer-contact problem named in
`ab-green-floor-loss-program.md`.

The review warning is important: direct $D\mid\rho$ or denominator-absorption
pressure does not currently appear to select AB-centered words.  Arithmetic
frontier probes should be used as stress tests, not as an assumed proof route.

## Blackboard Round: Why This Split Is Natural

For an actual cycle, AB minimax gives

```math
m(w)\le m_A.
```

If $m_A<2^B$, then the minimum root is lift-zero and low entry follows.  This
is already L2B; it uses no lower floor gate.

The remaining proof branches are therefore about what low entry does to the
word geometry.

1. If the word is in the centered cell, L5-main tries to prove
   $\Theta_{\mathrm{all}}(f,C_{\mathrm{AB}}/n)>0$, contradicting the exact
   lift-zero value $E=0$.
2. If a suffix upper gate appears, L5B/Step 4 tries to produce fixed centered
   damage from the shifted AB ridge margin.
3. If the word has low floor $m(w)<f m_A$, the L5 lower fence is unavailable.
   This branch needs its own exclusion mechanism.
4. If the word has large centered defect, it is already geometrically far from
   AB, but a cycle proof still needs to connect that geometric damage to a
   finite-front or closure obstruction.

Thus the best current theorem architecture is a branch proof, not a direct
claim that all survivors are centered-small.

The cleanest possible L1B theorem statement is therefore:

```math
\text{positive integer cycle constraints}
\Longrightarrow
\left[
\begin{array}{l}
m(w)<f m_A\ \text{is excluded},\\
\text{or }G_A^-(w)>C_{\mathrm{AB}}/n\ \text{is excluded},\\
\text{or }w\in\mathcal D_{\mathrm{AB}}(f,C_{\mathrm{AB}}).
\end{array}
\right.
```

If either complement exclusion cannot be stated without reusing the L5
conclusion, then L1B should be downgraded in the outline to an explicit
conditional branch assumption, and the active theorem target should become the
missing complement-exclusion result.

## L1B / L5-Main Bridge Checklist

L1B should be formalized as a branch theorem whose stable branch imports into
L5-main, not as a standalone proof that every survivor is AB-centered.

- [ ] **Low-floor complement.**  Prove or finite-front audit that a large
  cycle survivor cannot remain in $m(w)<f m_A$ while satisfying the low-entry
  and near-return constraints.
- [ ] **Large-defect complement.**  Prove that
  $m(w)\ge f m_A$ and $G_A^-(w)>C_{\mathrm{AB}}/n$ is excluded by a
  closure/floor-loss or upper-contact mechanism independent of the L5-main
  contradiction, except when explicitly routed to L5B.
- [ ] **Stable centered branch.**  If
  $m(w)\ge f m_A$ and $G_A^-(w)\le C_{\mathrm{AB}}/n$, import the L1A lower
  fence into L5-main.
- [ ] **L5-main discharge.**  Under that stable-branch import, prove
  $\Theta_{\mathrm{all}}(f,C_{\mathrm{AB}}/n)>0$ by one-cone separation or,
  if one cone is too weak, by two-contact elimination.  This contradicts the
  exact lift-zero value $E=0$ supplied by L2B/L4.
- [ ] **No circularity.**  The low-floor and large-defect complement proofs
  must not assume $\Theta_{\mathrm{all}}>0$ unless they first reduce to the
  stable centered branch or to the separate L5B upper-contact branch.

Thus the current dependency is narrow: L1B supplies the branch import, while
L5-main closes only the stable centered branch.  The complement branches remain
active L1B debts.

## Fast Probe Round

Two fast orientation probes were run for this L1B pass.

### Entry Certificates

Command:

```bash
uv run python tools/probe_closure_entry_certificate.py \
  --row 233,147 \
  --cap-bits 24 \
  --deficit-cap 24 \
  --max-h2 3 \
  --swap-depth 3 \
  --samples-per-depth 40 \
  --random-samples 80 \
  --floor-min 0.15 \
  --green-max 100 \
  --seed 20260618 \
  --progress-every 100 \
  --record-csv working_data/l1b_entry_certificate_row233_B24_C24_probe_20260618.csv
```

Result:

| row | group | pass/total | certified | deficit top | tail weight q50/top | worst source |
|---:|---|---:|---:|---:|---:|---|
| `(233,147)` | `ab` | `1/1` | `1/1` | `6` | `89/89` | `ab` |
| `(233,147)` | `h2` | `3/3` | `3/3` | `7` | `105/119` | `h2:166->161` |
| `(233,147)` | `random` | `10/80` | `10/10` | `14` | `97/111` | `random:23` |
| `(233,147)` | `swap-3` | `40/40` | `40/40` | `16` | `101/117` | `swap-3:12` |

The nearest AB-local H2 record in this small probe had floor ratio `0.984`,
centered defect $nG_A^-\approx7.41$, and still had a high address obstruction
at bit `226` for row length `233`.

Second row:

```bash
uv run python tools/probe_closure_entry_certificate.py \
  --row 317,200 \
  --cap-bits 46 \
  --deficit-cap 32 \
  --max-h2 3 \
  --swap-depth 3 \
  --samples-per-depth 40 \
  --random-samples 80 \
  --floor-min 0.15 \
  --green-max 100 \
  --seed 20260618 \
  --progress-every 100 \
  --record-csv working_data/l1b_entry_certificate_row317_B46_C32_probe_20260618.csv
```

Result:

| row | group | pass/total | certified | deficit top | tail weight q50/top | worst source |
|---:|---|---:|---:|---:|---:|---|
| `(317,200)` | `ab` | `1/1` | `1/1` | `9` | `138/138` | `ab` |
| `(317,200)` | `h2` | `3/3` | `3/3` | `12` | `136/144` | `h2:255->12` |
| `(317,200)` | `random` | `2/80` | `2/2` | `10` | `117/134` | `random:7` |
| `(317,200)` | `swap-3` | `40/40` | `40/40` | `17` | `131/154` | `swap-3:6` |

Read: AB and AB-local high-floor samples continue to force high triangular
address bits.  This supports an entry-barrier theorem for AB-like classes, but
it is not yet a full L1B cycle-to-cell import.

### H2 Green Scale

Commands:

```bash
uv run python tools/probe_ab_green_h2.py --row 233,147 --top 8
uv run python tools/probe_ab_green_h2.py --row 317,200 --top 8
```

For row `(233,147)`, the smallest nonzero H2 floor loss was about `0.004558`
bits.  For row `(317,200)`, it was about `0.003347` bits.  The scaling is
consistent with an AB-local $c/n$ Green shell, but this shell is only a local
symbolic result.

### Reviewer Orientation Probes

The probe reviewer also ran three cheap no-output checks:

- row `(89,56)` H2 AB/Green with kernel residual: `1846/1848` H2 moves had
  nonzero global floor loss;
- small-row cycle-candidate frontier on rows `(18,11)` and `(20,12)`: top
  floor and top denominator absorption were mostly disjoint;
- row `(89,56)` closure-entry certificate at cap `20`: AB and both H2 passing
  records were row-scale certified.

Read: these reinforce the same point.  Local AB/Green stability is real, but
cycle-like arithmetic pressure and AB-centered geometry should not be assumed
to be the same axis.

## Falsifiable Hypotheses

### H1: AB-Like Entry Barrier

For fixed constants $f$ and $C$, high-floor / centered-small words force a high
triangular address bit:

```math
m(w)\ge f m_A,\quad G_A^-(w)\le C/n
\Longrightarrow
\exists h\ge n-C':\ell_h=1.
```

This is a clean theorem candidate because it is stated in the actual low-entry
coordinate.  It would contradict a long zero-address suffix directly.

Probe direction: extend `probe_closure_entry_certificate.py` to stratify by
centered $G_A^-$ gates near theorem scale and by exact high-floor frontier
families, not by Hamming labels.

### H2: Low-Entry Forces Centered Damage

Contrapositive form:

```math
\ell_h=0\quad(B\le h<n-C)
\Longrightarrow
m(w)<f m_A\quad\text{or}\quad G_A^-(w)>C/n.
```

This matches the centered-envelope working log and is closer to the L5/L5B
machinery.  It may be the sharper route than proving the entry barrier first.
The focused spike is now `lemma1b-low-entry-damage-spike.md`.

Probe direction: keep using `probe_integer_itinerary_shadow_phase.py` and
`probe_high_suffix_escape.py`, but summarize results in L1B terms:
low floor branch versus centered damage branch.

### H3: Stable Branch Suffices For L5, But Does Not Cover Everything

If H1 or H2 is proved, L1B can be replaced by a clean branch theorem:

```text
cycle survivor
  -> low entry by AB minimax
  -> either not in centered cell, hence excluded by H2,
     or in centered cell, hence L5/L5B contradiction.
```

This would avoid needing to prove a direct unconditional import into
$\mathcal D_{\mathrm{AB}}$.

## Next Probe Queue

These are the most L1B-direct probes suggested by review.

### P1: Arithmetic Frontier Plus AB/Green Rescore

Use `tools/probe_cycle_candidate_frontier.py` to find high-pressure
floor/denominator-absorption candidates, then rescore selected words with
`tools/probe_ab_green_cocycle.py`.

Clarifies whether cycle-like arithmetic pressure tends toward or away from the
centered AB cell.  A high-pressure candidate with $m(w)\ge f m_A$ but large
$nG_A^-$ would be evidence against a naive L1B import and in favor of the
branch-exclusion framing.

### P2: Candidate-Correction Plus Centered Rescore

Use `tools/probe_candidate_correction_distribution.py` on rows such as
`(233,147)` and `(317,200)`, keep records with small scale gap or high
correction concentration, and rescore by centered AB diagnostics.

Clarifies whether near-return integer supply already violates L1B, or whether
the exact cycle condition is doing additional work not visible in near-return
windows.

### P3: Centered Closure-Entry Gate Sweep

Use `tools/probe_closure_entry_certificate.py` with CSV output and
post-process by both `floor_ratio` and `centered_green_scaled_n`.

Falsifier: a record with high floor, theorem-scale centered defect, and no high
address-bit certificate.  Existing row `(317,200)` data supports the
obstruction under tight centered gates.

### P4: Shadow-Phase Dangerous-Cell Sweep

Use `tools/probe_integer_itinerary_shadow_phase.py` across caps on `(233,147)`
and at least one larger row/cap when feasible.

Falsifier: a low-sigma, high-floor, low-$nG_A^-$ forced low-entry record whose
shadow minima stay near AB wells.  Existing data instead shows forced
low-entry records far outside theorem-scale centered gates.

## Current Recommendation

Work L1B as a branch reduction:

1. State the exact stable branch as already done by L1A.
2. Treat L5-main as the discharge for only that stable branch:
   $\Theta_{\mathrm{all}}(f,C_{\mathrm{AB}}/n)>0$ is proved by one-cone
   separation or two-contact elimination after L1B imports the centered cell.
3. Spike H2, the contrapositive low-entry damage theorem, because it aligns
   with the best existing Step 3/Step 4 machinery.
4. Use H1 as the sharper entry-barrier probe for AB-like/local families.
5. Run P1/P2 only as L1B falsification and branch-shaping probes; do not expect
   broad arithmetic pressure to prove centered stability by itself.
6. Do not claim that AB minimax / Green already proves L1B.  It supplies the
   coordinates and local stability, not the integer-contact import.
