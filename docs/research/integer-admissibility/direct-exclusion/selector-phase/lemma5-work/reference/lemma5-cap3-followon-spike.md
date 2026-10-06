# Lemma 5 Cap-3 Follow-On Spike

Date: 2026-06-20

Purpose: continue the cap-residue route without further extending
`lemma5-cap-residue-core-spike.md`.  Treat that older note as the detailed
ledger.  This note is the active launchpad for the next rounds: proof-contract
extraction, sidecar algebra review, and falsifiable probes.

## Current Status

L5-main is still the proof that the legal low-prefix entrance progression
misses every theorem-relevant centered active cell:

```math
(Q_b+2^L\mathbb Z)\cap I_p=\emptyset.
```

In the cap-dominated branch, write

```math
M=2^L,
\qquad
I_p=[\alpha_p,\beta_p]\cap\mathbb Z,
\qquad
W_p=\beta_p-\alpha_p+1,
```

and

```math
d_p=D2^{\ell_p},
\qquad
N_p=3^{o_p}\rho_{\min}^A+D c_p,
\qquad
\beta_p=\left\lfloor {N_p\over d_p}\right\rfloor.
```

The Cap-3 target is

```math
1\le (Q_b-\beta_p)\bmod M\le M-W_p.
```

The core algebra is now simple.  Define

```math
P_p=d_pQ_b-N_p.
```

If the transport convention is

```math
2^{\ell_p}Q_b-c_p=3^{o_p}q_p(Q_b),
```

then

```math
P_p=3^{o_p}D(q_p(Q_b)-m_A).
```

Since $Q_b$ is integral,

```math
Q_b-\beta_p=
\left\lceil {P_p\over d_p}\right\rceil.
```

Thus the sign core is

```math
Q_b>\beta_p
\quad\Longleftrightarrow\quad
P_p>0
\quad\Longleftrightarrow\quad
q_p(Q_b)>m_A.
```

The singleton/range bridge is also closed as elementary algebra.  If

```math
0\le Q_b<M,
\qquad
0\le\alpha_p\le\beta_p<M,
\qquad
Q_b>\beta_p,
```

then

```math
1\le Q_b-\beta_p\le M-W_p,
```

so the circular cap-residue exclusion follows.

Equivalently, inside one residue window,

```math
1\le (q-B)\bmod M\le M-W
\quad\Longleftrightarrow\quad
q\notin[A,B].
```

The observed branch is the right-side case $q>B$.

## What Is Still Open

The remaining proof debt is not the floor algebra.  It is the theorem-scope
selection statement:

```text
Every cap endpoint that survives L5-Cap-1 and L5-Cap-2 either has
q_p(Q_b)>m_A, or is routed to centered damage, L5B, or the finite bad-bucket
certificate.
```

Current reads:

| Debt | Status | Next proof move |
|---|---|---|
| L5-Cap-1 legal fiber normalization | likely close | State the bounded representative and singleton-collapse hypotheses exactly. |
| L5-Cap-2 cap endpoint dominance | likely close, but endpoint ties matter | State when the AB-floor cap is the true active upper endpoint. |
| L5-Cap-3 sign | promising and central | Prove cap endpoints lie in a high-suffix/contact-height branch with $q_p(Q_b)>m_A$. |
| L5-Cap-3 singleton/range | algebraically closed | Extract as a short lemma and stop re-proving it in probes. |
| L5-Cap-3 no-wrap/P-side certificate | promising fallback | Keep exact P-side interval certificate as the robust ledger. |
| $\beta_p$ high-block formula | corrected, not primary | Do not use the raw high-block formula without the carry correction. |

## Current Data

The adversarial data supports the simple right-side branch:

| run | active | formal hard | hits | cap-residue | P-cert | $P_p>0$ | singleton range |
|---|---:|---:|---:|---:|---:|---:|---:|
| row `(1024,646)`, `B=24,C=8` | `39` | `2` | `0` | `39 / 39` | `39 / 39` | `39 / 39` | `39 / 39` |
| row `(4096,2584)`, `B=24,C=8` | `8` | `2` | `0` | `8 / 8` | `8 / 8` | `8 / 8` | `8 / 8` |

The row `1024` prefix-length sweep also passed for all active records:

| cap bits | active | $P_p>0$ | singleton | P-cert | raw beta high-block |
|---:|---:|---:|---:|---:|---:|
| `20` | `37` | `37 / 37` | `37 / 37` | `37 / 37` | `0 / 37` |
| `22` | `37` | `37 / 37` | `37 / 37` | `37 / 37` | `0 / 37` |
| `24` | `39` | `39 / 39` | `39 / 39` | `39 / 39` | `0 / 39` |
| `26` | `35` | `35 / 35` | `35 / 35` | `35 / 35` | `0 / 35` |
| `28` | `37` | `37 / 37` | `37 / 37` | `37 / 37` | `0 / 37` |

Interpretation: the robust invariant is not the raw beta high block.  The
robust invariant is the no-wrap ordering shape

```math
0\le \beta_p\ll Q_b\ll 2^L,
```

plus exact P-side interval exclusion.

## Round Result 2026-06-20

This round executed the planned three-prong split: sidecar lemma extraction,
selector blackboard review, and prefix-focused probes.

### Sidecar Lemma Extraction

The theorem-ready easy lemmas are now stable.

**Cap3-Sign Identity.**  Under $D>0$, true cap endpoint

```math
\beta_p=\left\lfloor {N_p\over d_p}\right\rfloor,
\qquad
d_p=D2^{\ell_p},
\qquad
N_p=3^{o_p}\rho_{\min}^A+D c_p,
```

integer $Q_b$, global AB floor $m_A=\rho_{\min}^A/D$, and transport

```math
2^{\ell_p}Q_b-c_p=3^{o_p}q_p(Q_b),
```

one has

```math
Q_b>\beta_p
\quad\Longleftrightarrow\quad
P_p>0
\quad\Longleftrightarrow\quad
q_p(Q_b)>m_A.
```

The strict inequality matters: $P_p=0$ gives $Q_b=\beta_p$, a zero-bucket
case rather than exclusion.  The sign of $c_p$ is convention-sensitive, and
the cap endpoint must already be the true active upper endpoint after Cap-2.

**Cap3-Singleton Range.**  If

```math
0\le Q_b<M,
\qquad
0\le\alpha_p\le\beta_p<M,
\qquad
Q_b>\beta_p,
```

then

```math
1\le (Q_b-\beta_p)\bmod M\le M-W_p,
```

and therefore $(Q_b+M\mathbb Z)\cap I_p=\emptyset$.  This is the observed
right-side branch; the left-side branch $Q_b<\alpha_p$ could also exclude but
is not the current selector.

### Selector Blackboard Review

The selector should be stated as a contrapositive impossibility theorem:

```text
centered hard branch
+ legal singleton fiber
+ true cap endpoint p
+ no L5B upper gate
+ no centered damage
+ q_p(Q_b)<=m_A
```

is impossible, except for finitely certified bad buckets.

This is cleaner than trying to prove a universal high-suffix membership
statement.  High-suffix placement can be one route, but the theorem should
also allow direct P-side certificates and finite bucket certificates.

