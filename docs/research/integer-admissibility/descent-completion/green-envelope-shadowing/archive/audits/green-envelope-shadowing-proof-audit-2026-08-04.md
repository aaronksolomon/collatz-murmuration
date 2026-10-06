# Green Envelope And Integer Shadowing Push — Proof And Overlap Audit

Date: 2026-08-04

Status: completed claim-by-claim verification and repository overlap audit;
`GES-R1`--`GES-R6` promoted; closing lemmas remain conjectural

Source snapshot:
[`snapshots/green-envelope-shadowing-theory-return-2026-08-04.txt`](./snapshots/green-envelope-shadowing-theory-return-2026-08-04.txt)

Source SHA-256:
`775c56f713fc1e78f4536b74ae41bc52caa1cc5bc6920d415b804d4f1470731e`

## 1. Claim Disposition

| Received claim | Verdict | Repository action |
|---|---|---|
| Legal bridge as monotone common-clock zero-prefix path | Exact, but the accumulated zero prefix and bridge gauge already exist implicitly in IA-R2/CRF | Imported foundation; canonicalized as $\mathfrak p_t(L)=U_t-L_t$ |
| Constant-coefficient recurrence and boundary | Proved direct conjugation of IA-R2.0 | Promoted in `GES-R1` as a reusable normal form, not a new Green operator |
| Nested terminal zero-pulse decomposition | Proved and not found as a named prior theorem | Promoted in `GES-R1` |
| Same-profile comparison, nonvanishing, ratio contraction, ordered interval-pulse forcing | Proved; overlaps IA-R2.14 and CTF-R7/CTF-R12a at the response level but adds the common-clock pulse structure | Promoted as `GES-R2` with overlap firewall |
| Coordinatewise upper response envelope is legal | Proved; not subsumed by CTF-R13's pointwise bridge lattice | Promoted as `GES-R3` |
| Exact envelope flux and odd source purity defect | Proved | Promoted as `GES-R3` |
| Global flux identity and $D$-neutral smaller-root profile | Proved | Promoted as `GES-R4`; “descent” typed as root-state descent, not lower-rung or nested-ideal descent |
| Strict quadratic uncrossing energy | Proved; distinct from IA-R3.37 | Promoted as `GES-R5` |
| Carry overshoot as one-period pseudo-orbit drift | Proved direct synthesis of the affine word return and OAC mass identity | Promoted as `GES-R6` |
| Rank-$r\ge5$ first-crossing target must leave the child itinerary | Proved | Promoted in `GES-R6` |
| Ordered-pulse integrality implies no crossing | Open and stronger than the fixed-height CTF interface as stated | Recorded as `GES-C1`, not promoted as theorem |
| Departure/rejoining forces neutral flux or contradiction | Open; the periodic comparator is not constructed | Recorded as `GES-C2`, not promoted as theorem |
| Dynamic arrows from pseudo-orbit departure to periodic envelope flux | Interpretive only | Kept out of proved results |

## 2. Existing Green/Operator Library Audit

The workspace search covered the canonical IA results and symbol registry,
the ABC/Layer-2 Green response, CTF same-class mechanics, signed-descent/OAC
numerator formulas, resonant extension/transfer, and repository-wide theorem
index.  The following pre-existing objects are not renamed or re-promoted.

| Existing result | Exact overlap | Remaining new content |
|---|---|---|
| `IA-R2.0` | Legal bridge, $g_t$, $j_t$, odd/bridge gauge, genuine $\mathsf G_a^{\mathrm{br}}$, positive Green response, mechanical character | Multiplying the gauged response by $2^{U_t}$ produces the common-clock recurrence and enables response envelope selection |
| `IA-R2.14` | Arbitrary aligned same-row Green response | GES-R2 specializes the forcing to ordered dyadic interval pulses in the monotone zero-prefix coordinate |
| `IA-R2.27` | Nested bridge-height superlevels and their Green pairing | GES-R1 uses the different, dual filtration by accumulated zero level; its pulses are terminal in common-clock time |
| `CTF-R7` | Integral same-class response and finite modular-tail coalescence | It does not determine response sign or analyze a crossing envelope |
| `CTF-R12a` | Finite signed-digit and causal-cone code of same-class exchanges | It does not produce the ordered zero-level pulse decomposition or flux law |
| `CTF-R13` | Legal bridges form a lattice under pointwise bridge min/max | The GES upper path is selected by response order and can switch between bridges; its legality needs the new switch proof |
| `IA-R3.22`--`IA-R3.23` | Static coordinatewise legal-height envelope used in a noncoprime loss exclusion | It is neither a pairwise response envelope nor a crossing-flux construction |
| `IA-R3.37` | Constant-coefficient Fourier energy for repayment boundary polynomials | GES-R5 is a local two-source uncrossing identity with dissipation exactly at Green sign crossings |
| `OAC-R1`--`OAC-R16` | Positive mass, rung spacing, first-crossing defects, and defect walks | GES-R6 identifies the residual mass defect with an exact affine pseudo-orbit drift and proves high-corner itinerary departure |

