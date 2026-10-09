# OAK03/07 — exact-rational PH85 probe outcomes

Date: 2026-10-09, America/Los_Angeles. **Bounded run completed after [prerecord](run.md) and [script](probe.py) publication.** Environment: Python 3.13.5, stdlib only, command `python3 /mnt/data/oak03_07_probe.py` on byte-identical local source. Source SHA-256: `3bc59032eeb6c166338866de2f248197463c523e26c902377c9149cb5c35f52f`. Finite exact sums using `fractions.Fraction`; decimals below are **display only** and not used in strict tests. No candidate-cycle enumeration or external job.

Threshold (exact): `145893750/17` = 8,581,985.2941176...
Peer regressions reproduced **exactly**: old(49) `190107935/16`; old(50) `1073201355/128`. `PEER_REGRESSIONS_PASS`.

| ell | Old height-only upper | New mechanical phase-height upper | New < compulsory mass? |
|---:|---:|---:|:---:|
| 36 | 454314735.563 | 352141283.952 | no |
| 37 | 356875765.430 | 273454605.671 | no |
| 38 | 273928150.711 | 211428598.285 | no |
| 39 | 212860135.734 | 162806016.103 | no |
| 40 | 160463270.133 | 124693930.881 | no |
| 41 | 122435510.617 | 95122790.591 | no |
| 42 | 96103720.227 | 72095604.675 | no |
| 43 | 72318674.273 | 54373271.258 | no |
| 44 | 55834179.633 | 40786259.422 | no |
| 45 | 40834636.297 | 30434531.946 | no |
| 46 | 30546857.336 | 22587333.475 | no |
| 47 | 21465633.281 | 16593845.687 | no |
| 48 | 15508286.391 | 12135549.966 | no |
| 49 | 11881745.938 | 8811353.519 | no |
| 50 | 8384385.586 | 6393866.486 | **yes** |
| 51 | 6200846.383 | 4590456.782 | yes |
| 52 | 4188886.680 | 3266230.071 | yes |
| 53 | 2965225.797 | 2300220.655 | yes |
| 54 | 2289843.422 | 1604149.011 | yes |
| 55 | 1558496.641 | 1133440.643 | yes |
| 56 | 1121515.141 | 779285.688 | yes |
| 57 | 715279.922 | 535706.230 | yes |
| 58 | 482508.164 | 357662.137 | yes |
| 59 | 368296.320 | 236672.298 | yes |
| 60 | 238574.055 | 163688.635 | yes |
| 61 | 162812.227 | 105687.867 | yes |
| 62 | 96652.094 | 69893.700 | yes |
| 63 | 60499.953 | 42952.310 | yes |

Exact **first firing** value at ell=50:
[
B^{\rm PH}_{50}=32158572244633434137/5029597085696,
quad
145893750/17-B^{\rm PH}_{50}
=187091051662492419671/85503150456832>0.
]

Exact **last nonfiring** value at ell=49:
[
B^{\rm PH}_{49}=310222905860619348559/35207179599872,
quad
B^{\rm PH}_{49}-145893750/17
=137281940881703325503/598522053197824>0.
]

Strongest individual ell49 envelope terms (all are aggregate **upper capacities, not actual selected populations**):
`(r,Q,N,h_-,f)` begins with (47,10,2153308,3,672168619/4297751416), (47,8,511822,1,same f), (47,9,1009242,2,same f), (46,9,1388293,3,78588691815/137528045312), (47,11,3505386,4,same f), (46,10,2532359,4,same f). Remaining terms/counters are regenerated deterministically by published probe.

**Scientific disposition:** The new phase-height correlation is a **strict per-source mathematical improvement** in all `ell+Q > floor((r+ell)z/u)` strata. Assuming independent semantic validity of the BIRCH global H85 stopped-code source count, it supplies a shorter numeric certificate for lengths 50–63; it **does not yet** improve the length range from the BIRCH candidate, because the ell49 rational bound still exceeds compulsory mass by about 229,368.2. No true survivor or method-class escape is inferred from nonfiring; the actual integer source/phase/full word/R5 reset/image/ancestry compatibility remains untested.

**Next discriminators:** (i) replace coarse chord (2^{-(1-f)}\le(1+f)/2) with *provably rational* finer piecewise upper chords to test whether ell49 can be strictly rejected, prerecording the new bounded run before execution; (ii) independently audit absolute H85 residue and stopped-code semantics; (iii) if no universal upper contradiction, attach the unique actual source residue to its **same** fine phase/reset image and original ARR root/head.
