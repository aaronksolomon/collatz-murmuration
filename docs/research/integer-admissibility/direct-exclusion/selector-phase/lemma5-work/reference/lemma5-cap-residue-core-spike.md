# Lemma 5 Cap-Residue Core Spike

Purpose: attack the hard core of the cap-residue route:

```math
1\le (Q_b-\beta_p)\bmod 2^L\le 2^L-W_p.
```

The three-debt map is `lemma5-cap-residue-sublemmas.md`.  This note focuses
only on Sublemma L5-Cap-3, the dyadic phase comparison between the low-prefix
entrance $Q_b$ and the AB floor cap endpoint.

Follow-on work should continue in `lemma5-cap3-followon-spike.md`.  This file
is now the detailed source ledger rather than the active round plan.

## Status

The current data makes the route strong:

| row/front | scored/active | formal hard | hits | cap-residue exclusions | best $\log_2(\delta/W)$ |
|---|---:|---:|---:|---:|---:|
| `(89,56)` + `(145,91)` H2 active cells | `4,900` active | `324` active hard | `0` | `4,900 / 4,900` | `13.937` formal-hard min |
| `(1024,646)` adversarial | `385` scored, `39` active | `2` | `0` | `39 / 39` | `18.4409` |
| `(4096,2584)` adversarial | `385` scored, `8` active | `2` | `0` | `8 / 8` | `22.3956` |

The proof debt is not broad search anymore.  It is the exact algebraic
comparison

```math
Q_b
\quad\text{versus}\quad
\left\lfloor
{3^{o_p}\rho_{\min}^A+D c_p\over D2^{\ell_p}}
\right\rfloor.
```

## Core Variables

Fix a cap-dominated active cell with minimizer $p$.  Set

```math
M=2^L,
\qquad
W_p=\beta_p-\alpha_p+1,
```

and

```math
A_p=D2^{\ell_p},
\qquad
N_p=3^{o_p}\rho_{\min}^A+D c_p.
```

The cap endpoint is

```math
\widehat U_p={N_p\over A_p},
\qquad
\beta_p=\lfloor\widehat U_p\rfloor.
```

Define the cap phase numerator

```math
P_p=A_pQ_b-N_p
=
D(2^{\ell_p}Q_b-c_p)-3^{o_p}\rho_{\min}^A.
```

Then

```math
Q_b-\beta_p
=
\left\lceil {P_p\over A_p}\right\rceil.
```

Thus in the singleton cap-above branch, $Q_b>\beta_p$ is equivalent to

```math
P_p>0.
```

This is the hard core in one line.

## Spike 1A: Contact-Height Sign Identity

The comprehensive `gpt-5.5` review identified the cleanest sign reduction.
If the transport from cap contact $p$ to the low-prefix entrance $b$ is

```math
2^{\ell_p}Q_b-c_p=3^{o_p}q_p(Q_b),
```

then

```math
P_p
=D(2^{\ell_p}Q_b-c_p)-3^{o_p}\rho_{\min}^A
=3^{o_p}D(q_p(Q_b)-m_A).
```

Therefore

```math
P_p>0
\quad\Longleftrightarrow\quad
q_p(Q_b)>m_A.
```

This reframes the sign side of L5-Cap-3 as a contact-height lemma.  In any
branch where the cap endpoint $p$ is known to lie in a high-suffix region with
$q_p(Q_b)>m_A$, the ordinary sign $Q_b>\beta_p$ follows immediately.  The
remaining work is to prove that theorem-relevant cap endpoints are in that
region, or route the exceptions to L5B, centered damage, or the finite
bad-bucket certificate.

## Spike 1: Floor-Free Sign Reduction

Try to prove $P_p>0$ without floors.

Substitute the low-prefix normal form:

```math
Q_b={3^{s_b}R_b+A_b\over2^b}.
```

Then

```math
2^bP_p
=
D2^{\ell_p}(3^{s_b}R_b+A_b)
-
2^b(3^{o_p}\rho_{\min}^A+D c_p).
```

The legal representative $R_b$ is not free; it is the bounded representative
selected by the suffix phase.  The proof should use the residue-lift identity,
not generic lower bounds on $R_b$.

Possible target:

```text
the legal bounded representative R_b is large enough, relative to the cap
transport (ell_p,o_p,c_p), that 2^b P_p > 0.
```

Obstacle: broad low-entry representatives are sparse, and treating $R_b$ as a
free dyadic residue makes the inequality false in spirit.  The theorem needs
the exact AB-centered hard-band hypotheses.

## Spike 2: Progression Gap And No-Wrap

The lifted theorem needs more than singleton $P_p>0$.  With

```math
\delta_p=(Q_b-\beta_p)\bmod M,
```

the exclusion is

```math
1\le\delta_p\le M-W_p.
```

Using the floor identity,

```math
\delta_p
\equiv
\left\lceil {P_p\over A_p}\right\rceil
\pmod M.
```

A sufficient progression proof is:

```math
0<
\left\lceil {P_p\over A_p}\right\rceil
\le M-W_p.
```

The observed branch is much stronger: nearest representatives are above the
interval and $\delta_p/W_p$ is huge in all current exact probes.

Possible target:

```text
prove P_p is positive and below A_p(M-W_p+1), or prove the circular
representative of ceil(P_p/A_p) lies in [1,M-W_p].
```

