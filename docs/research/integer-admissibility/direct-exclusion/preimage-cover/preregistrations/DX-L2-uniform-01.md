# L2 full-domain legal sampling

Date: 2026-09-12. Authorized adaptive continuation after the complete scale
panel rejected all 2,656 controls from the capped/isolated-hole generators.
This is the predeclared construction-outside-the-failed-generator branch.

Rows: $(149,94),(485,306),(997,629),(1539,971),(4701,2966)$; 128 draws per
row with replacement, seed 20260912 and per-draw seed $20260912+100000n+i$
for $0\le i<128$. No height cap, no conditioned acceptance or early success
stop. Select $u-1$ cuts uniformly from $1,\ldots,n-1$, producing a uniform
weak composition of $z$ into $u$ gaps. Rotate at the unique maximum of
$u\sum_{s<t}g_s-tz$, then set $L_t=\lfloor tz/u\rfloor-\sum_{s<t}g_s$.
Coprimality gives a unique maximum and $u$ distinct rotations per legal
bridge, so the induced bridge distribution is uniform. Tests check the
complete multiplicity on a small fixed row independently.

Evaluate the identical scalar/global/localized factor conjunction, exact
residue only as an audit label. Record every full bridge, derived seed,
height, support, components, exact factor and collision data. Report per-row
counts and uncertainty only for this sampling distribution; not zero-fiber
statistics or a theorem of asymptotic filter survival. Duplicate draws remain
draws, with distinct-bridge counts reported separately.

If survivors appear, retain lowest-height and first survivors and export
their low-height factor-collision avoidance as the exact remaining theorem
question; no larger blind sample by default. If every sample is rejected,
preserve collision-height/length certificates and ask whether low-height
occupancy forces collisions analytically. Non-firing, sampling uncertainty
and model-invalid cases retain their separate scope limits. This final round
does not itself authorize a different proof architecture or a model call.

Command: `.venv/bin/python tools/probe_dx_family_lab.py --mode controls --uniform-only --with-local --rows 149:94,485:306,997:629,1539:971,4701:2966 --samples 128 --seed 20260912 --seconds 600 --output working_data/direct_exclusion/DX-L2-uniform-01`.
Session `dx-l2-uniform-01`, runner `tools/run_dx_uniform.zsh`; 600-second
ceiling, streamed CSV and events, three-second heartbeat; series manifest.
