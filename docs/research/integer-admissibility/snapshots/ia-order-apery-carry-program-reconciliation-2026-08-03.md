# IA Order-Apéry Carry Program Reconciliation

Date: 2026-08-03

Status: accepted Direction 07 strategy snapshot; theorem status remains
governed by the named results files

## Previous Program Position

Direction 06 organized positive closure as a coprime pair—higher-rung
comparability plus ground-rung exclusion—followed by noncoprime no-new-level
and seam/ground rigidity.

That position was correct at its 2026-08-02 boundary. The subsequent
`SDP-R18j`--`SDP-R18l` and `SDN-R7c`--`SDN-R7i` results materially changed
the available synthesis:

- both gcd branches now have the same atom reformulation and two-sided rung
  carry corridor;
- the cycle-facing coprime and exact noncoprime no-wrap branches are closed
  above rung one;
- arbitrary-seam noncoprime oscillation is proved at the cyclic loss level;
- ground and sparse two-bottom sheet survivors are sharply localized; and
- pure seam-only neutrality is excluded.

## Received Synthesis And Audit

The received 2026-08-03 GPT return proposed a single weighted-Ferrers
full-$D$ problem, an order-Apéry atom, a first-crossing corner lemma, and two
master statements: extremal rigidity and monotone carry completion.

The byte-exact source and SHA-256 are preserved in the new
[`order-apery-carry snapshots`](../order-apery-carry/snapshots/). The
[`proof audit`](../order-apery-carry/order-apery-unification-proof-audit-2026-08-03.md)
records the dispositions.

The audit accepted the architecture with six material repairs:

1. the common normalized model is restricted to the proved strip
   $0<z=n-u<u$, $D>1$;
2. the common full-row interior is not the smaller reduced-row triangle;
3. no-wrap uses the least bottom-cell weight;
4. the first-crossing overshoot allows an exact zero-overshoot hit;
5. the sheet-prefix identity is binary-only, while the all-row two-sided rung
   corridor is governed by `SDN-R7f`; and
6. the low-mass periodicity target applies only to decoded noncoprime
   full-zero profiles.

A final scope review also separated OAC-R5's general positive-poset mass
bound from its OAC-specific token and integrality consequences, and made
OAC-R6's proper-power period reduction explicit.

ER and MCC remain open. Their conjunction is proved sufficient for positive
closure in `OAC-R6`.

## Accepted Program Reset

The primary division is no longer coprime versus noncoprime. It is:

```math
\text{no-wrap extremal rigidity}
\qquad+\qquad
\text{exposed monotone carry completion}.
```

Noncoprimality contributes period/stabilizer reduction, genuinely new
cofactor decoding, transverse loss, and seam carries inside those common
branches. It is not erased and is not replaced by independent CRT conditions.

The new active workspace is
[`order-apery-carry/`](../order-apery-carry/). SDP and SDN remain intact as
the source theorem libraries. No empirical result was promoted and no probe
was run for this algebraic reconciliation.

## Active Direction

[`ia-directions-07.md`](../directions/ia-directions-07.md) is the active
strategy epoch. Direction 06 remains frozen provenance. Its former D1/D2
pair is absorbed into ER/MCC; its sheet debts become typed connectors inside
those two interfaces. The separate all-rank negative-determinant debt is
unchanged.

State Packet 09 remains the pre-ladder task-neutral handoff and is not
retroactively edited.
