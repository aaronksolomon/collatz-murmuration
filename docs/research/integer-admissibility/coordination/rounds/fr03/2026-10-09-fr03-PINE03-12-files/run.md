# PINE03/12 — preregistered entire remaining Q=5, ell=42 endpoint/source compatibility census

Date 2026-10-09 America/Los_Angeles; PINE03 immutable original claim PINE03-20261009-c57009c4c1040587198b599693ea9e8b.

## Authority / why this is the next genuinely joint discriminator

2026-10-09 amended FR03 AGENTS (blob bfe8acfc4808d3c6be78480e322c525c398ca2b1) and maintainer board update permit bounded numerical experiments with prior concrete run record. The original genuine target is the fixed row (n,u,z)=(217976794617,137528045312,80448749305), original ARR10/11 selection with a common exact canonical root, actual reset integer, complete positive exponent word, and shared reset paths. PINE03/11 already tested all sum-Q=5, ell=42 words with support at most three positions: 72,366 total, zero full physical reset blocks, with the one high-probative surviving full positive run failing the preceding source bound. This new test exhausts the **remaining** supports 4 and 5 and can therefore decide the *whole original target-facing (ell,Q)=(42,5) subtype* without guessing a prior word-support distribution.

## Domain and exact predicates

Positive-run length ell=42, total excess Q=5, ordered excess vector d_j>=0. Enumerate exactly
C(42,4)*4=447,720 support-four words (one 2 and three 1 values),
C(42,5)=850,668 support-five words (five 1 values),
total 1,298,388. Their union with the previous exact 72,366 support<=3 patterns is every C(46,5)=1,370,754 word. Do not assume any vector is necessarily realized by a genuine selected reset. Scale cone gives 27<=r<=47. Keep both unrestricted positive exponent alphabet and all licensed roots/heads *as universality of the necessary gate*, without selecting a favorable formal root/head.

For each full word, E=89 and r_min=27. Compute necessary postzero endpoint modulo M=3^(ell+r_min)=3^69 using true 2^{-(2+d_j)} (mod M) recurrence starting X_s=-1 (mod M). To improve speed *exactly*, precompute blocks of zero-excess e=2 letters as an affine modular map F0^k; compare full 42-step recurrence against that fast composition on the first 32 words and then each 100,000th word. Reject unless physically permitted integer 2^71<=X_w<1+3*2^111*(3/4)^42 and X_w≡3 mod4. Since M exceeds strict upper bound, the residue is the only possible endpoint.

For every passing tag compute full positive-word rho_+ and uniquely invert X_s=(2^89 X_w-rho_+)/3^42. Require integral odd X_s>=2^71, X_s nonzero mod3 and X_s+1≡2 mod4. Verify each of the 42 successor valuations equals exactly e_j=2+d_j and actual integer/state-floor path. For each 27<=r<=47 with 3^r | X_s+1, reconstruct exact preceding zero-run X_v=2^r(X_s+1)/3^r-1; require odd >=2^71, nonzero mod3, source X_v<Lambda*2^85 using safe **outer** rational x/Lambda bound X_v<2^85+2^45, exact r exponent-one transitions, all floors, and original selected scale 64*3^(r+ell)>2^(r+2ell+Q).

This supplies exact local actual integer reset blocks only. It does NOT check a single licensed canonical root x, its exact PI/height phase, the original ARR weighted selection/incoming multi-change genealogy, other reset packets, exact shared interpacket paths, or closing seam. A local survivor is *not* a genuine countercycle.

## Command/resource limitations and reproducibility

Use standard-library Python 3 inside provided Linux container, exact arbitrary-precision integers only, no network/install/external compute/paid tool:

    python3 /mnt/data/pine03_fr03_12_probe.py

One finite exhaustive run only; hard cap 1,298,388 word vectors, at most 42 forward transitions for any candidate, at most 21 candidate r values for a word, fast modular affine block evaluation <=11 operations/word, naive verification 32+~13 words. Command must stop/report partial on >45 sec or 200 MB. Print checkpoints every 100,000 words and a final summary. Preserve source, exact gate counts, ordered-tag SHA-256, one smallest residue, first surviving full local block or most informative first failed gate. Output /mnt/data/pine03_fr03_12_result.json and commit the same-scoped source and report in this owned 12-files directory. Any computed subtype theorem is provisional until code and domain independently audited.

## Predicted outcome branches

1. **No physically bounded complete local blocks across remaining supports:** combine with previously separately preregistered/certified <=3 result to exclude the entire genuine original-selected ell=42,Q=5 subtype. No probability or mass/row conclusion.
2. **At least one fully realized local reset block:** preserve the actual integer source, full positive word, r, endpoint, floor/scale checks. Attack its true exact root/head/phase, original ARR-selected incoming history and same-input next reset/gap. It defeats any universal exclusion based solely on the tested local gates, not real-cycle exclusion.
3. **Many endpoint survivors, no exact blocks:** identify whether parity, full word, 3^r, source bound, floor or scale first cuts; export this missing common-integer implication and contrast with the strongest FC4-r2/ELM controls.
4. **Error, timeout or incomplete:** publish only counts proven before failure and a stopping checkpoint. No expansion or second run without new prerecord.

After this finite domain the next broader step must address *actual canonical phase and shared reset skeletons* for a surviving hard joint source, or a separate ell/Q branch; pure marginal retuning is insufficient.
