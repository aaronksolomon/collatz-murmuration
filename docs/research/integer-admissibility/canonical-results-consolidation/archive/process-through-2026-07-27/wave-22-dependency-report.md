# IA Canonical Results Consolidation — Wave 22 Dependency Report

Date: 2026-07-24

Status: eight-label first-loss and reciprocal-contact audit complete;
canonical families remain unnumbered

Wave 22 covers WU-R13--WU-R20 and completes the Wall Unification result file.

## Dependency Closure

```mermaid
flowchart TD
    C17[CRF-R17 first-loss cylinder] --> R13[WU-R13 address localization]
    F8[CRF-F8 quarter-cap root] --> R13
    R13 --> R14[WU-R14 unique completion]
    F8 --> R14
    R11[WU-R11 overflow loss] --> R15[WU-R15 ascent weighting]
    R13 --> R16[WU-R16 Hensel window]
    C17 --> R17[WU-R17 binary-to-ternary transport]
    F8 --> R17
    A[Affine prefix identity] --> R18[WU-R18 partial closure]
    F8 --> R19[WU-R19 phasewise carry zero]
    F8 --> R20[WU-R20 reciprocal contact]
    C24[CRF-R24 cylinder composition] --> R20
```

## Reciprocal Minimality And Family Affinity

WU-R13--WU-R14 are complete corollaries in
`family:first-loss-cylinder-localization`: CRF-R17 and CRF-F8 already pin the
late-depth address and suffix entrance, so binary-cylinder uniqueness gives
the deterministic completion without another independent code.

WU-R16--WU-R17 remain independent members of that family. WU-R16 introduces
the exact Hensel continuation quotient, endpoint valuation, and first-loss
phase window. WU-R17 retains the finite binary-to-ternary progression and,
critically, the explicit six-condition boundary preventing an unsupported
identification with SP-R13.

WU-R15 forms `family:ascent-weighted-overflow` and strengthens WU-R11 using
the exact mechanical ascent distribution. WU-R18 forms
`family:partial-closure-budget`, retaining its exact cross comparison,
mechanical residue bounds, and reciprocal budget additivity. WU-R19 forms
`family:global-carry-free-cycle-reduction`; its phasewise theorem removes
all positive lifts and signed carry cancellation while explicitly leaving
the nonzero bridge problem open.

WU-R20 is a complete CRF-F8 cylinder corollary in
`family:reciprocal-cylinder-contact`. It records the useful factor interface
but requires no independent code.

Five of the eight reviewed statements require independent canonical
coverage: WU-R15--WU-R19. No new canonical number is reserved.

## Exact Boundary

- WU-R13--WU-R14 do not bound the mechanical address stabilization length or
  prove failure of the unique completion.
- WU-R15 supplies no row-uniform high-floor premise.
- WU-R16 localizes the first loss but does not prove $C_B=o(n)$.
- WU-R17 is not identified with SP-R13's selector progression.
- WU-R18 does not solve legal suffix numerator-language membership.
- WU-R19 leaves the bridge, Green, cylinder, and Knight constraints intact.
- WU-R20 proves reciprocal contact, not its impossibility.
