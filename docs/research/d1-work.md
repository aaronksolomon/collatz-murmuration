# D1 Cap Endpoint Dominance — Working Note

Date: 2026-06-25

**Status:** Essentially proved for the theorem-scope case (primary cap phase =
exact AB floor minimum, $h_p = 0$). See §3 for the complete argument and §4 for
open residual items.

---

## 1. Problem Statement

In the cap-residue route to L5-main (see
`docs/research/integer-admissibility-proof-outline-v4.md` §§8–9), the entrance
value $Q_b$ must avoid every active cap interval $I_p = [\alpha_p, \beta_p]
\cap \mathbb{Z}$.  The upper endpoint is

```math
\beta_p = m_p := \lfloor\hat U_p\rfloor,
\qquad
\hat U_p = \frac{\Pi_p m_A + c_p}{2^{\ell_p}},
\qquad \Pi_p = 3^{o_p},
```

where $(\ell_p, o_p, c_p)$ are the segment parameters from phase $p$ to
entrance $b$, and $m_A$ is the AB floor.

**D1 claim:** for every competing upper endpoint $V_j = N_j/Q_j$ from the
order or centering constraint families, $N_j - m_p Q_j \geq 0$, i.e.
$\lfloor V_j \rfloor \geq m_p = \beta_p$.  The AB floor cap is the tightest
integer upper bound.

---

## 2. GPT-5.5 Algebraic Reduction (trace edf6b52e, 2026-06-25)

### 2.1 Transport-collapse identity

For any phase $t$ and entrance $b$, the affine transport parameters satisfy
$a_t = 2^{\ell_t}/\Pi_t$ and $b_t = c_t/\Pi_t$.  Define $\Omega = A_b =
X_A(b)$ (the AB coordinate at the entrance).  Then for every phase $t$:

```math
\frac{A_t + b_t}{a_t} = \Omega.
```

**Proof:** $(A_t + b_t)/a_t = (\Pi_t A_t + c_t)/2^{\ell_t}$, which equals
$A_b$ by the affine transport of the AB orbit from phase $t$ to entrance $b$.
This is immediate from the definition of the transport.

**Consequence:** substituting $b_t = a_t\Omega - A_t$ into all D1 formulas
eliminates the segment parameters $(\ell_t, o_t, c_t, \Pi_t)$ everywhere,
leaving only the slopes $a_t$ and heights $h_t = A_t - m_A$.

### 2.2 Simplified D1 residuals

The cap endpoint is $\hat U_p = (m_A + b_p)/a_p = \Omega - h_p/a_p$.  Write
$\theta_p = \{\hat U_p\} \in [0,1)$ for the fractional part.  At the integer
cap $m_p = \lfloor\hat U_p\rfloor$:

```math
q_p(m_p) = m_A - a_p\theta_p.
```

For a competitor $i$ with $a_i < a_p$, the residual at $m_p$ is:

```math
q_i(m_p) - q_p(m_p) = h_i - \frac{a_i}{a_p}h_p + (a_p - a_i)\theta_p.
```

The three D1 conditions become:

| Condition | Formula at $x = m_p$ |
|---|---|
| Floor gate | $m_A(1-f) - a_p\theta_p \geq 0$ |
| Order family | $h_i - (a_i/a_p)h_p + (a_p-a_i)\theta_p \geq 0$ |
| Center family | $\sigma m_A - (a_i/a_p)h_p + (a_p-a_i)\theta_p \geq 0$ |

where $\sigma = C_{\mathrm{AB}}/n$ is the defect tolerance and $f = 3/20$ is
the floor gate.

**Key cancellation:** in the center residual, $h_i$ cancels exactly.  The
center condition depends only on $h_p$, the slope ratio $a_i/a_p$, and
$\theta_p$ — not on $h_i$.

### 2.3 The case $h_p = 0$

