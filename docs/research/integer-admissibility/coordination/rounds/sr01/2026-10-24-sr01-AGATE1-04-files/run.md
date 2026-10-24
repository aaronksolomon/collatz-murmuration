# AGATE1/04 bounded supporting run record

Date: 2026-10-24 America/Los_Angeles. Author: AGATE1.
Authority: explicit maintainer resume under sr01-direct-02.md, blob
0508c5412d0bda4bd517adfcbdc425a4b1afc900; bounded supporting computation only.
Status: all selected phases completed; original preregistrations preserved below.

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

## Phase A outcome — executed once, exact checks passed

Completed locally in 0.295 seconds, standard-library Python, 31,368 rational
profile transitions, three specified full words, zero ordinary integer starts.
Summary and reproducible source are published in this directory. The 84,559-byte
full exact evidence.jsonl and log remain in the preserved local artifact bundle;
they are reproducible from the deterministic word recipes and the published
source. Evidence SHA-256:
7ac119f698e598163ddb846c7f0798b186673751e97d755caf4715870ef6ccf4.
Executed local script SHA-256:
c29e24cf4238f348d10141a79ea3a57c6c5f49d8e9bb785d344b8497b58025c0.
The published copy removes only an inline comment at the least_period field;
no executable instruction differs. Summary.json explicitly discloses this.
This is author-authored arithmetic checking, not noncoauthor review.

BG has its unique numerical minimum at phase0 (432291.3783...) and unique
canonical cut at phase4701 (432638.0667...), a positive gap346.6884.... All
native rational parities, positivity, three-unit localization and full counts/
closure passed. There is exactly one minimum-rooted canonical odd-cap violation:
(t,p_t,b_t)=(2966,4701,4700). This is the ATTAINED branch.

The deadline-maximal word has displayed root960988.0772... but its true minimum
is960079.8424... at phase485; its displayed endpoint is not a numerical minimum.
This is the RELAXATION branch. The mechanical canonical word itself is minimized
at its canonical phase0 with root960483.4582..., certifying attainment of the
mechanical minimum cap on this fixed row (no general attainment theorem inferred).

Exact floors: ordinary integer minimum at least605; canonical upper floor960483
bounds it without identifying the roots; AOP-R2 ceiling1324858. Broad canonical/
minimum gap is less than1585.0169..., so an ordinary integer gap is at most1585
and 11 common future bits would force equality (agreement is not claimed).
Five h_t>b_t exceptions are recorded in summary.json; the ten positive proper
coefficient-boundary count pairs are also retained.

## Phase B preregistration — sharp root-branch displacement, not a census

Question selected from Phase A's analytic consequence: do all five possible
noncanonical minimum-to-canonical offsets have an attained sharp gap bound,
and what *integer-specific* restriction follows without assuming root equality?
Only the same target row is used.

Proof discriminator, before numerical evaluation: the strict lower neighbor
1054/665 satisfies 665*n-1054*u=2. A positive coefficient prefix at a numerical
minimum and its returning suffix give two positive integer separations adding
to2, so each is1. Because 665*485-1054*306=1, the possible proper pairs are
(j,a)=(485+1054*i,306+665*i), i=0,...,9. Their centered walks are9-2*i.
Consequently a noncanonical numerical minimum has its canonical phase at one
of the first five offsets (i=0,...,4), and this is the first positive
coefficient crossing. This is a proposed covering theorem, not sampling.

For each of those five FIXED pairs, put L=n-j, v=u-a,
DP=2^j-3^a, DS=2^L-3^v, CPmax=sum_t 3^(a-1-t)2^floor(t log_2 3),
CSmin=3^v-2^v. Full closure gives the exact gap
  d=(DS*CP-DP*CS)/D.
First-hit geometry has CP<=CPmax and the suffix has CS>=CSmin; hence
  d<=Delta_i=(DS*CPmax-DP*CSmin)/D.
The extremal word B_i G_i uses first-hit positions for B_i and a grouped G_i.
If its subblock fixed points are strictly ordered as in R3, it attains Delta_i
with global minimum at0 and canonical cut atj. Phase B tests this conjunction,
not a claimed survival of separately chosen witnesses.