The focused `gpt-5.5` `tnh-gen` selector call failed with
`EMPTY_CONTENT_WITH_TOKENS` and wrote no output.  The fallback `gpt-5.4`
external review succeeded:
`working_data/tnh_gen_l5_cap3_followon_selector_gpt54_20260620.md`.

Its most useful reduction is the finite bad-branch form.  The bad sign branch
$q_p(Q_b)\le m_A$ is equivalent to

```math
2^{\ell_p}Q_b-c_p\le3^{o_p}m_A,
```

with the divisibility constraint

```math
2^{\ell_p}Q_b-c_p=3^{o_p}t.
```

So for fixed cap data, the bad branch lies in the explicit finite set

```math
Q_b=
{c_p+3^{o_p}t\over2^{\ell_p}},
\qquad
0\le t\le m_A,
\qquad
c_p+3^{o_p}t\equiv0\pmod {2^{\ell_p}}.
```

The next proof move is to convert the routing labels into explicit
inequalities or congruences that exclude this finite interval, or isolate it
as a finite bad-bucket family.

### Probe Results

The probe was extended with:

- `--mutation-region {local,prefix,suffix,all}`;
- `beta_corrected_high_block`;
- `beta_corrected_high_block_formula_pass`;
- `beta_corrected_below_prefix_q`;
- `cap_endpoint_in_suffix_window`;
- `cap_endpoint_suffix_offset`.

The small row `(89,56)` prefix-region smoke passed all corrected fields:
`working_data/l5_cap3_prefix_region_smoke_row89_20260620.md`.

The row `(1024,646)` prefix-perturbation falsifier used prefix-only fixed-row
swaps:

```bash
uv run python tools/probe_l5_adversarial_cap_residue.py \
  --row 1024,646 --cap-bits 24 --deficit-cap 8 \
  --h2-samples 256 --random-samples 256 --random-depth 4 \
  --beam-size 32 --beam-iterations 2 --mutations-per-seed 8 \
  --mutation-depth 2 --mutation-region prefix \
  --frontier-size 96 --progress-every 25 --top 24 \
  --records-csv working_data/l5_cap3_prefix_perturb_row1024_20260620.csv \
  > working_data/l5_cap3_prefix_perturb_row1024_20260620.md \
  2> working_data/l5_cap3_prefix_perturb_row1024_20260620.log
```

Result: `838` scored, `52` formal-hard, `246` active, `0` hits, `246 / 246`
cap-residue exclusions.  On the `96` frontier active records:

- $P_p>0$: `96 / 96`;
- singleton range: `96 / 96`;
- P-side interval certificate: `96 / 96`;
- corrected beta formula: `96 / 96`;
- corrected beta below prefix $Q_b$: `96 / 96`;
- `gap + beta = prefix_q`: `96 / 96`;
- cap endpoint in suffix window: `96 / 96`, always offset `127`;
- best stress case improved to $\log_2(\delta/W)=11.3186`;
- minimum height gap $q_p(Q_b)/m_A-1$ dropped to about `12.2294`.

The row `(4096,2584)` corrected-carry confirmation was lighter:

```bash
uv run python tools/probe_l5_adversarial_cap_residue.py \
  --row 4096,2584 --cap-bits 24 --deficit-cap 8 \
  --h2-samples 32 --random-samples 32 --random-depth 4 \
  --beam-size 8 --beam-iterations 1 --mutations-per-seed 2 \
  --mutation-depth 2 --mutation-region prefix \
  --frontier-size 32 --progress-every 10 --top 12 \
  --no-contact-scan \
  --records-csv working_data/l5_cap3_beta_carry_row4096_20260620.csv \
  > working_data/l5_cap3_beta_carry_row4096_20260620.md \
  2> working_data/l5_cap3_beta_carry_row4096_20260620.log
```

Result: `76` scored, `8` formal-hard, `16` active, `0` hits, `16 / 16`
cap-residue exclusions.  All `16` active records passed $P_p>0$, singleton
range, P-side interval, corrected beta formula, corrected beta below prefix
$Q_b$, `gap + beta = prefix_q`, and cap endpoint in the suffix window.  Best
stress case was $\log_2(\delta/W)=20.0417`.

Interpretation: prefix perturbations significantly reduce the gap margin but
still do not threaten the selector.  The corrected beta carry is now a useful
diagnostic and should replace the raw beta high-block formula in future
probes.

## Next-Round Split

Use a three-prong round.

### 1. Sidecar Lemma Extraction

Promote the two sidecar lemmas above into `lemma5-cap-residue-sublemmas.md`
or a theorem-facing proof draft:

- **Cap3-Sign Identity.**  Under positive denominator and matching transport
  convention,

  ```math
  Q_b>\beta_p
  \quad\Longleftrightarrow\quad
  q_p(Q_b)>m_A.
  ```

  Required caveats: $D>0$, strict inequality, global AB floor
  $\rho_{\min}^A$, exact sign of $c_p$, and true cap endpoint.

- **Cap3-Singleton Range.**  If $Q_b$ and $I_p$ lie in the same fundamental
  window and $Q_b>\beta_p$, then the lifted residue progression misses
  $I_p$.

The output should be proof text, not another exploratory note.

### 2. Blackboard Core

Work locally or with a second sidecar on the actual open selector:

```text
Why is the theorem-relevant cap endpoint p in a branch with q_p(Q_b)>m_A?
```

Natural formulations to test:

- Contrapositive finite bad-branch form:

  ```math
  Q_b=
  {c_p+3^{o_p}t\over2^{\ell_p}},
  \qquad
  0\le t\le m_A,
  \qquad
  c_p+3^{o_p}t\equiv0\pmod {2^{\ell_p}}.
  ```

  Determine which branch hypothesis excludes these candidates.
- $p$ belongs to the high-suffix contact set $J$, so the existing high-suffix
  lower bound gives $q_p(Q_b)>m_A$.
- If $p\notin J$, then the active cell has fixed centered damage and routes
  out before Cap-3.
- Endpoint dominance plus AB mechanical order forces the pulled-back cap
  endpoint below the legal low-prefix representative.
- The P-side interval certificate follows from a one-constraint Chvatal
  rounding certificate even when ordinary sign proof is awkward.

This is the real proof spike for the next round.

### 3. Main-Thread Probes

Run probes that try to break the current selector shape, not broad random row
search.

Highest-value falsifiers:

1. Enumerate finite bad-branch candidates for active records and test which
   branch labels exclude them.
2. More aggressive prefix perturbations around row `(1024,646)` that preserve
   active/hard score but try to make corrected beta reach or exceed
   `prefix_q_mod_residue`.
3. Synthetic active cells or adversarial beam settings that drive
   $\log_2(\delta/W)$ toward `0`.
4. A contact-set audit: record whether each active cap endpoint belongs to the
   high-suffix set that would imply $q_p(Q_b)>m_A$.

Probe outputs should continue to include:

- `cap_phase_numerator_positive`;
- `cap_contact_height_gap_over_ab_floor`;
- `cap_singleton_range_pass`;
- `cap_phase_p_interval_pass`;
- `prefix_q_mod_residue`;
- `prefix_q_residue_matches_gap_beta`;
- raw and corrected beta carry fields.

## Immediate Commands To Stage

