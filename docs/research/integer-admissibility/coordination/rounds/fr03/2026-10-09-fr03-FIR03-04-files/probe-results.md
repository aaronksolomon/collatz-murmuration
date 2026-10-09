# FIR03/04 bounded exact RA7 suffix-depth probe result

**Run date:** 2026-10-09. **Preregistered:** [run.md](run.md), initial commit b5f5dabfd97a74ff4484d9dd34a480c0a1b428fd before any code execution. **Script:** [probe.py](probe.py), Git blob 68e0a810b033963b0400e8155a9e0b92d6813feb; identical local file verified by git hash-object. **Command:** python3 /mnt/data/fir03_ra7_probe.py, Python 3 standard library, no network/install.

## Result

- **PASS:** no falsifier for FIR03-RA7.2–4 among **4,551** aggregate parameter labels across all 25 original upper-branch lengths ell=39..63, all cone-admitted r=1..47 and integer Q>=0, with h<=9 and phase-uniform mechanical endpoint height envelope.
- **No negative terminal-height envelopes** were skipped (zero); the cone was covered entirely under this envelope.
- The exact slope z/u enables the rigorously safe *closed* sharper endpoint-height bound
  \[
  H_\ell^\sharp=9+\left\lceil\frac{(47+\ell)z}{u}\right\rceil-\ell
  \]
  and the minimal **upper-envelope** suffix depth
  \[
  k_\ell^\sharp=\min\{k\ge1:4\cdot3^k>2^{H_\ell^\sharp+36}\}.
  \]
- The resulting uniform k-depth is **35 at ell=39** (instead of published 36) and **29 at ell=63** (instead of 30), and never exceeds 35. The new result always leaves at least **four** unknown early positive exponent letters (not just three).
- Max reduction versus the earlier coarse RA7 depth is **two suffix letters** at ell=45,52,53,57. This is a *conservative exact-integer phase-width envelope*, not a proof of actual selected source/word/root occupation.

| ell | labels checked | RA7 k | sharpened k | excluded positive prefix (ell−k) | terminal height envelope |
|---:|---:|---:|---:|---:|---:|
|39|310|36|35|4|21|
|40|298|36|35|5|20|
|41|285|36|35|6|20|
|42|273|35|35|7|20|
|43|261|35|34|9|19|
|44|249|35|34|10|19|
|45|238|35|33|12|18|
|46|227|34|33|13|18|
|47|216|34|33|14|17|
|48|205|34|33|15|17|
|49|195|34|33|16|17|
|50|185|33|32|18|16|
|51|175|33|32|19|16|
|52|166|33|31|21|15|
|53|156|33|31|22|15|
|54|147|32|31|23|15|
|55|139|32|31|24|14|
|56|130|32|31|25|14|
|57|122|32|30|27|13|
|58|114|31|30|28|13|
|59|106|31|30|29|13|
|60|99|31|30|30|12|
|61|92|31|30|31|12|
|62|85|30|29|33|11|
|63|78|30|29|34|11|

## Exact proof transfer and limits

The loop verifies finite arithmetic and may catch an implementation or inequality error; the **mathematical proof** is simpler and does not rely on exhaustive execution: \(C=U_{s+R}-U_s\le\lceil Rz/u\rceil\le\lceil(47+\ell)z/u\rceil\) and \(h_t=h+C-\ell-Q\le H_\ell^\sharp\). Every genuine canonical endpoint phase corridor has width \(<2^{h_t+36}\le2^{H_\ell^\sharp+36}\). The chosen \(k_\ell^\sharp\) gives \(4\cdot3^{k_\ell^\sharp}>2^{H_\ell^\sharp+36}\) by its *definition*; all possible endpoint residues with one fixed suffix and outgoing reset parity lie on that lattice spacing. For all 25 explicit integer lengths, \(k_\ell^\sharp\le\ell-4\) (the finite values above). Thus the result is uniform over every licensed root/head, *conditional on the true ARR-selected original length branch* 39..63, without any independent phase assignments. The actual R5 same-input uniqueness from FIR03-RA3 then applies because these lengths force \(r\ge17\).

The probe does **not** show that any suffix is realized in a prescribed phase on one actual root or that multiple actual words/paths coexist. No original ARR mass is excluded, no closure, head viability or period seam is proved, and lengths 1..38 remain outside this uniform proper-suffix claim. ASH03-JAT2's general suffix/CRT/preimage technique is the strongest prior; this is an exact fixed-frontier depth specialization, not an independent mechanism. The next test needs genuine same-root canonical suffix choices on the ELM03-SX1 high-Q synchronized starts, with shared reset paths.

No random simulation, full orbit generation, expansion beyond the registered domain or live external computation was performed.
