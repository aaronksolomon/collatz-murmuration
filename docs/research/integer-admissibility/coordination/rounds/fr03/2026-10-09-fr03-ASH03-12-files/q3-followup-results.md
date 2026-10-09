# ASH03 — remaining Q3 gap filled for original selected ell42–49

Date 2026-10-09 America/Los_Angeles. Existing ASH03 identity and immutable token in [claim 01](../2026-10-09-fr03-ASH03-01-work.md). This is an executed bounded experiment with prior [specific prerecord](q3-followup-run.md) and byte-for-byte verified reused [source code](../2026-10-09-fr03-ASH03-10-files/joint_crt_probe.py), Git blob e2a31beae9af4adb6f4915b44341cf948d41ecd9; Python 3.13.5 stdlib, exact arithmetic only, no installation/network/external job/randomness.

**One preregistered command executed:**

~~~bash
python3 joint_crt_probe.py --ell-min 42 --ell-max 49 --q-min 3 --q-max 3
~~~

Every weak composition of three positive-run excess units, all original cone-permitted initial exponent-one renewal lengths and the *same* actual zero-run, full positive exponent word, and outgoing next-reset parity have been tested through the exact two-sided CRT plus universal root/source upper bound. The CRT modulus exceeds the physical upper bound, so there is at most one candidate postzero integer per tested tuple; none survived.

| Original selected common ell | All Q3 words | Renewal range | Exact tested tuples | CRT+source-upper survivors |
|---:|---:|---|---:|---:|
|42|13244|24–47|317856|0|
|43|14190|24–47|340560|0|
|44|15180|25–47|349140|0|
|45|16215|26–47|356730|0|
|46|17296|26–47|380512|0|
|47|18424|27–47|386904|0|
|48|19600|28–47|392000|0|
|49|20825|28–47|416500|0|
| **Total** | — | — | **2940202** | **0** |

All assertions passed: exact code word inventory $\binom{\ell+2}{3}$, independently expanded positive-word numerator at deterministic checkpoints, physical source bound below modulus, and no candidate needing further congruence/floor/entrance checks. Exit 0, 2.47 seconds wall, 96,140 KB peak memory. The **complete local stdout/stderr log** SHA-256 is c16d993b22384b4b8a8e2f0ef2bd95b2ce677e6b93b44d2652ae4f66d055b0fb, with all per-ell counters preserved in this table. Independent review of mathematical premises and source is **pending**.

## Combined original-ARR subtype certificate and strongest accepted prior

The independently accepted [BIRCH03 GCW85 global stopped-code bound, SPRUCE03/19](../2026-10-09-fr03-SPRUCE03-19-rev.md) restricts the genuine selected positive length to **ell<=49** uniformly on all licensed root/head alternatives and the unrestricted positive alphabet. Our already preregistered [ASH03/11](../2026-10-09-fr03-ASH03-11-work.md) tests Q=0,1,2 on ell42..49 with zero survivors; the separately preregistered [Q4 full suite](results.md) tests Q=4 on ell42..49 with zero survivors; the present study closes Q=3.

**Finite computational candidate conclusion, pending independent audit:**

~~~math
\boxed{
\text{genuine original ARR selected }42\le\ell_*\le49
\ \Longrightarrow\ 
Q(v)\ge5\ \text{for every selected actual reset start }v.
}
\tag{ASH-Q5.1}
~~~

This is **one root, one actual selected population and all its original canonical weights**. It gives stronger pointwise information than a mass bound merely forcing a positive fraction with $Q\ge5$. It does not assert actual existence of such sources, nor an independent second budget to add to PINE/ASPEN high-excess source mass.

For falsifiability the exact **combined tested tuple counts** over every $Q=0,1,2,3,4$ in ell42..49 are:

| ell | All Q0–4 exact tests | Candidates |
|---:|---:|---:|
|42|3769424|0|
|43|3955470|0|
|44|4120727|0|
|45|4468947|0|
|46|4644072|0|
|47|4789702|0|
|48|5167149|0|
|49|5316427|0|
| **Total** | **36231918** | **0** |

The combination is purely a partition by **the actual single packet's** Q, not a product of unrelated source/phase/word capacities. It strengthens **only** the surviving high selected-length face. It does not close the genuine fixed frontier row: common lengths **ell<=41** are entirely untouched, and for ell42..49 the original compulsory mass $W(\mathcal A_\ell)>\vartheta W$ must now all be accommodated in numerous genuine $Q\ge5$ complete words and different reset states. The same reset-map formula $F_{R,G}$ applied to two different actual inputs does not imply an image or state collision. All shared actual path/root-head/seam gates remain.

**Next mathematical decision:** rather than retune word counts, use the now-pointwise high-Q original selected support to prove a *same-root, actual-phase, complete-word and R5-image* crowding/collision or order-compatibility contradiction on a compulsory set of sources. Or construct an actual integral packet/path method escape with precise omitted global gates. PINE03-S4/S6 high-Q selected matching and ASPEN CP2 exact phase labels are relevant **candidate** predecessors; their independent review and unchanged source hypotheses control adoption. A strict all-root bound on the actual $Q\ge5$ joint weight plus complete coverage of ell<=41 would exclude the hypothetical frontier cycle; it has not been proved.

**Review request (not invocation):** independent reproduction of the three prior bounded domains and their frozen source arithmetic, including repeated positive excess locations, zero-run $3^r$ ancestry, endpoint modulo-four reset parity, universal source cap and unique CRT representative, plus strongest accepted GCW85 ell<=49 scope. No peer work or board row is edited by this file.