The first new probe should be a row `1024` prefix-perturbation run, because it
is fast enough to iterate and directly attacks the current falsifier.

The second should be a lighter row `4096` confirmation only after the row
`1024` falsifier is clean.

Use `working_data/` outputs and stream progress.  Prefer names of the form:

```text
working_data/l5_cap3_prefix_perturb_row1024_YYYYMMDD.*
working_data/l5_cap3_beta_carry_row4096_YYYYMMDD.*
```

## Stop Conditions

Stop extending this route and escalate if a probe finds any active hard record
with:

- $P_p\le0$;
- `cap_singleton_range_pass=0`;
- P-side interval certificate failure;
- `beta_mod_residue >= prefix_q_mod_residue` after corrected carry handling;
- a cap endpoint outside the high-suffix selector with no centered-damage or
  endpoint-dominance explanation.

Otherwise the next proof target is clear: formalize the two easy lemmas, then
prove the endpoint-scope sign selector.

## Round Result 2026-06-20B

This round focused on the finite bad branch and the exact P-side selector.
The main correction is conceptual: Cap-3 should not be over-formulated as a
universal right-side statement.  In one fundamental window, the target is

```math
Q_b\notin[\alpha_p,\beta_p].
```

The observed branch is $Q_b>\beta_p$, but $Q_b<\alpha_p$ is also an exclusion.
Thus the theorem-facing selector should be stated with a P-side bad bucket or
an outside-interval disjunction, with the strict sign route as a strong
sufficient branch.

### Finite Bad-Branch Lemma Candidate

Assume

```math
2^{\ell_p}Q_b-c_p=3^{o_p}t,
\qquad
t=q_p(Q_b)\in\mathbb Z.
```

Then integrality of $Q_b$ is equivalent to

```math
t\equiv -c_p(3^{o_p})^{-1}\pmod {2^{\ell_p}}.
```

Under the bounded window $0\le Q_b<M$, the bad sign branch
$q_p(Q_b)\le m_A$ lies in the finite progression

```math
\left\lceil {-c_p\over3^{o_p}}\right\rceil
\le t\le
\min\left(
\left\lfloor m_A\right\rfloor,
\left\lfloor {2^{\ell_p}(M-1)-c_p\over3^{o_p}}\right\rfloor
\right),
\qquad
t\equiv -c_p(3^{o_p})^{-1}\pmod {2^{\ell_p}}.
```

This replaces the earlier shorthand $0\le t\le m_A$, which silently assumes
nonnegative transported height.  If nonnegativity is later proved as a branch
invariant, the lower endpoint can be strengthened to `0`.

In bounded $Q$ coordinates, the harmful core is

```math
Q\in[\alpha_p,\beta_p],
\qquad
0\le Q<M,
\qquad
2^{\ell_p}Q\equiv c_p\pmod {3^{o_p}}.
```

The equality case $t=m_A$ remains a zero-bucket case: if it is integral and
admitted by the congruence, then $P_p=0$ and $Q_b=\beta_p$.

### Selector Review

The safer contrapositive target is now:

```text
centered hard branch
+ legal singleton fiber
+ true cap endpoint p
+ no L5B upper gate
+ no centered damage
+ P-side bad bucket
```

is impossible, except for finite bad buckets that can be explicitly listed and
routed.  This avoids proving the stronger universal claim that every surviving
cap endpoint must satisfy $q_p(Q_b)>m_A$.

Review caveats to carry forward:

- endpoint ties matter; the true cap endpoint statement must be tie-safe;
- current adversarial probes score selected/frontier active cells, not every
  active endpoint in a row;
- strict inequalities are essential, especially at $P_p=0$;
- the P-side certificate

  ```math
  1\le [P_p]_{d_pM}\le (M-W_p)d_p
  ```

  should be promoted ahead of raw high-block formulas.

### D2 Selector Certificate Contract

The theorem-facing selector contract is now:

```math
\mathrm{LegalCap}(R,p,b)\wedge Q_b\in H_p
\Longrightarrow
\mathrm{Finite}(R,p,b)\vee
\mathrm{Damage}(R,p,b,\eta)\vee
\mathrm{L5BGate}(R,p,b,J,i_*).
```

The certificate ledger should interpret this as follows:

- `selector_scope_status=theorem_scope_candidate` means D1, no-wrap, and
  q/t consistency have passed for the selected record.
- `selector_hit=0` means there is no current D2 obstruction in that selected
  record; it is not a positive proof of the theorem over unenumerated cells.
- `selector_hit=1` means $Q_b\in H_p$ in theorem scope and must have exactly
  one exact route.
- allowed exact routes are `finite_exception`, `fixed_centered_damage`, and
  `l5b_upper_gate`.
- a theorem-scope hit with `unclassified_hit`,
  `missing_exception_id`, `missing_centered_margin`, or
  `missing_l5b_certificate` is a proof failure, not a warning.

`tools/validate_l5_selector_certificates.py` now enforces this route contract
when `selector_strict_route` and `selector_certificate_missing` fields are
present.  It rejects selector hits without `selector_exact_route_certified=1`,
invalid route labels, nonempty missing-certificate reasons, and exact routes
attached to non-hit rows.  The existing row1024 accepted-floor-tie audit still
passes because it contains `96` theorem-scope rows with `selector_hit=0`.

Finite-route implementation update: `probe_l5_adversarial_cap_residue.py` now
certifies the finite bad-bucket route when the exact bad-branch arithmetic
places the transported contact height inside the finite bad `t` progression:

```text
contact_height_divisible=1,
contact_bad_rank is present,
contact_bad_rank_above_count=0.
```

Such a hit is emitted as:

```text
selector_strict_route=finite_exception
selector_certificate_status=certified_finite_exception
selector_exact_route_certified=1
finite_exception_id=bad_t_rank_<rank>_of_<count>
```

The validator checks the finite id, bad `t` count, rank, and
`finite_bad_rank_above_count=0`.  This is the first positive D2 route with an
executable certificate.

Centered-damage implementation update:
`probe_l5_adversarial_cap_residue.py` now also certifies the centered-damage
route, but only when the exact centered defect exceeds the AB-stability
threshold.  The emitted margin is

```math
G_A^-(w)-{C_{\mathrm{AB}}\over n}
```

in exact rational numerator/denominator form:

```text
selector_strict_route=fixed_centered_damage
selector_certificate_status=certified_centered_damage
selector_exact_route_certified=1
centered_damage_margin_num>0
centered_damage_margin_den>0
```

Hard-band failures without this exact positive centered margin remain
uncertified.

L5B-route implementation update:
`probe_l5_adversarial_cap_residue.py` now emits and can certify the exact L5B
upper-gate route fields for a theorem-scope hit.  The producer computes the
forced suffix window $J=[B,N-d)$, the pullback endpoint $i_*$, endpoint ridge
$r_i$, shielded maximum $S_M$, and exact margins

```math
\gamma=r_i-K,\qquad \sigma=S_M-K,
```

using the final-scale defaults $M=0.25$, $c_0=0.01$, and
$K=c_0+M-f$.  It marks `l5b_upper_gate` certified only when the L5B pullback
endpoint agrees with the selected cap endpoint and either:

- `l5b_branch=high_endpoint` with $\gamma\ge0$; or
- `l5b_branch=low_no_shield` with the adjacent local bit certificate from
  L5B and $\sigma>0$.

