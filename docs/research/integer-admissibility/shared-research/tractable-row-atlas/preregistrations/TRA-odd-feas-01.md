# Odd-Suffix Feasibility 01

Date: 2026-09-09. Status: preregistered before evaluation.
Authorization: user requested a quick fixed-slack feasibility check and a run
if clear. Governing branches: work Entry 39, OS-F / OS-E / OS-N.

First record a conservative analytic feasibility ceiling from TRA-S52a.
Using 1<lambda_3<8/5 gives RateGap>1/104, DefRate<11/8,
2lambda_3+1/2<37/10 and OddConst(S)<=137/20 for S=0,1.
For slack <=5 this yields n<9902.88+7443.8 log_2(n), hence n<262144:
at that endpoint the right side is smaller and its derivative is <1
thereafter. This is a sufficient global domain, not a sharp cutoff.
A naive full row scan up to that ceiling is not authorized as a quick job.

Run a bounded exact pilot on every positive coprime row 5<=n<=512,
n/2<u<n, D>1; k>=1, odd suffix length m>=2, slack ell=1,...,5,
surplus S=0,1. All k,m allowed by hidden length, critical type and exact
hidden peak bounds are included, not an arbitrary rank panel.
No canonical/properness filter precedes saving a component survivor.

For U=2k+m+3, N=3k+7+m+ell, q=n-N and A=u-U-S, require A>=1
and a possible first-critical length q0 in {L-A,L+1-A}, where
L=n+u-floor(log_2 D), q0>=A and q>=q0+S.
Use positive parameters b,j with 3^(2k+2)j-2^(m+5)b=1,
x=(3^(m+1)b-1)/2^ell. Enumerate b exactly by CRT:
b=-2^(-m-5) mod 3^(2k+2), b=3^(-m-1) mod 2^ell.
Both hidden peaks must be <=V:
6*9^k*j-10<=V and 3^(m+1)*b-1<=V.
Replay accepted histories and the forced q-bit component from x. Classify
first component failure by weight, critical weight, window, surplus entrance
congruence; save any survivor with both full histories and canonical checks.
A closure equality pauses for independent audit. Properness is not inferred.

Resource ceiling: 45 seconds, 128 MiB durable output, 3 GiB RSS, 10000
integer replays. Exact deterministic arithmetic; no sampling or seed.
Stream contexts with nonempty parameter progressions and all tested paths;
write per-length count CSV, events and checkpoint at most 1.5 seconds apart.
Preserve current n,u,k,m,ell,S,b and aggregate counters on early stop.

Outcomes: an empty completed pilot excludes only n<=512; keep n>512
unexamined and assess the measured cost before any larger authorization.
A surviving component exports exact paths, prior failures and no-bypass
premises to OS-F; no actual proper carrier claim without its certificates.
A cap exports partial coverage and pending progression to OS-N. An identity
failure invalidates downstream conclusions until repaired. No automatic
large-domain continuation, threshold tuning or cone enumeration.

Launch: screen -dmS tra-odd-feas-01 /bin/zsh tools/run_tra_odd_feas.zsh.
Status: tail -n 3 working_data/tractable-row-atlas/TRA-odd-feas-01.log.
Tool: tools/probe_tra_odd_feas.py. Outputs use exclusive prefix
TRA-odd-feas-01 under working_data/tractable-row-atlas. Record one summary
in the shared TRA-c01-01-summary.md and one ledger entry after completion.
