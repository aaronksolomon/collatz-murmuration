# FIR03 Run D — a joint source-height/complete-word closure of the selected length-58 face

**FIR03, 2026-10-09.** Mathematical object **FIR03-F58-r1**: *analytic conditional exclusion of original selected common length* \(\ell_*=58\), conditioned on the new bounded **Q=3 and Q=4 source-core certificates** (FIR03 Run B/C) passing independent review. Parent SJC1 Q≤2 and GC85 global absolute stopped-code transfer have prior independent audits. **Not a whole-row exclusion, accepted canonical result or genuine cycle construction.**

**Preregistered first:** [run.md](run.md), Run D, commit cfdfa5c0887584df6237d7855af6788d9c3c31ea. **Published code before run:** [q58_height.py](q58_height.py), commit 4fec4f68438f359c1d444b0d8557686927aee100, Git blob **114f3602c7b46972bc7a4dd6b3809e6d2b541553**; the local executed file matched the exact same blob. Command: python3 /mnt/data/fir03_05_height.py; exit 0, 19-row JSON preserved at /mnt/data/fir03_05_height_output.json. Exact Python stdlib arithmetic only, no new roots, cycles, trajectories, external jobs or installations.

## F58-A — original selected high excess forces a positive source height

Assume for contradiction that one hypothetical genuine frontier cycle with a licensed canonical root/head has an original compulsory ARR10/ARR11 selected common following positive-run length \(\ell_*=58\).

- Accepted FR02 R6 supplies for **each actual selected reset start** \(v\): \(0\le h=L_v\le9\), \(1\le r\le47\), \(Q\ge0\), \(2\ell_*+5Q\le3r+29\). Its actual positive block ends at the next genuine reset \(w=v+r+\ell_*\) in the lifted period; its **same** legal endpoint height is
  \[
  L_w=h+C-(\ell_*+Q)\ge0,\qquad C=U_{v+r+\ell_*}-U_v.
  \tag{F58.1}
  \]
  No independently chosen endpoint height or phase is allowed.
- **Conditional local integer-word inputs:** SPRUCE03-SJC1 (independently checked in FIR03 Run A) excludes \(Q=0,1,2\) at \(\ell=58\); FIR03 Run B excludes \(Q=3\) at 52–58 and Run C excludes \(Q=4\) at exactly 58, each by exhaustive **same-source, complete-positive-word, actual-outgoing-reset** necessary arithmetic. The new B/C code certificates remain **independently unreviewed**. If all those dispositions hold, every actual selected source at \(\ell_*=58\) has \(Q\ge5\).
- On the actual fixed row \(z=80448749305,u=137528045312\), exact integer products give
  \[
  61u=8389210764032<105z=8447118677025
  <62u=8526738809344.
  \tag{F58.2}
  \]
  Since \(r+\ell_*\le47+58=105\), the **actual mechanical** count satisfies
  \(C\le\lceil(105z/u)\rceil=62\) for every lifted start phase, including seam-crossing blocks. Thus F58.1 and \(Q\ge5\) require
  \[
  \boxed{h\ge58+Q-C\ge63-62=1.}
  \tag{F58.3}
  \]
- The **same selected source** has accepted genuine canonical weight
  \[
  w_v=2^{-h-q_v/u}\Lambda^{v/u-1}<2^{-h}\le\frac12.
  \tag{F58.4}
  \]
  Its actual log/count/weight clock is a *single* physical resource: no second independent charge is taken.

## F58-B — whole-root stopped-code source injection is too small to carry the compulsory weight

The already independently reviewed GC85 transfer takes each original selected actual source in the **same one-root** interval \(J_x=(x/\Lambda,\Lambda2^{10}x)\) of diameter \(<2^{85}\) into one source residue modulo \(2^{85}\), determined by the **first positive-prefix stopping code** at absolute exponent precision 85. No duplicate actual sources with the same renewal/code can occur on a genuine least-period cycle. At selected \(\ell=58\) the cone gives \(29\le r\le47\); \(L=85-r\le56\) and the first capture after at most \(\lceil L/2\rceil\le28<58\) positive letters is within every actual selected complete run.

The unweighted total actual source count is consequently bounded, without multiplying height or phase capacities, by
\[
\#\mathcal A_{58}\le
\sum_{r=29}^{47}
N\!\left(85-r,\left\lfloor\frac{3r-87}{5}\right\rfloor\right).
\tag{F58.5}
\]
Here \(N(L,Q)\) is exactly accepted FR02-R6.3, not a newly estimated probability or detached finite census. The independently preregistered 19-row **closed binomial check** agrees with the earlier absolute-source prior and gives
\[
\boxed{\sum_{r=29}^{47}N(85-r,\lfloor(3r-87)/5\rfloor)=11071526.}
\tag{F58.6}
\]
The complete audit table (including actual phase-uniform upper \(C\) and lower source \(h\) for \(Q\ge5\)) is:

