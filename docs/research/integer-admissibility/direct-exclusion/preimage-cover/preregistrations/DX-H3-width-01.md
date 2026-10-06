# H3 endpoint-width bound evaluation

Date: 2026-09-13. Preregistered before launch; laboratory 04 continuation.

On the named large-row slope, evaluate every feasible weight for each
$2\le b\le75$ using exact rational arithmetic:
```math
W_{b,q}=\sum_{i=0}^{q-1}\frac{2^{\min(\lfloor in/u\rfloor,b-q+i)}-2^i}{3^{i+1}},
\qquad K_{b,q}=1+\lfloor W_{b,q}/4\rfloor.
```
Preserve exact numerators/denominators, prefix populations $c_{b,q}$, and
$\sum_q\lceil c_{b,q}/K_{b,q}\rceil$. These are bounds, not observed
multiplicities. The assumed connector is proved separately before promotion.

Also tabulate the independent-fair-future-bit model
$\operatorname{Cnt}_h/(2^{h-75}\operatorname{Cnt}_{75})$ for the fixed H1
horizons. This is an explicit model comparison, not the actual post-pin law.
Stop after depth 1000 or 60 seconds; stream each accepted row and progress,
with a three-second heartbeat. H3 dispositions are in laboratory 04.

Launch: `screen -dmS dx-h3-01 /bin/zsh tools/run_dx_endpoint_width.zsh`.
Output `working_data/direct_exclusion/DX-H3-01/`, sibling log, shared manifest.