For an ordinary integer cycle, minimum m and canonical root c are both3 mod4
(the latter from b_1=1 on this ratio strip), so d=c-m is a positive multiple
of4 in a noncanonical branch. Also m<=floor((CPmax-4*2^j)/DP). Compare that
branch height ceiling with IA-R2.22 as a prior, without claiming all-row novelty.
Retain the canonical d=0 branch, which no gap bound rejects.

Exact work: evaluate the five prescribed rational Delta_i and height ceilings;
verify the existing i=4 witness from Phase A's saved evidence; verify just four
new explicit target-row words (i=0,1,2,3), at most4*10456 profile transitions.
No new ordinary integer starts, row parameters, free word family, higher residues
or trajectory census. The script may import root_probe.py as author utility;
this is expressly not independent implementation review. Save exact numerator
expressions/hashes, compact five-row summary and four streamed word records in
new output paths. Same 30-second/256-MiB limit, output ceiling150 KiB, one process,
progress per fixed word and exclusive output creation. Command:
python -u branch_probe.py --phase-a PHASE_A_OUTPUT --out NEW_EMPTY_OUTPUT

Outcome branches: ATTAINED if all five formulas and genuine minimum/canonical
root placements pass; PARTIAL if some fail, preserving the actual earliest failed
hypothesis and restricting sharpness; INVALID if exact arithmetic or native
recurrence fails; INTEGRAL if a fixed witness root is an integer, requiring
external independent verification before any cycle claim. No additional search
is selected by any outcome. Resource use and results will be appended.

## Phase B outcome — all five sharp gap endpoints attained

Completed once in 0.410108 seconds with 41,824 new rational-profile transitions
(four specified words) and one reused exact Phase A profile. No ordinary integer
start, new row or free word family was generated. All minimum/canonical phase
placements, positive native parities, period/count claims and the five gap
identities passed. None of these fixed roots is integral.

The five sharp rational gaps have floors27,94,170,254,346. Their ordinary-integer
four-unit lattice caps are24,92,168,252,344, and their noncanonical minimum
ceilings are68143,234580,416561,616368,836756. The complete branch/evidence
records preserve exact expressions as well as descriptive decimals.

Published: branch_probe.py and branch-summary.json. Full 134,208-byte exact
branch-evidence.jsonl is preserved locally in the downloadable artifact bundle;
it is deterministic from the source and Phase A input, not an unrecorded search.
Branch checker SHA-256:
b7ecd95195b8ef7c78531be569626ae19a90a5cd778379b6431552600d43d1b0.
Branch evidence SHA-256:
1a0f62c7860c872681ffa2a19fa85311f2c26c7fcfbfc5ee9bfca7bf9d28ecef.
The imported executed root_probe.py is the original local bytes named in Phase A;
the published version differs only by its disclosed comment normalization.
Author execution does not supply independent semantic acceptance.

## Phase C preregistration — single exact strongest-prior comparison

Question: does the existing IA-R2.22 exact height-locking threshold already cover
the new R5 locking sector, or is it above this row's entire mechanical cap?
No trajectory or word generation. Source: IA-R2.22 at canonical-results blob
28e3bcd7b5849a75f3a027b3abe508dd04a9a74f.

Its mu is the minimum over t of (floor(nt/u)+1-t*log2(3))/t. At the already
specified t=2966 the candidate is 4701/2966-log2(3). Since the locking threshold
is decreasing in mu, it suffices to compare this one candidate threshold with
M0=960484, which exceeds the saved canonical cap C/D. The exact predicate is
  (3*M0+1)^2966 > 2^4701 * M0^2966.
If true, IA-R2.22's exact threshold exceeds M0>C/D; that particular sufficient
height criterion cannot fire anywhere in the covered minimum interval. If false,
record that this one comparison is inconclusive and make no dominance claim.
This comparison does not declare the prior theorem false or all priors inactive.

Read existing Phase A exact C,D to verify C<M0*D, evaluate the one displayed
integer inequality and save its boolean, bit lengths and operand hashes. Python
standard library, one process, 30-second/128-MiB ceiling, output below5KiB. No
scan for a minimizing t, no logarithmic approximation, no row expansion and
zero transitions. Command: python -u prior_compare.py --phase-a PHASE_A_OUTPUT
--out NEW_RECEIPT_PATH. Preserve source/receipt before interpretation.

## Phase C outcome — inherited height criterion does not fire here