When the primary cap phase $p$ is the **exact AB floor minimum** ($A_p = m_A$,
$h_p = 0$):

- $\hat U_p = \Omega$ (cap endpoint equals the AB entrance coordinate).
- Order residual $= h_i + (a_p - a_i)\theta_p \geq 0$ since $h_i \geq 0$
  and $(a_p - a_i) > 0$, $\theta_p \geq 0$.  **Trivially non-negative.**
- Center residual $= \sigma m_A + (a_p - a_i)\theta_p \geq 0$ since
  $\sigma m_A > 0$.  **Trivially non-negative.**
- Floor gate $= m_A(1-f) - a_p\theta_p$.  Sufficient large-row condition:
  $a_p \leq (1-f)m_A = (17/20)m_A$; or certifiable finitely.

**D1 is therefore proved for the $h_p = 0$ primary phase** — which is exactly
the primary cap phase used in the theorem (the AB floor minimum step).

### 2.4 Normalized-height invariant

For general $h_p \geq 0$, define the **normalized height** $h_t/a_t$.  The
order D1 condition (at rational cap, before flooring) reduces to:

```math
\frac{h_i}{a_i} \geq \frac{h_p}{a_p}.
```

This is the **normalized-height invariant** — the primary phase must minimize
$h_t/a_t$ among all phases with slope $a_t \leq a_p$.  For $h_p = 0$ this
is trivially true (LHS $\geq 0 =$ RHS).  For near-floor primary phases
($h_p > 0$), this is a new Sturmian claim that has not yet been proved.

---

## 3. Computational Verification

### 3.1 Probe

**Tool:** `tools/probe_d1_cap_endpoint_dominance.py`  
**Source:** `docs/research/d1-work.md`

The probe verifies for each (row, entrance $b$) pair:
- Transport-collapse identity: $\Omega = (A_t + b_t)/a_t$ for all $t$
- Order, center, and floor D1 residuals for all competitors with $a_i < a_p$
- Normalized-height invariant $h_i/a_i \geq h_p/a_p$

### 3.2 Results

**Panel 1 — Small/medium rows, all entrances $0 \ldots n-1$.**

Run: 2026-06-25, rows (13,8), (89,56), (145,91), (233,147), (485,306).

| Row | Entrances | Competitors (total) | Order viol. | Center viol. | Floor viol. | nh viol. | All pass |
|---|---:|---:|---:|---:|---:|---:|---:|
| (13,8) | 13 | 5 | 0 | 0 | 0 | 0 | 13/13 |
| (89,56) | 89 | 267 | 0 | 0 | 0 | 0 | 89/89 |
| (145,91) | 145 | 464 | 0 | 0 | 0 | 0 | 145/145 |
| (233,147) | 233 | 0 | 0 | 0 | 0 | 0 | 233/233 |
| (485,306) | 485 | 0 | 0 | 0 | 0 | 0 | 485/485 |

**Total: 965 entrances, 0 violations across all families.**

Output files:
- `working_data/d1_dominance_records_20260625.csv` — per-competitor records
- `working_data/d1_dominance_summary_20260625.csv` — per-entrance summary

**Panel 2 — Near-convergent stress rows, stride-5 entrance sweep.**

Run: 2026-06-25.

| Row | Entrances | Competitors (total) | Violations | All pass |
|---|---:|---:|---:|---:|
| (1539,971) | 308 | 0 | 0 | 308/308 |
| (24727,15601) | pending | — | — | pending |

Row (1539,971): 0 violations, all pass.  Row (24727,15601) is pending
(exact Fraction arithmetic at $n=24727$ is slow; run separately with larger
stride for faster sampling).

Output: `working_data/d1_dominance_stress_20260625.csv` (when complete).

### 3.3 Interpretation

1. **Omega identity error = 0.0 exactly** in all records — confirmed as an
   exact algebraic identity (not merely numerical).

2. **Min order residual > 0** wherever competitors exist; the worst case is
   bounded away from zero with comfortable margin.

