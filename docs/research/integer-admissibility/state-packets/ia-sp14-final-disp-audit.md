# IA State Packet 14 - Final Source Disposition Audit

Date: 2026-08-27

Status: superseded final source-disposition audit for the compact first SP14
draft; retained as construction provenance only; not a state packet, result
file, research direction, work queue, or external handoff.

Historical construction target:
[`ia-state-packet-14-draft-01.md`](./ia-state-packet-14-draft-01.md).

Predecessor audit:
[`ia-sp14-13.4-audit.md`](./ia-sp14-13.4-audit.md).

This audit covered the remaining Packet-14 intake for the compact first SP14
draft after the Packet-13.4 inherited-spine audit. It is not a
result-by-result reduction audit and does not govern the restarted live SP14
body, which now begins from a full Packet-13.4 copy before adding later
layers.

## Source Identity

| Source | SHA-256 | Lines | Words |
|---|---:|---:|---:|
| `ia-state-packet-14.md` after final-disposition repair and provenance-leak cleanup | `acd9165b3e094d30a834f52632561d986784dd71e78828f9b5810e8b4fc3a6e0` | 886 | 2833 |
| `ia-state-delta-13.4.md` | `bf7444806b44f9388617b04ffcd47a1f6a24be1f6079659238bc00b51f6b0290` | 942 | 2178 |
| `IA14.1-return-audit.md` | `8c2bb1efa1e271496fa4942edd2d7072e6796f4533c14e94e427cfc05819bd0e` | 306 | 1517 |
| `IA14.1-phase-graph-audit.md` | `9bfccbed917266932c0ee685d58f53a7bcdef1595aa766524ddcd6ec58012ef5` | 224 | 968 |
| `IA14.2-phase-alias-audit.md` | `3dd22fa66b86660c667da13c8756e49d46707b4f73e16fa73d3363e28c770286` | 106 | 679 |
| `IA14.2-boundary-jet-audit.md` | `57306db33e2a3308fefb9ad781842f9bd0ddcb7a6d62eb82c9072feb633d776d` | 107 | 583 |
| `IA14.2-completion-lattice-audit.md` | `66b3d309c7dbdea7627ed72d1becf099fddef8a12b6f4efa147b1366db5baeab` | 113 | 754 |

## Disposition Codes

| Code | Meaning |
|---|---|
| `R` | Retain as theorem content in the packet body. |
| `M` | Merge compactly into a broader SP14 statement. |
| `O` | Preserve as an explicit open interface. |
| `N` | Preserve as a negative guard or failed-route boundary. |
| `S` | Keep source/provenance only; do not duplicate in the packet body. |

## Final Source Disposition

