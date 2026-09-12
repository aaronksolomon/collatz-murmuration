# SZA Adaptive Proper-Window And Rank-Three Triangle Spike — Preregistration

Date: 2026-08-09

Status: preregistered follow-up computation; no adaptive-window or triangle
defect outcomes inspected at registration

Governing theorem:
[`SZA-R6`](./sparse-zero-avoidance-results.md#sza-r6-terminal-tower-first-return-crt-connector)

Input round:
[`sza_crt_amplitude_round_20260808.md`](../../../../working_data/sparse_zero_avoidance/sza_crt_amplitude_round_20260808.md)

## 1. Frozen Split

The first CRT/amplitude round leaves 14,903 source-side survivors. The next
stage is split by the exact proper-window boundary:

1. $m_{\mathrm{top}}=3$: the adjacent two-edge window is already maximal
   proper, so record the omitted-edge triangle defect and arc language; and
2. $m_{\mathrm{top}}\ge4$: select a stronger single proper asymmetric window
   and reapply the exact amplitude gate.

The calibration input is the five-row table through $(23,14,9)$. The held-out
input is the completed $(27,17,10)$ table. No held-out values from either new
panel are to be inspected before the calibration run passes all identities.

## 2. Adaptive Proper Window For $m_{\mathrm{top}}\ge4$

Fix a possible minimum entrance $i$. For integers $r,s\ge1$ with
$r+s<m_{\mathrm{top}}$, compose the backward and forward blocks

```math
A^-_{i,r}x_i-B^-_{i,r}x_{i-r}=q^-_{i,r}>0,
```

```math
A^+_{i,s}x_{i+s}-B^+_{i,s}x_i=q^+_{i,s}>0.
```

Their union is one proper same-bridge window. Among all such pairs choose the
deterministic pair maximizing

```math
M_{i,r,s}:=B^-_{i,r}A^+_{i,s}.
```

Ties are broken by smaller $|r-s|$, then smaller $r+s$, then smaller $r$.
Only this one proper window is used at entrance $i$; constraints from
different windows are not intersected.

Apply CRT-A1--CRT-A2 from the first probe to the two composed block equations,
including central and endpoint oddness, minimum inequalities, and the
certified common amplitude cap. Record the selected radii, modulus, whether
$M_{i,r,s}>Y_{n,u,H}$, and the complete surviving arithmetic progression.
A bridge survives if at least one possible minimum entrance survives.

This is a necessary terminal-hit gate. It is not a full-lap integrality test,
and no omitted arc may be added to the selected window.

## 3. Rank-Three Triangle Panel

For $m_{\mathrm{top}}=3$, retain every radius-one CRT-A2 candidate $x_i$.
Reconstruct its two adjacent amplitudes

```math
x_{i-1}=\frac{A_{i-1}x_i-q_{i-1}}{B_{i-1}},
\qquad
x_{i+1}=\frac{B_ix_i+q_i}{A_i}.
```

The third arc is omitted from the proper gate. Record its exact closure defect

```math
\Delta_i(x_i)
:=A_{i+1}x_{i-1}-B_{i+1}x_{i+1}-q_{i+1}.
\tag{TRI-A1}
```

A terminal circuit requires $\Delta_i(x_i)=0$, but the zero test is a
diagnostic column, not a new proper-window exclusion. Also record:

1. the canonical cyclic rotation of $((p_i,d_i))_{i=1}^3$;
2. the canonical cyclic rotation of $((p_i,d_i,q_i^{\mathrm{FR}}))_{i=1}^3$;
3. defect sign, $|\Delta|$, and $\gcd(|\Delta|,D)$ distributions;
4. the unique rational full-circuit entrance amplitudes; and
5. height, cap, local lift count, and source signature multiplicities.

Reflection is not quotiented out because it reverses the directed recurrence.

## 4. Streamed Outputs And Invariants

The computation writes append-only adaptive and triangle CSV tables, a row
summary table, event JSONL, cap/input provenance metadata, a checkpoint, a
log, and a continuously updated generic summary. It must heartbeat and flush
within a few seconds and run detached under `screen`.

Required invariants are:

1. every parsed arc has positive source and the full products are $2^n$ and
   $3^u$;
2. every selected adaptive window satisfies $r+s<m_{\mathrm{top}}$;
3. the first and last compact adaptive candidates reconstruct positive odd
   capped endpoints no smaller than the proposed minimum;
4. every rank-three local candidate satisfies its two included arc equations;
5. full-circuit rational amplitudes satisfy all three arcs; and
6. any terminal calibration row must pass the appropriate necessary gate and
   have a zero triangle defect when $m_{\mathrm{top}}=3$.

## 5. Frozen Interpretation Rule

The adaptive panel distinguishes:

- **strong wider-window loss:** few rank-at-least-four bridges survive;
- **unique but compatible:** moduli exceed the cap but many uniquely pinned
  amplitudes remain; or
- **persistent high-rank compatibility:** many bridges survive even the
  maximal-modulus proper window.

The triangle panel distinguishes:

- a small repeated exponent/source grammar;
- repeated defect divisibility or sign structure without source collapse; or
- a high-entropy triangle language with no stable exact signature.

These are finite probe outcomes only. The computation does not select a proof
architecture or promote an empirical result.

## 6. Targeted Proper-Witness Addendum

Date frozen: 2026-08-09, after both two-panel runs and before any alternative
proper window was tested on the four held-out adaptive survivors.

The maximal-modulus selection leaves input ordinals
$12{,}522$, $19{,}468$, $178{,}539$, and $193{,}367$. For each possible
minimum entrance of each object, enumerate every individual pair

```math
r,s\ge1,
\qquad
r+s<m_{\mathrm{top}}.
```

An entrance receives a rejecting witness if at least one such single proper
window has an empty CRT-A2 progression. Record the witness with smallest
$r+s$, then smallest $r$, then smallest $s$. An object is witness-covered if
every possible minimum entrance has its own individual rejecting proper
window.

Candidate progressions from different windows must not be intersected. The
audit records separate nonexistence witnesses; it does not reconstruct the
full lap. The frozen outcomes are complete witness coverage, a residual set
of uncovered possible minima, or an invariant failure.
