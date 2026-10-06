# SZA Primal--Dual Holonomy Proof Audit

Date: 2026-08-09

Status: complete; exact claims promoted as `SZA-R7`--`SZA-R11`; received
tower--window localization not promoted

## 1. Audit Target

This audit checks the theory return preserved as
[`primal-dual-holonomy-theory-return-2026-08-09.txt`](./snapshots/primal-dual-holonomy-theory-return-2026-08-09.txt)
against State Packet 11, the governing SZA results, and the completed SZA
compute return. The received text contains:

1. exact algebraic deductions from the legal bridge, transfer character,
   APS residual, and tower identities;
2. a proposed local Fourier inverse mechanism;
3. a tower-assisted proper-window reduction; and
4. a strategic synthesis and four proposed computations.

Only claims that survive the domain, notation, index, sign, and state-variable
audits are promoted. Strategic recommendations remain in the SZA directions
file, not the results file.

## 2. Provenance And Empirical Audit

The snapshot is byte-identical to the received attachment and has SHA-256

```text
13ac0e6991c65efe85f0b67ed08d3f8952210353762af605c04677a827d9d419
```

The finite statements quoted in the return agree with
[`sza-compute-return-2026-08-09.md`](./prompts/sza-compute-return-2026-08-09.md):

- the broad $90\%$ spectral mass sets and $L^1$ complement budgets above one;
- three even terminal tower residuals, none divisible by $4$ and none zero;
- seam charges $-65,25,914$ with full cokernel order;
- $319{,}431$ nonintegral rank-one/rank-two circuits;
- four maximal-window survivors, three later witness-covered;
- the remaining ordinal $19{,}468$ local-to-global residue; and
- $86{,}864$ nonzero rank-three defects, including $2{,}066$ negative
  defects on the held-out row.

These remain finite probe outcomes and supporting evidence. The return does
not upgrade them to all-row or theorem-level empirical results.

## 3. Claim Disposition

| Received claim | Disposition | Audited scope |
|---|---|---|
| Canonical $(\delta-1)$ legal Boolean cube | **Proved** | Promoted as `SZA-R7`, including the exact product and a direct energy/count inverse bound. |
| Bounded dual residual words and primal--dual phase identity | **Proved** | Promoted as `SZA-R8a`--`SZA-R8b`. |
| Space--scale transfer field | **Proved** | Promoted as `SZA-R8c`. |
| Sparse ordered seam estimate `(LI)` | **Partial** | The cube-energy counting step is proved; the received anchor-arc compression is not sufficiently typed for promotion. |
| Primal--dual Wronskian | **Proved** | Promoted as `SZA-R9a`. |
| Dual corridor seam/order law and complement bound | **Proved** | Promoted as `SZA-R9b`. |
| Bilinear seam uncertainty | **Proved** | Promoted as `SZA-R9c`. |
| Tower telescoping and low digits of terminal states | **Proved with state-name correction** | Promoted as `SZA-R10`. The odd factor of $\mathbf m^{[H]}$ is distinguished from the peeled CTF first-return state. |
| Tower-assisted proper-window localization `(TW1)`--`(TW5)` | **Not proved as received** | The dyadic modulus loses one power of two when passing from $\eta_t$ to $(\eta_t-1)/2$. The stated threshold and giant-arc conclusions therefore require a corrected derivation. |
| Proper-window defect is global holonomy | **Proved** | Promoted as `SZA-R11`, including the two-window gluing criterion. |
| Unified proof program and next computations | **Strategic** | Reconciled into the active SZA directions; no theorem status. |

## 4. Algebraic Verification

### 4.1 Canonical legal cube

For the legal gap word

```math
g_t=a_t+L_t-L_{t+1},
```

the final lower-mechanical increment satisfies $a_{u-1}=1$, hence
$g_{u-1}=1+L_{u-1}>0$. Every other positive incoming gap identifies one
upward-addable coordinate. If
$\mathcal A(L)=\{t\in\{1,\ldots,u-1\}:g_{t-1}>0\}$, then
$|\mathcal A(L)|=\delta(L)-1$.

For a subset indicator $\sigma$, the edited gap is

```math
g_t(L^\sigma)=g_t(L)+\sigma_t-\sigma_{t+1}.
```

If $\sigma_{t+1}=1$, then $g_t(L)>0$ by construction; otherwise the edit
does not decrease that gap. All edited gaps are therefore nonnegative. The
incoming inequality also implies an addable coordinate lies below its
mechanical ceiling, so no separate height-ceiling debt occurs. The rooted-loss
increment at coordinate $t$ is exactly
$\omega_t2^{-L_t-1}$. This verifies the cube, product, and cosine formulas.

The received local inverse argument is rigorous up to the direct consequence

```math
|Z_{L,\mathrm{cube}}(k)|\ge2^{\delta-1}e^{-\Lambda}
\Longrightarrow
\sum_{t\in\mathcal A(L)}
\left\|\frac{kc_t(L)}D\right\|^2
\le\frac{\Lambda}{c_0}.
```

Markov counting then bounds the number of phases above any threshold. The
later conversion to the displayed ordered carry support `(LI)` introduces
anchor variables and arc exponents without a complete definition and
endpoint accounting. That stronger compression is retained as an open
lemma, not a promoted implication.

