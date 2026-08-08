# Corrected Adversarial Assessment Proof Audit

Date: 2026-08-08

Status: claim-by-claim audit; exact parent-depth and seam-order claims promoted
as `APS-R23`; strategic and conditional proposals retained only in the active
work ledger

## Source

[`corrected-adversarial-assessment-theory-return-2026-08-08.txt`](./snapshots/corrected-adversarial-assessment-theory-return-2026-08-08.txt),
SHA-256
`77b8f09c37e1a27c8a207da09f8f02b2857933751d26730056c8c7ec4cab9d73`.

The snapshot is byte-identical to the received attachment. Its finite-data
premise is the corrected census disposition: exactly one signed rotation of
the specific template $\boldsymbol\delta^\star$ among the `1,126,477` recorded
legal inverse-top lifts through $u=17$, with no outcome asserted at
$(u,z)=(29,17)$.

## Claim Disposition

| Received claim | Verdict | Repository action |
|---|---|---|
| Parent-depth reparameterization of legal bridges | Proved after adding the endpoint, range, and attained-zero conditions | `APS-R23.1`--`APS-R23.3` |
| Forced inverse-top mask and clipped-child source depth | Proved; repaired into typed canonical notation | `APS-R23.4`--`APS-R23.5` |
| Coupled pseudo-parent equation and zero-mismatch closure | Proved by exact reduction to `APS-R20` | `APS-R23.6` |
| General seam-charge order formula | Proved for every zero corridor of a canonical coupled mismatch | `APS-R23.7` |
| $h_I=0$ iff exact parent closure; $|h_I|=1$ gives full order $D$ | Proved from `APS-R20.4`, `APS-R20.6`, and oddness of $D$ | `APS-R23.8` |
| Unique signed rotation of $\boldsymbol\delta^\star$ through $u=17$ | Exact finite probe outcome already verified; no claim about every primitive seam template or an unbounded family | Ledger/supporting evidence only |
| Saturation of listed universal transfer/local frameworks by the finite witness | Correct finite logical assessment at the stated interfaces | Ledger only |
| Charge-primitive seam band and asymptotic bounded-local no-go | Definition plus conditional framework assessment; existence of an unbounded legal family is unproved | Ledger only |
| Primitive seam grammar as a bounded $S$-unit problem | Research proposal; no finiteness/effectivity theorem or legal-padding proof supplied | Ledger only |
| Corrected dyadic/shared-residual/coupling gate stack | Correct present boundary, consistent with Entry 20 | Ledger only |
| Monodromy, dyadic-purity, coupling, discrete-degree, and residual-tower programs | Strategic proposals with explicit proof debts | Ledger only; no directions-file promotion |
| Proposed $(29,17)$ census and seam-spectrum computations | Probe proposals, not outcomes | Ledger only |

## Verification Details

### 1. Exact parent-depth normal form

For a nonzero legal parent bridge $L$ of height $H$, set
$r_t^{\mathrm{dep}}=H-L_t$. Direct substitution gives

```math
g_t(L)=a_t+L_t-L_{t+1}
=a_t+r_{t+1}^{\mathrm{dep}}-r_t^{\mathrm{dep}}.
```

The received inequalities become a bijection only after retaining
$r_0^{\mathrm{dep}}=r_u^{\mathrm{dep}}=H$,
$0\le r_t^{\mathrm{dep}}\le H$, and
$\min_t r_t^{\mathrm{dep}}=0$. The inverse is
$L_t=H-r_t^{\mathrm{dep}}$.

The canonical top clipping is

```math
e_t^J=\mathbf1_{\{r_t^{\mathrm{dep}}=0\}},
\qquad
K_t=L_t-e_t^J=\min\{L_t,H-1\}.
```

Clipping preserves legality: the only gap that decreases is one leaving a
height-$H$ vertex, and that original gap is at least one. Therefore $K$ is a
legal height-$(H-1)$ child and

```math
(H-1)-K_t=(r_t^{\mathrm{dep}}-1)_+,
\qquad
2v_t(K)-e_t^J=2^{r_t^{\mathrm{dep}}}=v_t(L).
```

This proves the genuinely useful part of the received coupling
reparameterization without treating the two decoders as independent objects.

### 2. Pseudo-parent identity

Using the existing canonical decoder symbols from `APS-R20`,

```math
\Delta\mathbf q
=\mathbf q^{\mathrm{snap}}(K)
-\mathbf q^{\mathrm{par}}(\mathbf e^J),
\qquad
\mathbf U^\sharp
=2\mathbf m^{\mathrm{snap}}(K)
-\Pi_{\mathbf e^J}(\mathsf A^{-1}\mathbf e^J),
```

equations `APS-R20.3`--`APS-R20.4` and the source identity above give

```math
\mathsf A\mathbf U^\sharp
=2^{\mathbf r^{\mathrm{dep}}}+2\Delta\mathbf q,
\qquad
\Delta\mathbf q=0
\Longleftrightarrow
L\text{ is positive integer-admissible}.
```

No new decoder object is needed.

### 3. General charge-order formula

For a zero corridor $I=[p,q)$, `APS-R20.6` gives
$C_p=2^{N_I}h_I$. The class $[\Delta\mathbf q]$ is represented by
$C_p\bmod D$. Since $D$ is odd,

```math
\gcd(D,C_p)=\gcd(D,2^{N_I}h_I)=\gcd(D,h_I),
```

so the additive cyclic-group order is exactly
$D/\gcd(D,h_I)$. Equation `APS-R20.3` shows that the parent source has the
same order. If $h_I=0$, the mismatch class is zero; the centered-decoder
rigidity in `APS-R20.4` then forces $\Delta\mathbf q=0$, not merely local
seam cancellation. The converse is immediate.

The finite $h_I=1$ certificate in `APS-R22` is therefore one instance of this
general theorem, not the theorem's only domain.

## Symbol And Formula Repairs

- The received bare depth $r_t$ is promoted as
  $r_t^{\mathrm{dep}}(L)$; the clipped-child exponent is
  $d_t^{\mathrm{clip}}$. This avoids collisions with existing rooted residues,
  ranks, and valuation variables.
- The received $q^D(r)$ is type-ambiguous because the canonical snap decoder
  takes a bridge, not a scalar depth. The promoted result retains
  $\mathbf q^{\mathrm{snap}}(K)$ and
  $\mathbf q^{\mathrm{par}}(\mathbf e^J)$.
- The received $h_S$ is identified with the existing zero-corridor charge
  $h_I$, where $S=I^c$; no duplicate central symbol is introduced.
- The broken display in the received dyadic-purity section is read as

  ```math
  2^{a_t+1}m_{t+1}-3m_t-p_t-\delta_t=2^{d_t}.
  ```

  It remains proposal-local and is not promoted.
- The received seam word $\Delta_a$, monodromy $\tau$, signature $\Sigma$,
  and discrete-degree notation remain local to the strategic proposal until
  their domains and invariance statements are established.

## Scope Boundary

`APS-R23` is a normal form and an exact order calculation. It neither creates
an unbounded legal unit-seam family nor proves one cannot exist. The bounded
$S$-unit grammar, legal padding, monodromy obstruction, discrete degree, and
residual-tower first-hit routes remain candidate programs. No computation was
performed for this audit, and no current directions, debt, TODO, state packet,
or navigation document is reconciled by this theory pass.
