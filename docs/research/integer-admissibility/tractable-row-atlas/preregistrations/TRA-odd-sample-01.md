# Larger-Row Odd-Suffix Sample 01

Date: 2026-09-09. Status: preregistered before sampling.
Authorization: user requested a little larger-n sampling for the same pattern.
Governing branches: Entry 39 OS-F/OS-N; Entry 40's pilot boundary.

Seed 20260909. Select six distinct lengths uniformly without replacement
in each band [309,512], [513,1024], [1025,2048], [2049,4096],
[4097,8192], [8193,16384], [16385,32768], [32769,65536],
[65537,131072], [131073,262143]. At each length select the two largest
u with n/2<u<n, gcd(n,u)=1 and 2^n-3^u>1. This deliberately favors
near-boundary rows; it is not a uniform row sample. Persist the full planned
length schedule before evaluating row predicates; visit round-robin by band.

First apply an exact conservative row gate from TRA-S52 and critical
geometry. Let d=n-floor(log_2 D), so d_2<d. With M=2k+m,
ell<=5 and surplus<=1, necessarily
M>=max(4,floor((u-10-d)/2)+1), M<=1232+143d.
The upper follows from RateGap>1/104, DefRate<11/8 and
OddConst<=137/20. If the interval is empty, reject this sampled row's
entire declared fixed-slack family by that necessary gate. Report this
separately from sampled component failures.

For each row passing that gate, sample up to 64 distinct pairs: draw M
uniformly from the displayed interval (also truncate by M<=u-4 and
M<=n-11), then k uniformly from 1..floor((M-2)/2), and set m=M-2k.
At most 1024 draws per row; preserve duplicates/attempt counters.
Every sampled pair receives all ell=1..5 and surplus=0,1 tests.
Use the exact first-critical type gate and integer CRT/hidden-peak sieve
from TRA-odd-feas-01. If a parameter progression has <=8 entries, replay
all; otherwise sample eight distinct indices uniformly by the same RNG.
Preserve progression size and sampled indices. No untested history is
inferred to fail. Replay the actual hidden path and forced component;
record every component survivor for later prior/properness validation.
A closure match pauses for independent audit.

Cap 45 seconds, 128 MiB, 3 GiB RSS, 10000 histories. Deterministic seed;
stream all row gates and all sampled subcontexts to CSV, full replays to
JSONL, counters and RNG state to checkpoint every <=1.5 seconds. On a cap,
preserve pending row/pair/progression and the unvisited schedule.

Branches: a component survivor exports its exact word/state/type/residue
record to OS-F; no proper hard carrier is claimed. All sampled failures
support only the sampled domain; exact row-gate rejections are distinguished.
No nonempty integer progression is a non-firing history sample, not evidence
for a component failure rate. A cap preserves partial domains under OS-N.
No automatic enlarged sample or search follows this run.

Tool tools/probe_tra_odd_sample.py; wrapper tools/run_tra_odd_sample.zsh.
Launch screen -dmS tra-odd-sample-01 /bin/zsh tools/run_tra_odd_sample.zsh.
Status tail -n 3 working_data/tractable-row-atlas/TRA-odd-sample-01.log.
Exclusive output prefix TRA-odd-sample-01 under working_data/tractable-row-atlas.
Use the shared manifest and one ledger entry at round completion.