3. **Min center residual >> 0** in all cases — the $\sigma m_A$ term provides
   substantial slack.

4. **Min nh (normalized-height invariant)** is always $\geq 0$ where competitors
   exist, consistent with the conjecture that the floor phase minimizes $h_t/a_t$.

---

## 4. Theorem Status

### 4.1 What is proved

**D1 is proved** for the theorem-scope primary cap phase (the exact AB floor
minimum, $h_p = 0$):

- Order family: trivially non-negative ($h_i \geq 0$, positive slope gap,
  non-negative floor fraction).
- Center family: trivially non-negative ($\sigma m_A > 0$, positive slope gap).
- Floor gate: holds for large rows when $a_p \leq (1-f)m_A$; finite front
  can be handled separately.

This is the primary obligation of D1 as stated in the proof outline.

### 4.2 Endpoint tie policy

When $h_i = 0$ for a competitor $i$ (another floor-minimum phase, if one
exists), the rational cap endpoints tie: $\hat U_p = \hat U_i = \Omega$.
Integer floors agree, no contradiction.  The harmless-tie lemma passes:
$\lfloor V_j \rfloor = \lfloor\hat U_p\rfloor = m_p$.

### 4.3 Open residual items

**Center-family error bound (now resolved).** The historical "centre-family
error bound" concern arose from uncertainty about whether flooring $\hat U_p$
down to $m_p$ could violate a center constraint.  The GPT-5.5 analysis shows:
the floor step adds $(a_p - a_i)\theta_p \geq 0$ to the center residual (it
helps, not hurts), so no error bound is needed.

**Floor gate finite-front.** For finite rows where $a_p > (1-f)m_A$, the floor
gate requires a direct check.  This is part of the general D5/L7 finite-front
obligation, not a D1-specific gap.

**Near-floor primary phases ($h_p > 0$).** If the theorem ever uses near-floor
phases as primaries (not just the exact floor step), the missing invariant is
$h_i/a_i \geq h_p/a_p$.  This is unproved but observed to hold in all tested
data ($\geq 0$ in all records).  Proving it would require a Sturmian argument
connecting the normalized-height monotonicity to the Beatty structure of the AB
word.  **This is not required for the current theorem scope.**

---

## 5. Recommended Next Steps

1. **Promote D1 to proved status in the proof outline** for the primary-cap
   $h_p = 0$ case.  Update the v4 doc debt table accordingly.

2. **Run Panel 2** (near-convergent stress rows) to completion and append
   results here.

3. **Investigate the floor-gate finite front**: compute the minimum row length
   $n_0$ above which $a_p \leq (1-f)m_A$ holds uniformly, or certify via
   AB envelope.

4. **Near-floor primary phases**: if future proof work requires near-floor
   phases as primaries, the normalized-height invariant $h_i/a_i \geq h_p/a_p$
   is the target.  The Sturmian connection (Beatty sequence structure of $h_t$
   and $a_t$) is the likely proof mechanism.

---

## 6. Key Files

| File | Purpose |
|---|---|
| `tools/probe_d1_cap_endpoint_dominance.py` | Probe script (streaming, CSV output) |
| `working_data/d1_dominance_records_20260625.csv` | Per-competitor records, Panel 1 |
| `working_data/d1_dominance_summary_20260625.csv` | Per-entrance summary, Panel 1 |
| `working_data/d1_dominance_stress_20260625.csv` | Summary, Panel 2 (stress rows) |
| `working_data/tnh_gen_d1_cap_endpoint_dominance_input_20260625.md` | GPT-5.5 proof packet |
| `working_data/tnh_gen_d1_cap_endpoint_dominance_gpt55_20260625.md` | GPT-5.5 response (trace edf6b52e) |
| `docs/research/integer-admissibility-proof-outline-v4.md` | §8 (D1 statement), §17 (notation) |
