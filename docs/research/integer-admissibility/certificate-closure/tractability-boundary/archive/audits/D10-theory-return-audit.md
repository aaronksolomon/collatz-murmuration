# IA Direction 10 Theory-Return Audit

Date: 2026-08-14

Status: claim-level symbol, proof, overlap, and promotion audit complete

Source: [verbatim return](./snapshots/IA-D10-theory-return-20260814.txt),
SHA-256
`c0c9f6d7b12db1622c1eb2c914af0cac01f1b185c33ff6f6bfff62c819517358`.

The audit uses the positive coprime domain

```math
n=u+z,\qquad 0<z<u,\qquad \gcd(u,z)=1,\qquad
D=2^n-3^u>1,\qquad \alpha=\gamma^{-1}.
```

## Claim Disposition

| Received claim | Audit disposition | Durable location |
|---|---|---|
| `D10-R1`, automatic primitivity | Correct, but already proved in `AOP-R7.2`; the $L=0$ flat core is $1$ and does not affect the zero coefficient. | `AOP-R7`; imported by `TB-R1` |
| `D10-R2`, order-ideal specialization | Correct after using a theorem-local flat-core enumerator rather than identifying it termwise with the canonical mask enumerator. Their identity coefficients agree. | `TB-R1` |
| `D10-R3`, irreducibility | Correct with a repaired factor-support proof. The theorem holds for every nonempty finite connected poset. | `TB-R2` |
| `D10-R4`, necklace transfer | The zero-count identity repeats `AOP-R7`. The displayed upper-bidiagonal transfer product is exact but is another neutral encoding, not a distinct coercive theorem. | Audit only; source remains `AOP-R7` |
| `D10-R5`, binomial quotient | Correct. It is the reciprocal $Y=X^{-1}$ presentation of the cyclic Smith quotient in `RBN-R7`. The received sentence about $Y$ being a unit was insufficient by itself; the existing cyclic quotient proof supplies the result. | Cross-reference to `RBN-R7` |
| `D10-R6`, Apéry reduction | Correct. Here $a_r=r+uL_r^{\mathrm K}$ follows from `SDP-R18.4`--`SDP-R18.6`, and $C_L=(1-Y)A_L/(1-Y^u)$. | Imported in `TB-R3` and `TB-R5`; no duplicate result |
| `D10-R7`, index-$D$ lattice | Correct. Direct multiplication gives $Q_L^{\mathrm K}=(X-1)W_L$ in $\mathbb Z[X]/(X^u-2)$, and $X-1$ is a unit. This is the canonical sparse--dense factorization already registered in `CBR-R2`, `RBN-R7`, and `IA-R3.35`--`IA-R3.36`. | Cross-reference only |
| `D10.13`--`D10.15`, canonical norm | Multiplicative divisibility is the existing repayment lattice. The maximal-ideal norm formula and its strict failure of the all-legal $<D$ bound are new and analytically verified. | `TB-R3` |
| `D10.16`--`D10.17`, interval kernels | Correct. The congruence uses $1-\alpha^z=\alpha^n$, and semimodule $z$-predecessor closure excludes every displayed interval. | `TB-R4` |
| `D10.18`--`D10.20`, two resultants | Divisibility and the maximal-ideal formulas are correct. The received nonvanishing proof is invalid: absence of a positive real zero does not exclude common complex roots. Degree reduction below two reciprocal Eisenstein binomials repairs the proof. | `TB-R5` |
| `D10.21`, $0<G_{\cap}(L)<D$ | Open and stronger than needed. The sufficient exclusion target is $D\nmid G_{\cap}(L)$. No same-root/split-root prime-power factorization was actually defined or proved. | Open boundary; clarification prompt |
| Proposed adversarial census | Sensible, but not run in this integration pass. It must be reconciled with the existing two-Knight resultant artifacts before a new probe is specified. | Deferred |

## Reconciled Exact Identities

The received Apéry and boundary polynomials match canonical notation as

```math
a_r=r+uL_r^{\mathrm K},\qquad
v_r=2^{H-L_r^{\mathrm K}},\qquad
V_L(Y)=\sum_{r=0}^{u-1}v_rY^r,
```

```math
W_L(X)=X^{u-1}V_L(X^{-1}),\qquad
Q_L^{\mathrm K}=(X-1)W_L
\quad\text{in }\mathbb Z[X]/(X^u-2).
```

The quotient

```math
\mathbb Z[Y]/(2Y^u-1,3Y^z-2)\cong\mathbb Z/D\mathbb Z,
\qquad Y\longmapsto\alpha,
```

is the reciprocal-coordinate form of `RBN-R7`, not a new lattice. The
explicit received Bézout relation for $D$ is algebraically correct.

## Qualification Boundary

`TB-R2` blocks only factorization of the unspecialized legal language into
independent poset components. Arithmetic specialization in
$\mathbb Z[\mathbb Z/D\mathbb Z]$ may still factor or cancel.

`TB-R3` closes the canonical determinant/resultant norm as an all-legal
implementation of the strict Archimedean separator. It does not close every
norm, nor the same norm after an independently proved reduction to a narrower
cycle-facing subclass.

`TB-R4` gives nonlegal kernels. It proves that coefficient alphabet, endpoint
normalization, and one-interval support are insufficient; it does not produce
a legal admissible profile.

`TB-R5` is the full-Apéry analogue of the existing complementary two-Knight
resultants. Earlier cap work already isolates off-diagonal root switching,
including switched-component witnesses on its finite domain. A future proof
must add legal Apéry control or a canonical local-intersection decomposition;
taking a gcd alone does not remove the known contamination mechanism.

## Document-Stack Boundary

The new theorem codes are indexed and the parent IA navigation points to this
contained workspace. State Packet 12.3 remains frozen. No IA directions,
priority, debt, or canonical-result consolidation file was changed by this
audit.