Obstacle: $P_p$ can be enormous at raw scale; the useful statement is
circular modulo $2^L$, unless singleton size bounds place all terms in one
range.

## Spike 2A: Two-Adic High-Block Formula

Because $D$ is odd, the cap endpoint has an exact $2$-adic high-block form.
Let

```math
Y_p\equiv c_p+3^{o_p}D^{-1}\rho_{\min}^A
\pmod {2^{\ell_p+L}},
\qquad
0\le Y_p<2^{\ell_p+L}.
```

Then

```math
\beta_p\bmod 2^L
=
\left\lfloor {Y_p\over 2^{\ell_p}}\right\rfloor.
```

Similarly, for the low prefix

```math
R_b\equiv -3^{-s_b}A_b\pmod {2^b},
\qquad
0\le R_b<2^b,
```

and

```math
Q_b\bmod 2^L
=
{(A_b+3^{s_b}R_b)\bmod2^{b+L}\over2^b}.
```

Therefore the exact circular gap is

```math
\delta_p
=
\left[
{(A_b+3^{s_b}R_b)\bmod2^{b+L}\over2^b}
-
\left\lfloor {Y_p\over2^{\ell_p}}\right\rfloor
\right]\bmod2^L.
```

This is the cleanest direct phase-order form.  The problem is no longer to
estimate a rational endpoint; it is to order two length-$L$ dyadic high-bit
blocks.

Possible target:

```text
forced positive mismatch + centered active-cell inequalities imply the
low-prefix high block is above the cap high block by at least W_p.
```

Obstacle: low-bit valuations do not control the high $L$-bit block order.  The
proof must use active-cell/mechanical order, not valuation alone.

## Spike 2B: Root-Pullback Cap Order

In the common branch where the cap minimizer $p$ lies in the suffix, factor
the transport from $p$ to the entrance through the low prefix.  Write the
tail segment from $p$ to the prefix root with length $h$, odd count $a$, and
offset $e$, and define the pulled-back AB-floor cap

```math
V_p={3^a\rho_{\min}^A+D e\over D2^h}.
```

Then

```math
\widehat U_p={3^{s_b}V_p+A_b\over2^b},
\qquad
\beta_p=\lfloor\widehat U_p\rfloor,
```

while

```math
Q_b={3^{s_b}R_b+A_b\over2^b}.
```

Hence

```math
Q_b-\beta_p
=
\left\lceil
{3^{s_b}(R_b-V_p)\over2^b}
\right\rceil.
```

So the singleton cap-above sign reduces to the ordinary order comparison

```math
R_b>V_p.
```

This is currently the sharp sign formulation, but it is not the whole
cap-residue lemma.  It moves the proof from dyadic residue language to an
Archimedean comparison between the least legal prefix-cylinder representative
and the AB-floor cap pulled back to the prefix root.  It proves positivity of
the ceiling representative, but does not by itself rule out residue `0` or the
forbidden top interval modulo $2^L$.

Possible target:

```text
In the hard cap branch with p in the suffix, prove V_p<R_b, then prove either
a size/no-wrap bound on ceil(3^s_b(R_b-V_p)/2^b), or a direct finite
bad-residue exclusion for its class modulo 2^L.
```

Obstacle: $R_b>V_p$ is not a congruence fact.  It is the phase wall: the least
bounded low-prefix representative must sit to the right of a real AB-floor
pullback.

## Spike 2C: Finite Bad-Residue Form

The cleanest exact certificate can be written on the $P_p$ side before any
ceiling ambiguity.  Put

```math
d_p=D2^{\ell_p},
\qquad
M=2^L,
\qquad
M_p=M-W_p.
```

Since

```math
Q_b-\beta_p=\left\lceil {P_p\over d_p}\right\rceil,
```

the cap-residue target is equivalent to

```math
1\le [P_p]_{d_pM}\le M_p d_p.
```

The forbidden top bucket is

```math
M_p d_p < [P_p]_{d_pM}\le (M-1)d_p,
```

and the residue-zero bucket is

```math
[P_p]_{d_pM}=0
\quad\text{or}\quad
(M-1)d_p < [P_p]_{d_pM}<M d_p.
```

This is the preferred exact ledger for computation and a clean proof target:
it avoids deciding the ceiling residue first.

In the suffix-pullback form, the same target is

```math
1\le [3^{s_b}(R_b-V_p)]_{2^{b+L}}\le (2^L-W_p)2^b.
```

The finite bad-residue form is the complement of this interval certificate.
Let

```math
\Delta_p=R_b-V_p,
\qquad
B=2^b,
\qquad
M=2^L,
\qquad
a=3^{s_b}.
```

Write the exact quotient-remainder decomposition

```math
a\Delta_p=Bq+r,
\qquad
0\le r<B.
```

Then

```math
Q_b-\beta_p=q+\mathbf 1_{r>0}.
```

The bad top residues are therefore explicit.  For
$1\le j<W_p$, the residue $Q_b-\beta_p\equiv M-j\pmod M$ is equivalent to

```math
B(M-j-1) < a\Delta_p \le B(M-j)
\pmod {BM}.
```

Since $a$ is odd, multiplication by $a^{-1}\pmod {BM}$ converts this into a
finite union of terminal blocks for $\Delta_p\bmod BM$.  Thus the formal
target can be stated as:

```text
the active-cap hard branch forces Delta_p outside the explicit finite bad set
modulo 2^(b+L), and also outside the zero-residue class.
```

