# L2 localized factor connector

Date: 2026-09-12. User-authorized adaptive continuation, frozen before replay.
Input: all 2,988 completed L1 records, unchanged. No sampling or new words.

Connector: S105 gives distinct integral odd states under the zero hypothesis,
$0<X_t^{\mathrm{odd}}<2^{L_t+1}m_{\mathrm{mech}}$. If two distinct odd starts
of height at most $h$ have equal length-$\ell$ physical factors and
$2^\ell\ge2^{h+1}m_{\mathrm{mech}}$, the transfer identity makes their
integer state difference divisible by $2^\ell$ but smaller in absolute value.
Hence no zero has this repeated-factor configuration. This uses a proved
pointwise envelope, not observed rational states or the residue audit.

For each input bridge set $b=\min\{b\ge1:2^b\ge2m_{\mathrm{mech}}\}$.
At every distinct observed height $h$, compare factors of length $b+h<n$
starting at all odd indices with $L_t\le h$. The smallest eligible length
is strongest; longer factors cannot introduce a collision. Record first
collision ordered by height then odd index, both indices, height, length,
number of tested levels, and conjunction with the old filter verdict.
Retain all original rows and labels in the output, including failures.

Expected branches: partial incremental rejection preserves the hardest
remaining full bridge for scaling; complete rejection preserves the local
collision certificates and routes to a legal-family search that avoids these
collisions (not a larger repetition of the same generator); no incremental
rejection is a scoped non-firing outcome for this panel. A contradictory
certificate halts for audit. All are L1/L2 dispositions in the governing plan.

Command: `.venv/bin/python tools/probe_dx_family_lab.py --mode localized --input working_data/direct_exclusion/DX-L1-01/rows.csv --output working_data/direct_exclusion/DX-L2-local-01 --seconds 600`.
Session `dx-l2-local-01`; runner `tools/run_dx_local.zsh`. CSV/event streaming
and three-second heartbeat unchanged; ceiling 600 seconds. No result promotion
or universal zero/method conclusion follows from the finite replay.
