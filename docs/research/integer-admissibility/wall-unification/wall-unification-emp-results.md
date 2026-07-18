# Wall-Unification Empirical Results

Status: canonical direction-shaping empirical results  
Date: 2026-07-18

This file promotes only finite findings that materially constrain the
wall-unification program. It does not promote routine probe observations or
claims beyond the declared domains.

## WU-E1 — Three universal compression hypotheses fail on reviewed panels

**Status: Exact finite or deterministic-catalog evidence for three
non-mechanisms.**

### Locking is not a uniform selector on the row catalog

The deterministic scan covered all `36` eligible positive-denominator
continued-fraction/semiconvergent catalog rows in
`data/convergents_log2_3.csv` through $n\le1{,}000{,}000$. The rational-grid
part of $\mu_{n,u}$ was evaluated exactly, catalog $\epsilon$ values used the
stored high precision, and $m_A$ used the repository reciprocal-prefix
recurrence.

Exactly `19/36` rows have $\theta_{\mathrm{lock}}<1$. The minimum is

```math
\theta_{\mathrm{lock}}=0.010160369946\ldots
\quad\text{at }(n,u)=(301994,190537),
```

while the maximum is

```math
\theta_{\mathrm{lock}}=1.172300702718\ldots
\quad\text{at }(n,u)=(13133,8286).
```

Thus the proved locking criterion is nonvacuous on some catalog rays but is
not uniformly subunit on this panel.

- rows:
  [`locking_ratio_rows_20260717.csv`](../../../../working_data/wall_unification/locking_ratio_rows_20260717.csv)
- summary:
  [`locking_ratio_summary_20260717.md`](../../../../working_data/wall_unification/locking_ratio_summary_20260717.md)
- tool: `tools/probe_wall_locking_ratio.py`
- reproduction: `screen -dmS wall_lock_ratio_20260717 /bin/zsh working_data/run_wall_locking_ratio_20260717.zsh`
- boundary: deterministic catalog rows only; no claim about all convergent,
  semiconvergent, determinant, or cycle-facing rows.

### Low bridge height/support does not control signed carries

The exact canonical bridge census covered all `26,911` records through
$n=18$ from
`working_data/constrained_rho_families/canonical_floor_loss_records_n18_20260714.csv`.
Phase-source, gap-source, and local residue identities were checked in exact
integer arithmetic with zero failures. Normalized masses are binary64
renderings of exact integer ratios.

Among the `100` closest nonzero weighted balances, the median fraction of
negative carry mass at bridge height at most one is `1.0`; the positive-mass
median is `0.8820855874...`. In `25/100` records, both sign masses lie
entirely at heights zero and one. The explicit support-two witness at ordinal
`26881`, row $(18,11)$, has

```math
\boldsymbol\gamma=(0,1,0,0,2,0,0,2,0,1,1),
```

```math
\widehat\kappa=(1,-1,1,-2,3,-1,1,2,-1,2,-2),
\qquad
\frac{|e_0|}{F(L)}=0.0004442621184\ldots.
```

Its bridge support is `2`, bridge maximum height is `1`, and compressed-carry
support is `11`. Therefore neither low height nor small bridge support alone
controls signed carry support or separates its two signs on this domain.

- rows:
  [`gap_carry_geometry_n18_20260717.csv`](../../../../working_data/wall_unification/gap_carry_geometry_n18_20260717.csv)
- summary:
  [`gap_carry_geometry_n18_20260717.md`](../../../../working_data/wall_unification/gap_carry_geometry_n18_20260717.md)
- tool: `tools/probe_wall_gap_carry_geometry.py`
- reproduction: `screen -dmS wall_gap_carry_n18_20260717 /bin/zsh working_data/run_wall_gap_carry_geometry_n18_20260717.zsh`
- boundary: all records in the declared canonical census through $n=18$;
  nothing is claimed for larger rows or a conditioned cycle family.

### Signed carry coefficients do not uniformly compress R47

Restricting the same census to all `14,206` coprime rows, exact integer
Laurent collection after multiplication by $1-Y^{-1}$ gives:

| Comparison with unsigned derivative support | Records |
|---|---:|
| signed strictly smaller | 8,413 |
| equal | 2,331 |
| signed strictly larger | 3,462 |

The strongest nonzero compression is ordinal `5384`, row $(16,7)$, with
unsigned/signed supports `14/2`. The strongest expansion is the zero-bridge
ordinal `26911`, row $(18,11)$:

```math
\boldsymbol\gamma=(0,1,0,1,1,0,1,1,0,1,1),
```

```math
\widehat\kappa=(-1,0,-1,1,-1,1,-1,2,-2,3,1),
```

with unsigned/signed supports `2/12`, a ratio of `6`. Hence raw signed support
is not a uniform compression of the R47 polynomial on this domain.

