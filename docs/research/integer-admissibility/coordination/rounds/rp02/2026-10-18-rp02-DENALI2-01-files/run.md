# DENALI2/01 bounded supporting checks

## Preregistration A — exact prefix boundary and entropy certificate

Status: preregistered before execution. Supports the candidate finite universal
legal-prefix lemma in DENALI2/01 Entries 4–5. This is a finite diagnostic of
definitions and a reproducible integer certificate, not a proof by enumeration.

**Discriminator.** Does the phase-cell prefix definition include every actual
zero-height-root prefix, including a final partial zero gap? Does the exact
mechanical incidence bound `ceil(bu/n)` hold? Do the two integer power
comparisons certify the analytic entropy margin above 1/5?

**Fixed domain.** Coprime rows `2 <= u <= 8`, `1 <= z < u`,
`D = 2^(u+z)-3^u > 1`; all nonnegative zero-gap compositions of z into u
parts whose reconstructed maximum-root bridge is nonnegative. For each bridge,
all zero-height odd roots and physical lengths `1 <= b <= min(6,n)`.
For each row/length also examine every rank and every binary prefix starting
with one, at most `2^(b-1)` prefixes. This domain will not be enlarged after
a nonfiring or successful check.

**Predicates.** Exact phase-cell constancy of `M_i`, equality between direct
local legal-prefix feasibility and the condition `L_i=M_i-d_i >= 0`,
`b <= M_k`; inclusion of actual prefixes; and incidence at each physical odd
phase. Check `3^12 > 2^19`, `7^26 < 2^73`, and
`791/3952 > 1/5` by integer arithmetic. No floating-point certificate,
full-D search, empirical onset, or theorem adoption is inferred.

**Command.** From this artifact directory:
`python check_prefix.py`.
Python standard library only, one process, no network/installation, expected
under 10 seconds, hard wall limit 60 seconds and no more than 10,000 legal
bridges, 5,000,000 checked prefix instances or 5,000,000 tested phase/word
instances. Stop and report if any bound is exceeded or counterexample occurs.
The script reports its environment, counters, integer certificates and any
counterexample to `check_results.json`; no random seed is needed.

**Checkpoint and successor.** A failed condition pauses the affected lemma and
exports the first exact row/root/prefix counterexample. A clean result only
supports the finite definitions; continue the analytic proof and independent
semantic review. Do not launch a larger panel or estimate the Wu–Wang onset.

## Execution outcome

Passed within the fixed domain in about 0.07 seconds; no domain expansion.
Nine rows; 796 legal bridges; 3,243 phase/word instances; 16,069 actual prefix
instances; 35,952 incidence instances. No counterexample was found.
The exact certificates are 3^12 = 531441 > 524288 = 2^19 and
7^26 = 9387480337647754305649 < 9444732965739290427392 = 2^73;
791*5 - 3952 = 3 > 0. Environment and counters are retained in
[check_results.json](check_results.json). These checks support the finite
encoding; they neither prove the asymptotic theorem nor establish full-D.
The analytic proof and independent semantic review are in DENALI2/01 Entry 5.
