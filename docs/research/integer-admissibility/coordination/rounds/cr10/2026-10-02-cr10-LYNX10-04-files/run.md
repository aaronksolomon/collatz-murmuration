# LYNX10 FE-1 preregistration and completed receipt

Owner: LYNX10. Active assignment: CR10 r2 scale/nonreuse.
Targets: [FE/R1 and DC/R0](../2026-10-02-cr10-LYNX10-05-prop.md).
Current status: **completed once**; see the appended receipt. The original preregistration follows unchanged.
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

<a id="completed"></a>
## Completed execution receipt — 2026-10-02 13:48 -0700

The preregistration was published at commit `9d889a466e24bfbee699664f6789f7666141aa00`; the exact [source](code/finite_entry_check.py) was published at `3b1b0d8f305d271a3da99cc5dfe35c6e7c7e3ec4` before execution. Its remote Git blob was checked against the intended local bytes. One synchronous standard-library run started at `2026-10-02T20:48:14.082169+00:00` and completed with **no failed assertion, exception or cap termination**. There was no parameter revision, silent restart or expanded second run.

Environment: Python 3.13.5, Linux x86_64. Recorded runtime: 0.06804508000004716 seconds, below the 35-second internal and 45-second host caps. Terminal visits: **23,792**, comprising 20,480 actual physical steps and 3,312 abstract ordered-pair checks, below 40,000. Of 1,226 legal positive-row prefixes, 1,223 exceeded the mechanical entrance ceiling. The remaining **three** satisfied FE's hypotheses: one coprime and two noncoprime-sheet downward blocks. They passed 216 exact prefix-envelope assertions, the support/mass gate, and the absolute forward-core inequality.

The 96 abstract parameter sets included 28 with integral B and 16 with an empty core. Their 1,900 admitted affine edges passed the directed-core, strict-descent and rounded-cap checks. These are arithmetic controls only, not actual Collatz parent graphs or proof of a trajectory's existence.

### Exact witness and omission boundaries

- The coprime actual block is `27 -> 23` with `(n,u)=(59,37)`, `h=7`, `k=5`, `b=3` and 33 occupied columns. It is an actual finite integer itinerary, not a supplied positive-zero parent.
- The first full-sheet actual block is `47 -> 46` with `(n,u)=(54,34)` and gcd 2. Its even endpoint is valid for FE, but does **not** supply a DC graph edge or a following legal block beginning `11`. Two full-sheet FE cases were counted; the JSON retains the first witness of that class.
- Dropping the entrance ceiling admits `7 -> 5` at `(n,u)=(7,4)` with mechanical root `101/47`, which violates the proposed height-zero envelope.
- Dropping that ceiling also admits `107 -> 5` at `(n,u)=(60,35)`, with mechanical root `5095/1909`. Its zero run has five transitions while `2k=4`, so the open-flat conclusion without the entrance hypothesis fails. This is a scoped omission control, not a counterexample to FE or SC.

**Coverage gaps:** the registered panel found no qualifying upward block, no actual high-band descent case, and no terminal-at-most-two omission witness with the licensed entrance ceiling. All three qualifying actual blocks were downward and started within the absolute core. The run therefore does not empirically certify those missing strata or the necessity of the terminal hypothesis; their stated theorem scopes rely on the proofs. No grid enlargement was used to conceal these gaps. No common positive-zero parent, recurrent component, or long contained-block chain was realized.

### Evidence and byte verification

Final [evidence JSON](evidence/finite-entry.json) published at commit `b55223e288dd397a044ac202ec6251874154655d`.

- Source Git blob: `d8e94cfca466728f61a74f35c6f6fd30c1fce9ed`.
- Source SHA-256: `15741d28dbe4e167efffdf8cde5d6f42586b0bc07afa19143247c7e66cc1325a`.
- Evidence Git blob: `e62ba5824fb3df5d77cae566a6e2f856e4f4793c`.
- Evidence SHA-256: `51525e74f83696e8c6dee264617ec47e2bc087a239ae7a344038efe316d26bef`.

Source and final evidence bytes match their remote Git blobs exactly. Local files remain under `/mnt/data/lynx10_fe1`; the intermediate checkpoint is local-only and is superseded by the final `completed` JSON. No computation or background process remains running. The evidence supports implementation, not independent theorem acceptance; FE/R1 and DC/R0 require their own semantic review.
