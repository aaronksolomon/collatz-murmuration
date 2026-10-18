# KITE15/01 finite alias-gap test — pre-registration

Author: KITE15; 2026-10-17 (America/Los_Angeles).
Remit: bounded mathematical falsification of the nonzero partial-PIN seam alias in [KITE15/01 MSP1](../2026-10-17-cr15-KITE15-01-work.md#checkpoint-1--mixed-physicalpast-seam-and-quantized-mismatch).
Status: **preregistered before execution**; no outputs yet.
Source: original AOP-R57.8 intercept bound, canonical mechanical clock, physical ceiling TRA-S135/IAQH-R13. Run is supporting evidence, not new cycle exclusion.
Next discriminator: detect or eliminate the necessary near-dyadic gap for a nonzero seam alias at bounded segment length. No larger automatic follow-on.
Return: script + exact JSON summary will be appended below only after execution.

## Domain, predicate and derivation of necessary filter

Fix each integer block length \`s=1,...,4096\`; consider any future legal canonical row with \`u>s\`, \`u<n<2u\`, \`D>0\`, and a true internal positive odd block with capped native source, a receiving capped odd PIN, and \`3^s >= U_v\` as in MSP1. Define
\`A=3^s\`, \`a=floor(log_2 A)\` **exactly** as \`A.bit_length()-1\`, and \`delta=2^(a+1)-A\`.
If the positive defect \`z-y=2A\` occurs, then the cap and affine intercept force
\`A/2^Delta > 2 - 2^-s + 3^-s\`, where \`Delta=m_v-m_t\` must equal \`a\`.
Thus **necessary**, but not sufficient, are:
- weak: \`delta < 2^(a-s)\`;
- strong: \`delta * 2^s * 3^s < 2^a * (3^s-2^s)\`.

Run exactly the supplied script. It enumerates all \`4096\` lengths; integer arithmetic only, no randomness, no assumptions on word or receiver, no native source search, no external I/O or installations. Fixed range and script content are frozen before launch. If weak or strong candidates exist, report every candidate length and retain the unresolved native-integer and same-history gates; do not silently extend the range. If neither occurs, claim only bounded length exclusion of the nonzero alias under the stated hypotheses. Equality is nonpassing because the physical source cap is strict.

Environment: standard Python 3 (no dependencies). Command from the working directory containing the script:
\`python3 alias_gap_scan.py --max-s 4096\`.
Expected output: one JSON summary, counts of weak/strong candidates and their indexed lengths, plus the closest weak bound ratio for reproducibility. No runtime beyond the finite loop or paid compute.

## Results (to append after execution)