This is stronger and cleaner than sign alone.  The most useful shortcut would
be an ordinary size bound

```math
0<Q_b-\beta_p\le M-W_p,
```

which implies the residue exclusion immediately.  The new cap-phase probe
records whether this shortcut is present in selected high-row cells.

## Spike 3: Active-Cell Inequality As Rounding Certificate

After substituting the progression

```math
x=Q_b+Mk,
```

every active-cell inequality becomes a one-dimensional integer inequality

```math
D A_iM k\ge H_i(Q_b).
```

The interval is empty exactly when

```math
\max_{A_i>0}
\left\lceil {H_i(Q_b)\over D A_iM}\right\rceil
>
\min_{A_i<0}
\left\lfloor {H_i(Q_b)\over D A_iM}\right\rfloor.
```

For a cap-dominated cell, the upper cap inequality contributes the upper
endpoint $\beta_p$.  The observed exclusion says the legal progression starts
above that endpoint before any lower constraint becomes relevant.

Possible target:

```text
derive the cap-residue gap as a one-constraint Chvatal certificate, then show
competing constraints only enlarge the excluded region or create fixed
centered damage.
```

Obstacle: a full certificate may become a case system unless the AB mechanical
order picks a canonical constraint family.

## Spike 4: Relation To One-Cone Gap

The cap phase numerator has the same shape as a transported one-cone gap:

```math
P_p
=
D(2^{\ell_p}Q_b-c_p)-3^{o_p}\rho_{\min}^A.
```

The one-cone note uses

```math
\Gamma_t
=
3^o\rho_t^A-D(2^\ell Q_b-c).
```

So $P_p=-\Gamma_p$ for the AB floor cap coordinate, with
$\rho_t^A=\rho_{\min}^A$ and $(\ell,o,c)=(\ell_p,o_p,c_p)$.

Therefore the cap-above branch is a sign statement:

```math
P_p>0
\quad\Longleftrightarrow\quad
\Gamma_p<0.
```

This is useful because the one-cone hard branch asks whether a forced positive
child can have

```math
0<\Gamma_t\le D3^o\mathcal B.
```

The cap-residue data says the active cap coordinate itself lies on the
opposite side: the legal entrance is above the cap endpoint.

Possible target:

```text
prove that any legal hard-band hit would need both a negative cap-floor cone
at p and a small positive child cone at t, then eliminate their coexistence
with the active-cell inequalities or a two-contact Xi relation.
```

Obstacle: this imports the fallback one-cone/two-contact machinery.  It may
help if direct dyadic phase comparison stalls, but it is not the cleanest
primary closure.

## Current Probe Ability

The new adversarial tool makes the core spike testable at high rows:

```bash
uv run python tools/probe_l5_adversarial_cap_residue.py --help
```

The important shift is not merely speed.  The tool can now:

- sample H2 and fixed-row beam mutations without full H2 enumeration;
- score loose theorem-band candidates first;
- build exact active cells only for plausible survivors;
- record exact cap-residue gaps on rows around `1024` and `4096`.

Immediate instrumentation to add:

Done in `tools/probe_l5_adversarial_cap_residue.py`:

- exact $\widehat U_p$ numerator and denominator;
- `cap_endpoint_floor_delta = beta_p - floor(Uhat_p)`;
- `cap_phase_numerator = P_p`;
- `cap_phase_ceiling = ceil(P_p / A_p)`;
- `cap_phase_ceiling_matches_gap`;
- `cap_residue_margin_over_width`.
- quotient-remainder phase fields for the finite bad-set diagnostic:
  `cap_phase_floor_quotient`, `cap_phase_remainder`,
  `cap_phase_zero_residue`, `cap_phase_top_residue`,
  `cap_phase_forbidden_residue`, `cap_phase_below_modulus`, and
  `cap_phase_below_room`.
- P-side exact interval certificate fields:
  `cap_phase_p_residue`, `cap_phase_p_interval_pass`,
  `cap_phase_p_zero_bucket`, `cap_phase_p_top_bucket`,
  `cap_phase_p_lower_margin_bits`, and `cap_phase_p_upper_margin_bits`.
- range/sign audit fields:
  `cap_phase_numerator_positive`, `cap_contact_height_gap_over_ab_floor`,
  and `cap_singleton_range_pass`.
- low-prefix residue diagnostics:
  `prefix_q_mod_residue` and `prefix_q_residue_matches_gap_beta`.

Saved field smoke:

```bash
uv run python tools/probe_l5_adversarial_cap_residue.py \
  --row 1024,646 --cap-bits 24 --deficit-cap 8 \
  --h2-samples 16 --random-samples 16 \
  --beam-size 4 --beam-iterations 1 --mutations-per-seed 2 \
  --frontier-size 8 --progress-every 20 --top 6 --no-contact-scan \
  --records-csv working_data/l5_adversarial_cap_residue_row1024_field_smoke_20260620.csv \
  > working_data/l5_adversarial_cap_residue_row1024_field_smoke_20260620.md \
  2> working_data/l5_adversarial_cap_residue_row1024_field_smoke_20260620.log
```

Result: `41` scored candidates, `2` formal-hard, `7` selected exact active
cap cells, `0` hits, `7 / 7` cap-residue exclusions, all frontier cap records
had `cap_endpoint_floor_delta=0` and `cap_phase_ceiling_matches_gap=1`.

