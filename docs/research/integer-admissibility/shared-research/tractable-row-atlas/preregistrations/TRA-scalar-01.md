# Full-Row Scalar Baseline 01

Date: 2026-09-10. Preregistered after the bit-policy outcome and before
evaluation on the full first-query partition. Authorized continuation.

The bit audit closed 40/40 admissible surviving children, depths one or
two. Its saved predicted 22-bit words all have weight different from 13.
This motivates an explicit stronger arithmetic baseline, not independent
evidence for cross-root coordination or bit-query necessity.

Exact domain: all 604 attained answers of the already certified all-proper
row-22 first query $(b,c)=(1,4)$, covering all 497420 rooted words.
Recompute G1 from all $x=1,\ldots,312$ and replay the 70 surviving answers.
For each candidate preserve its full 22-step actual trajectory.
Successive necessary gates: (W) odd count 13; (V) all states at most 312;
(R) $T^{22}(x)\equiv x\pmod{3^4}$. Record exact closing equality as a
separate target control, never credit it as a weaker-gate rejection.

W follows from row composition for a hypothetical cycle. V follows from
the supplied universal cycle window. Under W the full numerator identity
and the retained ternary answer give R: since
$D\equiv2^{22}\pmod{3^4}$, the actual word's rational entrance has
residue $T^{22}(x)$, while the pinned entrance has residue $x$.
No new physical query or member filtering is performed. Properness of
the original observed carrier therefore remains unchanged.

Expected branch: W absorbs much or all of the observed bit-policy success.
If W closes all answers, export that exact finite arithmetic certificate
and the answer-free integer control; no adaptive advantage follows.
If W leaves candidates, retain their trajectories and V/R failures.
If R survivors remain, preserve their full physical keys and closing
residual; the next debt is another necessary predicate or proper query.
Closing equality triggers independent cycle audit. Any pin/count/trace
discrepancy stops the affected claim. Partial output retains evaluated keys.
No larger row panel is queued by any branch.

Tool `tools/probe_tra_scalar.py`; runner `tools/run_tra_scalar.zsh`.
Launch `screen -dmS tra-scalar-01 /bin/zsh tools/run_tra_scalar.zsh`.
Outputs under `working_data/tractable-row-atlas/TRA-scalar-01`:
answers CSV, candidate trajectories JSONL, events, checkpoint and log.
Caps: 60 s, 16 MiB, 3 GiB RSS. Deterministic, no seed. Check/flush
every 64 answers, at most every 1.5 seconds. Input digests are recorded.
Check `tail -n 2 working_data/tractable-row-atlas/TRA-scalar-01.log`.