The validator checks the emitted `l5b_J_*`, `l5b_branch`, `l5b_i_star`,
`l5b_r_i_*`, `l5b_S_M_*`, `l5b_gamma_*`, and `l5b_sigma_*` fields whenever a
ledger claims `selector_strict_route=l5b_upper_gate`.  A conservative row1024
smoke run wrote
`working_data/l5_cap3_d2_l5b_route_smoke_row1024_20260620.certificates.csv`
and validated cleanly; it contained `15` theorem-scope no-hit rows, so it
exercises producer/validator compatibility but not a live L5B hit.  D2 still
requires theorem proof that every theorem-scope $Q_b\in H_p$ hit is covered by
one of the finite, centered, or certified L5B branches.

### Probe Extension

`probe_l5_adversarial_cap_residue.py` now records:

- right/left/outside interval branches:
  `prefix_q_minus_alpha`, `prefix_q_minus_beta`,
  `prefix_q_below_alpha`, `prefix_q_above_beta`,
  `prefix_q_outside_interval`;
- finite integer bad-branch fields:
  `cap_contact_height_divisible`, `cap_bad_t_min`,
  `cap_bad_t_max`, `cap_bad_t_count`,
  `cap_contact_bad_t_gap`;
- the previous exact P-side, corrected beta carry, and suffix-window fields.

### Row 1024 Prefix Stress

Command output:

- report: `working_data/l5_cap3_finite_bad_prefix_row1024_20260620.md`
- CSV: `working_data/l5_cap3_finite_bad_prefix_row1024_20260620.csv`
- log: `working_data/l5_cap3_finite_bad_prefix_row1024_20260620.log`

The run generated `1025` candidates, scored `802` unique words, found `74`
formal-hard records and `326` active cap-source records, with `0` hits.

Frontier summary:

| audit | result |
|---|---:|
| cap-residue exclusion | `128 / 128` |
| outside interval | `128 / 128` |
| right branch $Q_b>\beta_p$ | `128 / 128` |
| left branch $Q_b<\alpha_p$ | `0 / 128` |
| $P_p>0$ | `128 / 128` |
| P-side interval certificate | `128 / 128` |
| corrected beta carry | `128 / 128` |
| corrected beta below prefix | `128 / 128` |
| finite integer bad $t$ candidates | `0 / 128` |

Best stress improved to

```text
log2(delta/W)=7.101856
```

with width `11` and `Q_b-\beta_p=1511` in the best frontier record.  This is
substantially closer than the prior row `1024` prefix run while still clearing
all exact certificates.

Interpretation: the observed selected-frontier branch remains right-side and
P-side certified.  The finite integer bad set is empty in these bounded
representatives because the transported height congruence is not integral in
the one-window representative.  This supports treating the finite bad branch
as a separate theorem-scope selector certificate rather than the whole sign
story.

### Row 4096 Prefix Confirmation

Command output:

- report: `working_data/l5_cap3_finite_bad_prefix_row4096_20260620.md`
- CSV: `working_data/l5_cap3_finite_bad_prefix_row4096_20260620.csv`
- log: `working_data/l5_cap3_finite_bad_prefix_row4096_20260620.log`

The run generated `417` candidates, scored `367` unique words, found `34`
formal-hard records and `139` active cap-source records, with `0` hits.

Frontier summary:

| audit | result |
|---|---:|
| cap-residue exclusion | `96 / 96` |
| outside interval | `96 / 96` |
| right branch $Q_b>\beta_p$ | `96 / 96` |
| left branch $Q_b<\alpha_p$ | `0 / 96` |
| $P_p>0$ | `96 / 96` |
| P-side interval certificate | `96 / 96` |
| corrected beta carry | `96 / 96` |
| corrected beta below prefix | `96 / 96` |
| finite integer bad $t$ candidates | `0 / 96` |

Best stress was

```text
log2(delta/W)=17.0059
```

with width `2` and `Q_b-\beta_p=263221` in the best frontier record.  The
same selected cap endpoint offset `127` appeared throughout the frontier.

The higher-row confirmation did not improve on the row `1024` stress, but it
kept the exact certificates stable after much larger arithmetic.  The main
current falsifier remains a row `1024` or synthetic search that can drive
`log2(delta/W)` closer to `0`.

### Tooling Note

The live `tnh-gen` CLI now defaults `--reasoning` to `high` and exposes
`--no-max-tokens-limit`.  In the current implementation this resolves the
request to the registry model maximum, not to an omitted OpenAI
`max_completion_tokens` parameter.  For `gpt-5.5`, the current registry maximum
is `16384`.  That should avoid the previous self-imposed `12000` cap, but it
is not a literal unlimited-generation mode.

## `gpt-5.5` Follow-Up Review

The `gpt-5.5` `tnh-gen` review eventually returned after one retryable timeout:

- output: `working_data/tnh_gen_l5_cap3_finite_bad_push_gpt55_20260620.md`
- stderr: `working_data/tnh_gen_l5_cap3_finite_bad_push_gpt55_20260620.stderr.log`

The main simplification is decisive: Cap-3 should be promoted as an exact
outside-interval / P-bucket equivalence.  Let

```math
d=D2^{\ell_p},
\qquad
N=3^{o_p}\rho_{\min}^A+D c_p,
\qquad
\beta=\left\lfloor {N\over d}\right\rfloor,
```

and write

```math
s=N-d\beta,
\qquad
0\le s<d,
\qquad
P=dQ-N=d(Q-\beta)-s.
```

Then, under one-window hypotheses

```math
0\le Q<M,
\qquad
0\le\alpha\le\beta<M,
\qquad
W=\beta-\alpha+1,
```

one has the exact equivalence

```math
Q\notin[\alpha,\beta]
\quad\Longleftrightarrow\quad
1\le (Q-\beta)\bmod M\le M-W
\quad\Longleftrightarrow\quad
1\le [P]_{dM}\le (M-W)d.
```

This makes the P-side bucket the primary Cap-3 algebra lemma.  The sign route
$q_p(Q_b)>m_A$ is only the right-side sufficient branch $Q_b>\beta_p$.

The review also tightened the finite bad branch.  The broad sign-bad set is
not the theorem target; the actually harmful middle set is

```math
H_p=
[\alpha_p,\beta_p]
\cap
\left\{
Q:\ 2^{\ell_p}Q\equiv c_p\pmod {3^{o_p}}
\right\}.
```

Equivalently, since $2^{\ell_p}$ is invertible modulo $3^{o_p}$,

```math
H_p=
[\alpha_p,\beta_p]\cap
\left(r_Q+3^{o_p}\mathbb Z\right),
\qquad
r_Q\equiv c_p(2^{\ell_p})^{-1}\pmod {3^{o_p}}.
```

The transported-height version is

```math
T_\alpha=
\left\lceil {2^{\ell_p}\alpha_p-c_p\over3^{o_p}}\right\rceil,
\qquad
T_\beta=
\left\lfloor {2^{\ell_p}\beta_p-c_p\over3^{o_p}}\right\rfloor,
```

with

```math
t\equiv -c_p(3^{o_p})^{-1}\pmod {2^{\ell_p}}.
```

