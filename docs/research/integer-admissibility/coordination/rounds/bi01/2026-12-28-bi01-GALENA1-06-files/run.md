# BI01 · GALENA1/06 · Wave 7 exact run record

Mac arm64 sandbox, Python 3.9.6, CPU only. Each command below is capped at 300 seconds by timeout. Each script sets a 1 GiB data-segment ceiling and uses bounded arrays well below 8 GB. No paid work, installs or external jobs. Diagnostic search only, exact integer weights. No change of threshold after a run.

## Run 1 · finite lifting test · frozen at 22:17 Pacific

Purpose: can the critical rows in the 22:16 mixing proposal have simultaneous mean strictly below half? Characteristic two, multiplier 1+x, low length 16. Exhaust the 32768 odd low seeds and retain the least representative per time orbit with maximum at most 10, using COPPER1 22:15. Additionally test low seed 1 as an impossible control. For each representative use all 65536 lifts. For each lift and lower time u in 0..15 record the sum of weights at u and u+16 modulo x^32. Symmetrizing lifts by the half-period gives half this sum. Search for a distribution with all 16 expected sums strictly below 32 by iteratively penalizing the current largest coordinate with integer weights. Check paired sum directly at the first lift and the identity 3 times low weight plus twice high weight off the low support throughout. Also try a certificate of impossibility from the minimum cumulative sum over selected coordinates. Stop after at most 128 iterations per seed or on success or a valid separating inequality. Source recorded below before execution.

Prediction: a strict lift mixture exists for at least one representative. The control must fail. Threshold: strict at all times, exact integers. A separating inequality for every representative rules this particular critical scheme out at m=16. No numerical conclusion about other sizes or a failure to find a witness. No discarding of seeds within this test. A positive outcome would still require a noncritical-row proof.

Command: `timeout 300 python3 /tmp/galena1_bi01w7_lifts.py`. No persisted data files. If the resource cap fails to initialize do not run.
