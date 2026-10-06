# Q2a residue-cylinder connector

Date: 2026-09-13. Preregistered before launch; laboratory 06 Q2a.

Exhaust all unit addresses $a\bmod3^k$ for $1\le k\le8$. Construct the
inverse path specified in laboratory 06, stop at its first multiplicative
crossing, and reverse it. Verify every forward prefix is universal, its
exact cylinder pair is valid, and its target cylinder intersects the
specified address. Refine their intersection to precision at least $k$.
Construct and replay a positive $3\bmod4$ target and its smaller ancestor.

Let $m_k$ be the least nonnegative integer with
$3^{k+m_k}>2^{4k-2+m_k}$. Check target precision at most $k+m_k$ and word
length at most $4k-2+m_k$. These are exact integer inequalities, not floating
logarithm tests.

For $1\le k\le4$, combine each address with every legal length-eight binary
prefix on slope $63/100$ by CRT. Verify the resulting positive integer has
that exact prefix, the constructed legal ancestor, and bound
$x\le2^8 3^{k+m_k}$. Do not require it to fit below $2^8$: escape from a
pinned window is a declared scope branch, not an invalid construction.

Also tabulate the already recorded Q0 bank's exact stopping-tail upper bound
$\sum_y(\operatorname{Stop}_{\uparrow}(y)-L-1)_+$, number of distinct
source/target edges first reached after $L$, and targets whose shortest
incoming edge exceeds $L$, for $L=24,48,96$. This is a deterministic audit
of saved complete banks, not new sampling. A loose stopping-tail bound routes
to the window-return condition; no mass-to-density extrapolation.

Caps: 60 seconds; first invariant mismatch stops the run with its address,
word and arithmetic witness preserved. Stream each case and mixed CRT witness,
progress every 128 cases and the standard three-second heartbeat. Complete
earlier levels survive interruption. No random seeds or statistical pooling.

Launch: `screen -dmS dx-q2-01 /bin/zsh tools/run_dx_residual_cylinder.zsh`.
Output `working_data/direct_exclusion/DX-Q2-01/`, sibling log; the shared
`DX-residual-summary.md` manifest owns this round.