Saved cap-phase rerun:

```bash
uv run python tools/probe_l5_adversarial_cap_residue.py \
  --row 1024,646 --cap-bits 24 --deficit-cap 8 \
  --h2-samples 128 --random-samples 128 \
  --beam-size 16 --beam-iterations 2 --mutations-per-seed 4 \
  --frontier-size 64 --progress-every 25 --top 24 --no-contact-scan \
  --records-csv working_data/l5_adversarial_cap_residue_row1024_B24_C8_cap_phase_20260620.csv \
  > working_data/l5_adversarial_cap_residue_row1024_B24_C8_cap_phase_20260620.md \
  2> working_data/l5_adversarial_cap_residue_row1024_B24_C8_cap_phase_20260620.log
```

Result: `385` scored candidates, `2` formal-hard, `39` selected exact active
cap cells, `0` hits, `39 / 39` cap-residue exclusions.  All active records had
`cap_endpoint_floor_delta=0`, `cap_phase_ceiling_matches_gap=1`,
`cap_phase_forbidden_residue=0`, `cap_phase_zero_residue=0`,
`cap_phase_top_residue=0`, `cap_phase_below_modulus=1`, and
`cap_phase_below_room=1`.  The maximum observed `cap_phase_ceiling` was
`39079214`, while the suffix modulus is $2^{992}$; in these selected cells the
ordinary size shortcut is far stronger than the modular statement.

Saved P-side certificate rerun:

```bash
uv run python tools/probe_l5_adversarial_cap_residue.py \
  --row 1024,646 --cap-bits 24 --deficit-cap 8 \
  --h2-samples 128 --random-samples 128 \
  --beam-size 16 --beam-iterations 2 --mutations-per-seed 4 \
  --frontier-size 64 --progress-every 25 --top 24 --no-contact-scan \
  --records-csv working_data/l5_adversarial_cap_residue_row1024_B24_C8_pcert_20260620.csv \
  > working_data/l5_adversarial_cap_residue_row1024_B24_C8_pcert_20260620.md \
  2> working_data/l5_adversarial_cap_residue_row1024_B24_C8_pcert_20260620.log
```

Result: `385` scored candidates, `2` formal-hard, `39` selected exact active
cap cells, `0` hits, `39 / 39` cap-residue exclusions, and `39 / 39`
P-side interval certificates.  There were no P-side zero-bucket or top-bucket
failures.  The minimum P-side lower-margin bit count was `1279.68`; the
minimum upper-margin bit count was `2248.28`.

Saved row `4096` P-side confirmation:

```bash
uv run python tools/probe_l5_adversarial_cap_residue.py \
  --row 4096,2584 --cap-bits 24 --deficit-cap 8 \
  --h2-samples 128 --random-samples 128 \
  --beam-size 16 --beam-iterations 2 --mutations-per-seed 4 \
  --frontier-size 64 --progress-every 25 --top 24 --no-contact-scan \
  --records-csv working_data/l5_adversarial_cap_residue_row4096_B24_C8_pcert_20260620.csv \
  > working_data/l5_adversarial_cap_residue_row4096_B24_C8_pcert_20260620.md \
  2> working_data/l5_adversarial_cap_residue_row4096_B24_C8_pcert_20260620.log
```

Result: `385` scored candidates, `2` formal-hard, `8` selected exact active
cap cells, `0` hits, `8 / 8` cap-residue exclusions, and `8 / 8` P-side
interval certificates.  There were no P-side zero-bucket or top-bucket
failures.  Runtime was `345.81s`, reinforcing that row `4096` is confirmation
only rather than the main exploration row.

Saved beta high-block audit:

```bash
uv run python tools/probe_l5_adversarial_cap_residue.py \
  --row 1024,646 --cap-bits 24 --deficit-cap 8 \
  --h2-samples 128 --random-samples 128 \
  --beam-size 16 --beam-iterations 2 --mutations-per-seed 4 \
  --frontier-size 64 --progress-every 25 --top 24 --no-contact-scan \
  --records-csv working_data/l5_adversarial_cap_residue_row1024_B24_C8_beta_audit_20260620.csv \
  > working_data/l5_adversarial_cap_residue_row1024_B24_C8_beta_audit_20260620.md \
  2> working_data/l5_adversarial_cap_residue_row1024_B24_C8_beta_audit_20260620.log
```

Result: the P-side certificate still passed on `39 / 39` selected row `1024`
active cap cells, but the uncorrected high-block formula

```math
\beta_p\bmod2^L=
\left\lfloor {Y_p\over2^{\ell_p}}\right\rfloor
```

failed on `39 / 39` active records.  The correction term is real.  The proof
should either use the exact P-side ledger or repair the high-block formula
before using any $V_p$ statement that depends on it.

Prefix-q residue post-processing on the same row `1024` beta-audit CSV found
an additional pattern:

- `37 / 39` active records had
  `cap_residue_gap + beta_mod_residue = 11037649`;
- the remaining `2 / 39` had
  `cap_residue_gap + beta_mod_residue = 39085924`;
- in row `4096`, all active P-cert records had
  `cap_residue_gap = 11035411` and width `2`.

The probe now emits two explicit fields for future runs:
`prefix_q_mod_residue` and `prefix_q_residue_matches_gap_beta`.  A small row
`(89,56)` smoke confirmed `gap+beta matches=5/5` and prints a
`prefix-q residues` profile:

```bash
uv run python tools/probe_l5_adversarial_cap_residue.py \
  --row 89,56 --cap-bits 22 --deficit-cap 8 \
  --h2-samples 4 --random-samples 2 \
  --beam-size 1 --beam-iterations 1 --mutations-per-seed 1 \
  --frontier-size 8 --top 5 \
  --records-csv working_data/l5_adversarial_cap_residue_row89_residue_field_smoke_20260620.csv \
  > working_data/l5_adversarial_cap_residue_row89_residue_field_smoke_20260620.md
```

This does not prove a theorem.  It gives a sharper falsifiable diagnostic:
try to prove the corrected $\beta_p\bmod2^L$ stays below a small
`prefix_q_mod_residue`, or find an active hard cell where this ordinary
low-prefix residue is not small and positive.

Sidecar review caveat: the fixed `11037649` value is probably AB-prefix /
adversarial-generator bookkeeping, not itself a structural invariant.  In the
row `1024` beta-audit data, `gap + beta_mod_residue` equals `prefix_base_q`
on `39 / 39` active records, and `beta_mod_residue` equals the selected
`active_interval_last`.  Row `4096` collapses even further because the active
records preserve the same first `24` AB prefix bits.  The proof signal is
therefore not "fixed residue", but the no-wrap shape

```math
0\le \beta_p \ll Q_b \ll 2^L.
```

The best falsifiers are:

- force prefix perturbations while keeping the suffix/adversarial score active;
- find one active hard cap record with
  `beta_mod_residue >= prefix_q_mod_residue`;
- sweep `B=20,22,24,26,28` and check whether the corrected
  beta-below-prefix inequality survives changes in prefix length;
- rerun row `4096` with beta-audit fields and verify the corrected carry
  formula rather than the raw high block.

## External Algebra Review 2026-06-20

`tnh-gen` is available through the sibling repo venv:

```bash
../tnh-scholar/.venv/bin/tnh-gen
```

The global launcher `USER_HOME/.local/bin/tnh-gen` currently fails because
its Python environment is missing `jsonschema`.  The sibling-repo venv works.
The local prompt catalog is `working_data/tnh_gen_prompts`.  After adding
`gpt-5.5` to the `tnh-scholar` registry, the smoke test succeeded:

```bash
../tnh-scholar/.venv/bin/tnh-gen \
  --prompt-dir ../tnh-scholar/tnh-prompts \
  run --prompt test \
  --input-file working_data/tnh_gen_gpt55_smoke_input_20260620.md \
  --model gpt-5.5 --max-tokens 80 \
  --output-file working_data/tnh_gen_gpt55_smoke_20260620.md
```

Follow-up adapter audit showed that `gpt-5.5` was registered but was not
matched by the `tnh-scholar` GPT-5 reasoning helper because the model name uses
a dot rather than a dash.  The sibling repo was patched so `gpt-5.5` and
`gpt-5.5-*` calls omit temperature and use reasoning effort.  A later
`tnh-gen` patch added `--reasoning/--reasoning-effort`, defaulting to `high`;
`max` is accepted as an alias for `high`, and `none` suppresses the SDK
reasoning field.  The focused adapter/client and `tnh-gen` tests passed.

The first full L5 call with `--max-tokens 4500` failed with
`EMPTY_CONTENT_WITH_TOKENS`, with provider finish reason `length`.  The larger
budget run succeeded:

```bash
../tnh-scholar/.venv/bin/tnh-gen \
  --prompt-dir working_data/tnh_gen_prompts \
  run --prompt collatz_algebra_review \
  --input-file working_data/tnh_gen_l5_core_input_20260620.md \
  --model gpt-5.5 --max-tokens 12000 \
  --output-file working_data/tnh_gen_l5_core_review_gpt55_20260620.md
```

Earlier `gpt-5.4` review output is also saved:

```bash
../tnh-scholar/.venv/bin/tnh-gen \
  --prompt-dir working_data/tnh_gen_prompts \
  run --prompt collatz_algebra_review \
  --input-file working_data/tnh_gen_l5_core_input_20260620.md \
  --model gpt-5.4 --max-tokens 4000 \
  --output-file working_data/tnh_gen_l5_core_review_gpt54_20260620.md
```

Main review outcome:

- $R_b>V_p$ is a promising sign core, but is not equivalent to the needed
  cap-residue exclusion.
- The cleanest exact certificate is the P-side interval
  $1\le [P_p]_{d_p2^L}\le (2^L-W_p)d_p$.
- In the suffix branch, the matching target is
  $1\le [3^{s_b}(R_b-V_p)]_{2^{b+L}}\le (2^L-W_p)2^b$.
- The next blackboard move is to write the P-side and suffix-side interval
  equivalences as standalone propositions.
- `gpt-5.5` flagged a possible carry audit in the asserted
  $\beta_p\bmod2^L$ high-block formula: either prove the correction term is
  zero in the active hard branch, or absorb it into the definition of $V_p$.
- The next computational check is exactly the new P-side ledger fields above:
  test zero bucket, top bucket, interval pass, and signed margins.

## Four-Route GPT-5.5 Push 2026-06-20

Four independent `gpt-5.5` prompts were run from
`working_data/tnh_gen_l5_cap3_*_input_20260620.md`.