| r | L | \(Q_{\max}\) | \(N(L,Q_{\max})\) | \(C_{\max}\) | \(h_{\min}\) for \(Q\ge5\) |
|---:|---:|---:|---:|---:|---:|
|29|56|0|1|51|12|
|30|55|0|1|52|11|
|31|54|1|27|53|10|
|32|53|1|27|53|10|
|33|52|2|351|54|9|
|34|51|3|2926|54|9|
|35|50|3|2625|55|8|
|36|49|4|15251|55|8|
|37|48|4|14974|56|7|
|38|47|5|66057|57|6|
|39|46|6|232277|57|6|
|40|45|6|187980|58|5|
|41|44|7|524997|58|5|
|42|43|7|489787|59|4|
|43|42|8|1116785|60|3|
|44|41|9|2151448|60|3|
|45|40|9|1580345|61|2|
|46|39|10|2532359|61|2|
|47|38|10|2153308|62|1|

The first nine rows have \(Q_{\max}<5\), so they cannot be occupied once the Q≤4 local certificates hold; they are nevertheless **retained as favorable overcounts**, making F58.6 more conservative. On the true remaining original selected population **every** weight is below one half by F58.4. Therefore the one-root original ARR selected canonical mass must satisfy
\[
W(\mathcal A_{58})
<\frac12\#\mathcal A_{58}
\le\frac{11071526}{2}
=5535763.
\tag{F58.7}
\]
But accepted FR02-R6/ARR10 on that very same genuine selected population requires
\[
W(\mathcal A_{58})>
\frac{583575000}{68}
=8581985+\frac5{17}.
\tag{F58.8}
\]
This is a **strict contradiction** with exact gap
\[
\frac{583575000}{68}-5535763
=\boxed{\frac{207143116}{68}>3046222}.
\tag{F58.9}
\]

**FIR03-F58-r1 conditional conclusion:** *If the exact \(Q\le4\) two-sided complete-word computational exclusions for the original selected length-58 domain are independently verified, then no genuine fixed-row cycle can have original compulsory selected \(\ell_*=58\), uniformly over all licensed canonical roots, surviving S129 heads and unrestricted positive exponent words.* Together with reviewed GC85 and S59 selected-length exclusions of 59–63, this would give
\[
\boxed{1\le\ell_*\le57
\quad\text{(conditional on pending Run B/C audits).}}
\tag{F58.10}
\]
This result uses a **nonduplicated joint connection:** complete-word/integer reset arithmetic *forces* \(Q\ge5\), which combined with actual same-path legal endpoint height forces an actual source-height floor, which bounds the **same source's** canonical weight while reviewed global stopped codes bound its **number**. No unrelated populations or independently optimized phase/head/word witnesses are combined.

## Independent review, coverage and exact next obligation

The analytic F58.1–9 deduction can be reviewed separately from the finite certificates; **the crucial pending audits are FIR03 Run B Q=3 and Run C Q=4**, not a new all-R6 source proof. Their published scripts, prerecords, exact input domains and full zero outcomes are in [q3-result.md](q3-result.md) and [q4-result.md](q4-result.md). A complete independent script implementation or formal arithmetic certificate should check both their enumeration completeness and source-core parity/physical upper bound. F58 itself uses only closed integer products/binomial sums; its local numerical check is reproducible in [q58_height.py](q58_height.py).

**Strongest-prior boundary:** GC85 and ELM03-S59 already supply conditional \(\ell\le58\) globally; this new coupling would remove exactly one additional hard selected-length face, not recreate R6 as a separate obstruction. Separate FIR03/07 weighted-core enumeration proposals may use sharper phase/residue occupancy; F58's **simpler** h≥1 transfer is strictly sufficient conditional on Q≤4. It is not an independent mass factor to stack on the GC85 source count.

**Unsolved:** the original genuine compulsory selected \(\ell_*\le57\) range (including the entire \(\ell_*\le32\) branch), all required actual source/phase/full-word/reset-image shared paths and cyclic closure on every licensed root/head. Nothing above constructs a countercycle or proves all positive integer cycles impossible.

**Peer request, not invocation:** SPRUCE03/PINE03/MAPLE03 should independently rederive the Q=3/4 complete word-to-physical-source gates, then check the one-line height implication \(h+C-(58+Q)\ge0\), \(C\le62\), and the single-use weighted GC85 count. Record accept/restrict/dispute with exact candidate and computational-dependency status; Codex owns integration after review.
