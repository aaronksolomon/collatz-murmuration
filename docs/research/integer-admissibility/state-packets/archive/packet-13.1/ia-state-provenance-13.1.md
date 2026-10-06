# IA State Packet 13.1 — Corrective Provenance Record

Date: 2026-08-20

Status: withdrawn provenance record paired with the inaccurate
[`ia-state-packet-13.1.md`](./ia-state-packet-13.1.md); retained to document
the superseded audit

Pre-withdrawal audited draft SHA-256:
`5bb6af8b0e7b7a1ff78d05dd719ff8ef7720c34d6e5d25b67bb371297a0ca4eb`.

The withdrawal marker subsequently added to the paired packet changes its
current file hash; the value above identifies the draft that was audited on
2026-08-20.

## 1. Revision Boundary

Packet 13.1 is a minor corrective successor to Packet 13. It preserves the
Packet-13 architecture and imports the verified theorem return supplied
against Packet 13 and IA Direction 12. The predecessor packet is retained
unchanged at SHA-256
`f7fc5c41bf9ff5d16f5a69d487bc1ecf12c474d039beeb49dfcdc03cf3e94e3a`.

The received return is preserved byte-exactly at
[`RWZ-SP13-return-20260820.txt`](../root-word-zero-exclusion/snapshots/RWZ-SP13-return-20260820.txt),
SHA-256
`5000d47d9d2d7d8fe75658a4d131dc712be511f64e7ae978fcf06765aa58dff5`.
Its completed claim audit is
[`RWZ-SP13-return-audit.md`](../root-word-zero-exclusion/RWZ-SP13-return-audit.md).

## 2. Confirmed Packet-13 Defect

Packet 13 §5.2 introduced the cap generators as $(a_i,b_i)$ without locally
stating their coordinate map. The canonical source `RWZ-R6` explicitly types
them as Frobenius coordinates and later writes
$c_i=\Phi(a_i,b_i)=a_i u-b_i z$. Packet 13 was therefore source-consistent
but not self-contained at that point.

Packet 13.1 repairs the omission by including the coordinate identity in
§5.2. No symbol renaming or glossary change is needed.

## 3. Imported Delta

The corrective packet imports:

1. `RWZ-R29a`--`RWZ-R29c`: the mechanical state envelope, rank-free edge
   localization, and exact first-cap bound;
2. `RWZ-R29d`: the directed-interval displayed-row entrance certificate;
3. `RWZ-R29e`: unconditional all-rank decoded-containment exclusion on the
   displayed row and the determinant-thin necessary condition;
4. the displayed-row canonical-zero antichain corollary; and
5. `EIS-R16`: exact one-step singular obstruction and strict fixed-$M$
   two-step hypocoercivity.

The prior $k\ge4$ theorem and rank-four wrap-chain analysis remain true and
are retained as structural background, but they no longer define the live
displayed-row decoded-containment frontier.

## 4. Source Identities

| Source | SHA-256 at Packet-13.1 audit |
|---|---|
| [Packet 13](./ia-state-packet-13.md) | `f7fc5c41bf9ff5d16f5a69d487bc1ecf12c474d039beeb49dfcdc03cf3e94e3a` |
| [RWZ results](../root-word-zero-exclusion/root-word-zero-exclusion-results.md) | `061f12a6209a0b5d4e9390c5c439ba369fd54e0139eecc880ec8cb38a81e781b` |
| [EIS results](../endpoint-image-tractability/endpoint-image-results.md) | `56176f3d94fba75f4961dac299846339e5ec1e1c41bf2cac1468888dedd61aab` |
| [Canonical symbol glossary](../ia-canonical-symbol-glossary.md) | `356f841a2f7be4f9d19a25075347b703a0d3750bb6a76199ee112284978c2ef5` |
| [Theory result index](../../theory-result-index.md) | `a0eab6e7ef3ae1fb5121f113400fe179048f458f7e509822ab861a3aa2ab42a4` |

These hashes identify the source state at completed draft validation. If a
source changes before packet freeze, this table and the packet audit must be
refreshed.

## 5. Strategy Boundary

The theory return recommends demoting decoded containment in the
full-determinant program and prioritizing direct avoidance, maximum
multiplicity, and anchored compression. Packet 13.1 records the proved
mathematical boundary without adopting a new research program. IA Direction
12, its priorities, and its debts are intentionally unchanged; their update
requires a separate explicit strategy reconciliation.

## 6. Validation

The displayed-row constants are certified using outward-rounded MPFR
intervals in `tools/verify_rwz_bounds.py` and the focused test
`tests/test_verify_rwz_bounds.py`. Documentation validation checks packet
self-containment, result-code/index synchronization, source hashes, math
formatting, and the absence of stale live rank-four claims.

Validation completed 2026-08-20:

- `uv run ruff check tools/verify_rwz_bounds.py tests/test_verify_rwz_bounds.py`:
  passed;
- `uv run pytest tests/test_verify_rwz_bounds.py -v`: $7$ passed;
- `tools/repair_math.py --check` on every modified research Markdown file:
  passed; and
- byte comparison of the received attachment and preserved snapshot: exact.

## 7. 2026-08-21 Withdrawal

The asserted coordinate repair was itself incorrect. The positive-mass and
Pascal sources use the reverse-product Frobenius coordinate
$\Phi(a,b)=uz-au-bz$. Packet 13.1 retained the corresponding weight
$2^{u+a-b-3}3^{b-1}$ but replaced the cell by the reflected expression
$au-bz$ without transforming the exponent. This invalidates its import of
`RWZ-R29e`, the displayed-row all-rank exclusion, the determinant-thin
necessity, and the canonical-zero antichain corollary. Packet 13.1 is
withdrawn rather than silently rewritten. A future state handoff requires a
corrected successor packet.