The exact missing selector is now:

```text
centered hard + legal singleton + true cap endpoint
+ no L5B upper gate + no centered damage
  -> Q_b notin H_p.
```

Equivalently, the contrapositive is:

```text
Q_b in H_p
  -> L5B upper gate, centered damage, or finite listed exception.
```

The review explicitly warns that local algebra alone does not exclude
$H_p\ne\emptyset$; a centered/no-L5B/no-damage invariant must do real work.
This is now the sharp proof debt.

### New Probe Target

The next probe field should therefore be the exact harmful-middle count

```text
uncertified_bad_H_count
```

where, until explicit L5B/damage routing labels are implemented, this is simply
the size of $H_p$ for the selected active cap interval.  A positive value in
the theorem-scoped branch is a direct falsifier of the current selector.

`probe_l5_adversarial_cap_residue.py` now includes this exact audit:

- Q-side fields: `cap_harmful_q_modulus`, `cap_harmful_q_residue`,
  `cap_harmful_q_count`, `cap_harmful_q_first`, `cap_harmful_q_last`;
- transported-height fields: `cap_harmful_t_modulus`,
  `cap_harmful_t_residue`, `cap_harmful_t_min`, `cap_harmful_t_max`,
  `cap_harmful_t_count`, `cap_harmful_t_first`, `cap_harmful_t_last`;
- cross-check and falsifier fields: `cap_harmful_counts_match`,
  `prefix_q_in_harmful_middle`, `uncertified_bad_H_count`.

### Harmful-Middle Probe Results

The exact $H_p$ audit was run on the same focused prefix perturbation settings
as the previous round.

Row `(1024,646)`:

- report: `working_data/l5_cap3_harmful_middle_prefix_row1024_20260620.md`
- CSV: `working_data/l5_cap3_harmful_middle_prefix_row1024_20260620.csv`
- log: `working_data/l5_cap3_harmful_middle_prefix_row1024_20260620.log`

Summary:

| audit | result |
|---|---:|
| scored / active cap-source | `802 / 326` |
| hits | `0` |
| frontier cap-residue exclusion | `128 / 128` |
| frontier P-side certificate | `128 / 128` |
| frontier right branch | `128 / 128` |
| $H_p$ count | `0 / 128` |
| Q/t harmful count agreement | `128 / 128` |
| `prefix_q_in_harmful_middle` | `0 / 128` |
| `uncertified_bad_H_count` | `0 / 128` |

Best stress remained

```text
log2(delta/W)=7.101856
```

with the best record at width `11` and $Q_b-\beta_p=1511$.

Row `(4096,2584)`:

- report: `working_data/l5_cap3_harmful_middle_prefix_row4096_20260620.md`
- CSV: `working_data/l5_cap3_harmful_middle_prefix_row4096_20260620.csv`
- log: `working_data/l5_cap3_harmful_middle_prefix_row4096_20260620.log`

Summary:

| audit | result |
|---|---:|
| scored / active cap-source | `367 / 139` |
| hits | `0` |
| frontier cap-residue exclusion | `96 / 96` |
| frontier P-side certificate | `96 / 96` |
| frontier right branch | `96 / 96` |
| $H_p$ count | `0 / 96` |
| Q/t harmful count agreement | `96 / 96` |
| `prefix_q_in_harmful_middle` | `0 / 96` |
| `uncertified_bad_H_count` | `0 / 96` |

Best stress remained

```text
log2(delta/W)=17.0059
```

with the best record at width `2` and $Q_b-\beta_p=263221$.

Interpretation: in these selected frontier records, the theorem-sharp harmful
middle set is not merely routed out; it is empty.  This is stronger than the
previous broader bad-sign audit and matches the exact `gpt-5.5` selector
shape.  The next falsifier should search directly for active theorem-scope
records with `uncertified_bad_H_count > 0`.

## Final Crux Review Launch 2026-06-20

The final crux packet was sent to reviewers and to a detached `gpt-5.5`
`tnh-gen` run.

Detached `tnh-gen` job:

- screen session: `l5_cap3_final_crux_gpt55_20260620`
- script: `working_data/run_tnh_gen_l5_cap3_final_crux_20260620.zsh`
- input packet: `working_data/tnh_gen_l5_cap3_final_crux_input_20260620.md`
- output: `working_data/tnh_gen_l5_cap3_final_crux_gpt55_20260620.md`
- stdout: `working_data/tnh_gen_l5_cap3_final_crux_gpt55_20260620.stdout.log`
- stderr: `working_data/tnh_gen_l5_cap3_final_crux_gpt55_20260620.stderr.log`
- status:

  ```bash
  screen -ls | rg l5_cap3_final_crux_gpt55_20260620
  ls -lh working_data/tnh_gen_l5_cap3_final_crux_gpt55_20260620.*
  tail -n 80 working_data/tnh_gen_l5_cap3_final_crux_gpt55_20260620.stderr.log
  ```

Exact command inside the script:

```bash
../tnh-scholar/.venv/bin/tnh-gen \
  --prompt-dir working_data/tnh_gen_prompts \
  run \
  --prompt collatz_algebra_review \
  --input-file working_data/tnh_gen_l5_cap3_final_crux_input_20260620.md \
  --model gpt-5.5 \
  --reasoning max \
  --no-max-tokens-limit \
  --output-file working_data/tnh_gen_l5_cap3_final_crux_gpt55_20260620.md
```

Outcome: the first `gpt-5.5` call failed without usable text.  The screen
session ended and stderr recorded:

```text
provider-status:ProviderStatus.FAILED
provider-missing-payload
trace_id=76cfb459bc3d495b96469e41eb9c23bf
error_code=EMPTY_CONTENT_WITH_TOKENS
```

Stdout reported:

```text
Error: Provider returned no extractable text after consuming completion tokens.
```

A retry was launched with a tighter prompt that asks for visible output first:

- screen session: `l5_cap3_final_crux_retry_gpt55_20260620`
- script: `working_data/run_tnh_gen_l5_cap3_final_crux_retry_20260620.zsh`
- input packet: `working_data/tnh_gen_l5_cap3_final_crux_retry_input_20260620.md`
- output: `working_data/tnh_gen_l5_cap3_final_crux_retry_gpt55_20260620.md`
- stdout: `working_data/tnh_gen_l5_cap3_final_crux_retry_gpt55_20260620.stdout.log`
- stderr: `working_data/tnh_gen_l5_cap3_final_crux_retry_gpt55_20260620.stderr.log`

Retry status:

```bash
screen -ls | rg l5_cap3_final_crux_retry_gpt55_20260620
ls -lh working_data/tnh_gen_l5_cap3_final_crux_retry_gpt55_20260620.*
tail -n 80 working_data/tnh_gen_l5_cap3_final_crux_retry_gpt55_20260620.stderr.log
```

Outcome: the retry returned usable text:

- output: `working_data/tnh_gen_l5_cap3_final_crux_retry_gpt55_20260620.md`
- stdout: `working_data/tnh_gen_l5_cap3_final_crux_retry_gpt55_20260620.stdout.log`
- stderr: `working_data/tnh_gen_l5_cap3_final_crux_retry_gpt55_20260620.stderr.log`
- trace: `d48d7a8f3c46410ea4e960a38a68a15a`