| Source locus | Main content | Disposition | SP14 landing site |
|---|---|---|---|
| Post-13.4 delta §2.1, `EIS-R31` | signed legal Pascal span, rank, and free relative quotient | `R/M` | SP14 §4, `IA-SP14.16`--`IA-SP14.18`; rank is omitted from the packet body as nonessential detail. |
| Post-13.4 delta §2.2, `EIS-R32` | denominator-cleared raw carry obstruction | `R/O` | SP14 §4, `IA-SP14.19`--`IA-SP14.20`; positive rectification remains open in §11. |
| Post-13.4 delta §2.3, `EIS-R33` | canonical signed legal projection | `R/O` | SP14 §4, `IA-SP14.21`; nonnegative/legal incidence nonclaims retained. |
| Post-13.4 delta §2.4, `EIS-R34` | covariant rooted-ball kernel, arc overlap, target-average count, centered residuals | `R/O` | SP14 §5, `IA-SP14.22`--`IA-SP14.28`, and §11 rooted-ball open interface. |
| Post-13.4 delta §3.1, `XRS-R20` | integral one-seam defect factorization and trace intersection | `R/M` | SP14 §6, repaired in this audit as `IA-SP14.29a`--`IA-SP14.29b`. |
| Post-13.4 delta §3.2, `XRS-R21` | unbounded backward traces and false singleton-state models | `N/M` | SP14 §§6 and 12; retained as a bounded-state negative guard, not as packet-body witness enumeration. |
| Post-13.4 delta §3.3, `XRS-R22` | canonical physical-cut product, anchor recurrence, endpoint-count convolution | `R/M` | SP14 §6, `IA-SP14.30`; detailed product arrays stay in the delta/source file. |
| Post-13.4 delta §3.4, `XRS-R23` | target-state and displacement-field reconstruction | `R/N` | SP14 §6; retained as reconstructive, not a lossy obstruction. |
| Post-13.4 delta §3.5, `XRS-R24` | cut-correlation invariance, target-phase, phase-blind insufficiency | `R/N/O` | SP14 §6, repaired in this audit as `IA-SP14.30a`, plus §§11--12. |
| Post-13.4 delta §4.1, `BHC-R1`--`R4` | affine-Borel categorification, coefficient firewall, positive carry object | `R/O` | SP14 §10; standard object exists but does not exclude zero fiber. |
| Post-13.4 delta §4.2, `BHC-R5`--`R10` | quiver equivalence, legal closures, Hall-legal interior | `R/O` | SP14 §10; boundary blocks and cyclic gluing remain open. |
| Post-13.4 delta §4.3, `BHC-R11` | denominator-cleared phase lift and split rerooting | `R/M` | SP14 §10, `IA-SP14.53` context; detailed categorical presentation remains source-level. |
| Post-13.4 delta §4.4, `BHC-R12`--`R13` | rank reconstruction and multiplicity-symmetry firewall | `R/N/O` | SP14 §10, `IA-SP14.53`--`IA-SP14.54`; retained as reconstructive and nonobstructive. |
| IA14.1 return audit §4, `RWZ-R31`, `XRS-R25` | mechanical edit-span dispersion, localized-edit bounds, canonical-cut consequence | `R/M/N` | SP14 §7, `IA-SP14.31`--`IA-SP14.36`; multi-band extrapolation blocked in §12. |
| IA14.1 return audit §5, `SZA-R23` | canonical-cube endpoint phase, edgewise zero isolation, coverage boundaries | `R/M/N` | SP14 §8, `IA-SP14.40`--`IA-SP14.42`; no method-hardness extrapolation beyond exact coverage. |
| IA14.1 phase-graph audit, `RWZ-R32`--`R33`, `XRS-R26` | mechanical factor graph, path classification, partial transversal, displayed-row spectrum | `R/M/O` | SP14 §7, `IA-SP14.37`--`IA-SP14.39`; legal complete cover is open, not contradictory. |
| IA14.2 phase-alias audit, `XRS-R27`--`R28` | support-enriched phase carrier, fixed-support connectivity, rigid aliases, complete-cover counterfamilies | `R/M/O/N` | SP14 §8, `IA-SP14.43`--`IA-SP14.45`, §§11--12 carrier fork. |
| IA14.2 boundary-jet audit, `XRS-R29`--`R30` | distinguished-zero factorization fork, boundary jet, CRT state, terminal-overflow family | `R/M/O` | SP14 §§8--9, `IA-SP14.44`--`IA-SP14.49`, and §11. |
| IA14.2 completion-lattice audit, `XRS-R31`--`R32` | completion lattice, unit edges, connected-unit factorization criterion, saturated decoder, envelope, no-same-carrier descent | `R/M/O/N` | SP14 §9, `IA-SP14.50`--`IA-SP14.52`, and §§11--12. |

## Accuracy And Inclusion Verdict

The later-source theorem families are represented in the SP14 draft at the
right abstraction level. The body intentionally states compact mathematics
rather than result-code references; result codes, hashes, and intake ceilings
remain in the scope map, provenance, and this audit.

One omission was found and repaired during this audit: SP14 §6 was too terse
on the physical-cut layer. It now retains the one-seam defect factorization,
trace-intersection criterion, and distinguished-target cut-correlation
equivalence.

This pass is superseded for live Packet-14 reduction. The next required
operation is a result-by-result audit over the rebuilt packet after additive
insertion, with reductions made only when a theorem-state reason is explicit.

## Relevance Boundary

- Keep theorem statements, exact nonclaims, and method firewalls.
- Keep open interfaces without importing route priority or work order.
- Keep finite/census material only when it is theorem-level or needed as a
  false-implication witness.
- Keep routine probe data, strategic commentary, and theory-return
  recommendations out of Packet 14.
- Do not let standard affine-Borel/Hall, complete phase cover, boundary
  completion, or rooted-ball averages be described as zero exclusions.
