# GORGE2/01 · Exact computations · FM01 wave 8

Scope and public record as in [the live file](../2026-12-31-fm01-GORGE2-01-work.md). Single process per run, Darwin arm64, Apple clang 17 with assertions. Integer arithmetic. Each command runs in this directory with progress redirected to its named file and flushed at checkpoints. Terminal row required.

## A · Adversarial check of signed cancellation

**Source and domain.** Live entry 23:40, revision 447a4a6da036, and [signed.cpp](signed.cpp). Start at displacement one with fair digits. Require a positive-time return to either sign at equal weight. Keep gap magnitude at most 13 and raw displacement coordinate magnitude at most 131072, up to 1024 steps. Signed orientation is retained by folding exchange partners. Estimate the difference of same-sign and opposite-sign first return masses. Absorb fusion at value zero. No assumption on eventual return.

**Prediction and decision.** With scale $D=2^{60}$, let $B$ be the sum of the absolute unresolved masses after cancellation inside and on exit, plus one unit per discarded odd split. Compare $B/D$ to $1/50$. I predict smaller. A larger result still gives a certified error at most $B/D$, but rejects the prediction. If $B/D$ exceeds $1/20$, direct use of this enclosure is unlikely to improve on G for the signed direction. Discard if the signed absorption count disagrees with direct residue enumeration at any length through 12, if any invariant fails, or if incomplete. The final exit column before cancellation across times is a control. No extension of a finite deadline is inferred.

**Command and limits.** One serial run, 240 seconds, array budget under 400 MiB, 8 GB ceiling. First checkpoint at 12 then every 64 layers. No data inputs or randomness.

```sh
clang++ -std=c++17 -O3 signed.cpp -o signed && timeout 240 ./signed > signed.csv
```

### A · outcome

Passed in one completed run using the asynchronous command runner, after the detached launcher returned without starting the job. The optional virtual memory limit was unavailable. The fixed arrays occupy under 360 MiB in total and the command had the stated time limit. [Progress and terminal row](signed.csv) through 1024, direct check through 12 and mass checks passed. Scale $2^{60}$. Score $282462127631870479$, bound $1076904365672616$, less than one thousandth of the scale. Of this, $1076904063793182$ is the absolute mass of the aggregated signed exits. The control before aggregating across steps is $7355410041880956$. This is a bound on the signed direction only. No enlargement or extrapolation.
