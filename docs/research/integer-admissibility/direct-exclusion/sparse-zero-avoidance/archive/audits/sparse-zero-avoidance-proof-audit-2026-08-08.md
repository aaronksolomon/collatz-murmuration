# Sparse Zero-Avoidance Initial Proof Audit

Date: 2026-08-08

Status: placement and claim audit; `SZA-R1`--`SZA-R5` promoted; strategy
accepted through IA Direction 08

## Source And Placement

[`revised-research-posture-theory-return-2026-08-08.txt`](./snapshots/revised-research-posture-theory-return-2026-08-08.txt),
SHA-256
`006ae8ddfd4b94ed06341207a04921f848e41b724f7a654154a498f3eb296484`.

This return does not fit wholly inside APS. Its legal-language entropy is
CTF/SDP mathematics, its quantizer and truncation tower are APS mathematics,
and its proposed bulk/exceptional/final-band architecture governs IA-wide
strategy. The durable home is therefore the new
[`sparse-zero-avoidance`](./) synthesis workspace. APS remains a source and
exceptional-set module.

## Claim Disposition

| Received claim | Verdict | Repository action |
|---|---|---|
| Rational-Narayana rank count and $N_{u,z}=n^{-1}\binom nu$ | Already proved as `SDP-R18a.3`--`SDP-R18a.4` and `CTF-R13c.1` | Imported, not duplicated |
| $N_{u,z}/D=2^{-c_*n+O(\log n)}$ at the Collatz slope | Already proved at exact scope as `CTF-R13c.4`--`CTF-R13c.7`; $O(\log n)$ requires bounded density error | Imported with scope retained |
| Sparse-support total-variation lower bound and forced Fourier energy | Proved for every obstruction map on the legal language | `SZA-R1` |
| Exact target Fourier inversion | Proved by character orthogonality | `SZA-R2.1` |
| $O(z)$ twisted transfer representation | Proved after typing a phase-local obstruction presentation and the legal path matrices | `SZA-R2.2`--`SZA-R2.5` |
| Boolean-cube factorization and cosine decay | Proved whenever the declared independently toggleable legal cube exists | `SZA-R3` |
| Large-frequency inverse theorem produces short $2$--$3$ relations | Conjectural; the displayed two-weight congruence is only motivation and does not prove a grammar | Directions debt `SZA-D3` |
| Residual recurrence and centered forward tower | Already proved as `APS-R17.4`--`APS-R17.5` | Imported, not duplicated |
| Backward contraction and exact-overlap series | Proved after retaining canonical vector notation and branch orientation | `SZA-R4` |
| Multiscale suffix identities and unique dyadic class | Proved from `APS-R17`, with parent depth reconciled to `APS-R23` | `SZA-R5` |
| Adelic tower transversality | Open nonintersection theorem | Directions debt `SZA-D4` |
| Critical-overlap/$S$-unit inverse theorem | Open; fixed-support $S$-unit heuristics do not cover growing $O(\log n)$ support | Directions debt `SZA-D5` |
| Two-tier proof architecture | Coherent strategy synthesis, not a theorem | Accepted as Direction 08 |
| Broad method-intractability theorem | Only the cyclic-character and uniform-mixing components are unconditional; the full claim depends on an unproved adversarial family and is not a formal proof-class theorem | Ledger only |
| Four proposed computation families | Well-posed decision probes after exact typing; no computation was executed in this audit | Directions computation gate |

## Verification Notes

### Sparse Fourier barrier

The legal-language entropy and determinant comparison are already stronger
and more carefully scoped in `CTF-R13c`. The genuinely new deduction is that
the pushforward measure has support at most $N_{u,z}$, whence

```math
\|\mu_\chi-U_D\|_{\mathrm{TV}}
\ge1-N_{u,z}/D.
```

Parseval and Cauchy--Schwarz give

```math
\sum_{k\ne0}|\widehat\mu_\chi(k)|^2
\ge D/N_{u,z}-1.
```

Thus total-variation mixing and uniform smallness of all nontrivial Fourier
coefficients are impossible. This does not prevent cancellation in the one
Fourier combination selecting the closure target.

### Twisted transfer

The received schematic matrix becomes exact only after declaring the affine
target and phase-local character. On the rooted-loss presentation the phase
at height $x$ is $\omega_t(1-2^{-x})\bmod D$; dyadic inverses exist because
$D$ is odd. Legal bridges are nonnegative paths from height zero back to zero
with transition $y\le x+a_t$ and maximum at most $z$, giving a $(z+1)$-state
matrix product.

### Tower identities

The received typo in $e_t^{[h]}$ is repaired. The forward recurrence is
exactly `APS-R17`; solving it backward gives `SZA-R4`. Reverse iteration of
the residual recurrence gives `SZA-R5.2`. For
$r_t^{\mathrm{dep}}=H-L_t$,

```math
\sum_{j=0}^{k-1}2^je_t^{[H-j]}
=
\begin{cases}
0,&r_t^{\mathrm{dep}}\ge k,\\
2^k-2^{r_t^{\mathrm{dep}}},&r_t^{\mathrm{dep}}<k,
\end{cases}
```

and odd determinant makes the suffix class unique modulo $2^k$. No ternary
or real-cell incompatibility follows automatically.

### Finite scale check

The return's displayed row count is correct:

```math
\frac1{46}\binom{46}{29}=38{,}036{,}848{,}410.
```

It correctly rules out naive complete enumeration at $(29,17)$. Existing
`ER1` already contains a different fixed-weight-word residue occupancy and
Fourier null-model study; any new legal-bridge probe must cross-link that
evidence rather than rediscover it.

## Symbol Reconciliation

- The legal set and its size are $\mathcal L_{u,z}$ and $N_{u,z}$ only in
  this workspace; source results retain $\operatorname{Legal}(a)$.
- The obstruction map is $\chi$ only after its exact source presentation and
  affine target are declared; it is not a new independent character.
- The Fourier objects are $\mu_\chi$, $\widehat\mu_\chi$, and $Z_\chi$.
- Tower objects remain the canonical bold vectors
  $\mathbf e^{[h]},\mathbf q^{[h]},\mathbf m^{[h]},\mathbf s^{[h]}$, and
  $\boldsymbol\xi^{[h]}$.
- The received depth $d_t$ is the existing
  $r_t^{\mathrm{dep}}(L)=H-L_t$.
- The received $S_k,E_k$ become typed vectors
  $\mathbf S_k^{\mathrm{tow}}$ and $\mathbf E_k^{\mathrm{tow}}$.

## Scope Boundary

No result proves a major/minor-arc decomposition, target-specific
anti-concentration, extensive independent-toggle dimension, short-resonance
inverse theorem, $S$-unit grammar, tower transversality, exact zero avoidance,
or positive-cycle exclusion. Direction 08 adopts these as prioritized debts,
not established claims.