It agreed that the smallest hard core is the transported-height exclusion,
but gave a useful equivalent contact-residue form.  Let

```math
r_p=N_p-d_p\beta_p,
\qquad
0\le r_p<d_p,
```

and define

```math
C_p=\left\lceil {r_p\over3^{o_p}}\right\rceil,
\qquad
F_p=\left\lfloor {r_p+d_p(W_p-1)\over3^{o_p}}\right\rfloor,
```

with

```math
R_p=[\rho_{\min}^A-D\tau_p]_{d_p}.
```

Then the harmful condition is equivalently

```math
H_p\ne\emptyset
\quad\Longleftrightarrow\quad
(R_p+d_p\mathbb Z)\cap[C_p,F_p]\ne\emptyset.
```

This is just the same obstruction in cap-contact coordinates, but it is likely
the better theorem-facing bridge to L5B/no-damage routing:

```text
Q_b in H_p
  -> contact-residue interval hit
  -> L5B upper gate, centered damage, or finite listed exception.
```

## Reviewer Consensus and Local Attempt

Both sidecar reviewers converged on the same sharpening.  The robust Cap-3
theorem should not assert $H_p=\emptyset$ unless an additional admissibility
lemma proves that every point in $H_p$ is a legal singleton candidate.  L5-main
only needs the legal singleton to miss:

```math
Q_b\notin H_p.
```

Positive $H_p$ with `prefix_q_in_harmful_middle = 0` is therefore a failure of
the stronger empty-$H_p$ selector, not necessarily a failure of L5.

The proof-facing form is the transported-height residue statement.  Define

```math
T_\alpha=
\left\lceil {2^{\ell_p}\alpha_p-c_p\over3^{o_p}}\right\rceil,
\qquad
T_\beta=
\left\lfloor {2^{\ell_p}\beta_p-c_p\over3^{o_p}}\right\rfloor,
```

and

```math
\tau_p\equiv -c_p(3^{o_p})^{-1}\pmod {2^{\ell_p}},
\qquad
0\le\tau_p<2^{\ell_p}.
```

Then

```math
H_p\ne\emptyset
\quad\Longleftrightarrow\quad
(\tau_p+2^{\ell_p}\mathbb Z)\cap[T_\alpha,T_\beta]\ne\emptyset.
```

The final crux is therefore the low-address starvation statement

```math
\text{surviving theorem-scope cap endpoint}
\quad\Longrightarrow\quad
(\tau_p+2^{\ell_p}\mathbb Z)\cap[T_\alpha,T_\beta]=\emptyset.
```

In the current row `1024` and row `4096` frontier probes, this is very strong:
the transported windows are tiny and low, around `1955..1963`, while the least
nonnegative residue $\tau_p$ is enormous.  Equivalently, the Q-side residue
$r_Q$ is nowhere near the active interval.

My local proof attempt reaches the same boundary.  If $Q\in H_p$, then

```math
2^{\ell_p}Q-c_p=3^{o_p}t
```

for an integer $t\in[T_\alpha,T_\beta]$.  Since

```math
\beta_p=
\left\lfloor {3^{o_p}\rho_{\min}^A+D c_p\over D2^{\ell_p}}\right\rfloor,
```

the upper condition $Q\le\beta_p$ translates into $t\le m_A$ up to the
integer-floor boundary.  The harmful branch is exactly: the suffix transport
from $p$ to the entrance maps a very low transported integer $t$ back into the
AB-floor band.  The cap floor algebra repackages this condition but does not
contradict it by itself.

So the missing ingredient is not another floor manipulation.  It must be a
global branch invariant:

- no L5B upper gate forces $\tau_p>T_\beta$ or otherwise excludes the residue
  class;
- centered damage catches the cases where the low residue can land in the
  window;
- finite exceptions cover any remaining low-suffix contacts.

### Immediate Falsifiers

The reviewers identified several concrete falsifier channels to keep visible:

- $H_p>0$ with `prefix_q_in_harmful_middle = 0`: failure of empty-$H_p$, not of
  L5-main.
- `prefix_q_in_harmful_middle = 1`: direct failure of the current selector
  unless routed to L5B, centered damage, or a finite exception.
- endpoint ties such as `cap:...;order:...`: cap dominance may be overstated.
- zero bucket / endpoint equality: $Q_b=\beta_p$ is harmful even when the
  P-side residue view is being used.
- left-side misses: $Q_b<\alpha_p$ can prove L5 but is not a positive-sign
  branch.
- no-wrap assumptions: the equivalence requires
  $0\le Q_b<M$ and $0\le\alpha_p\le\beta_p<M$.
- low $o_p$: if $3^{o_p}$ is small, $H_p$ can be dense and should not be
  expected to be empty.

The probe now records all-scored active-cap counters before frontier trimming:
`active_cap_h_positive`, `active_cap_prefix_in_h`,
`active_cap_h_positive_not_prefix`, `active_cap_h_count_match_fail`,
`active_cap_upper_noncap_ties`, and `active_cap_h_max_count`.  This closes the
main audit gap where a positive $H_p$ case could be hidden by the displayed
frontier.

### Row 1024 All-Scored Counter Audit

After adding the all-scored counters, the row `(1024,646)` prefix stress was
rerun with contact scanning disabled:

- report: `working_data/l5_cap3_final_crux_counter_row1024_20260620.md`
- CSV: `working_data/l5_cap3_final_crux_counter_row1024_20260620.csv`
- log: `working_data/l5_cap3_final_crux_counter_row1024_20260620.log`

Summary:

| audit | result |
|---|---:|
| generated / scored | `1025 / 838` |
| formal-hard | `52` |
| active cap-source | `246` |
| hits | `0` |
| all-scored active-cap $H_p>0$ | `0 / 246` |
| all-scored `Q_b in H_p` | `0 / 246` |
| all-scored $H_p$ max count | `0` |
| all-scored q/t count failures | `0 / 246` |
| endpoint non-cap ties | `246 / 246` |
| cap-residue exclusions | `246 / 246` |
| frontier $H_p$ count | `0 / 128` |
| frontier P-side certificate | `128 / 128` |
| frontier right branch | `128 / 128` |

The positive result is stronger than the previous frontier-only statement:
for this row and search regime, no scored active cap-source record has a
nonempty harmful middle set.  The caveat is also now explicit: every active
cap source in this run had an endpoint tie of the form `cap:...;order:...`,
so the proof statement must remain tie-safe.

## L5B Bridge Round 2026-06-20

The Cap-3 obstruction is now routed through proof-v2 as:

```text
Q_b in H_p
  -> L5B upper gate, centered damage, or finite listed exception.
```

The L5B upper-contact branch was promoted into
`lemma5b-final-scale-proof.md`.  The theorem-facing read is:

- fix $0<f<M<1$, $c_0>0$, and $K=M-f+c_0<(1-M)/2$;
- in a forced zero-address suffix with $|J|\ge2$, $P_j>0$, and
  $r_j\ge0$, the upper-contact endpoint either has $r_i\ge K$ and gives
  $G_A^-(w)\ge c_0$ directly, or has $r_i<K$ and must satisfy the no-shield
  invariant $S_M=\max_j(r_j-e_j)>K$;
