# Lemma 1B Asymptotic Collapse Summary

Date: 2026-06-23

Purpose: record the current high-level L1B conclusion from the 2026-06-23
work session, with pointers to the working-data runs and algebra-review
outputs that support it.

This note is a summary layer.  The detailed run outputs remain under
`working_data/`.

## Executive Summary

The main conclusion of this session is that the useful L1B theorem target is
**scale-free asymptotic collapse**, not a proof at a fixed local block length
such as `L32`.

The evidence now supports the following shape:

```text
dangerous + large local length
  -> absorber
  or positive ridge
  or terminal-deficit-1 shield.
```

In particular:

- `L32` is a cleanup threshold, not a structural theorem constant;
- lower-length sweeps already show monotone collapse of failures toward
  terminal-deficit-1 geometry;
- the first shield-to-cap ledger pass shows that the observed `L32` residual
  failures are either terminal-absorber cases or already have positive ridge
  damage;
- the remaining conceptual branch is not "prove a better finite `L`", but
  "exclude active-cap alignment for the pinned singleton residue in the
  terminal-shield / no-positive-ridge branch."

This substantially sharpens how L1B should feed into L5-main.

## Main Local Results

### 1. Fixed `L` is not structural

The `L`-sweep over the current HSE record set shows:

- row `(89,56)`: all failures are terminal-deficit-1 by `L24`;
- row `(145,91)`: all failures are terminal-deficit-1 by `L28`;
- row `(233,147)`: deficit `1` by `L20`, but remains the long-shield stress
  case.

So the point of `L32` is only that it is the first clean audit point where the
remaining set is small and uniformly terminal.  It is not a theorem scale.

Primary sources:

- `working_data/l1b_hse_length_sweep_scale_controls_20260623.md`
- `working_data/l1b_hse_length_sweep_counts_rows89_145_233_C24_20260623.csv`
- `working_data/l1b_hse_length_sweep_detail_16_20_rows89_145_233_C24_20260623.md`
- `working_data/l1b_hse_length_sweep_detail_24_28_32_rows89_145_233_C24_20260623.md`

### 2. The observed `L32` residual set is already thin

The first shield-to-cap ledger pass on the `L32` failures found:

- `172` residual failures total;
- all `172` are deficit-`1`;
- `160` have terminal absorbers;
- the remaining `12` already have positive ridge damage;
- no observed record yet realizes the pure branch
  `terminal shield + no positive ridge`.

So the hard conceptual branch still exists as a theorem obligation, but it is
not yet realized in the current observed residual set.

Primary sources:

- `working_data/l1b_hse_shield_to_cap_L32_rows89_145_233_C24_20260623.md`
- `working_data/l1b_hse_shield_to_cap_L32_rows89_145_233_C24_20260623.csv`

### 3. Naive component certificates are not the right theorem

The dynamic block-positive partition certificate remains strong, but the naive
"merge bad motifs, then require all complements nonnegative" component theorem
fails badly on the same exact record set.

This matters because it suggests the final theorem must allow a flexible
dynamic partition or a sharper routed reduction, not a rigid component-only
certificate.

Primary sources:

- `working_data/l1b_routed_and_component_audit_20260623.md`
- `working_data/l1b_hse_component_certificates_rows89_145_233_C24_20260623.md`
- `working_data/l1b_hse_block_certificates_rows89_145_233_C24_L32_rerun_20260623.md`
- `working_data/l1b_hse_block_certificates_rows89_145_233_C24_L90_rerun_20260623.md`

## Higher-Row Stress Read

The current high-row stress row is `(377,237)`, but it should not be treated as
a standalone finite proof target.  Its purpose is asymptotic diagnosis.

Completed evidence so far:

- exact `B30` low-entry scan found only `118` matched starts out of `2^30-1`;
- a relaxed follow-up range `90m..133m` produced only `3` starts;
- the current `B30` packet produced `0` HSE/floor records and `0` two-gap
  records.

This suggests that, at higher rows, exact low-entry admissibility may become
so sparse that the dangerous HSE / two-gap geometry disappears before the full
local mechanics matter.

Primary sources:

- `working_data/low_entry_language_row377_237_B30_20260622_summary.csv`
- `working_data/low_entry_range_row377_237_B30_90m_133m_20260622.md`
- `working_data/high_suffix_escape_row377_B30_90m_133m_relaxed_20260622.md`
- `working_data/l1b_hse_direct_damage_row377_B30_90m_133m_relaxed_20260622.md`
- `working_data/l1b_hse_two_gap_row377_B30_90m_133m_relaxed_20260622.md`

Follow-up run launched this session:

- session: `row377_B31_asymptotic_packet_20260623`
- script: `working_data/run_row377_B31_asymptotic_packet_20260623.zsh`
- log: `working_data/low_entry_language_row377_237_B31_20260623.log`

Expected outputs:

- `working_data/low_entry_language_row377_237_B31_20260623_summary.csv`
- `working_data/low_entry_language_row377_237_B31_20260623_records.csv`
- `working_data/high_suffix_escape_row377_B31_20260623.md`
- `working_data/l1b_hse_direct_damage_row377_B31_20260623.md`
- `working_data/l1b_hse_two_gap_row377_B31_20260623.md`

## Asymptotic Reframing of L5-Main

The strongest algebraic clarification from this session came from the
asymptotic `tnh-gen` review:

- input:
  `working_data/tnh_gen_l1b_l5_asymptotic_simplification_input_20260623.md`
- output:
  `working_data/tnh_gen_l1b_l5_asymptotic_simplification_gpt55_20260623.md`

That memo says the real asymptotic hard core is not "find a larger finite
shield length", but a normalized cap-alignment exclusion for the pinned
singleton residue `r_2(s)`.

Starting from

```math
0<\Gamma_t=3^o\rho_t^A-D(2^\ell r-c_v)\le D3^o\mathcal B,
```

divide by `D` and use `r=r_2(s)`:

```math
0<3^oX_A(t)+c_v-2^\ell r\le 3^o\mathcal B.
```

So the remaining L5-main obstruction is exactly the interval-hit problem

```math
r_2(s)\in I_t
=
\left[
\frac{3^oX_A(t)+c_v-3^o\mathcal B}{2^\ell},
\frac{3^oX_A(t)+c_v}{2^\ell}
\right)\cap\mathbb Z.
```

Equivalently, with `M=m_A`, define the normalized surplus

```math
\kappa_{t,s}
=
\frac{n}{3^oM}\bigl(3^oX_A(t)+c_v-2^\ell r_2(s)\bigr).
```

Then the target theorem becomes

```math
\kappa_{t,s}\notin(0,K].
```

This is the clean asymptotic formulation of the remaining cap-alignment
problem.

## What L1B Should Import Into L5

L1B should reduce dangerous survivors to the following normal form:

1. singleton low-entry pinning:

   ```math
   q_B=r_2(s);
   ```

2. terminal-deficit-1 shield normal form;
3. no positive ridge;
4. a small active cap set `T_{\text{act}}`.

At that point L5-main only needs to exclude

```math
r_2(s)\in\bigcup_{t\in T_{\text{act}}} I_t.
```

That is the right asymptotic interface between the two branches.

## Current Best Next Algebra Step

The most plausible missing invariant is a shield-to-cap / shield-to-D3 ledger
identity of the schematic form

```math
\Theta_{t,s}
:=
3^oX_A(t)+c_v-2^\ell r_2(s)
=
\mathrm{Cap}
-\mathrm{ShieldDebt}
-\mathrm{D3}
+\mathrm{Ridge}.
```

Under terminal deficit `1` and no positive ridge, the desired sign consequence
is

```math
\kappa_{t,s}\le 0
\quad\text{or}\quad
\kappa_{t,s}\ge K_*
```

for some `K_*>K`.

This is the narrowest current statement of the remaining gap.

## Session Working Notes

The most relevant working notes from this session are:

- `working_data/l1b_hse_length_sweep_scale_controls_20260623.md`
- `working_data/l1b_routed_and_component_audit_20260623.md`
- `working_data/l5_l1b_next_steps_20260623.md`

These are the compact working summaries.  The detailed raw probes remain in the
linked `working_data/` outputs above.
