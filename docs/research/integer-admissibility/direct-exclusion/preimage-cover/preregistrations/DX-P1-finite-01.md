# P1 finite ancestral forests

Date: 2026-09-13. Preregistered before launch; laboratory 05 P1.

Use only completed P0 cutoffs $4,8,12,16,20,24$. For $b=12,16,20$ and
slopes $u/n=3/5,63/100,137528045312/217976794617$, exhaust
```math
\mathscr S_b(n,u)=\{0<x<2^b:\forall j\le b,\ n q_j(x)\ge uj\}.
```
These are lower-barrier survivors, not the finite-weight completion language;
their $3\bmod4$ entrance is automatic. A universal map must send every
covered member to a smaller member of this same set. Verify this by ascending
enumeration and independent forward-prefix replay.

For each cutoff preserve the chosen parent and final primitive representative
of every surviving root. Count primitive roots, exact representative fibers,
root residues modulo three, and representatives used by targets $3\nmid x$.
Representatives divisible by three are retained. The latter target-only cover
uses the declared deterministic map choice and is not asserted optimal.

Limits: 180 seconds globally, at most 262144 entrance roots per panel;
stream each accepted survivor and its six map records, progress every 1024
entrance attempts and a three-second heartbeat. Partial panels are not complete
forests. P1 terminal branches are in laboratory 05.

Launch: `screen -dmS dx-p1-01 /bin/zsh tools/run_dx_preimage_finite.zsh`.
Output `working_data/direct_exclusion/DX-P1-01/`, sibling log; shared manifest.