| Route | Output | Main value |
|---|---|---|
| P-side interval | `working_data/tnh_gen_l5_cap3_p_interval_gpt55_20260620.md` | Shows the P-side certificate is exactly equivalent to the original residue exclusion unless the modular carry is isolated; proposes MILP/SMT forbidden-bucket feasibility and Farkas/CG certificates after fixing or branching on the carry. |
| Pullback order/no-wrap | `working_data/tnh_gen_l5_cap3_pullback_order_gpt55_20260620.md` | Sharpens the route to the window lemma $\beta_p\in[Q_b-(2^L-W_p),Q_b-1]$; sign and no-wrap are separate proof obligations, and no-wrap requires a lifted phase invariant. |
| Beta carry audit | `working_data/tnh_gen_l5_cap3_beta_carry_gpt55_20260620.md` | Gives the exact correction $\Delta=\lfloor(D r-2^{\ell+L}\nu)/(D2^\ell)\rfloor$ with $\nu=(-2^{-(\ell+L)}3^o\rho)\bmod D$; the uncorrected high-block formula is valid only under endpoint carry conditions. |
| Bad set / rounding certificate | `working_data/tnh_gen_l5_cap3_badset_farkas_gpt55_20260620.md` | Ordinary real Farkas cancels the modular quotient and does not see the obstruction; this route needs genuine Chvatal-Gomory/integer rounding certificates or a quotient invariant tied to active-cell variables. |

Combined read: the strongest near-term route is not the raw high-block
$V_p$ formula.  The robust path is now the P-side interval ledger plus a
separate audit of the carry correction.  Pullback order remains useful only
after replacing the high block by the corrected value or proving the
correction harmless in the active hard branch.

## Comprehensive GPT-5.5 Review 2026-06-20

After adding `tnh-gen --reasoning/--reasoning-effort`, a single large-context
review was run with `--reasoning max` (`max` normalizes to `high`).  The input
packet includes the v2 proof outline, L5 crux/status docs, the current L5
global-pullback note, the cap-residue sublemma/core docs, the four route
reviews above, and the row `1024`/`4096` data summaries.

```bash
../tnh-scholar/.venv/bin/tnh-gen \
  --config working_data/tnh_gen_large_context_config_20260620.json \
  --prompt-dir working_data/tnh_gen_prompts \
  run --prompt collatz_algebra_review \
  --input-file working_data/tnh_gen_l5_comprehensive_reason_high_input_20260620.md \
  --model gpt-5.5 --reasoning max --max-tokens 20000 \
  --output-file working_data/tnh_gen_l5_comprehensive_reason_high_gpt55_20260620.md
```

Main output: `working_data/tnh_gen_l5_comprehensive_reason_high_gpt55_20260620.md`.

Important new conclusions:

- Separate the global L5 core from Cap-3.  Global L5 remains the proof that
  the pinned entrance $Q_b$ misses every active centered cell; Cap-3 is the
  cap-dominated interval miss.
- The P-side certificate is exactly equivalent to Cap-3.  It is the safest
  ledger, but it is not a proof invariant until sign/range or integer
  rounding data force it.
- The sign side collapses to the contact-height identity
  $P_p=3^{o_p}D(q_p(Q_b)-m_A)$.
- If the theorem branch has singleton range
  $0\le Q_b<2^L$ and $0\le\alpha_p\le\beta_p<2^L$, then $Q_b>\beta_p$
  immediately gives the circular cap-residue exclusion:

```math
1\le Q_b-\beta_p\le 2^L-W_p.
```

- The exact missing invariant is the lifted order/carry selection:
  prove the legal suffix-pinned entrance lies on the correct lift relative to
  the AB-floor cap endpoint.
- Highest-value next blackboard moves:
  1. prove the contact-height sign lemma and audit whether every theorem cap
     endpoint is in a high-suffix region;
  2. write the singleton-range lemma separately from the lifted progression
     version, so the proof does not over-strengthen the needed exclusion.
- Highest-value next computational check: add a range/sign audit for
  $Q_b,\alpha_p,\beta_p,2^L,C_p=Q_b-\beta_p$, and
  $q_p(Q_b)/m_A-1$ on every active cap cell.

## Formalization And Probe Round 2026-06-20

Two sidecar formalization passes separated the Cap-3 core into proof contracts.

Sign contract.  Assume $D=2^n-3^u>0$, the cap endpoint is

```math
\beta_p=
\left\lfloor
{N_p\over d_p}
\right\rfloor,
\qquad
d_p=D2^{\ell_p},
\qquad
N_p=3^{o_p}\rho_{\min}^A+D c_p,
```

and the transport convention is

```math
2^{\ell_p}Q_b-c_p=3^{o_p}q_p(Q_b).
```

Then

```math
P_p=d_pQ_b-N_p=3^{o_p}D(q_p(Q_b)-m_A).
```

Since $Q_b$ is integral,

```math
Q_b-\beta_p=
\left\lceil {P_p\over d_p}\right\rceil.
```

Thus

```math
Q_b>\beta_p
\quad\Longleftrightarrow\quad
P_p>0
\quad\Longleftrightarrow\quad
q_p(Q_b)>m_A.
```

The remaining mathematical obligation is not this algebra.  It is to prove
that theorem-relevant cap endpoints lie in the branch where
$q_p(Q_b)>m_A$, or to route the exceptions to the centered-damage or finite
bad-bucket certificate.

