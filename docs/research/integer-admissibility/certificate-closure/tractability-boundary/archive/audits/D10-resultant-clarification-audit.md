# IA Direction 10 Resultant-Clarification Audit

Date: 2026-08-14

Status: symbol, proof, overlap, and exact-witness audit complete

Source:
[verbatim clarification return](./snapshots/IA-D10-resultant-return-20260814.txt),
SHA-256
`493650fec58ec07708dcb21cc303a27eabfb0782330f3cf172011cdcf8d0cdb3`.

## Outcome

The return survives with one proof completion and one material novelty
qualification:

1. The capped diagonal/off-diagonal factorization and its all-prime local
   refinement are correct.
2. The two legal witnesses are exact and falsify a prime-local
   noncontamination theorem in both tame and ramified cases.
3. The common quotient itself is the reciprocal form of `RE-R4` and
   `RBN-R7`, while diagonal/off-diagonal factorization was already developed
   for the earlier two-Knight cap coordinates in `RBN-R3` and `RBN-R5`.
   The new content is its canonical full-Apéry scalar factorization, the
   ramified formulas in those coordinates, and exact legal saturation
   witnesses.
4. The global assertion $D\nmid G_{\cap}^{\mathrm{Ap}}(L)$ remains open. Its
   exact content is now a cross-prime no-complete-split-cover theorem.

The surviving mathematics is promoted as `TB-R6`--`TB-R7` in
[tractability-boundary-results.md](./tractability-boundary-results.md).

## Symbol Reconciliation

| Received symbol | Reconciled notation | Reason |
|---|---|---|
| $\alpha_D$ | canonical $\alpha=\gamma^{-1}\pmod D$ | The global reciprocal Knight unit is already registered. |
| $\alpha_{p^e}$ | image of $\alpha$ modulo $p^e$ | Retained as a typed local image. |
| $\kappa_p(A)$ | $d_p^{\mathrm{Ap}}(L)$ | Bare $\kappa$ is reserved for the canonical physical carry; $d_p$ is the registered distinguished-depth type. |
| $h_p$ | $h_p^{\mathrm{Ap}}(L)$ | Typed as the capped paired Apéry-resultant depth. |
| $\sigma_p$ | $s_p^{\mathrm{off}}(L)$ | Avoids collision with temporal support $\sigma(L)$ and identifies the off-diagonal role. |
| $d_{i,p},t_{i,p}$ | $\delta_{i,p}^{\mathrm{diag}},t_{i,p}^{\mathrm{off}}$ | Makes local-algebra type and branch explicit. |
| $\rho_{i,p}$ | $\operatorname{ram}_{i,p}$ | Avoids collision with the rooted numerator $\rho(w)$. |
| $H_{\mathrm{diag}},H_{\mathrm{pair}},H_{\mathrm{off}}$ | same symbols with superscript $\mathrm{Ap}$ | Retained as theorem-local factors while distinguishing the earlier cap-resultant coordinates. |
| received temporal $L_t$ | canonical temporal bridge $L_t$; Apéry exponents use $r_t=[tz]_u$ | Prevents accidental treatment of temporal order as Knight residue order. |

No new persistent symbol was added to the canonical glossary.

## Claim Disposition

| Received claim | Disposition |
|---|---|
| Unique simultaneous root modulo every $m$ coprime to $6$ iff $m\mid D$ | Correct. Bézout in the unit group proves uniqueness without a tame-prime hypothesis. |
| $\mathbb Z[Y]/(2Y^u-1,3Y^z-2)\cong\mathbb Z/D\mathbb Z$ | Correct but overlapping: reciprocal-coordinate form of `RE-R4`/`RBN-R7`. |
| $H_{\mathrm{diag}}=\gcd(D,A(\alpha))$ and $H_{\mathrm{diag}}\mid H_{\mathrm{pair}}$ | Correct. The quotient order and resultant Bézout identities prove both statements. |
| Canonical $H_{\mathrm{off}}=H_{\mathrm{pair}}/H_{\mathrm{diag}}$ | Correct. It is an exact residual scalar factor, not a recovered set of root labels. |
| Prime-power factorization by distinguished depth and surplus | Correct after notation reconciliation. |
| Multiplicities $p^{v_p(u)}$ and $p^{v_p(z)}$ at the common reduction | Correct by Frobenius factorization; coprimality permits at most one ramified side. |
| Tame and ramified formulas for the surplus | Correct. The received proof needed an explicit reason that the ramified distinguished length is at least the endpoint depth; evaluation maps the local primary algebra onto $\mathbb Z_p/(p^e,A(\widetilde\alpha))$ for an integer lift $\widetilde\alpha$ of $\alpha_{p^e}$. |
| Weakest split-root failure mechanism | Correct for $p\parallel D$ with nonzero distinguished evaluation. It is the ordinary resultant common-factor criterion after removing the unique common primary factor. |
| $(u,z)=(10,9)$ witness | Exact, legal, nonzero, primitive, and unramified at $p=17$. |
| $(u,z)=(11,10)$ witness | Exact, legal, nonzero, primitive, and ramified at $p=5\mid z$. |
| Local implication $p^e\mid\gcd(R_2,R_3)\Rightarrow A(\alpha_{p^e})=0$ | Falsified on the legal primitive domain by `TB-R7`. |
| Global target $D\nmid G_{\cap}^{\mathrm{Ap}}$ | Still open; neither witness fills every prime-power component of its row. |

