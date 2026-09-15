# RWZ Mechanical Rank-Amplification Return Audit

Date: 2026-08-21

Status: completed provenance, dependency, algebra, scope, notation, and exact-arithmetic audit; verified mathematics promoted as `RWZ-R30`; strategy reconciliation limited to the current RWZ stack and successor State Packet 13.3

## Intake And Placement

The byte-exact received return is
[`RWZ-rank-return-20260821.txt`](./snapshots/RWZ-rank-return-20260821.txt),
SHA-256
`d4cbdd8f0566b30b3c372d93978f38f9aa541e1b12654fdc9ac6f5b0b848d9ca`.
It repairs the supplied-containment branch already housed in this workspace;
no new research workspace is warranted.

## Claim Disposition

| Received claim | Audit disposition | Canonical home |
|---|---|---|
| Canonical, temporal, and reflected coordinate separation | Verified; already canonical | RWZ common context and IA glossary |
| Child scaled-state window | Verified for every decoded positive child in the stated determinant-one strict-upper-record row domain | `RWZ-R30` hypothesis audit |
| Every occupied child cap-run is mechanically short | Verified, including the `76` off-by-one constant | `RWZ-R30a` |
| Rank-independent contact propagation | Verified from `RWZ-R25.18` | `RWZ-R30b` |
| Displayed-row floor $k\ge23$ | Verified by exact rational recurrence and terminal identity | `RWZ-R30c` |
| Fixed-rank exclusion along growing row families | Verified after making the row-family hypotheses and exact comparison explicit | `RWZ-R30d` |
| Contact-state realization of every wrap quotient | Verified by subtracting the two actual phase-state identities and matching the normalized suffix mass | `RWZ-R30e` |
| Affine-growth-with-slack normal form | Verified after replacing the received $\Theta_{i+1}$ by a theorem-local suffix ratio | `RWZ-R30f` |
| $k=23$ adversarial skeleton and carry/slack program | Research proposal, not a theorem | RWZ work ledger |
| Direction-12 architectural reorientation | Strategy proposal only | deferred IA strategy reconciliation |

## Dependency Audit

The only questioned import is valid. `XRS-R12` applies to every legal profile
on the determinant-one Farey child row, and its integral clause requires only
integer admissibility. A decoded positive full-$D$ child is such a legal
integer-admissible profile. On the displayed strict upper-record row,
`CCA-R9` identifies that child's canonical root with its least state.
Consequently `RWZ-R3.3` applies independently to the child:

```math
2^{L'_t}y_{min}\le y_t<2^{L'_t+1}y_{min}.
```

No verified-basin bound is used. `RWZ-R29a.2` separately gives
$y_{min}\le X_{\mathrm{mech}}$.

## Algebra Audit

On the $i$th occupied cap interval,
$\mathfrak p_t(L')=a_i$ and $j'_t=t+a_i$. Thus its
$R_i=\operatorname{len}_i-1$ consecutive odd transitions give

```math
2^{R_i}(y_{t_i+R_i}+1)=3^{R_i}(y_{t_i}+1),
\qquad y_{t_i}\ge2^{R_i}-1.
```

Combining this with the child state window proves the cap-run bound. At an
internal cut, `RWZ-R25.18` with index $i+1$ is

```math
\mu2^{n-\operatorname{disp}_{i+1}}>3^{\operatorname{tail}_i}.
```

The exact substitutions

```math
\operatorname{tail}_i=u-r-(t_i+\operatorname{len}_i),
\qquad
\operatorname{disp}_{i+1}
=t_{i+1}+\mathfrak p_{t_{i+1}}(L)-\ell
```

give the promoted contact recurrence. The terminal identity is

```math
u=t_k+\operatorname{len}_k+r.
```

For the state-carry identity, subtract the parent and child phase-state
formulas, replace the prefix mass by the global mass minus the suffix mass,
and use `RWZ-R25.2`. The resulting ternary exponent is $r+t_1$ at the first
contact and $t_i-q_{i-1}-1=\operatorname{sep}_{i-1,i}$ thereafter.

## Exact Displayed-Row Certificate

With

```math
T_1=74,
\qquad
T_{i+1}=\left\lceil\frac{64}{25}T_i+196\right\rceil-1,
```

exact integer arithmetic gives

```math
T_{22}=74{,}580{,}727{,}484.
```

The final-cap identity and cap-run bound instead force

```math
t_k>\frac58(u-121)
=85{,}955{,}028{,}244.375,
\qquad
t_k\ge85{,}955{,}028{,}245.
```

The contradiction margin at $k\le22$ is
$11{,}374{,}300{,}761$. The exact arithmetic is permanently checked by
`mechanical_rank_floor_certificate` and its focused test.

## Scope And Notation Repairs

The general scale statement is retained only for row families satisfying the
same determinant-one strict-record and decoded-parent/child hypotheses. Its
exact comparison is stated before the asymptotic corollary; this makes the
needed bounded near-critical slope and $0<\varepsilon_{n,u}<1$ explicit.

The received symbol $\Theta_{i+1}$ is not admitted because $\Theta$ is
already reserved for contraction families. `RWZ-R30f` uses the theorem-local
$\operatorname{rel}^{\mathrm{suf}}_{i+1}$ instead. The contact carry remains
the already canonical $Q_i=\operatorname{quo}^{\mathrm{wrap}}_i$.

## Exact Boundary After Intake

Every supplied nonempty proper decoded full-$D$ neutral containment on the
displayed row now has at least $23$ irredundant canonical generators. Along
the stated growing strict-record families with
$\log_2X_{\mathrm{mech}}=o(u)$, its generator rank tends to infinity. This
does not force a second canonical zero, force containment, exclude high-rank
containment, empty the endpoint zero fiber, or prove MCC. The remaining exact
containment interface is compatibility of the long contact-state carry and
structural-slack system.