Two focused `gpt-5.5` sign-formalization calls failed with
`EMPTY_CONTENT_WITH_TOKENS` and produced no output file:
`working_data/tnh_gen_l5_cap3_sign_formalization_gpt55_20260620.log` and
`working_data/tnh_gen_l5_cap3_sign_formalization_gpt55_retry_20260620.log`.
The sign contract above is therefore from sidecar blackboard work plus the
successful comprehensive `gpt-5.5` review, not from the focused sign prompt.

Singleton/range contract.  Let $M=2^L$, take least nonnegative residues, and
write $I_p=[\alpha_p,\beta_p]\cap\mathbb Z$ and
$W_p=\beta_p-\alpha_p+1$.  If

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

and therefore

```math
1\le (Q_b-\beta_p)\bmod M\le M-W_p.
```

Equivalently, inside one residue window the cap-residue inequality is just
bounded interval avoidance:

```math
1\le (q-B)\bmod M\le M-W
\quad\Longleftrightarrow\quad
q\notin[A,B].
```

The right-side case $q>B$ is the branch currently observed in probes; the
left-side case $q<A$ would also certify exclusion.  The focused
`gpt-5.5` singleton/range output is
`working_data/tnh_gen_l5_cap3_singleton_range_gpt55_20260620.md`.

The new range/sign probes confirm that the data is already in this simple
right-side branch.

Saved row `1024` range/sign audit:

```bash
uv run python tools/probe_l5_adversarial_cap_residue.py \
  --row 1024,646 --cap-bits 24 --deficit-cap 8 \
  --h2-samples 128 --random-samples 128 \
  --beam-size 16 --beam-iterations 2 --mutations-per-seed 4 \
  --frontier-size 64 --progress-every 25 --top 24 --no-contact-scan \
  --records-csv working_data/l5_adversarial_cap_residue_row1024_B24_C8_sign_audit_20260620.csv \
  > working_data/l5_adversarial_cap_residue_row1024_B24_C8_sign_audit_20260620.md \
  2> working_data/l5_adversarial_cap_residue_row1024_B24_C8_sign_audit_20260620.log
```

Result: `385` scored candidates, `2` formal-hard, `39` selected exact active
cap cells, `0` hits, `39 / 39` cap-residue exclusions, `39 / 39` P-side
interval certificates, `39 / 39` records with $P_p>0$, and `39 / 39` records
passing the singleton range test.  The contact-height gap
$q_p(Q_b)/m_A-1$ had profile
`1692.316 / 5078.993 / 5284.092 / 5995.338`.  The raw beta high-block formula
still failed on `39 / 39` records, but the corrected
`gap + beta = prefix_q` diagnostic passed on `39 / 39`.

The prefix-length sweep on row `1024` was a direct falsifier for the
beta-below-prefix shape:

| cap bits | active | hard | $P_p>0$ | singleton | P-cert | beta high-block pass | min gap | max width | min height gap |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `20` | `37` | `2` | `37 / 37` | `37 / 37` | `37 / 37` | `0 / 37` | `478697` | `55` | `42.978` |
| `22` | `37` | `2` | `37 / 37` | `37 / 37` | `37 / 37` | `0 / 37` | `359023` | `41` | `42.978` |
| `24` | `39` | `2` | `39 / 39` | `39 / 39` | `39 / 39` | `0 / 39` | `11030947` | `31` | `1692.316` |
| `26` | `35` | `2` | `35 / 35` | `35 / 35` | `35 / 35` | `0 / 35` | `89389712` | `69` | `6341.112` |
| `28` | `37` | `2` | `37 / 37` | `37 / 37` | `37 / 37` | `0 / 37` | `357607651` | `52` | `32511.046` |

Across this sweep there were no active records with
`beta_mod_residue >= prefix_q_mod_residue`, and
`prefix_q_residue_matches_gap_beta` passed on every active record.  The sweep
log is `working_data/l5_adversarial_cap_residue_row1024_B_sweep_20260620.log`.

Saved row `4096` range/sign confirmation:

```bash
uv run python tools/probe_l5_adversarial_cap_residue.py \
  --row 4096,2584 --cap-bits 24 --deficit-cap 8 \
  --h2-samples 128 --random-samples 128 \
  --beam-size 16 --beam-iterations 2 --mutations-per-seed 4 \
  --frontier-size 64 --progress-every 25 --top 24 --no-contact-scan \
  --records-csv working_data/l5_adversarial_cap_residue_row4096_B24_C8_sign_audit_20260620.csv \
  > working_data/l5_adversarial_cap_residue_row4096_B24_C8_sign_audit_20260620.md \
  2> working_data/l5_adversarial_cap_residue_row4096_B24_C8_sign_audit_20260620.log
```

Result: `385` scored candidates, `2` formal-hard, `8` selected exact active
cap cells, `0` hits, `8 / 8` cap-residue exclusions, `8 / 8` P-side interval
certificates, `8 / 8` records with $P_p>0$, and `8 / 8` records passing the
singleton range test.  The contact-height gap profile was
`5719.462 / 6190.706 / 6700.777 / 6700.777`.  Runtime was `349.52s`, so this
row remains a confirmation row rather than the main search row.

## Tractability Estimate

