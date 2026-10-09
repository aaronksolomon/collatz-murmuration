# SPRUCE03/13 — exact frontier-scale TS47 probe outcomes

- Date 2026-10-09 America/Los_Angeles. Identity SPRUCE03, original verified claim retained.
- Pre-run scope and command: [run.md](run.md); committed source: [probe.py](probe.py), Git blob \`a30582bb64fd21ecb5dcd4a66592015a005cb3c5\`; local check \`git hash-object probe.py\` matched exactly. This run used the committed source bytes.
- Python 3, 95-digit standard-library Decimal; exact integer CRT, mechanical phase, reset-map and valuation operations; one process and no installations or external calls.
- Actual executed command: \`python3 /mnt/data/spruce_ts47_probe.py > /mnt/data/spruce_ts47_result.json\` (published source placed in the runtime work directory; no change of code). It wrote 17,942 bytes of structured JSON locally.
- Domain: fixed true frontier \((n,u,z)\); two **uncertified** trial roots \(2^{71}+5=2361183241434822606853\), \(2^{74}+1=18889465931478580854785\); two original-selected-*compatible* tuple labels \((r,Q,C,h)=(44,7,63,8),(47,8,65,6)\); two widest C-compatible source-oriented 55-cells per tuple; suffix length 47, with 0–3 excess units in last 47 letters.
- **Important omission:** scalar roots are not S129-head-certified and sampled tuples/cells are not proved occupied by the original genuine ARR selection. These are necessary-relation probes, not a search for actual cycles or an empirical measure of selected mass.

## 1. Reproducible gate totals

| Last-47 excess j | Cases | Integer endpoints inside same-cell envelope | Exact endpoint PI and mechanical label | R5 preimage with exact source renewal | Source PI/full path |
|---:|---:|---:|---:|---:|---:|
| 0 | 8 | 0 | 0 | 0 | 0 |
| 1 | 376 | 0 | 0 | 0 | 0 |
| 2 | 9,024 | 19 | 4 | 0 | 0 |
| 3 | 147,392 | 329 | 62 | 0 | 0 |
| **Total** | **156,800** | **348** | **66** | **0** | **0** |

These are *suffix-case counts*, not necessarily distinct endpoint integers or probabilities. The modular endpoint uniqueness within each one cell/tuple/suffix held for every case, as independently proved in TS47-A. No denominator from the observed attrition is transported into a genuine selected-weight bound.

## 2. All eight root/type/cell panels

The two source cells of each label are shown as ordinary integer q intervals. “Env/PI” records the number of passing cases among the **18,424 j=3 suffixes** per panel; j=2 cases are separately aggregated above.

| Scalar root | r,Q,C,h | Source q cell | j=3 envelope | j=3 exact endpoint PI | j=3 source R5 |
|---|---|---|---:|---:|---:|
| \(2^{71}+5\) | 44,7,63,8 | [59767970483,62456644959) | 13 | 3 | 0 |
| \(2^{71}+5\) | 44,7,63,8 | [62456644959,65145319435) | 12 | 1 | 0 |
| \(2^{71}+5\) | 47,8,65,6 | [93477813192,96166487668) | 6 | 2 | 0 |
| \(2^{71}+5\) | 47,8,65,6 | [96166487668,98855162144) | 2 | 0 | 0 |
| \(2^{74}+1\) | 44,7,63,8 | [59767970483,62456644959) | 98 | 19 | 0 |
| \(2^{74}+1\) | 44,7,63,8 | [62456644959,65145319435) | 93 | 17 | 0 |
| \(2^{74}+1\) | 47,8,65,6 | [93477813192,96166487668) | 52 | 8 | 0 |
| \(2^{74}+1\) | 47,8,65,6 | [96166487668,98855162144) | 53 | 12 | 0 |

The j=2 endpoint-envelope counts by panel in this order were 1,0,0,1,5,3,5,4 and endpoint PI counts 0,0,0,1,1,0,2,0. All failed the R5-plus-renewal gate. All j=0,1 panels were empty before PI.

## 3. Smallest explicit surviving endpoint and first integral attachment failure

The first recorded j=3 endpoint accepted by exact endpoint PI in the first panel has

\[
Y=4869429510479148216019,\quad
p=127009751990,\quad q_p=6084619270.
\]

Its source label is r=44, ell=63, Q=7, so R=107, total exponent E=177. The **actual** necessary reset source condition is
\[
X+1=2^{45}b,\quad b\text{ odd},\qquad
(Y-1)2^{132}<3^{107}b\le(Y+1)2^{132}.
\]
Exact integer division gives
\[
b_{\min}=23521404796,\qquad
b_{\max}=23521404795.
\]
There is **no integer b** in this interval, even before the oddness, source PI, full positive word or global ARR ancestry tests. This is a concrete first failed **same-input integer reset-map** attachment, not a failure manufactured by an independently reassigned source.

It is also a worked counterexample to the implication “proper suffix + genuine endpoint fine phase + matching mechanical selected label **implies** an actual reset source”; the antecedent is realized by this constructed integer endpoint, the consequence fails by exact rational arithmetic. The counterexample is a relaxed selected-*compatible* packet only, not a genuine selected reset of a cycle.

## 4. Scientific disposition

The 66 endpoint-phase aliases make the initial 47-suffix projection **nonvacuous** on these trial fibers. None of them survives imposing the source's true renewal and the realized R5 map. This gives a concrete reason to keep the **joint** source/endpoint condition instead of treating endpoint suffix pinning as physical block realization.

No claim is made about frequency, randomness or likely genuine cycles. The genuine hard survivor could occupy different 55-cells, actual licensed S129 roots/heads, other \(r,Q,h,C\) labels, later suffix excess \(j\ge4\), or the \(\ell_*\le62\) branch. To obtain a theorem, one would need a **uniform target-including capacity or incompatibility** for the same-integer R5-preimage intersection over those complements, not an extrapolation from these 156,800 tested suffix cases.

**Next discriminator:** symbolically analyze the narrow R5 preimage
\((Y-1)2^{E-r-1}<3^{r+\ell}b\le(Y+1)2^{E-r-1}\)
under \(b\) odd and the actual root/phase/cell constraints, across the compulsory TS47 \(J_{\rm late}\ge3\) population. If this intersection accommodates some actual candidate, validate its **complete** positive exponent word before claiming escape. If it rejects for an entire original selected carrier, identify exact branch and root/head coverage. A pointwise nonfiring or empty sample does neither.
