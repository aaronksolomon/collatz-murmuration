# ASH03/12 bounded Q4 joint-CRT results — archived exact output summary

Executed 2026-10-09, America/Los_Angeles, Python 3.13.5 standard library, no installation/network/external job. Six specified commands executed **after** [the prerecord](run.md) and [the published exact source](jcrt4_probe.py); the local source Git blob was independently checked identical to remote ffda4eac02fe57db2d604f5d4a065b34af236fed.

**Evidence status:** author-run exhaustive necessary-subtype certificate, independent semantic/code review pending. It does not independently prove full cycle exclusion. One true original selected complete reset block with Q=4 on the stated row and chosen common length must satisfy PINE/SJC1's simultaneous 3-adic zero-run and 2-adic actual next-reset congruences on the **same postzero integer**, plus the all-root genuine source upper bound. This script enumerates every ordered Q4 excess composition (including repeated positions) and every original cone-permitted $r$, then tests the unique CRT representative against that physical upper bound. **No** necessary candidate survived.

| Selected ell | Q=4 ordered words | Renewals | Exact tests | CRT+physical-upper bound |
|---:|---:|---:|---:|---:|
|42|148995|23|3426885|0|
|43|163185|22|3590070|0|
|44|178365|21|3745665|0|
|45|194580|21|4086180|0|
|46|211876|20|4237520|0|
|47|230300|19|4375700|0|
|48|249900|19|4748100|0|
|49|270725|18|4873050|0|
|50|292825|17|4978025|0|
|51|316251|17|5376267|0|
|52|341055|16|5456880|0|
|53|367290|15|5509350|0|
|54|395010|15|5925150|0|
|55|424270|14|5939780|0|
|56|455126|13|5916638|0|
|57|487635|13|6339255|0|
|58|521855|12|6262260|0|
| **Total** | — | — | **84786775** | **0** |

Per-batch counts, exact SHA-256 of full local stdout/stderr logs, measured wall seconds, measured max resident KB and successful exit codes:

| Range | Tuple count | SHA-256 of output log | Wall seconds | Peak KB |
|---|---:|---|---:|---:|
|42–44|10762620|a4a783c23b0ccfe98203d65242f15fd2ab8c67a845366eb435e49e8414f2745f|5.01|96024|
|45–47|12699400|e819007529f862e4da0c3ed72e8c6f16e31a8e8947bb51707445bd6b1737cc94|5.68|96024|
|48–50|14599175|5f16b78c4a729c7a19856410ddf013353e53b5f0da72b04e07c14d784d46df4b|6.91|96008|
|51–53|16342497|55d794b1b0490ad80003ccf585954eba141b558d53200ecd57fbf4ba238efc3a|8.17|96020|
|54–56|17781568|c8e344ef000184c492942c3edb69f5db618d1f8b21b965b62f0bb41907e7c12b|9.16|96028|
|57–58|12601515|89e719f19d1d5a8049029c0640ed1183c4456dac3d808c75c099769c1873e3b6|6.88|96016|

All automated assertions passed: exactly $\binom{\ell+3}{4}$ weak compositions per length, counts equal words times permitted renewals, sparse numerator independently checked against full recurrence at first/final and every 4096th composition, positive unique-CRT modulus greater than source upper bound. Each batch reported zero CRT candidates, zero following floor-gated candidates, and zero necessary next-positive-run entrance candidates; no example was omitted or falsely promoted. This is deterministic exhaustive finite-domain evidence, not a probabilistic sample.

## Independent prior comparison and next handoff

A newer independently accepted [BIRCH global H85 stopped-code result, reviewed by SPRUCE03/19](../2026-10-09-fr03-SPRUCE03-19-rev.md) restricts genuine original selected common lengths to $\ell\le49$ (subject to its exact published hypotheses). Thus this Q4 finite certificate's *live genuine-target domain after that stronger prior* is **42≤ell≤49**; computed 50..58 zeros are not another independent restriction on the already-excluded length faces.

[ASH03/11](../2026-10-09-fr03-ASH03-11-work.md) has finite candidates for Q<=2 on 40..51 and Q=3 on 52..58. Hence for **42..49** the exact next untested subtype is **Q=3**: without that test do *not* claim all Q<=4 are absent or full Q>=5 selected mass. A new prerecord for 42..49 Q=3, followed by semantic/code review, is the next bounded connector. Even if all these low-Q subtypes reject, Q>=5 and the entire selected ell<=41 branch, root/head/actual path and cyclic seam remain unexcluded.

The meaningful closing implication would need an exact original same-root selected high-Q mass or common-reset-path contradiction across **every** surviving common-length/root/head branch; a map-formula collision or source count alone is insufficient. No observed CRT survivor is a real cycle, and this run does not prove method-class impossibility.

**Review requested** (no worker invocation): noncoauthor audit of CRT lemma, all-root source bound, full ordered Q4 enumeration, exact script/logs and strongest R6/GCW85 prior. Outcome is presently **pending independent audit**.