### 4.2 Dual residual and phase identities

The transfer character satisfies

```math
\mathsf A^T\boldsymbol\omega=D\mathbf e_0.
```

Thus $\mathsf A^T\mathbf R^{(k)}\equiv0\pmod D$ and
$\mathbf d^{(k)}=\mathsf A^T(\mathbf R^{(k)}/D)$ is integral. Centering in
$(-1/2,1/2)$ gives exactly the received alphabets $[-2,2]$ when
$a_{t-1}=0$ and $[-3,3]$ when $a_{t-1}=1$. If $\mathbf d^{(k)}=0$, real
invertibility of $\mathsf A^T$ gives $\mathbf R^{(k)}=0$; since
$\omega_0=3^{u-1}$ is a unit modulo $D$, this forces $k=0$.

For $\mathbf q=\mathsf A\mathbf m-\mathbf v=\mathsf A\boldsymbol\xi$,

```math
\operatorname{Char}(\mathbf v)
=D m_0-\boldsymbol\omega^T\mathbf q.
```

Multiplication by $k/D$, reduction modulo one, and adjointness verify both
phase pairings. The bridge identity
$r_*-\chi(L)=2^{-H}\operatorname{Char}(\mathbf v(L))$ then gives the received
height-normalized target phase with the displayed positive sign.

The vertical and horizontal space--scale laws follow respectively from
multiplication by $2$ and
$3\omega_{t+1}=2^{a_t+1}\omega_t$. Sampling at
$h=L_t+1$ gives the boundary exponent $g_t+1$ exactly.

### 4.3 Wronskian and seam laws

Direct expansion of

```math
q_t=2^{a_t+1}\xi_{t+1}-3\xi_t,
\qquad
d_{t+1}=2^{a_t+1}x_t-3x_{t+1}
```

gives the pointwise Wronskian identity. Its cyclic sum gives the phase
pairing, and simultaneous zero primal and dual residuals make
$x_t\xi_t$ constant along the corridor.

On a dual-zero corridor $I=[p,q)$,

```math
2^{N_I}R_p=3^\ell R_q.
```

Coprimality of powers of two and three gives the unique integer seam
$h_I^\vee$. Because every $\omega_t$ is a unit modulo $D$, its gcd gives the
additive order of $k$. Substitution of
$D=2^n(1-2^{-\varepsilon})$ and
$3^u=2^{n-\varepsilon}$ into the centered endpoint bounds gives the two
complement inequalities exactly.

When the same corridor is primal-zero, $\mathfrak r_t=-D\xi_t$ has the
oppositely oriented seam factorization. Multiplying the two centered bounds
and rewriting by the complementary exponents verifies the bilinear
uncertainty inequality, including its factor $4\,2^{-\varepsilon}$.

### 4.4 Tower digits and the rejected modulus transfer

From

```math
\mathbf s^{[h]}=2\mathbf m^{[h-1]}-\mathbf m^{[h]},
```

the weighted suffix sum telescopes to

```math
\mathbf S_k^{\mathrm{tow}}
=2^k\mathbf m^{[H-k]}-\mathbf m^{[H]}.
```

For a terminal tower, $\mathbf y=\mathbf m^{[H]}$ therefore satisfies
$\mathbf y\equiv-\mathbf S_k^{\mathrm{tow}}\pmod{2^k}$. Dividing by the
known valuation $2^{H-L_t}$ verifies the received low-digit statements for
the odd factor of $y_t$.

At a top coordinate the CTF peel uses

```math
\widetilde x_t=\frac{y_t-1}{2},
```

not $y_t$. Knowledge of $y_t$ modulo $2^H$ determines
$\widetilde x_t$ only modulo $2^{H-1}$. More directly, a contracted CTF
first-return amplitude occurs at a top entrance with $L_t=H-1$ and equals
$y_t/2$, so the suffix code again determines it only modulo $2^{H-1}$. The
received Section 4 instead intersects a claimed modulus $2^H$ for that
amplitude.
Consequently its uniqueness threshold, exceptional-arc criterion, and
giant-arc normal form do not follow as written. A repair may be possible with
the weaker modulus and a shifted ternary threshold, but that proof debt is
open.

### 4.5 Circuit holonomy

Compose the exact block equation on $I=[p,q)$ with its complement $S$.
With $Q_p=B_Sc_I+A_Ic_S$, direct substitution gives

```math
Dx_p-Q_p=A_I\Delta_S.
```

Since $A_I$ is dyadic and $D$ is odd, multiplication by $A_I$ is a unit
modulo $D$; the gcd and cokernel-order statements follow. First-order affine
recurrence uniqueness proves that two exact proper-window solutions covering
the circuit glue globally once they agree at one shared state.

## 5. Promotion And Reconciliation Decision

The verified identities are promoted as `SZA-R7`--`SZA-R11` and indexed in
the theory result index. The canonical cube discharges the existence portion
of legal oscillatory supply but not the global overlap/aggregation problem.
The dual residual and Wronskian results establish an exact SZA--APS connector.
The holonomy result retypes the final high-rank residue as a window-gluing
problem.

The active strategy is reconciled locally inside SZA. The program remains in
the SZA workspace and under IA Direction 08; no new IA epoch or state packet
is created. The next computations are certificate-directed and must keep the
received finite claims within their stated domains.