## Exact Witness Verification

For $z=u-1$ the mechanical increments are

```math
a_0=0,\qquad a_t=1\quad(1\le t<u).
```

Both received temporal profiles satisfy

```math
L_0=0,\qquad L_{t+1}\le L_t+a_t
```

on every cyclic edge. Reordering by $r_t=[tz]_u$ reproduces exactly the two
displayed Apéry exponent sets.

For $(u,z,p)=(10,9,17)$, exact modular polynomial arithmetic gives

```math
\overline\alpha_p=5,\qquad
A_L(5)=11,
```

```math
\gcd(A_L,F_2)=Y+5,\qquad
\gcd(A_L,F_3)=Y^2-Y+8,\qquad
\gcd(F_2,F_3)=Y-5.
```

The integer resultants have scalar gcd $17$, while
$H_{\mathrm{diag}}^{\mathrm{Ap}}=1$.

For $(u,z,p)=(11,10,5)$, exact modular polynomial arithmetic gives

```math
\overline\alpha_p=2,\qquad
A_L(2)=4,
```

```math
\gcd(A_L,F_3)=Y+2,
```

```math
\gcd(A_L,F_2)
=Y^5-2Y^4+Y^3-2Y^2-2Y-2,
\qquad
\gcd(F_2,F_3)=Y-2.
```

The exact integer resultants are

```math
R_2^{\mathrm{Ap}}=5^5\cdot853,
```

```math
R_3^{\mathrm{Ap}}
=5\cdot17^2\cdot23^2\cdot331\cdot243917,
```

so their scalar gcd is $5$, while
$H_{\mathrm{diag}}^{\mathrm{Ap}}=1$.

These checks verify the supplied certificates; they are not a search outcome.

## Tractability Consequence

The row-level dichotomy is now exact:

```math
\text{retain exact root labels}
\Longrightarrow
\mathbb Z[Y]/(F_2,F_3,A_L)
\Longrightarrow
\text{the original endpoint},
```

whereas

```math
\text{retain scalar resultants}
\Longrightarrow
H_{\mathrm{off}}^{\mathrm{Ap}}
\Longrightarrow
\text{unavoidable legal split-root contamination}.
```

Thus the pairwise resultant gcd is closed as a local legality separator. Its
only surviving general form is the global assertion that split contributions
cannot fill every missing prime-power component simultaneously. This does not
prove that the global assertion is true.

## Computation Assessment

No search or census was launched during integration. A next computation is
mathematically justified only as a direct falsification attempt for

```math
H_{\mathrm{pair}}^{\mathrm{Ap}}(L)=D,
\qquad
H_{\mathrm{diag}}^{\mathrm{Ap}}(L)<D.
\tag{TB-CP.1}
```

The adversarial first family is $z=u-1$, because both local saturation
witnesses already occur there. A useful implementation should:

1. enumerate exact legal temporal profiles and convert them through
   $r_t=[tz]_u$;
2. factor $D$ and compute only capped prime-power endpoint and resultant
   depths;
3. stream every local saturation record and every improving split-cover
   record;
4. stop immediately on the first profile satisfying (TB-CP.1); and
5. report separately whether failure comes from tame, ramified, or mixed
   prime components.

The existing cap-oriented two-Knight probe cannot be reused without changing
its polynomial family and its second binomial. A new probe should therefore be
specified and reviewed before launch.

## Document-Stack Boundary

This pass updates the contained tractability-boundary results, work ledger,
audit, navigation, and theory-result index. Frozen Packet 12.3, IA Direction
10, the canonical consolidation, and the older RBN/CRF/PLC ledgers remain
unchanged pending an explicit strategy reconciliation.
