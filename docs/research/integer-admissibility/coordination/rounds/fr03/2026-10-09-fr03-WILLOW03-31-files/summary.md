# WILLOW03/31 — independently reproduced MAPLE ND1 arithmetic

Prerecorded in [run.md](run.md) before one completed Python 3.13.5 standard-library pass. Independently coded iterative Euclidean floor sum in [nd_independent.py](nd_independent.py), no source copied from MAPLE's implementation. Exactly **50** enlarged-domain count evaluations and **80** direct small-modulus controls. All assertions passed, exit 0; no installation, external/paid service or orbit simulation.

Executed local source SHA256:
\`0850f5a5d934058b0b82a895c762811aa33350683b86913b4325b48971991ba0\`.
Exact complete stdout SHA256:
\`3627c4f03fc7a49122db4d98f7e89e62fc317fdaefef95881f691fc4d5cdd403\`.
The stdout is also preserved as a local file; the complete 50 values and weighted sums are reproduced below.

| Original conditional ell | source r | image lower r0 | h=0,1,2,3,4 | h=5,6,7,8,9 | sum C(h)/2^h |
|---:|---:|---:|---|---|---:|
| 47 | 47 | 29 | 0,1,3,3,7 | 16,33,64,128,257 | 2345/512 |
| 48 | 46 | 29 | 2,3,4,9,18 | 35,65,129,258,511 | 6079/512 |
| 49 | 45 | 30 | 2,3,5,9,16 | 32,64,128,257,512 | 3041/256 |
| 50 | 44 | 31 | 2,4,6,10,17 | 33,64,127,256,512 | 1643/128 |
| 51 | 43 | 31 | 4,8,12,20,36 | 67,129,258,513,1028 | 6627/256 |

All five source-weight ceilings are strictly below 26, exactly as in MAPLE03/08 ND1. They count only **possible enlarged-range integer reset inputs satisfying both source and image valuations**, not realized original ARR-selected sources.

**Crucial strongest-prior absorption:** The independently reviewed PC75 necessary ceiling \(\ell_*\le44\) means none of these five lengths can be the original genuine ARR-selected common length. Thus the 26-unit removal is a valid conditional calculation but **does not eliminate any bad source from the currently live original selected set**. ELM SX3's same-height/same-55-cell image-return classification already says any such high-Q4 selected source→selected image collision requires \(R=94,\ r=94-\ell_*,\ell_*\ge47\), so on all currently live \(\ell_*\le44\), the selected collision set B is *empty*. This does not invalidate the 33/57 necessary matched-node configurations, but those now follow from the previously reviewed generic ELM SX3 / PINE S4–S6 branches without an ND1 pruning charge.

See independent mathematical review [WILLOW03/31](../2026-10-09-fr03-WILLOW03-31-rev.md). No fixed-row Collatz-cycle exclusion, nonempty synthetic control or probability estimate is claimed.