The hard core is now tractable experimentally only in targeted word-first
mode.  Plain low-entry enumeration is poor value: row `(377,237)`, `B=28`
took about `6716s` for `268435455` starts, found only `18` low-entry matches,
and found zero Q-gate records.  Very large random rows such as $n=10^{20}$ are
not expected to help unless a sampler can target the active hard band directly.

Current estimate by debt:

| Debt | Read | Why |
|---|---|---|
| L5-Cap-1 legal fiber normalization | likely close / low difficulty | This is mostly exact representative bookkeeping.  The main risk is overstating lifted progression exclusion as exact low-prefix legality. |
| L5-Cap-2 cap endpoint dominance | likely close / medium difficulty | The selected row `1024` and `4096` active cells all support exact cap endpoint dominance.  The proof still has to be at integer endpoint scale, including ties with order/center endpoints. |
| L5-Cap-3 sign core $P_p>0$ | promising but still central | The sign is equivalent to $q_p(Q_b)>m_A$.  This is cleaner than $R_b>V_p$ and may follow from high-suffix placement of the cap endpoint, but the endpoint-scope audit is still open. |
| L5-Cap-3 no-wrap/size shortcut | promising / medium difficulty if structural | The row `1024` cap-phase rerun has $0<\lceil P_p/A_p\rceil<2^L-W_p+1$ in every selected active cell.  If this comes from active-cell scale inequalities, the modular part collapses to ordinary inequalities. |
| L5-Cap-3 P-side interval certificate | promising / medium difficulty if structural | The exact statement $1\le [P_p]_{d_p2^L}\le (2^L-W_p)d_p$ is cleaner than the ceiling bad-set form and now passes on all row `1024` selected active cap cells.  The proof debt is to derive the interval from active-cell inequalities. |
| L5-Cap-3 finite bad-residue exclusion | viable fallback / medium-hard | The bad set for $\Delta_p\bmod2^{b+L}$ is explicit.  This is a clean certificate route if the size shortcut fails, but it may require a real high-bit phase invariant. |
| $\beta_p$ high-block carry audit | active correction / must repair | The uncorrected high-block formula fails on `39 / 39` selected row `1024` active cap records.  This does not damage the P-side certificate, but any pullback-order proof using that high block must absorb or prove away the correction. |

Bottom-line read: L5-Cap-3 is not routine, but it is no longer amorphous.
The route is high enough value to keep prioritizing because it now has several
falsifiable closure paths.  I would not call the core "likely closed" until one
of the following is derived on paper:

1. a structural proof of $R_b>V_p$ plus the observed size bound;
2. a direct active-cell inequality proving
   $0<\lceil P_p/A_p\rceil<2^L-W_p+1$;
3. the exact P-side interval
   $1\le [P_p]_{d_p2^L}\le (2^L-W_p)d_p$;
4. a finite bad-residue certificate excluding
   $\Delta_p\bmod2^{b+L}$ from the explicit terminal blocks.

If all three fail, the cap-residue line is still useful as a cycle-limiting
contribution, but L5-main would probably need the Chvatal/Farkas active-cell
certificate or an independent two-contact selector.

Row `(1024,646)` is the useful experimental workhorse: the cap-phase rerun
scored `385` words in about `21s` and returned `39` active cap cells.  Row
`(4096,2584)` is useful as confirmation only: the latest P-side run scored
`385` words in `345.81s` and returned `8` active cap cells, with no
qualitative change.

## First Core-Spike Work Plan

1. Re-run rows `(1024,646)` and `(4096,2584)` with the same adversarial
   settings and confirm:
   - $\beta_p=\lfloor\widehat U_p\rfloor$;
   - $P_p>0$;
   - $0\le Q_b,\alpha_p,\beta_p<2^L$ in the singleton branch;
   - $q_p(Q_b)/m_A-1>0$ on cap endpoints, matching
     $P_p=3^{o_p}D(q_p(Q_b)-m_A)$;
   - $\lceil P_p/A_p\rceil$ matches the recorded cap residue gap in the singleton
     range;
   - $\lceil P_p/A_p\rceil<2^L-W_p+1$ whenever the size shortcut is present;
   - the circular margin remains many interval widths.
2. Write the exact P-side interval equivalence
   $1\le [P_p]_{d_p2^L}\le (2^L-W_p)d_p$ as a standalone proposition.
3. Write the finite bad-set equivalence for
   $\Delta_p=R_b-V_p\bmod2^{b+L}$ as a standalone proposition.
4. Audit the $\beta_p$ high-block formula for the possible carry correction.
5. Try to prove the sign of $P_p$ under the exact low-prefix normal form.
6. If sign alone is accessible but no-wrap is not, route the theorem through
   either the observed size shortcut or the finite bad-residue proposition.
7. Run prefix-perturbation and `B`-sweep falsifiers for the corrected
   beta-below-prefix sublemma.

## Open Questions

- Is $P_p>0$ a consequence of AB mechanical order plus low-prefix legality, or
  does it require the full centered active-cell hypotheses?
- Can $P_p$ be decomposed into a positive AB gap plus a dyadic carry term with
  fixed sign?
- Does the cap minimizer $p$ belong to a small set of AB floor wells in large
  rows, making the endpoint comparison finite-pattern/mechanical?
- Is the huge observed $\delta/W$ margin structural, or only a consequence of
  the current cap-bit choices?
- Can a synthetic active cell drive $\log_2(\delta/W)$ near `0` while still
  passing the formal hard-band screen?
