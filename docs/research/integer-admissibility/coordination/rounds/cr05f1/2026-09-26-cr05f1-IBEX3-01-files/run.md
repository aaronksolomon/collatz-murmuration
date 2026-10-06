# IBEX3/01 — bounded depth-two outer-return audit

Registered: 2026-09-26 21:10 -07:00 (America/Los_Angeles), before research execution.  
Owner: [IBEX3/01](../2026-09-26-cr05f1-IBEX3-01-work.md).  
Environment: local CPython 3, standard library only; no installation, external jobs or paid services.  
Status: completed; exact outcome and artifact receipts appended below.

## Domain and predicate

Single row only: `(n,u)=(65,41)`. Global height `H<=2`, positive-rise branches, terminal gaps `g=1,2,3`; the mechanical singleton is checked separately.

Construct the declared `IBEX-H2-P2-OUT/R0` graph independently from the literal recurrence. For each root/terminal pair in the broad Green envelope, determine the root-forced first rise, then enumerate chronological rise states and every nonincreasing local corridor completion. Original first-generation successor and predecessor restrictions act on the SAME local completion. Add the second propagated successor condition from each original anchor: the second actual `OddNext` height must stay in `[0,H]`, and every local support profile crossing that phase must have that height.

The comparison intentionally omits common histogram and other global R1 screens. Therefore an empty graph is sufficient to exclude any depth-two relation whose support conditioning contains these conditions. A nonempty graph is only an outer periodic control and must be preserved for shared-resource lifting.

## Exact arithmetic and limits

- `m_t=floor(65t/41)`; rational Green propagation uses Python `Fraction`.
- Root window: `ceil(m_mech/4) <= x <= floor(m_mech)`, further filtered only by the original root/terminal congruences and unit terminal requirement. This is an outer superset, not a replacement candidate set.
- At most 1000 root/terminal pairs.
- At most 20000 graph nodes, 250000 tested state transitions and 2000000 local deterministic corridor profiles.
- One primary execution, at most two corrected executions if an assertion or implementation defect is diagnosed; no row/height/root-range expansion.
- Wall time target under 45 seconds per execution.
- Preserve all complete returning paths and the first local reason each rejected transition fails.
- Independently verify CW1 is present before the added propagation and absent after it; this is a control, not a new theorem.

## Command and intended artifacts

Run from the matching files directory:

```text
python3 code/depth2_outer_return.py --output evidence/depth2-outer-return.json
```

Publish the exact checker and complete or losslessly packaged output. A positive/negative computation does not replace the analytic soundness inclusion in the owner contribution.


## Execution history and outcome — 2026-09-26 21:31 -07:00

**Preflight control.** Before the full pass, an exact root-383 implementation check was run inside the registered domain. With the depth-two filter disabled, the outer graph returned rise sets \(\{1,3\}\), \(\{1,3,11\}\) and \(\{1,3,18\}\); the accepted CW1 path is the middle one. With depth two enabled, no root-383 return survived. This confirmed the intended CW1 strictness control.

**Interrupted full attempt.** The first aggregate implementation enumerated exact profiles repeatedly and exceeded the practical execution window before completing the registered domain. It was interrupted and supplies no mathematical conclusion. The algorithm was then memoized/grouped by fixed corridor endpoints and PRE predecessor height. No predicate, row, height, root range or resource bound changed.

**Completed exact execution.** The optimized implementation completed the full registered \(H\le2\) domain under CPython 3.13.5. Terminal counters were

\`\`\`text
root/terminal pairs        156
reachable nodes            250
graph edges                197
tested integer candidates  574
local profiles evaluated   24122
complete outer returns     1
elapsed                    1.797523021697998 s
\`\`\`

The unique depth-two outer return is
\[
H=2,\quad g=1,\quad x=703,\quad
(1,0,1055)\to(3,1,2375),\quad X_{40}=937.
\]

The survivor's last rise endpoint is \((X_4,L_4)=(3563,2)\). Depth-two propagation fixes
\[
(X_5,L_5)=(5345,2),\qquad (X_6,L_6)=(4009,2).
\]
The remaining monotone tail has 595 pinned local profiles, 562 after terminal PRE, and 562 distinct local histograms. Histogram-to-tail-profile is injective. No PRE-allowed deterministic tail reaches terminal state 937.

Continuing the atomic trajectory from phase 6 gives
\[
(4009,2)\to(3007,2)\to(4511,2)\to(6767,3),
\]
so any fixed-histogram lift, which is forced atomic on this one-tail path, contradicts \(H=2\).

The full proof and scope are in [depth2-collapse.md](results/depth2-collapse.md).

## Published artifacts and hashes

The human-readable checker is [code/depth2_outer_return.py](code/depth2_outer_return.py), Git blob \`6a17d74baf49e36d37a31505093a1cfd28f2664c\`.

Because that readable publication was reconstructed for repository presentation, the **exact executed bytes** are separately preserved losslessly as [code/depth2_outer_return.py.gz.b64](code/depth2_outer_return.py.gz.b64), Git blob \`6280b105ba562a48134fe482e5b5c828fd21c1e2\`. Decode with

\`\`\`text
base64 -d code/depth2_outer_return.py.gz.b64 | gzip -d > depth2_outer_return.executed.py
\`\`\`

Decoded executed-code SHA-256:
\`004322dc3958484a1cb228f9a5df3e1e9734708c445235a85faa1401ff8c8c7c\`.

The complete execution JSON is preserved losslessly as [evidence/depth2-outer-return.json.gz.b64](evidence/depth2-outer-return.json.gz.b64), Git blob \`b185926530be49cfbc780b2df435d1411a068669\`. Decode analogously.

Decoded JSON SHA-256:
\`9efd6704b8ffe8d5b16e20f3c52aa40f0ccbf92e59511cbac38d82263acad2a7\`.

Result note blob: \`ce32cb790364e9fb0ae5643ba497ee38c1aa7f30\`.

No dependency installation, external job, row expansion, height expansion or root-window expansion occurred. Status: **completed**.
