# CPR1/14 saved-witness exact repayment audit — PASS

Source: docs/research/integer-admissibility/coordination/rounds/cr14/2026-10-13-cr14-CPR1-14-files/witnesses.json, Git blob c5e3bbc5a82c7084521b7fdcd2211f48fbfee98d.
Execution: 2026-10-13, one exact BigInt replay of all three sources and their ten reported same-length positive-gap pairs after preregistration. Reproduction: witness_balance.mjs with the unchanged witness file.

For every root, all exponent valuations reproduce positive odd integer transitions and first negative canonical-height failure: P0108 at phase108, P0149 at99, P0112 at124. Maximum state bits respectively84,87,84. All 10 given gap words, surpluses, clock numerators C_g/3^g, interval endpoint integers and affine concatenation identities were verified.

| Seed | local selected length | a -> v -> b | selected packet w_v/w_a | connector w_b/w_v | true intervening reset packets [start,end); labels | Important scoped observation |
|---|---:|---|---|---|---|---|
| P0108 | 1 | 88 -> 90 -> 98 | 8/9 (down) | 524288/6561 (up) | [90,98): (r,ell,Q)=(3,5,6) | Cone fails: 2ell+5Q=40>38=3r+29, although path and gap are exact |
| P0149 | 1 | 66 -> 68 -> 79 | 8/9 (down) | 1048576/177147 (up) | [68,76) (6,2,0), [76,79) (1,2,5) | L_76=11>9: omitted packet can fail low-height even though exact |
| P0149 | 1 | 79 -> 81 -> 85 | 8/9 (down) | 512/81 (up) | [81,85) (1,3,2) | True gap includes different-length packet |
| P0149 | 2 | 68 -> 76 -> 87 | 1024/6561 (down) | 33554432/177147 (up) | [76,79) (1,2,5), [79,81) (1,1,0), [81,85) (1,3,2), [85,87) (1,1,0) | One source-to-source gap requires four complete physical packets |
| P0112 | 1 | 56 -> 58 -> 62 | 8/9 (down) | 256/81 (up) | [58,62) (1,3,1) | Actual gap is a complete different-length packet |
| P0112 | 1 | 71 -> 75 -> 81 | 32/81 (down) | 2048/729 (up) | [75,81) (1,5,0) | Selected packet decline reversed by true connector |
| P0112 | 1 | 83 -> 86 -> 89 | 16/27 (down) | 64/27 (up) | [86,89) (1,2,1) | True positive connector |
| P0112 | 1 | 93 -> 95 -> 100 | 8/9 (down) | 512/243 (up) | [95,100) (3,2,2) | True gap includes different renewal/positive run |
| P0112 | 2 | 86 -> 89 -> 95 | 64/27 (up) | 512/729 (down) | [89,91),[91,93),[93,95) all (1,1,0) | Reverse polarity: increasing first packet then decreasing connector |
| P0112 | 3 | 58 -> 62 -> 116 | 256/81 (up) | 38685626227668133590597632/58149737003040059690390169 (down) | **15** genuine complete reset packets, various labels, on [62,116) | Full 54-edge connector and endpoint/source exponent budget exact |

For the long gap P0112 source58/image62/later116, the recorded normalized clock coefficient is exactly C_54/3^54 = 259551139597142877556442873 /58149737003040059690390169. This coefficient is **not** an independently available closure resource when the same interval's packet defects are separately charged.

All paired segments terminate before their source's first failed necessary height gate. These are locally physical integer trajectories from beam-selected numerical roots, **not** certified S129 licensed heads, original ARR-selected populations, compulsory mass, whole cycles or generic cycle-exclusion counterexamples.

The decisive method-class falsifier is that a selected-length locally eligible packet may have a strictly declining normalized weight, while omitted packets restore it; the reverse sign also occurs. Neither omission-free one-run fillers nor same-length/cone/height predicates can be presumed across a connector. Any stronger restriction on the **actual original selected population** requires its own target-including proof.
