# AB/Sturmian Layer Direction — Foundation for Carry Exhaustion

Date: 2026-06-29  
Status: Layer 1.5 research direction / foundation note

Related notes:
- [`carry-lemma-f-explore.md`](./carry-lemma-f-explore.md)
- [`arch-s-adic-sturmian-directions.md`](./arch-s-adic-sturmian-directions.md)

Suggested compact name for the broader space:

```text
ABC space = Archimedean–Beatty–Carry space
```

The original name "Archimedean–S-adic–Sturmian selector space" remains descriptive,
but ABC space is shorter and closer to the proof-facing structure:

- **A** = Archimedean floor/window geometry
- **B** = Beatty/Sturmian support language
- **C** = 2-adic carry/corridor dynamics

## 0. Executive Call

Spend focused time making the AB/Sturmian layer solid.

The main weakness in the current Lemma F / terminal-boundary proof is not the local
carry obstruction itself. The weak point is exhaustion: knowing exactly which
Beatty/Sturmian local states are possible for arbitrary rows.

This layer should answer:

1. What is the AB word for a row?
2. What local support/gap factors can occur?
3. Where are the active phases?
4. What terminal factors occur near $q_J < m \le q_{J+1}$?
5. Which symbolic descriptors should be passed to carry/corridor automata?
6. Can observed Beatty factors be replaced by certified Beatty factors?

Current call:

- Prioritize Layer 1.5 now.
- Keep Layer 4 as conceptual guidance, not the main proof engine yet.

## 1. Purpose

This note defines the Layer 1.5 program: **AB/Sturmian Foundation for Carry Exhaustion**.

The goal is not to develop Sturmian theory broadly. The goal is to extract exactly
the AB/Sturmian facts needed by the carry machinery.

The ideal deliverable is an interface contract:

- Layer 1 says what symbolic inputs are possible.
- Carry layers say whether those inputs can remain integer-admissible.

## 2. Why Layer 1 Matters Now

The terminal Lemma F work shows:

- formal boundary branches exist,
- but the actual carry cannot remain glued to them at full required 2-adic depth.

However, arbitrary-$n$ strengthening requires:

```text
observed Beatty terminal factors
  → certified Beatty terminal factors
  → arbitrary-row terminal language
```

That is a pure AB/Sturmian question.

A solid Layer 1 can convert

```text
terminal-language = beatty-observed-factors
```

into

```text
terminal-language = beatty-certified-factors for the theorem slope window
```

or at least into a finite family statement.

## 3. Core Deliverables

### 3.1 AB word definition and normalization

State cleanly how $w_A$ is represented.

Candidate normalization: $q_j = \lfloor jn/u \rfloor$.

Clarify:

1. Which coordinate is used: A positions, B positions, or support positions?
2. What phase/rotation convention fixes the AB word uniquely?
3. What symmetries remain: cyclic rotation, reversal, complement, endpoint shift?
4. Which convention is used by the carry reports?

**Deliverable:** Definition: AB/Beatty support convention for row $(n,u)$.

### 3.2 Slope regime and gap alphabet

For the positive-$D$ AB rows under study, record the slope range that gives
$g_j = q_{j+1} - q_j \in \{1, 2\}$.

**Deliverable:** Lemma: In the theorem slope regime, the AB support gap alphabet is $\{1, 2\}$.
Also record the exact regime in which larger gaps cannot occur.

### 3.3 Local factor language

For bounded radius $r$, classify possible local gap factors
$g_i\, g_{i+1} \cdots g_{i+r-1}$.

Methods:

1. Direct Beatty/Sturmian factor theorem.
2. Continued-fraction / Ostrowski factor generation.
3. Rotation interval partition.
4. Certified finite factor enumeration for a slope window.

**Deliverable:** Certified local factor language for the theorem slope window and
required radius $r$.

### 3.4 Terminal factor language

The key Lemma F interface is terminal. Terminal index: $q_J < m \le q_{J+1}$.

Classify local factors around $J$:

```text
..., g_{J-3}, g_{J-2}, g_{J-1}, g_J, g_{J+1}, ...
```

with descriptors:

- $d_0 = m - q_J$
- $q_J \bmod$ small powers
- $J \bmod$ beta-period
- local slope/Ostrowski state
- active flag context

**Deliverable:** Terminal Beatty factor classification. This is the highest-value
Layer 1 item for Lemma F.

### 3.5 Active phase classification

Classify active phases only to the extent needed for phase atlas and carry corridors.

For each phase $p$, compute or characterize:

- active/inactive
- valley rank
- local AB gap factor
- Ostrowski digits of $p$
- rotation coordinate
- distance to nearest AB valley
- window/corridor type

**Deliverable:** AB active-phase interface table.

### 3.6 Ostrowski descriptors

For each relevant phase/support index, record:

- continued-fraction convergents of $n/u$
- Ostrowski expansion of index
- carry digits
- return-time type
- local Christoffel block

**Deliverable:** Ostrowski descriptor schema for AB active/terminal states. The goal
is to make reports produce data in a form that can reveal finite families.

## 4. Reports to Build

### 4.1 AB/Sturmian foundation table

```text
--report ab-sturmian-foundation
--positive-d-only
--max-n 20000
--emit word,support,gaps,slope,cf,ostrowski,active,terminal
```

Emit per row: `n`, `u`, `slope = n/u`, `positive_D`, `continued_fraction`,
`convergents`, `semiconvergent_status`, `AB_word_convention`, `support_q`,
`support_gap_alphabet`, `gap_counts`, `factor_counts_by_radius`, `terminal_J`,
`terminal_d0`, `terminal_gap_context`, `active_phase_count`, `active_phase_summary`.

### 4.2 Local factor language by slope window

```text
--report ab-local-factor-language
--positive-d-only
--max-n 20000
--radius-list 4,6,8,12,16
--slope-window theorem
--dedupe-by factor,ostrowski_class
```

Emit: `radius`, `factor`, `count`, `first_seen_row`, `last_seen_row`,
`slope_interval`, `ostrowski_class`, `terminal_seen`, `active_seen`, `carry_bad_seen`.

Purpose: identify which local factors are universal, rare, terminal-only, or carry-dangerous.

### 4.3 Terminal factor exhaustion report

```text
--report ab-terminal-factor-exhaustion
--positive-d-only
--max-n-list 5000,10000,20000,40000,80000
--radius-list 4,6,8,12
--include beta_period_classes
```

Emit: `max_n`, `radius`, `terminal_factor_count`, `new_terminal_factors`,
`new_terminal_factor_classes`, `new_beta_period_classes`, `new_d0_classes`,
`stabilized_factor_count`, `carry_bad_factor_count`.

Purpose: determine whether terminal factors stabilize or grow by predictable families.

### 4.4 Active phase atlas support report

```text
--report ab-active-phase-support
--positive-d-only
--max-n 20000
--phase-window full
--emit ostrowski,local_gap,valley,window_type
```

Emit per active phase: `n`, `u`, `p`, `phase_offset_from_p_star`,
`rotation_coordinate`, `ostrowski_digits`, `valley_rank`, `local_gap_context`,
`window_type`, `expected_corridor_type`.

### 4.5 AB factor to carry-state interface

```text
--report ab-factor-carry-interface
--positive-d-only
--max-n 20000
--state-bits 12
--radius 8
--join lemma_f_bad_states
```

Emit: `local_factor_id`, `factor_word`, `terminal_or_active`, `ostrowski_class`,
`beta_phase_class`, `d0_class`, `possible_carry_states`, `bad_state_seen`,
`bad_edge_seen`, `exit_family`.

Purpose: map pure AB/Sturmian local factors to carry obstruction families.

## 5. Theorems to Aim For

**Theorem A (AB support convention).** For row $(n,u)$ in the AB regime, the minimax
AB support is the balanced support