- hence every theorem-scope L5B upper-contact suffix gives fixed centered
  damage once the no-shield recurrence lemma, finite/front cases, and indexing
  conventions are handled.

The `gpt-5.5` bridge review made the missing L5B invariant explicit.  At the
upper endpoint,

```math
\mu_s(\Omega_M;f)=c_0+S_M-K,
```

so the low-endpoint branch is exactly $r_i<K\Rightarrow S_M>K$.  A stronger
budget sufficient for this, when its extra endpoint-position hypotheses are
available, is

```math
r_i+S_M\ge1-M.
```

This budget is not the universal local theorem: it is a useful diagnostic and
optional strengthened branch.  The local target remains the no-shield
recurrence statement $S_M>K$.

`probe_l5_adversarial_cap_residue.py` now keeps the exact harmful-middle audit
separate from route proxies:

- `harmful_middle_status`: `empty_h`, `prefix_misses_h`, `prefix_in_h`, or
  `h_audit_inconsistent`;
- `harmful_middle_route`: only meaningful when `harmful_middle_status` is
  `prefix_in_h`; possible values are `tie_hazard`, `finite_exception`,
  `l5b_upper_gate_candidate`, `centered_damage_candidate`, or `unclassified`;
- `harmful_middle_route_basis`: short audit text explaining the route label.

This avoids overclaiming: current L5B and centered-damage labels are candidate
routes until the exact L5B gate and fixed centered-damage certificates are
ported into the probe.

### Theorem-Facing Selector Bridge Checklist

The proof-v2 bridge should be stated only after L5-Cap-1 and L5-Cap-2 have
put the record in theorem scope: a legal singleton representative $Q_b$ in one
fundamental window, a true active cap endpoint $p$, exact
$I_p=[\alpha_p,\beta_p]$, and the no-wrap hypotheses
$0\le Q_b<M$ and $0\le\alpha_p\le\beta_p<M$.

In that scope, the desired selector is:

```text
Q_b in H_p
  -> finite listed exception, fixed centered damage, or L5B upper gate.
```

Use this strict discharge order when turning probe records into proof
certificates:

1. **Finite listed exception.**  Exact only when the hit is attached to an
   explicit exception id, finite-front row/bucket data, and a checked
   disposition.  The current broad bad-branch arithmetic is exact, but it is
   not itself a routed exception until the candidate appears in the finite
   list.
2. **Fixed centered damage.**  Exact only with a rational centered-damage
   margin showing the active cell is discharged independently of L5B.  Current
   `centered_damage_candidate` labels are route hints, not certificates.
3. **L5B upper gate.**  Exact only with suffix data for the forced
   zero-address window: $J$, $|J|$ or finite/front class, $K$, endpoint
   $r_i$, and either the high endpoint $r_i\ge K$ or the low-endpoint
   no-shield certificate $S_M>K$.  Current `l5b_upper_gate_candidate` labels
   are proxies until these exact fields are emitted.
4. **Unclassified hit.**  Any theorem-scope `prefix_in_h` record not discharged
   above is a live Cap-3 selector counterexample, not a harmless positive
   $H_p$ count.

Current exact probe labels:

- `harmful_middle_status`, `H_p` count, and `prefix_q_in_harmful_middle` are
  exact arithmetic audits of the middle set for the displayed cap interval.
- P-side quantities such as $P_p$, $q_p(Q_b)-m_A$, right/left interval branch,
  and singleton-range/no-wrap checks are exact conditional on the true cap
  endpoint and no-wrap hypotheses.
- q/t consistency checks and finite bad-branch candidate enumeration are exact
  arithmetic checks, but they do not by themselves supply a theorem route.

Current proxy or caution labels:

- `tie_hazard` is a cap-dominance warning, not a discharge route.
- `finite_exception` is theorem-exact only when linked to a named checked
  exception; otherwise it is a candidate bucket label.
- `centered_damage_candidate` and `l5b_upper_gate_candidate` are proof-route
  hypotheses until their exact rational certificate tables are added.

The missing certificate table should therefore include one row per theorem-hit
with: cap identity, $H_p$ membership/count, true-endpoint/no-wrap flags,
finite-exception id if any, centered-damage margin if any, L5B suffix window
and endpoint slack if any, final strict-route label, and an `unclassified`
reason when no route applies.

### Selector Certificate Probe Fields

`probe_l5_adversarial_cap_residue.py` now emits a derived selector certificate
layer in the CSV and Markdown report.  These fields deliberately do not upgrade
proxy labels into proof certificates:

- `selector_scope_status`: `theorem_scope_candidate` only when the selected
  record has a cap upper endpoint, no blocked endpoint tie under the active
  tie policy, singleton/no-wrap range, and consistent $H_p$ q/t counts;
- `endpoint_tie_hazard`, `endpoint_tie_floor_certified`, and
  `endpoint_tie_policy`: distinguish raw cap/non-cap upper-source ties from
  the D1 policy.  By default, floor-certified ties remain blocked; with
  `--accept-floor-certified-ties`, a tied row can enter theorem-scope only
  when the selected integer upper endpoint equals the cap endpoint floor;
- `true_upper_floor`, `cap_endpoint_numerator`,
  `cap_endpoint_denominator`, `cap_endpoint_floor`, and
  `cap_endpoint_floor_delta`: exact D1 audit fields for the selected cap
  endpoint;
- `selector_hit`: true only for theorem-scope candidates with
  `harmful_middle_status=prefix_in_h`;
- `selector_strict_route`: strict discharge order applied to the hit:
  `finite_exception`, `fixed_centered_damage`, `l5b_upper_gate`, or
  `unclassified_hit`;
- `selector_certificate_status`: names the missing exact object, such as
  `missing_exception_id`, `missing_centered_margin`, or
  `missing_l5b_certificate`;
- `selector_exact_route_certified`: currently false for all proxy routes until
  explicit finite ids, rational centered margins, or L5B endpoint slack tables
  are added.

Read: a future adversarial row with `selector_hit=1` and
`selector_certificate_status=unclassified_hit` is the cleanest Cap-3 selector
counterexample shape.  A row with `selector_hit=1` and a missing-certificate
status tells us which exact table to implement next.

The probe also accepts

```bash
--selector-certificates-csv working_data/*.csv
```

to write a normalized certificate ledger.  This ledger includes theorem-scope
cap records and explicit theorem-scope blockers such as endpoint ties.  It
records cap identity, $H_p$ membership/count fields, no-wrap and tie flags,
strict route status, and reserved columns for the exact certificate objects
still missing from the proof: finite exception ids, rational centered-damage
margins, and L5B endpoint slack $(r_i,S_M,\gamma,\sigma)$.  Blank reserved
columns mean the route is not yet theorem-certified, not that the value is
zero.

The D1 floor-tie policy can be toggled with

```bash
--accept-floor-certified-ties
```

This does not prove D1 globally.  It only tells the probe to treat selected
cap/non-cap endpoint ties as theorem-scope when
`cap_endpoint_floor_delta=0`; the proof still needs the all-endpoints
integer-floor dominance lemma.

The normalized ledger can be checked with

```bash
uv run python tools/validate_l5_selector_certificates.py working_data/*.certificates.csv
```

Use the same accepted-tie policy when validating accepted-tie ledgers:

```bash
uv run python tools/validate_l5_selector_certificates.py \
  --accept-floor-certified-ties working_data/*.certificates.csv
```

The validator enforces the current certificate contract: conservative tied
rows must stay blocked, accepted floor ties must have exact selected floor
equality, theorem-scope rows must pass no-wrap and $H_p$ q/t consistency, and
theorem-scope selector hits must already have an exact finite, centered, or
L5B route certificate.

The probe also accepts

```bash
--endpoint-audits-csv working_data/*.endpoints.csv
```

to write the full D1 endpoint-list audit for selected frontier records.  Each
row records one upper-producing endpoint $V=N/Q$, its floor, the D1 residual
$N-m_pQ$, the raw comparison against the cap endpoint, whether it was one of
the selected integer upper sources, and whether it attains the true rational
minimum.

Smoke run:

- report: `working_data/l5_cap3_selector_certificate_smoke_row89_20260620.md`
- CSV: `working_data/l5_cap3_selector_certificate_smoke_row89_20260620.csv`
- certificate CSV:
  `working_data/l5_cap3_selector_certificate_smoke_row89_20260620.certificates.csv`
- log: `working_data/l5_cap3_selector_certificate_smoke_row89_20260620.log`

For row `(89,56)`, the smoke found `6` active cap records in
`theorem_scope_candidate` selector scope, `0` selector hits, and
`selector_certificate_status=no_selector_hit` for all scoped records.

Row `(1024,646)` certificate panel:

- report: `working_data/l5_cap3_selector_certificate_row1024_20260620.md`
- CSV: `working_data/l5_cap3_selector_certificate_row1024_20260620.csv`
- certificate CSV:
  `working_data/l5_cap3_selector_certificate_row1024_20260620.certificates.csv`
- log: `working_data/l5_cap3_selector_certificate_row1024_20260620.log`

With `B=64`, `C=64`, and a moderate local beam, the panel found `10` active
cap records, `8` theorem-scope certificate rows, `2` endpoint-tie blocked
records, and `0` selector hits.  The normalized certificate ledger therefore
has `8` rows, all with `selector_certificate_status=no_selector_hit`.

Prefix-aligned row `(1024,646)` certificate panel:

- report:
  `working_data/l5_cap3_selector_certificate_prefix_row1024_20260620.md`
- CSV: `working_data/l5_cap3_selector_certificate_prefix_row1024_20260620.csv`
- certificate CSV:
  `working_data/l5_cap3_selector_certificate_prefix_row1024_20260620.certificates.csv`
- log: `working_data/l5_cap3_selector_certificate_prefix_row1024_20260620.log`

With the historical `B=24`, `C=8` prefix-stress setup, the run reproduced the
all-scored pattern: `838` scored, `246` active cap-source records, and `0`
hits.  The frontier certificate ledger has `96` rows, all
`selector_scope_status=blocked_endpoint_tie` and
`selector_certificate_status=not_theorem_scope`.  This identifies the next
formal D1 cleanup target: prove these cap/order endpoint ties preserve the
integer endpoint, or restate the Cap-3 interval with the true tied endpoint.

D1 floor-tie policy rerun:

- conservative report:
  `working_data/l5_cap3_d1_floor_tie_blocked_row1024_20260620.md`
- conservative certificate CSV:
  `working_data/l5_cap3_d1_floor_tie_blocked_row1024_20260620.certificates.csv`
- accepted-floor-tie report:
  `working_data/l5_cap3_d1_floor_tie_accept_row1024_20260620.md`
- accepted-floor-tie certificate CSV:
  `working_data/l5_cap3_d1_floor_tie_accept_row1024_20260620.certificates.csv`

Both ledgers contain the same `96` frontier rows.  All have
`endpoint_tie_hazard=1`, `endpoint_tie_floor_certified=1`, and
`cap_endpoint_floor_delta=0`.  Under the conservative policy, all `96` remain
`selector_scope_status=blocked_endpoint_tie` with
`endpoint_tie_policy=certified_floor_tie_blocked_by_policy`.  Under
`--accept-floor-certified-ties`, all `96` become
`selector_scope_status=theorem_scope_candidate`, all with
`selector_certificate_status=no_selector_hit` and `selector_hit=0`.

Interpretation: for the selected frontier records, the cap/order tie is an
integer-floor tie, not a lower competing endpoint.  This is strong evidence
for the D1 harmless-tie lemma, but the theorem still needs the universal
all-upper-endpoints floor comparison before the accepted policy can be used in
the final proof.

Both ledgers pass `tools/validate_l5_selector_certificates.py` under their
respective policies.

Full endpoint-list audit:

- report:
  `working_data/l5_cap3_d1_endpoint_audit_accept_row1024_20260620.md`
- certificate CSV:
  `working_data/l5_cap3_d1_endpoint_audit_accept_row1024_20260620.certificates.csv`
- endpoint audit CSV:
  `working_data/l5_cap3_d1_endpoint_audit_accept_row1024_20260620.endpoints.csv`
- log:
  `working_data/l5_cap3_d1_endpoint_audit_accept_row1024_20260620.log`

This accepted-tie endpoint audit found `5480` upper endpoints across the `96`
frontier records.  Every endpoint has `floor_safe=1`, every row has
`alpha_le_cap_floor=1`, and there are no raw under-cap endpoints.  The only
true-min / selected upper sources are `cap:p151` and `order:p151:t663`, one
of each per record, with raw cap comparison zero.  Therefore the historical
tie is an exact rational cap/order tie in this selected frontier, not a lower
order endpoint hidden inside the same integer floor band.

Proof cleanup review:

- output: `working_data/tnh_gen_v2_proof_cleanup_review_gpt55_20260620.md`
- trace: `1f2295f36206441081eed3c119d6432a`
- main ordering correction: write D1 endpoint/tie policy first, prove the L5B
  adjacent-witness certificate with uniform slack
  $\gamma_0=(1-M)/2-K>0$, then state the D2 selector trichotomy.  L5-main
  should assemble those certified routes rather than silently depend on them.
- next validator target: reject theorem-scope selector hits unless the ledger
  contains a finite-exception id, a rational centered-damage margin, or L5B
  endpoint slack $(J,i_*,r_i,S_M,\gamma,\sigma)$.

D1 floor-tie review:

- output: `working_data/tnh_gen_d1_floor_tie_review_gpt55_20260620.md`
- trace: `667b4497ae1f488e95086d641feec578`
- main conclusion: integer-floor dominance is enough for D1 endpoint equality.
  A competing endpoint can lie rationally below $\widehat U_p$ and still be
  harmless if it stays in the same integer floor band.
- exact residual form for the next endpoint audit:

  ```math
  V_{p,j}={N_{p,j}\over Q_{p,j}},
  \qquad
  N_{p,j}-m_pQ_{p,j}\ge0,
  \qquad
  m_p=\lfloor\widehat U_p\rfloor.
  ```

- caution: `cap:p151;order:p151:t663` is an integer-source tie, not a rational
  endpoint equality certificate; `cap_endpoint_floor_delta=0` is the selected
  D1 equality certificate.  The theorem proof still needs full endpoint-list
  residuals and an audit of whether D3/L5B ever needs raw rational cap
  dominance.
