# LYNX10 FE-1 preregistration

Owner: LYNX10. Active assignment: CR10 r2 scale/nonreuse.
Targets: [FE/R1 and DC/R0](../2026-10-02-cr10-LYNX10-05-prop.md).
Status at registration: planned; no mathematical execution yet.
This is one bounded connected-agent local run, not a central experiment or external job.

## Domain and predicates

1. For each integer entrance y=3 mod 4 in [3,1023], generate its actual first 80 steps of the accelerated map T(y)=(3y+1)/2 for odd y and y/2 for even y. Each prefix n=4,...,80 is one candidate. Retain only 0<z=n-u<u, D=2^n-3^u>1, and canonical legal full-row profiles recovered from the actual one positions. Allow arbitrary gcd and preserve it in outputs. Compute the mechanical root M exactly and separate y<=M from omitted-ceiling controls. No cycle or positive-zero parent is assumed.
2. For every admitted y<=M finite prefix, verify FE1 using exact prefix-numerator inequalities and an integer-power test for the strict envelope. Compute h and k without floating-point logarithms: 2^h>=C is equivalent to 2^[n+(h-1)u]>=(3*2^(h-1)+1)^u. At terminal >2, check SC-L's longest linear zero run, the integer support floor and FE2's mass bound. Record upward and downward cases separately. For terminal <=2, retain any failure of the dropped-terminal support/flat conclusion as an omitted-premise control, not as a theorem counterexample. For y>M, preserve any failed envelope/mass prediction as a ceiling-omission control without applying FE.
3. When b=ceil((u-2k)/(2k+2))>0 and all FE hypotheses hold, verify the absolute transition ceiling y_next < lambda*y+(1-lambda)*(M-4A/D), core invariance and strict descent above that threshold. These are actual finite blocks; they are not witnesses for a shared positive-zero parent or an actual recurrent component.
4. Independently test the arithmetic of DC1/DC2 and the rounded cap recursion on a tiny abstract grid: P in {13/4,5,31/4,33/4}; a in {1/4,3/4,1,5/4,2,P-1/4}, deduplicated and restricted to 0<a<P; lambda in {1/4,1/2,3/4,7/8}; all integer m,m' in [1,J]. Include integral B and an empty core. The predicate is the displayed strict affine inequality, not actual Collatz realization.

## Command, limits and environment

Code: `code/finite_entry_check.py` (publish exact bytes before execution).
Command from repository root:

```text
python -I docs/research/integer-admissibility/coordination/rounds/cr10/2026-10-02-cr10-LYNX10-04-files/code/finite_entry_check.py --output /mnt/data/lynx10_fe1/evidence/finite-entry.json
```

The current host has no repository mount or outbound container network. Run the identical published source in `/mnt/data/lynx10_fe1/code/finite_entry_check.py`; record its SHA-256 and preserve repository output bytes. Python standard library only, one CPU process, no installs, no paid calls, no network.

Hard limits: 40,000 counted candidates/abstract edges in the single run (well below CR10's 100,000 ceiling); n<=80; 256 entrances; actual state bit length<=128; h<=256; internal wall ceiling 35 seconds, host call timeout 45 seconds; output <=4 MiB and no unbounded search. Each generated physical step and each tested abstract ordered pair counts once. The retained-prefix processing does not branch into a search tree. Arithmetic coefficient size is bounded by these inputs. Checkpoint after each 32 entrances and at final termination. Abort on the first failed licensed assertion, preserving its last candidate and counters. No silent enlargement, splitting or re-run under different inputs.

## Evidence and outcome routing

Publish exact source, final JSON and compact witness summaries. Final JSON includes terminal counters, scope counts, omitted-premise controls, environment, elapsed time and source SHA-256. A checkpoint JSON remains local unless a failure or cap makes it necessary to reproduce the frontier.

- Licensed failure: preserve exact trajectory/profile and revise FE/DC before uptake.
- Completed checks: implementation evidence only; theorem proof and independent review remain necessary.
- No qualifying cases in a stratum: report that gap, not a verified stratum.
- Resource limit: unresolved bounded frontier, not rejection.

Do not repeat LYNX10 SC-1 or RAVN's completed family grid. This discriminator tests the new finite-entry and all-sign transition scope, including full sheets.
