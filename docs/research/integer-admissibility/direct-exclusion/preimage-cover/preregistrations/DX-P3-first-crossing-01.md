# P3 weighted inverse-crossing bound

Date: 2026-09-13. Preregistered before launch; laboratory 05 P3.

Count reverse binary paths through depth 1024, stopping each at its first
$3^q>2^b$. Record exact first-crossing counts and weights $3^{-q}$, preserving
live depth/weight counts at every depth. Compare short counts through depth 12
with exhaustive binary words in focused tests.

For each completed P0 cutoff $h\le24$, evaluate
```math
\mu_h+\sum_{b=h+1}^{1024}\frac{a_b}{3^{\lceil b/\log_2 3\rceil}}
+32(31/32)^{1025},
```
where $a_b$ is the number of first-crossing words and $\mu_h$ is the exact
short-image union measure. Use integer powers for thresholds; the displayed
logarithm is notation only. The bound concerns ternary Haar measure, not
integer natural density or conditional forward-survivor counts.

Limits: 60 seconds, 1024 depths; exact rationals and integer counts; every
depth flushes plus a three-second heartbeat. If capped, recompute the
rigorous tail using the actual completed depth; preserve its looser bound.
P3 favorable, adverse and invalid-control branches are in laboratory 05.

Launch: `screen -dmS dx-p3-01 /bin/zsh tools/run_dx_preimage_tail_bound.zsh`.
Output `working_data/direct_exclusion/DX-P3-01/`, sibling log; shared manifest.
