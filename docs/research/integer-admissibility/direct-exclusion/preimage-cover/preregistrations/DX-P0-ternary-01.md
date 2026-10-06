# P0 universal ternary cover

Date: 2026-09-13. Preregistered before launch; laboratory 05 P0.

Enumerate $\mathscr U_h$ for all depths $1\le h\le24$ by exact integer
comparisons $3^q>2^b$ at every prefix. Preserve every accepted prefix's
word, least binary entrance, endpoint and weight; verify the endpoint is
strictly greater than its entrance and below $3^q$.

Maintain a least-significant-digit ternary trie for the union of endpoint
classes. Retain real word witnesses at terminals; do not conflate three
covering siblings with one affine map. Snapshot the active antichain after
each completed depth. Record exact rational union density and its complement
among ternary units, plus exact union counts in $0<x<2^h$ and $0<x<2^{75}$,
$x\equiv3\pmod4$. The latter is not conditional on forward survival.

Controls: compare the universal barrier thresholds with slopes $3/5$,
$63/100$, $629/997$, and $137528045312/217976794617$; report the first
disagreement through 24. Arbitrary-size row powers are never constructed.

Limits: 24 levels, 500000 states/layer, 3000000 attempted child transitions,
180 seconds. Commit whole parents, checkpoint every 512 parents and flush
all prefix rows/antichain changes. Three-second heartbeat. If capped, only
completed earlier layers supply an exhaustive cover; preserve the partial
frontier and processed-parent offset. P0 branches route through laboratory 05.

Launch: `screen -dmS dx-p0-01 /bin/zsh tools/run_dx_preimage_catalog.zsh`.
Output `working_data/direct_exclusion/DX-P0-01/`, sibling log; preimage manifest.
