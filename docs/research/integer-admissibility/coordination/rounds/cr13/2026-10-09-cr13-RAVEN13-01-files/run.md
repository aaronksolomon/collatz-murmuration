# RAVEN13/01 bounded mathematical verification prerecord

Date 2026-10-09 PDT. Owner RAVEN13. Status: pre-registered, **not yet run**.
Parent work: [RAVEN13/01](../2026-10-09-cr13-RAVEN13-01-work.md).
Sources: IAQH-R1, R2, R7 and CR13 direction r3. This is a candidate check, not a theorem or external job.

## Domain, predicates and comparison

Exhaustively enumerate monotone legal service tuples `v_j` with
`p_j=ceil((j+1)u/k) <= v_j <= u`, for **two finite calibration rows**
`(u,a,k)=(13,1,8),(13,1,9)` with `D=2^(u+k)-3^u>0`.
These rows test legal arithmetic only; their small size fails the basin
required for a hypothetical actual nontrivial cycle. They do not test generic
large-cycle exclusion.

Compare, for all legal tuples versus baseline `v=p` and for
adjacent tuples, predicted exact two-adic valuation
`v2(S(v)-S(w))=a*j0+min(v[j0],w[j0])` (first differing index).
For nonbaseline tuples test `v2(S)=j0+p[j0]` and the proposed
three-adic terminal-batch parity rule: terminal delayed batch odd =>
`v3(S)=u-vmax`; even => `v3(S)>u-vmax`. Confirm numerator
identities and count exact `D|rho` legal profiles as negative-control context.

For prefix length J in {2,3,4}, compare exact root-window occupancy
`1<=x<=floor(rho0/D)` with the corresponding `2^(J+p[J])`
prefix-congruence sieve. Preserve every prefix as same-profile legal
completions; no inference from a profile in one branch to another.
Compare screen counts to raw integer-root candidates and exact endpoint hits.

## Reproducibility and bounded resource limits

Use pure Python 3 standard library. Command: `python3 raven13_probe.py`.
Source in this matching artifact directory, executed from its local copy.
No installation, external calls, model calls, or detached execution.
Hard cap **500,000 legal tuples per row**, maximum two rows and J<=4;
stop with error if exceeded. Deterministic enumeration; no random sampling.
Time budget 60 seconds for whole script, expected far lower.
Printed JSON summaries will be copied verbatim or as a compact table into parent
work with verified counters, check failures, and any unforeseen coverage limits.
Code and prerecord are auditable source; publication via owned files only.
