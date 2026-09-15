# H1 independent tail confirmation

Date: 2026-09-13. Preregistered before launch; laboratory 04 continuation.

Repeat H1 with one million independent with-replacement ranks, new seed
2026091302, 300-second ceiling, and a new output directory. Population,
fixed horizons, replay and independent screens are unchanged. Analyze this
sample separately; its fixed size is not adjusted after seeing any tail.

Primary endpoint: canonical legality through step 500. If no survivors,
report the one-sided pointwise 95% binomial upper bound
$1-0.05^{1/N}$, with completed sample size $N$. Other fixed horizons are
descriptive or explicitly pointwise, not simultaneous. This bounds a
fraction statistically; it neither locates nor exhaustively rejects the
unobserved population. Keep every long survivor if present.

Launch: `screen -dmS dx-h1-02 /bin/zsh tools/run_dx_tail_confirm.zsh`.
Output `working_data/direct_exclusion/DX-H1-02/`, sibling log, shared manifest.