- rows:
  [`signed_knight_compression_n18_20260717.csv`](../../../../working_data/wall_unification/signed_knight_compression_n18_20260717.csv)
- summary:
  [`signed_knight_compression_n18_20260717.md`](../../../../working_data/wall_unification/signed_knight_compression_n18_20260717.md)
- tool: `tools/probe_wall_signed_knight_compression.py`
- reproduction: `screen -dmS wall_signed_knight_n18_20260717 /bin/zsh working_data/run_wall_signed_knight_compression_n18_20260717.zsh`
- boundary: exact coprime canonical rows through $n=18$; localized or
  carry-free subfamilies were not tested.

## WU-E2 — Primitive lift gaps stay strictly above one-half through $n=18$

**Status: Exact finite primitive-necklace census.**

Exact rational arithmetic evaluated the WU-R1 orbit-wide lift gap on all
`26,787` primitive nonintegral canonical necklaces through $n=18$. No record
attains the proved $1/5$ lower bound, and no record has gap at or below $1/2$.
The exact finite minimum is

```math
\frac{128156}{255583}=0.50142\ldots
```

at ordinal `19023`, row $(18,8)$, with

```math
\boldsymbol\gamma=(0,1,0,2,0,0,2,5),
```

```math
\kappa=(0,-1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0).
```

The smallest-row nonintegral baseline is $(3,1)$ with gap word $(2)$ and gap
$3/5$. These data support no universal $1/2$ theorem; they establish only the
displayed finite minimum and absence of a counterexample in the declared
domain.

- rows:
  [`lift_gap_sharpness_n18_20260717.csv`](../../../../working_data/wall_unification/lift_gap_sharpness_n18_20260717.csv)
- summary:
  [`lift_gap_sharpness_n18_20260717.md`](../../../../working_data/wall_unification/lift_gap_sharpness_n18_20260717.md)
- tool: `tools/probe_wall_lift_gap_sharpness.py`
- reproduction: `screen -dmS wall_lift_gap_n18_20260717 /bin/zsh working_data/run_wall_lift_gap_sharpness_n18_20260717.zsh`
- arithmetic model: exact Python integers and `fractions.Fraction`
- boundary: primitive nonintegral canonical necklaces through $n=18$ only.

## WU-E3 — Forced late-depth candidates fail by weight through $n\le10^6$

**Status: Exact deterministic catalog evidence.**

The scan covered all `26` positive-$D$ rows in
`data/convergents_log2_3.csv` with $505\le n\le1{,}000{,}000$; the actual
largest eligible row is $(301994,190537)$. For each row, exact integer
arithmetic constructed the WU-R14 quarter-prefix residue, followed its unique
forced suffix itinerary, and checked the resulting row weight, return,
maximum-walk root, and suffix range.

Every `26/26` forced word has too few one-bits. The exact odd-count deficit
ranges from `-146` at $(1539,971)$ to `-29399` at $(301994,190537)`. Thus the
WU-R14 branch with first-loss cylinder depth $e\ge B=\lceil n/4\rceil$ is
excluded by weight mismatch on every catalog row in this finite panel. All
prefix endpoints satisfy $y_B<2^{n-B}$; all return defects are negative and
nonzero; only `1/26` selected roots passes the maximum-walk check.

The same run measured the mechanical address continuation at five caps. Among
`130` row/cap records,

```math
\max(\tau_B-B)=8
```

at $(n,u)=(11025,6956)$ and $B=\lceil0.10n\rceil$. The respective maxima for
$\alpha=0.10,0.15,0.20,0.25,0.30$ are `8, 4, 5, 3, 4`. This finite panel
contains no linear-scale address zero run, but it proves no asymptotic bound.

- forced rows:
  [`forced_completion_1e6_20260718.csv`](../../../../working_data/wall_unification/forced_completion_1e6_20260718.csv)
- address rows:
  [`address_zero_runs_1e6_20260718.csv`](../../../../working_data/wall_unification/address_zero_runs_1e6_20260718.csv)
- summary:
  [`forced_address_1e6_20260718.md`](../../../../working_data/wall_unification/forced_address_1e6_20260718.md)
- progress metadata:
  [`forced_address_1e6_20260718.json`](../../../../working_data/wall_unification/forced_address_1e6_20260718.json)
- tool: `tools/probe_wall_forced_address.py`
- reproduction: `screen -dmS wall_forced_address_1e6_rerun_20260718 /bin/zsh working_data/run_wall_forced_address_1e6_20260718.zsh`
- arithmetic model: exact Python integers; huge defects retained by sign, bit
  length, and bounded exact checksums rather than full decimal rendering
- boundary: the declared positive-$D$ catalog panel only; no claim about rows
  above $10^6$, lower semiconvergents absent from the catalog, repeated-gcd
  panels, or all cycle-facing rows.
