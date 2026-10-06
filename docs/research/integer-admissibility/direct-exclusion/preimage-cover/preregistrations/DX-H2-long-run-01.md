# H2 long-initial-run control

Date: 2026-09-13. Preregistered before launch; authorized laboratory 04, H2.

Exhaust the 32768 roots $x=2^{60}y-1$, $1\le y\le2^{15}$, in the
named large-row envelope. They all lie in $\mathscr S_{75}$: the first
60 bits are odd, and weight at least 60 suffices at every remaining
depth through 75. The exact connector is $T^{60}(x)=3^{60}y-1$.

Use the H1 independent trajectory replay, fixed horizons and separate basin/
divisibility screens; horizon 1000, 300 seconds. Persist every parameter/root
before scoring and every completed trajectory, with worst histories and
progress every 256 roots plus a three-second heartbeat. The finite family is
exhaustive only on normal completion. No statistical extrapolation from it.

H2 survivor: retain every surviving parameter and the exact residual family
obligation in laboratory 04. H2 closure: preserve the maximal failure depth
and all member certificates; enumeration is not a single shared certificate.
Partial/model-invalid: preserve pending root and completed domain; no closure.

Launch: `screen -dmS dx-h2-01 /bin/zsh tools/run_dx_long_run.zsh`.
Output `working_data/direct_exclusion/DX-H2-01/`, sibling log, shared manifest.
