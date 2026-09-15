# H1 uniform true-survivor tails

Date: 2026-09-13. Preregistered before launch; authorized laboratory 04.

Population: uniform draws with replacement from $\mathscr S_{75}$, exactly
as defined in laboratory 04; population size $31122659145833916004$.
Draw 100000 independent uniform ranks using seed 2026091301. Unrank legal
75-bit parity prefixes with exact suffix-count weights; the parity-cylinder
bijection supplies the unique integer root below $2^{75}$ and its exact
75-step endpoint. Uniformity is over roots in this population, not over all
integers and not over full row words.

Replay actual trajectories through their first canonical failure or depth
1000. Fixed reporting horizons: 75, 100, 125, 150, 200, 300, 500, 1000.
Record weight/run strata, root and maximum-state bit lengths, first failure,
all observed parity bits and the terminal integer. Independently mark root
divisibility by three and entry into the imported basin $x<2^{71}$; preserve
unconditional and joint-screen counts separately. Do not stop on a mere
drop below the starting value. No projected survivor count is an exact bound.

Limit: 300 seconds; arbitrary-precision integer arithmetic, no silent overflow.
Every root is durable before trajectory scoring; every scored row flushes;
progress every 256 samples or two seconds, plus a three-second heartbeat.
Persist sample index/rank, seed, command, worst history and counters.
If partial, analyze only completed draws and retain the pending accepted root.

Primary analysis: exact sample survival counts and nominal pointwise 95%
binomial intervals (zero-success upper bound $1-0.05^{1/N}$ may be reported
one-sided). Stratum conclusions are exploratory. H2 remains required even
if the uniform sample has no late survivors.

Launch: `screen -dmS dx-h1-01 /bin/zsh tools/run_dx_survivor_tails.zsh`.
Output `working_data/direct_exclusion/DX-H1-01/`, sibling log; shared history
manifest. Focused tests exhaustively check unranking and independent replay.
