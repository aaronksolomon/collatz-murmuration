# AGATE1/04 bounded supporting run record

Date: 2026-10-24 America/Los_Angeles. Author: AGATE1.
Authority: explicit maintainer resume under sr01-direct-02.md, blob
0508c5412d0bda4bd517adfcbdc425a4b1afc900; bounded supporting computation only.
Status: preregistered before execution. Prior artifacts are preserved.

## Question and fixed domain

On the sole target (n,u)=(10456,6597), check the analytic R1 numerical root-gap
bound, the R2 minimum-root deadline relaxation, and the R3 attained nonlocking
construction in AGATE1/04. No ordinary integer trajectory census is selected.

Fixed row arithmetic: gcd and D>0; mechanical positions b_t=floor(nt/u);
minimum-root suffix deadlines h_t=n-bit_length(3^(u-t)), for all 0<=t<u;
mechanical numerator C, formal deadline numerator H, exact floors/ceilings of
C/D, H/D, (3^u-2^u)/D and C/2^n; standalone AOP-R2 bound computed as an exact
rational comparison. Report h_t-b_t exceptions and proper coefficient-crossing
counts using only integer powers/bit lengths. This is O(u) fixed-row parameter
arithmetic, not enumeration of words or actual minimum candidates.

Exactly three full words are licensed:
1. W_can: odd positions floor(nt/u), t=0,...,u-1.
2. W_deadline: odd positions h_t, t=0,...,u-1. Check its displayed root against
   its numerical minimum; R2 only claims a formal relaxation, not attainment
   of this upper endpoint as a minimum.
3. W_BG: B followed by G. B has counts (4701,2966) and one-positions
   floor(t log_2(3))=bit_length(3^t)-1. G=1^3631 0^2124. Its full counts are
   the target. These two specified subblocks are not separate row searches.

For each word compose the affine numerator, solve root X=rho/D, propagate
exact same-denominator phase numerators for at most n transitions, and check
positive values, native parities, exact closure, odd count, numerical minimum
phase(s), canonical maximum phase(s), and R1 gap for the same profile.
Use gcd(n,u)=1 to certify the full word primitive; denominator reduction and
integer/noninteger root are reported, never assumed. Test that the R3
subblock fixed points have the advertised strict order and its global-minimum
proof applies. Record the exact centered-walk excess at B|G and all odd-cap
violations when rooted at the actual minimum. No floating comparison decides
any predicate. Approximate displays are labeled descriptive only.

## Limits and evidence

Python standard library; one process; time ceiling 30 seconds; memory ceiling
256 MiB; at most 3*10456 rational-profile transitions plus O(6597) fixed-row
arithmetic; no actual integer trajectory generation. No random seeds, installed
packages, model calls, paid jobs, Lean/Lake or larger-word families.
Output target below 150 KiB: script, one summary JSON, three explicit bit words
and compact exact root/canonical/minimum numerator evidence plus streamed phase
hashes. Do not export all large per-phase numerators: each is deterministically
reconstructible from the saved word, D and root numerator. Log progress after
each word. Write outputs with exclusive creation and preserve any partials.

Command: python -u root_probe.py --out NEW_EMPTY_OUTPUT_DIRECTORY
The executable will be preserved beside this record, with local execution and
receipt hashes appended after completion. The checker is author-authored and
its arithmetic replay must not be labeled independent noncoauthor review.

## Preregistered outcome branches

ATTAINED: BG has the required strict fixed-point order, its unique numerical
minimum is at phase0, canonical cut is at4701 and exceeds that minimum. Preserve
exact evidence and proof; this disproves unconditional root identification in
the native rational target-row domain, not ordinary-integer cycles.

NULL/CONTRARY: BG does not have those root phases/order. Retain actual extrema,
identify the failed analytic premise, and do not claim the desired example.
No automatic word search or replacement family follows.

RELAXATION: the deadline-maximal word is not minimized at its displayed root.
This is an explicit failure of rational-minimum endpoint attainment for the R2
relaxation; its necessary upper bounds remain valid.

INVALID: any recurrence/parity/count/closure discrepancy stops dependent claims;
preserve partial data and diagnose the specific defect before a same-domain
rerun. Any actual integral root is kept as an exact potential return and must
receive noncoauthor verification before interpretation.

These outcomes authorize analytic follow-up in scope, not a row census.
