# Coercivity And State Survey — Disposition And Proof Audit

Date: 2026-08-05

Status: completed retrospective audit; one repaired normal form promoted as
`APS-R8`; remaining material imported, contextual, or conjectural

Source snapshot:
[`coercivity-state-survey-theory-return-2026-08-05.txt`](./snapshots/coercivity-state-survey-theory-return-2026-08-05.txt)

Source SHA-256:
`f20301008700e30a7398052b366fa6a83a807706348ec4e6d68d313505986347`

## 1. Why The Snapshot Is Retained

This survey chronologically precedes the two adversarial returns already in
the workspace. It introduced the coercivity diagnosis, terminal-atom framing,
near-resonant common-clock normalization, and overlap-holonomy proposal that
the later returns sharpened. The later source record remains mathematically
understandable without it, but omitting it obscures why the nearest-lattice
pseudocycle was selected as the canonical adversary. It is therefore retained
as theory provenance, not as a strategy adoption.

## 2. Claim Disposition

| Survey claim | Verdict | Repository action |
|---|---|---|
| The missing ingredient is a sign or nonzero integral gap rather than another equivalent linear representation | Strategic diagnosis consistent with Packet 10 and later APS work | Work ledger only |
| Full-zero and charged rung states form arithmetic progressions with step $-4$ | Already OAC/GES state-spacing algebra | Imported; no re-promotion |
| Every full-zero legal ideal contains a terminal order-Apéry atom | Already `OAC-R2` | Imported; no re-promotion |
| Coprime words cannot become proper powers after neutral deletion | Elementary under $\gcd(n,u)=1$ when the same row counts are retained | Context only; no separate label |
| Atomic state-reduction dichotomy (`ASR`) | Closure target, not a proved exclusion | Conjectural |
| Periodic near-resonant Green equation and Fourier decomposition | Exact after notation and lattice-pin repair | Promoted as `APS-R8` |
| Integer-shadow rigidity | Open theorem proposal | Conjectural |
| Local state holonomy | Proposed proof engine; nonzero holonomy not constructed | Conjectural |
| Two-sided minimum-weight dichotomy derived from `SDP-R18f.21` | Algebraically valid only on the stronger raw-weight no-wrap domain of that result | Work ledger only; not promoted into the active normalized OAC no-wrap interface |
| Closest-row five-type inventory | Already conditional `CTF-R2a` | Imported; charged open-segment extension remains open |
| Standard $(8,9,5)$ run divisibility and state-length gate | Already `CTF-R15a`--`CTF-R15b` | Imported; no re-promotion |
| Hasse sheet-moment filtration and ramified transverse rigidity | Research proposal; no implication from full-sheet zero to the asserted divisibility/exclusion was proved | Conjectural |

## 3. Repair Of The Near-Resonant Normal Form

The received conjugation is algebraically correct. Starting from the rational
bridge repayment $\boldsymbol\eta=\mathsf A^{-1}\mathbf v$, define

```math
X_t^{\mathrm{clk},\mathbb Q}
=2^{U_t-H}\eta_t.
```

Then

```math
2X_{t+1}^{\mathrm{clk},\mathbb Q}
-3X_t^{\mathrm{clk},\mathbb Q}
=2^{U_t-L_t},
```

with twisted boundary
$X_u^{\mathrm{clk},\mathbb Q}=2^zX_0^{\mathrm{clk},\mathbb Q}$.
Conjugation by $(2^{z/u})^{-t}$ gives the periodic APS-R8 equation with
multiplier $2^{-\varepsilon_{n,u}/u}$ and forcing
$2^{-1-z/u-L_t-\{tz/u\}}$. The mean and Fourier formulas follow by cyclic
summation and the declared discrete Fourier convention.

The received lattice condition

```math
X_t^{\mathrm{clk}}\in\mathbb Z
```

was only necessary, not sufficient. A legal integral repayment requires the
exact valuation and oddness signature

```math
X_t^{\mathrm{clk},\mathbb Q}
\in2^{U_t-L_t}(2\mathbb Z+1).
```

APS-R2 supplies the forward valuation, and the reverse scaling reconstructs
$\eta_t\in2^{H-L_t}(2\mathbb Z+1)$. This repaired equivalence is
`APS-R8.7`.

## 4. No-Wrap Scaling Boundary

The survey's two-sided minimum-weight dichotomy follows directly from
`SDP-R18f.21`. If

```math
W_+(I)-\operatorname{wt}_+(m)<D
```

for every bottom cell $m$, then each such weight lies on one common side of
$R_{u,z}^{+}$, and

```math
W_+(I)=R_{u,z}^{+}
\quad\text{or}\quad
W_+(I)=R_{u,z}^{+}+D.
```

This is not automatically the active OAC no-wrap condition. OAC uses
$S_+=W_+/24$ and
$S_+(I)-\kappa_{\min}(I)<D$, equivalently a raw-weight window of $24D$.
The survey silently moved between these scales. The derived dichotomy is
therefore retained only at the exact stronger `SDP-R18f.21` scope and is not
promoted as a new active no-wrap theorem.

## 5. Verification Boundary

No computation was run. This audit verifies the normal-form algebra, repairs
the integral lattice signature, and reconciles the remaining claims with
existing OAC, SDP, CTF, and GES results. It does not establish a holonomy,
state-reduction exclusion, charged five-type extension, or sheet-moment
rigidity theorem.

