# IA State Packet 13.2 — Corrective Provenance Record

Date: 2026-08-21

Status: completed audit record for the current coordinate-correct handoff
draft [`ia-state-packet-13.2.md`](./ia-state-packet-13.2.md)

Packet SHA-256:
`6498ade4b2ba2aa7446454f1327c9905b9e19bcc9ed6f7c9187c139e8393b945`.

## 1. Construction Boundary

Packet 13.2 is rebuilt from Packet 13, not from the withdrawn Packet 13.1.
It preserves Packet 13's broad task-neutral architecture, adds the verified
fixed-modulus two-step statement `EIS-R16`, and imports only the current
mechanical entrance results `RWZ-R29a`--`RWZ-R29d`.

Its Frobenius dictionary is explicit and self-contained:

```math
\Phi(a,b)=uz-au-bz,
\qquad
(a,b)=(\lfloor tz/u\rfloor-h+1,u-t),
```

```math
\Phi(a,b)=[tz]_u+u(h-1),
\qquad
s_+(\Phi(a,b))=2^{u+a-b-3}3^{b-1}.
```

All unaccented generator coordinates in the packet use this convention.

## 2. Imported RWZ Boundary

The packet imports the exhaustive current disposition in
[`RWZ-results-audit-02.md`](../root-word-zero-exclusion/RWZ-results-audit-02.md):

1. `RWZ-R1`--`RWZ-R28` remain proved at their displayed scopes;
2. `RWZ-R29a`--`RWZ-R29d` give mechanical state, edge, first-cap, and
   displayed-row entrance localization for a supplied decoded containment;
3. supplied decoded neutral deletions of generator ranks one through three
   are excluded on the displayed row; and
4. rank at least four, existence of a second canonical zero, existence of a
   neutral deletion, and the full-$D$ endpoint zero fiber remain open.

No all-rank containment exclusion, determinant-thin conclusion, or
canonical-zero antichain conclusion is imported.

## 3. Audited Source Identities

| Source | SHA-256 |
|---|---|
| [Packet 13.2](./ia-state-packet-13.2.md) | `6498ade4b2ba2aa7446454f1327c9905b9e19bcc9ed6f7c9187c139e8393b945` |
| [RWZ results](../root-word-zero-exclusion/root-word-zero-exclusion-results.md) | `f6c49ea3c1ccb94666934a813b6e1181bf21a17f79478415566cd93d97ccd03a` |
| [RWZ proof](../root-word-zero-exclusion/root-word-zero-exclusion-proof.md) | `33deb2e84c4dfa223c4f55dd374e5139f098064a4e1a47eb06053b6026194861` |
| [RWZ audit 02](../root-word-zero-exclusion/RWZ-results-audit-02.md) | `ac85e93884d04d2f3488e9a07fadb393830e4642b63594fb6d48c1e3d1d2b352` |
| [Canonical symbol glossary](../ia-canonical-symbol-glossary.md) | `0e1896886f5f830aae7a2f4ac237ea19543454ea3022c090ada1a8125733a988` |
| [Theory result index](../../theory-result-index.md) | `f58296aa6c451ae30af83cc362b9fa7b61292fad795ca444548728c7c95375a6` |
| [EIS results](../endpoint-image-tractability/endpoint-image-results.md) | `2bd9d5a527bb35cb53f46348af53664f1820f5fd8ce92c0722b5d3506c57aa2b` |
| [Coordinate regression test](../../../../tests/test_rwz_coordinates.py) | `4b7f61805587dc0a6aab88b7649070e7a27a27959e1c05995d63ac42df9b5e9e` |

These hashes identify the completed 2026-08-21 audit state. A later source
change requires a refreshed provenance record or successor packet.

## 4. Validation

Validation completed with:

- exhaustive canonical/reflected algebra on $17{,}864$ cells over $112$
  positive coprime rows;
- exhaustive temporal/Frobenius crosswalk checks on $56{,}595$ cells over
  $197$ positive coprime rows;
- $40$ focused RWZ tests passed, including every bound and exact certificate
  test plus the new coordinate regression test;
- `ruff` passed on the coordinate and bound verification files;
- math-format checks passed on every modified research document;
- the result/proof/index inventory contains exactly `RWZ-R1`--`RWZ-R29`,
  with `RWZ-R29` ending at subresult `RWZ-R29d`; and
- no current canonical artifact contains the mixed formula
  $\Phi(a,b)=au-bz$ or a reference to `RWZ-R29e`.

## 5. Strategy Boundary

Packet 13.2 corrects theorem state and handoff scope only. IA Direction 12
and local RWZ Direction 01 are unchanged; strategy reconciliation remains a
separate user-initiated operation.
