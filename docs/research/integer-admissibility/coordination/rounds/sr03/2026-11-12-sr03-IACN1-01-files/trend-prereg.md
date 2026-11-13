# Active-prefix trend: adversarial and length panels

Date: 2026-11-12. Explicit user authorization: continue bounded local probing
of the observed prescribed-bit trend, separately from preparing IACN1's SR03
review. This does not invoke an SR03 research lineage or change its direction.

Question: after cropping at the first selection of the final nearest entrance,
is near-unit slope/high R2 a word-uniform phenomenon, a typical-case feature,
or an effect of root scale, stable-prefix intervals and population choice?
Keep endpoint Q and actual integer paths alongside the fit; do not infer a
precision theorem from regression.

Seed 2026111202; lengths N in {100,200,500,1000}. At each length use u=floor
(N/log2(3)) and u+1 (deterministically verify 63/64,126/127,315/316,630/631).
Panels:

1. Uniform paired words: 500 fixed-u uniform words, each paired with one
   uniformly selected zero flipped to 1. 4,000 rows; marginally uniform.
2. Delayed contradiction: m=floor(f*(N-u)) for f in {0,.25,.5,.75,1}.
   Prefix (10)^m followed by 11, then uniformly place the remaining u-m-2
   ones among N-2m-2 positions. Thirty draws per (N,u,f), 1,200 rows.
   The 11 forces departure from the native history of 1 at bit 2m+2;
   the full-word actual native start is computed rather than assumed.
   Duplicates at f=1 are expected; retain and count them.
3. At each (N,u), 32 equally spaced cyclic phases of the f=1 word;
   256 dependent phase rows. No claim of exhaustive rotation coverage.
4. Fixed delayed-final-bit controls (10)^(N/2-1)11, four rows. These are
   not near-critical and remain separately labeled.
5. Three saved native witnesses: X=36901 at length 100; the 631-one
   223-bit start at length 1,000; and the best structured-prefix 1,000-step
   witness (saved attempt 15141). Three rows; no new start search.

Total 5,463 rows maximum, one process, five-minute collection ceiling,
1 GiB memory. No adaptive sample increase, external model or new length.
Stream exact words, source/parent/phase IDs, first and nearest full lifts,
root numerator/denominator, endpoint/error, Q, minimum state and hit-one flag;
full and active OLS slope/R2/RMSE/max residual; active cutoff K; longest
constant-entrance interval within 1..K; largest log-distance jump; residual
normalized by K; root/starting heights; maximum and median gap below the
exact ceiling described below. Log statuses every 100 rows and flush all
rows before checkpoints. Preserve partial results on timeout/failure.

Analytic null: for fixed full-word root r and nearest positive prefix lifts,
e_k=|a_k-r| is nondecreasing. It is bounded by both e_N and
2^k+max(0,-r). Check this inequality exactly at every prefix. This supplies
a dyadic upper scale, not a lower bound or near-linearity theorem.
Define active K as the first prefix selecting the final nearest entrance;
fit all depths 1..K, not only changes. A zero distance or K<2 is retained
as an explicitly undefined log-fit case. Exact returns remain distinct.

Declared adverse flags: active R2<.98; active slope outside [.9,1.1];
active max residual >.1 K. Report each separately by length, count, panel,
including duplicates/unique words and signed-root strata. Report Q alongside
extreme fits; no pooling of targeted rows as independent uniform samples.
These thresholds are diagnostics, not assumed theorem constants.

Verify native parities/endpoints and the ceiling during collection. Independently
replay the first row and each active-R2 minimum, slope minimum/maximum and
Q maximum per (N,u,panel) using the existing exact prefix helpers. Persist
selected validation IDs and progress. This saved-data replay has a separate
five-minute ceiling; no new candidates are produced. Numerical summaries
are candidate evidence, not a proof of a typical-case or universal limit.

Routing: a failure in critical-count words refutes a universal version even
with count control; preserve the exact plateau/jump mechanism and test whether
rotation changes it. A tight uniform cloud supports only that sampling measure.
If the root/plateau controls account for the fit, identify the remaining
conditional question instead of claiming a new rigidity theorem. A null or
underpowered result preserves the measured population and stops this run;
no automatic successor search.

Local-only operational record:
working_data/ia-closure-notebook/trend-adversaries/manifest.md.