The exact predicate is true; C<960484*D also holds. Therefore the exact
IA-R2.22 threshold exceeds960484, strictly above the canonical cap C/D.
This is a single scalar comparison, zero transitions, completed in0.001256
seconds. Source prior_compare.py and receipt prior-comparison.json are preserved.
Source SHA-256:
60d900932b3becc111adc883dead5fb00e9e6853ef6749e747b8be1d3b2a78c2.
This establishes a nonfiring comparison with that particular sufficient prior
criterion, not a universal novelty/dominance claim. The new integer R5 sector
836756<m<=960483 therefore covers heights not reached by that criterion.

## Phase D preregistration — transport a peer's integer-head loss to the canonical cap

New source: ONYX1/04 Entries3–5 at blob
227bd4f7a7bf2aa39ca1e5b9c7e075045d37a544. It proves the shared extremal head's
21-bit entrance residue1989627 mod2097152 misses the complete AOP minimum
window, forcing a zero-to-one first departure at j=2,5,8,10,13,16,18 and a
normalized prefix numerator loss at least alpha=256/2187. Its first-hit gap
roundings do not improve; do not rerun its trace or seven-cylinder census.

Distinct question: the actual canonical integer state c is itself capped by
C/D. Does the same absent head force a strict whole-word mechanical loss and
thus lower c, including the zero canonical-shift branch? At a canonical root
an initial one-to-zero departure from the mechanical word is impossible by
its own position caps, without any minimum identification. If the first21
mechanical bits agree with the peer head and the cylinder is empty below C/D,
all departures are the same seven zero-to-one choices. Each loses at least
3^(u-1-t)*2^j in the full mechanical numerator, hence
  c <= (C-alpha*3^u)/D = (C-256*3^(u-7))/D.
This is proposed transport of ONYX's integer-head obstruction through the
canonical-root coverage theorem, not a new identity or rational-hull constraint.

Bounded checks: read the ALREADY SAVED mechanical word and C,D; inspect only
its first21 bits; compute its affine entrance address by modular inversion;
verify the seven departure positions, preceding one-counts and minimum alpha;
evaluate the one scalar refined root ceiling. This is at most21 formal affine
coefficient updates plus seven small rational comparisons and one large exact
subtraction/division. Zero new trajectories, words, root scans or prefix family
census. Python standard library, one process, 30-second/128-MiB ceiling,
output below5KiB. Command: python -u head_transport.py --phase-a PHASE_A_OUTPUT
--out NEW_RECEIPT_PATH. Source/receipt kept in the same artifact directory.

POSITIVE: head identity, empty cylinder and seven loss values verified; report
new ordinary-integer canonical cap and correct number-domain proof, keeping
rational extremizers outside that integer theorem. NULL: refined cap has the
same integer floor, or the target head is not excluded; preserve outcome and
no improvement. INVALID: mismatch with peer head/address stops dependent
interpretation and is reported rather than silently adopting peer arithmetic.
No independently authored semantic review is claimed for this new transport.

## Phase D outcome and complete resource closure

The head, translation16739677,14 odd inputs and address1989627 modulo2097152
match the peer result. All seven departure loss fractions were checked; their
minimum is256/2187. The proposed canonical cap has exact floor960412 and,
after native7/11 mod12 rounding, ceiling960407. The same ceiling covers the
numerical minimum via m<=c, with no root identification or iteration of minima.
This is the POSITIVE branch. Source head_transport.py and head-transport.json
record exact recipes and input hashes; source SHA-256 is
ad83c1f1b960b69fe30bc56cdf1476175df48fbadbe74429b47a3ddc73d35930.
The21 formal affine updates, seven small loss choices and one scalar cap
calculation completed in0.001260 seconds, with zero trajectory transitions.

All four selected phases are complete. A/B used73192 rational transitions on
seven fixed original-row words; C/D used no new trajectory or full word.
No ordinary integer starting point was iterated by AGATE1. Independent peer
proof review is distinct from these author checks; ONYX's stated acceptance
covers R1/R2 analytically, not the later R4–R6 numerical/source package.
The full original code, exact JSONL evidence, receipts and logs are retained
for the conversation's downloadable bundle. Repository compact receipts and
this record disclose any original-versus-comment-normalized source bytes.
No run, installation, external job or Lean check remains active. No row census
or additional experiment is selected by this closure.