The earlier positive Green no-crossing question remains open in Packet 09 and
the CTF records.  GES-C1 is a concrete common-clock formulation, not a proof
or a claim that the earlier fixed-height and broader path formulations are
identical without qualification.

## 3. Symbol Reconciliation

The received notation was repaired as follows.

1. The temporary common-clock deficit becomes
   $\mathfrak p_t(L)=U_t-L_t$.  Bare $P_t$ is unavailable because the global
   glossary reserves it for a suffix multiplier.
2. The received $Z_t$ becomes $X_t^{\mathrm{clk}}(L)$.  This avoids reviving
   the retired historical mechanical-response symbol $Z$ and keeps the object
   typed as a scaled odd state.
3. Pairwise $Y_t$ becomes $\Delta_t^{\mathrm{clk}}(M,L)$; pair orientation is
   explicit.
4. The global Green crossing flux becomes
   $\Phi_{\mathrm{cr}}(M,L)$, with local flux $f_t^{\mathrm{cr}}$ and odd
   impurity coefficient $c_t^{\mathrm{odd}}$.
5. The base $\mathsf G$ remains exclusive to genuine rational inverse
   operators.  The common-clock recurrence is a coordinate normal form, not
   itself named a new canonical Green operator.

The persistent common-clock and crossing-flux symbols are added to the global
and IA symbol glossaries.  Ratios, hitting times, envelope selectors, and
energy sources remain workspace-local.

## 4. Proof Checks

### 4.1 Common-clock conjugation

Legality gives

```math
\mathfrak p_{t+1}(L)-\mathfrak p_t(L)
=
a_t+L_t-L_{t+1}
=
g_t(L)\ge0.
```

Multiplication of the odd recurrence by $2^{\mathfrak p_t(L)}$ gives
`GES-R1.2` exactly.  Iteration against the twisted boundary produces the
established numerator $\rho(L)$; no new cokernel class is introduced.  The
terminal-pulse formula is the level expansion of $2^{\mathfrak p_t}$, and
its geometric-tail sum was checked term by term.

### 4.2 Comparison and nonvanishing

Subtraction gives `GES-R2.1`.  If a common-clock difference vanished, equal
$2$-adic valuations would force equal zero prefixes and equal odd states.
The next gap is determined by $\nu_2(3x+1)$, so deterministic propagation
would identify the two profiles.  This validates the strict selection used
by the envelope theorem.

The ratio update is a convex combination with
$\theta_t=(3x_t(L)+1)^{-1}$.  Its full-cycle homogeneous factor telescopes to
$3^u/2^n$, agreeing with the canonical Green monodromy.

### 4.3 Envelope switch

At a switch $\Delta_t>0>\Delta_{t+1}$, the comparison equation forces
$\mathfrak p_t(M)<\mathfrak p_t(L)$.  The selected upper exponent therefore
jumps from $\mathfrak p_t(M)$ to at least $\mathfrak p_t(L)$ at the next
phase.  This proves monotonicity across the only nontrivial case; the
mechanical ceiling is inherited pointwise.

Writing the exponent difference as $h>0$ and
$\Delta_t=2^pk$ with $k$ odd gives

```math
2\Delta_{t+1}=2^p(3k+1-2^h).
```

The sign reversal makes $2^h-1-3k$ positive.  This proves positivity of both
redistributed sources and makes the upper coefficient $2^h-3k$ odd and at
least three.

### 4.4 Flux orientation repair

Iteration of the upper-envelope recurrence gives

```math
D x_{\max}=\rho(\widehat L)+\Phi_{\mathrm{cr}}.
```

If the flux is $4rD$, then $x_0(\widehat L)=x_{\max}-4r$.  In OAC
coordinates this moves to a **higher** rung because rooted state decreases as
normalized loss increases.  The received word “descent” is retained only as
root-state descent; no nested ideal or lower-rung relation is claimed.

### 4.5 Energy sign

At a crossing, direct expansion gives

```math
s_t^\vee s_t^\wedge-s_t^Ls_t^M
=
6|\Delta_t\Delta_{t+1}|>0.
```

Because the source sums agree, the original sum of squares exceeds the
uncrossed sum of squares by twice this product increase.  This fixes the
sign and punctuation obscured by the source transcript's rendered fraction
lines and yields `GES-R5.3`.

### 4.6 Pseudo-orbit scope

The child numerator is

```math
\rho(M)=Dx+4(mD+e)=D(x+4m)+4e.
```

The affine return identity gives the exact drift $4e/2^n$, and every prefix
multiplies the discrepancy by $3^o/2^\ell$.  For a strict rank-$r$ first
crossing, $e<D/(r-1)$; $r\ge5$ therefore makes the full-period drift strictly
between zero and one.  An integer following the full parity itinerary would
have an integer endpoint, so departure is forced.

This does not prove that the departing integer orbit later rejoins the child
itinerary, has the same row, or supplies the periodic comparator required by
GES-R3.  Those missing steps are precisely GES-C2.

## 5. Verification Boundary

No new computation was run.  The user explicitly chose to skip probing in
favor of this theory import.  The audit is algebraic and cross-repository:
it verifies the displayed identities, checks theorem scope and symbol types,
and prevents duplication of the existing Green/operator results.