```math
q_j = \lfloor jn/u + \theta \rfloor
```

for the normalized phase $\theta$, up to cyclic rotation.

**Theorem B (gap alphabet).** In the positive-$D$ near-critical theorem regime, every
AB support gap is either 1 or 2.

**Theorem C (bounded local factor).** For every fixed radius $r$, the AB local factor
language in the theorem slope window is generated by the finite Sturmian factor set
determined by the continued-fraction prefixes up to depth $r$.

**Theorem D (terminal factor classification).** The terminal support condition
$q_J < m \le q_{J+1}$ restricts the local factor and phase data to a finite set of
Ostrowski classes. These classes are exactly those emitted by the terminal factor
certificate. This is the direct bridge to Lemma F.

**Theorem E (active phase classification).** Active phases are exactly the rotation
indices whose Ostrowski digits satisfy a bounded carry condition relative to the AB
valley profile.

## 6. Interface Contract for Higher Layers

Layer 1 should provide the following contract to Lemma F and forced-corridor analysis.

For any row $(n,u)$ and phase/support index under consideration, provide:

| Field | Description |
|-------|-------------|
| `row_id`, `n`, `u` | row identifier |
| `slope_class` | continued-fraction regime |
| `continued_fraction_prefix` | CF prefix to depth $r$ |
| `ostrowski_class` | Ostrowski digit class of index |
| `support_index j`, `q_j` | Beatty support position |
| `local_gap_factor radius r` | gap word around $j$ |
| `terminal_flag`, `active_flag` | phase classification |
| `phase_offset_from_p_star` | offset from minimizer |
| `J_mod_beta_period` | period class |
| `d0 = m - q_J` | terminal offset |

Higher layers can then append:

| Field | Description |
|-------|-------------|
| `beta_mod_k`, `kappa_mod_k` | carry modular data |
| `forced_branch_or_corridor_id` | corridor label |
| `Delta_mod_k`, `v2_Delta` | 2-adic valuation |
| `required_depth` | depth for carry certificate |
| `defect`, `rank_or_exit_family` | exit classification |

## 7. Current Focus Recommendation

Current priority order:

1. Build AB/Sturmian foundation and terminal factor exhaustion reports.
2. Continue Lemma F obstruction growth/family classification.
3. Build phase atlas / forced corridor generalization.
4. Return to Layer 4 ABC/S-adic target-avoidance formalism after the interface stabilizes.

Layer 4 has real potential, but should not be the main focus yet. It is likely the
right eventual conceptual language, but premature abstraction could obscure the
concrete carry obstruction.

Layer 1.5 is the best immediate investment because it is:

- tractable,
- mathematically clean,
- directly useful for arbitrary-$n$ exhaustion, and
- likely to simplify every higher layer.

## 8. Practical Short-Term Work Block

Recommended immediate implementation sequence:

- [ ] Add `--report ab-sturmian-foundation`.
- [ ] Add `--report ab-local-factor-language`.
- [ ] Add `--report ab-terminal-factor-exhaustion`.
- [ ] Add `--report ab-active-phase-support`.
- [ ] Add `--report ab-factor-carry-interface`.
- [ ] Write a small theorem-facing section: AB support/gap convention.
- [ ] Cross-link terminal factor classes to Lemma F bad-state families.

Recommended first proof target:

> **Lemma:** In the positive-$D$ theorem slope regime, the AB support gap alphabet is
> $\{1, 2\}$, and bounded terminal factors are generated by the certified
> Beatty/Sturmian factor language.

## 9. Bottom Line

The AB/Sturmian layer should be made solid now, but in a targeted way.

Do not try to write a broad Sturmian monograph. Instead, build the exact Layer 1
interface needed by the carry machinery:

- AB support convention
- local factor language
- terminal factor exhaustion
- active phase descriptors
- Ostrowski classes
- interface to $\beta$/$\Delta$/carry states

This is the most tractable layer and the one most likely to convert current
certificate-backed results into stronger arbitrary-row statements.
