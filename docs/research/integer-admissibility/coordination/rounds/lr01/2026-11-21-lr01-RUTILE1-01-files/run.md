# RUTILE1 fixed correction-capacity checks

## Preregistration — 2026-11-21, America/Los_Angeles

Owning work: [RUTILE1/01](../2026-11-21-lr01-RUTILE1-01-work.md).
Authorization: standing bounded connected-research allowance for active LR01.
This is fixed exact arithmetic for a proposed analytic implication, not a
trajectory search, inverse-tree search, basin census or test of target attainment.

Question: does the descent-destination correction decomposition force any
low valuation-(2,1) centers on the conditional 485/306 carrier, and does its
uniform capacity improve the stated SRRA-R5 bound without claiming exclusion?

Inputs: row (485,306); M_B=2256663; three hypothetical minima 90007, 94007,
96007, all in the necessary SRRA-R4 residue classes and carrier interval.
No actual trajectory is claimed for these conditional strata. Evaluate each
candidate integer K=0,...,153, representing the number of actual descending
valuation-two destinations below H=(4m−1)/3. All calculations comparing
correction capacities with the required quarter-alignment correction use
Python standard-library Fraction; decimal logs are for display only.

Discriminators:
1. Determine the least K whose proved relaxed capacity reaches the necessary
   correction (if any). Positive least K is a conditional occupancy theorem
   once the analytic proof is independently checked.
2. Compare maximal relaxed capacity with the required correction and SRRA-R5.
   A surplus means this bound does not exclude that stratum. A deficit would
   require proof audit before any exclusion claim.
3. Preserve exact rational inputs, classifications and decimal display values.
   No larger scan or trajectory search follows automatically.

Limits: three strata, 154 K values each, exact integers of at most a few
thousand digits, at most 30 seconds, no external processes or dependencies.
Python standard library only. Script writes one JSONL checkpoint after each
stratum and prints progress immediately. An interruption leaves completed
strata and no implied coverage of unprocessed ones.

Command (from the matching files directory):
```sh
python -u correction_capacity.py
```
Equivalent platform execution is the tool's bounded exec session; output
streaming and persisted per-stratum checkpoints satisfy the connected-work
exception to the repository's detached-launch default.

Artifacts: correction_capacity.py; correction-capacity.jsonl.
Outcome and environment to be appended after execution.

## Completed first fixed check

Python 3.12.14; Linux x86_64; standard library only. All three strata and
462 K cases completed in under one second. Exact RU1.19 implications give
K at least 15, 40, 53 at m=90007, 94007, 96007. The relaxed maxima exceed
the required correction and are below SRRA-R5 at the same m. No native
trajectory or attainment was tested. Output: correction-capacity.jsonl.

## Preregistered refinement of the same fixed check

The analytic proof now supplies K<=130 from short chronological chains
and selected residues {7,31,43} modulo48. Re-evaluate the same three m
values using these two stronger proved constraints, K=0,...,130, at most
393 cases and 30 seconds. Retain the first result unchanged. A separate
canonical-root/arrival-height argument excludes m>=95414, so m=96007 is
now only a vacuous-antecedent arithmetic diagnostic. The other two strata
have unproved feasibility; none is a claimed target survivor.

The refined script imports only Fraction/log helpers from the first script
and writes correction-capacity-refined.jsonl, one flushed record per
stratum. Same outcome branches: occupancy implication if lower K positive;
no exclusion if maximum capacity still exceeds required correction. This
does not authorize any new trajectory sample or further parameter scan.

Command: python -u refined_capacity.py

## Completed refined check

All three strata and 393 K cases completed in under one second, same Python
environment. The exact necessary counts remain 15, 40, 53. All refined
maximal capacities are below their preceding relaxed maxima and above the
required correction. The two not-yet-excluded strata remain conditional,
not attained. All thresholds, retained fractions and comparison results are
in correction-capacity-refined.jsonl. No trajectory search was run.

## Strongest-prior correction and preregistered exact reproduction

An independent review subsequently supplied a stronger complete source-floor
bound: the first 87 odd sources are at least M_B, the first 160 are at least
M_A=191069, and all 306 are at least m. Thus the bound is
A(M_B)^87 A(M_A)^73 A(m)^146, with A(s)=1+1/(3s).
The reviewer reported that a single separator m=80000 proves the entire
positive-K firing region of RU1.19 is already excluded by this stronger
prior. This is preregistration of an exact reproduction, not a claim that
the separator comparison was first discovered after preregistration.

Fixed input: m=80000, M_A=191069, M_B=2256663, theta=3^306/2^485.
Discriminator: verify source-floor bound < required correction < K=0
capacity at this one point, plus the two integer power comparisons used in
the finite-future odd-count proofs. Monotonicity then gives the universal
absorption result; no grid or trajectory is evaluated. A failed comparison
would withdraw the absorption claim pending analytic repair.

Limits: one separator, five exact comparisons, Python standard-library
Fraction, under 30 seconds. Retain exact fractions and display decimals in
source-floor-separator.json. Preserve both preceding capacity outputs as
historical diagnostics; their feasibility labels are superseded by this
entry, because all three m values are already excluded.

Command: python -u source_floor_separator.py


## Completed strongest-prior reproduction

All five exact comparisons passed in under one second, Python 3.12.14,
Linux x86_64, standard library only. The single separator proves absorption
throughout the positive-K firing region by monotonicity; no parameter scan
or native trajectory was evaluated. All three earlier diagnostic strata
are excluded by the stronger inherited source-floor allocation. Earlier
raw files remain unchanged and their scientific interpretation is superseded.

## Preregistered fixed consumer of CHERT1's marked mass

Source: CHERT1/01 section7, blob c19219c9ce6275f2b4c0ea295e7e692f59dfa68d,
particularly CH1.18's nine explicit (start,low-source-count) pairs. This
is direct uptake of the lead's packet proof and the finite source-floor
corollary, not a new enumeration of packet options or an independent proof
of the nine-group certificate.

Question: all marked bad sources and every complete eligible packet start
below T=2^17<M_A, hence after the first160 odd sources. Does replacing the
next73 baseline A_T factors by A_M_A in CH1.18 certify a thirteen-percent
discounted bad-source mass? Formula:
Ustar=A_MB^87 A_MA^73 A_T^51 A_H^9 product of the nine run factors, H=2^20.

One fixed case only. Verify exactly Ustar=U(A_MA/A_T)^73 and
Ustar-1 < (87/100)(R-1)/R for R=(3+theta)/(4theta); verify the nine source
costs sum to95. If these comparisons fail, retain only the symbolic
consumer and the already proved six-percent CHERT bound. No threshold
sweep, packet optimization, path search or basin computation is authorized.

Limits: three exact comparisons, standard-library Fraction, under30seconds.
Preserve the formulas and exact fractions in reset-mass-consumer.json;
decimal logs are display only. Command: python -u reset_mass_consumer.py

## Completed fixed reset-mass consumer

All three exact comparisons passed in under one second, Python3.12.14,
Linuxx86_64, standard library only. The thirteen-percent certificate agrees
with CHERT1's subsequently read CH1-D+ (final work blob
 d14940886645ec48505cdcd2fd88ea43220a3bc2). This is a reproduction and
consumer, not a second packet-population proof. No parameter panel,
channel enumeration, target trajectory or external process was run.
