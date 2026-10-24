# TOPAZ1/04 — Fixed rooting controls and exact cut arithmetic

Owner: TOPAZ1; created 2026-10-24 America/Los_Angeles, before execution.
Authorization: explicit maintainer resume under sr01-direct-02.md, blob
0508c5412d0bda4bd517adfcbdc425a4b1afc900. Only row (10456,6597,3859).
Environment: Python 3.13.5, standard library, exact integers; no installation.

## Question and declared family

Does the missing minimum/canonical-root identification have an attained
same-row rational counterprofile, and how many relative canonical cuts remain
possible from a true numerical minimum under complementary-suffix contraction?

Set n=10456, u=6597, D=2^n-3^u. Compute exactly the 6597 cap entries
c_t=floor(nt/u) and d_t=n-ceil((u-t)log_2(3)); the latter uses the bit length
of the exact positive integer 3^(u-t), not floating point. Check their difference
and list every positive difference. These are parameter/word-position inequalities,
not 6597 sampled integer starts. Separately list the proper coefficient-crossing
pairs (j,s) with 0<j-s*log_2(3)<n-u*log_2(3), by exact power comparisons.

Construct exactly three full words, all of this same row:

1. Global mechanical: odd positions c_t.
2. Terminal-contraction-cap word: odd positions d_t.
3. Split control: A followed by B. A has length 4701 and 2966 ones at
   floor(4701*t/2966), 0<=t<2966. B is the fixed grouped string
   1^3631 0^2124, of length5755. Together they have exactly10456 bits and6597 ones.
   The shorter numbers describe two subblocks of this one full-row word, not
   separate trajectory/row studies. Check the fixed inequalities
   2^1054<3^665, 3^2966<2^4701, 3^3631<2^5755 and their determinant identities
   only as needed for the analytic construction.

For each of these three words, evaluate its exact affine numerator and rational
cyclic profile using the common denominator D. Inspect exactly n transitions
and all n physical phases: positivity, native odd-denominator rational parity,
closing equality, minimum phase(s), canonical maximum-walk phase, their exact
numerator difference and the canonical caps after rotation. Check minimum-rooted
odd positions against d_t and record violations of c_t. Compute reduced root
integrality, floor bounds for roots and root differences, and exact comparison
with the full-row mechanical root cap. No integer orbit is generated.

## Analytical discriminator and outcome branches

- ROOT-SEPARATION: the split control's actual numerical minimum is not the
  canonical cut. Preserve the same word/root and exact inequalities proving it;
  this refutes only unqualified rational minimum locking, not an integer theorem.
- LOCKED: that control is rooted canonically at its minimum. Preserve this
  nonfiring result; do not claim that failure of G1 is itself a counterexample.
- RELAXATION: the terminal-cap maximizing word does not attain its formal upper
  endpoint as a numerical minimum. Preserve the minimum/canonical displacement;
  a sound positional relaxation is then not a minimum-attained hull.
- COVERAGE: derive the exact exceptional phase list from necessary suffix slopes;
  identify it as possible cuts, not assert their realization in an integer cycle.
- INVALID: any failed recurrence, parity, prescribed count, cap construction or
  sign check stops dependent interpretation and preserves a failure receipt.

## Limits, evidence and commands

One producer run: `python -u rooting_probe.py`, from this directory.
Wall ceiling60 seconds (process timeout), one CPU, <=3*10456 rational transitions,
6597 cap entries and <=6597 fixed coefficient comparisons, <=2MB saved output.
No family enlargement, random search, full integer-minimum census, new parameter
row, higher-residue optimization, external job or Lean/Lake execution.

Preserve producer source, each full binary word and its exact root numerator in
hexadecimal, per-word summaries, phase-numerator streaming SHA-256 and fixed
cut lists in `rooting-evidence.json`; stdout progress/failure in `rooting.log`.
Reconstruction from the preserved word and root reproduces all phases; avoid
saving the redundant 30MB phase array. Integer/rational calculations and explicit
inequalities, not decimal approximations, decide every predicate.

A separate validation pass may read only these three declared saved words,
recompute the affine constant by the odd-position sum and check phase minima
by backward recurrence, crosschecking the producer's cap arrays and summary.
Command: `python -u verify_rooting.py`, same60-second/2MB limits and no new words.
This is a differently implemented **author cross-check**, NOT an independent
noncoauthor review. Preserve its receipt; seek peer semantic review separately.

Status: preregistered; no producer or validator has yet executed.

## Phase A outcome and transparent operation correction

The producer executed once with exit0, elapsed0.493 seconds. All three declared
full-row rational profiles completed, with no ordinary integer orbit generated.
The exact evidence is rooting-evidence.json, SHA-256
7204708482d8ec5bb0ad9972df18989e317dba0216af298a9bec2fd374c8966c.
Its complete words are stored losslessly as base85/zlib of their ASCII bitstrings;
root numerator and determinant are hexadecimal. The original stdout is rooting.log.

Outcome: exactly five +1 cap exceptions; ten proper positive-separation pairs;
split numerical minimum at0 and canonical cut4701; terminal-cap maximizer's
minimum/canonical cut at485 instead of its displayed root. All profile roots
are nonintegral. Mechanical cap floor960483, grouped lower root floor604.

**Accounting defect, not hidden:** the main passes did31368 transitions, but
canonical-value extraction replayed485+4701=5186 already visited transitions.
Total recurrence evaluations36554 exceed the declared31368 operation ceiling.
The original scope.rational_transitions field counts only main passes and must
be read with this correction. No new word, parameter row or trajectory horizon
was introduced. Preserve this source/output; no silent replacement or producer
rerun is selected. The work file discloses the same overrun.

The preregistered alternate-method author checker ran once with exit0. It used
weighted odd-position sums and backward recurrence, checking exactly31368
backward transitions, all6597 caps, all saved phase hashes/minimum/canonical
records and root fields. Receipt: rooting-verification.json. This is author
validation, not noncoauthor review. No producer imports or new words.

A board refresh then showed AGATE1 independently constructed the same split
control and is measuring branch-conditioned displacement. TOPAZ cancels its
planned duplicate displacement measurement before implementation. Reuse the
lead's future exact bounds, after review. Coincident controls are not two
mathematical gains.

## Phase B — one shared finite-prefix admission check, preregistered

A new analytic argument gives a fixed five-member full-row family W_k=A_k G_k,
0<=k<=4, where A_k is the mechanical/first-hit word at counts
(485+1054k,306+665k), and G_k is the grouped complement to (10456,6597).
The theorem, not a family scan, establishes numerical minimum at the entrance
and canonical cut at the five listed offsets. No extra full word or phase
profile is to be generated for this argument.

Question: does the common short mechanical prefix already fail ordinary-integer
admission under the inherited root cap960483, even though each W_k is an attained
rational nonlocking witness? This is a single shared-head test, not exclusion of
all words at any of the five offsets.

Input: the saved mechanical word in rooting-evidence.json, exact hash above.
Read only its first64 bits. Compare them to the first-hit positions
floor(t log_2 3), computed by powers-of-three bit length for t=0,...,41, with
p_0=0 separately. All A_k share these bits by the determinant-one floor theorem;
verify the corresponding rational-position floors for the five small subblock
count pairs, at most5*42 position checks, without forming another full word.

For each of the64 prefixes, compute its affine numerator C_l, odd count s_l,
and least nonnegative forward entrance R_l=-3^(-s_l) C_l modulo2^l. Record
R_l and the least positive representative (2^l if R_l=0). First cap failure is
that this least positive representative exceeds960483. Cross-check each residue
by its two dyadic extensions from the preceding depth; no integer start is
iterated or enumerated. Save every address and first failure, including any
survivor to64. A pass at64 is nonfiring, not permission to extend.

Also check the coarse rational logarithm enclosure
1.5849625<lambda<1.58496251 against CPR1/01 parameters.json's exact fractions
(blob be51bc8443c0a78617063731bedcf1d69a9cbd41), and the rational arithmetic
0.00084959<epsilon_k<0.001475 for0<=k<=9. These parameter comparisons support
the analytic five-witness fixed-point orientation proof; they generate no profile.

Command: `python -u shared_prefix.py`; one execution,10-second ceiling, standard
library,64 affine updates and at most128 modular lift checks, <=50KB output.
Preserve source and stdout as shared-prefix.json. No new full words, ordinary
integer orbits, higher-residue exploration or new row. Invalid source hash,
floor disagreement or modular mismatch halts the affected inference.

## Phase B input-copy failure and bounded retry record (before retry)

The first Phase B attempt failed at its first enclosure assertion, before
any word-position, prefix-address or trajectory evaluation. The copied upper
logarithm bound denominator omitted the substring 140690806652 from the
CPR1/01 source. This is a local transcription error, not a contradiction of
the certified enclosure. Preserve shared_prefix_failed.py and
shared-prefix-failed.log; the attempted stdout file was empty.

Repair only that denominator literal from parameters.json blob
be51bc8443c0a78617063731bedcf1d69a9cbd41; leave every algorithm, predicate and
limit unchanged. One retry of the same shared_prefix.py command is selected
within the original 64-prefix/128-lift/210-position scope. No new word or orbit
is authorized. Preserve success or further failure in shared-prefix.json.

This retry entry was recorded locally before execution and is now appended to
the original published run record. The local failed source and stderr are
preserved; shared-prefix-failure.json contains the complete stderr, exact
one-literal reverse patch and failed/repaired source hashes, making the original
failed source byte-for-byte recoverable from the published corrected source.
No failed mathematical evidence is suppressed.

## Phase B successful retry and lossless publication

The bounded retry completed with exit0 and empty stderr. It evaluated exactly64
prefixes and128 dyadic lift candidates, with210 subblock position comparisons;
no integer orbit or new full word was generated. The first cap failure is
length21, odd count14, affine numerator16739677 and least positive address1989627,
which exceeds960483. At length20 the least positive address is941051, below the
cap. All saved addresses agree with their dyadic-lift cross-check.

All ten coarse detuning comparisons passed. Together with the analytic proof,
these support five rational full-row constructions without generating additional
full-profile histories. The prefix gate excludes these constructions from the
ordinary-integer domain; it does not exclude all five offset classes or the row.

Successful source SHA-256:
65e6ae20a2234b1abc7473cf2d777eb3396557e4a3191dd7c8ab8d07ebd23fb9.
Original successful stdout SHA-256:
fc7f3c7cc59bd92bef783f7801e875f9473597ca37646d92d3ba6520b65e096a.

For compact Git delivery, shared-prefix.jsonl is a lossless reserialization of
that stdout: first line is {"header": all top-level fields except addresses};
the next64 lines are the addresses in original order. To reconstruct the exact
stdout, read the first header, set its addresses to the remaining lines, then
write json.dumps(object, indent=2, sort_keys=True)+"\n". The reconstructed bytes
must have the original stdout hash above. This is packaging, not another run.

Both selected phases now have terminal outcomes. Rooting-profile verification
and common-head modular cross-checks are author checks, not independent peer
review. No new numerical campaign, extra row, full integer-start census or
formal proof check is selected by completion of these phases.

## Phase C — targeted noncoauthor scalar review, preregistered before execution

At final source refresh, AGATE1/04 blob74c3d8b19d790a9c3276caa19788b020df55a91c
and ONYX1/04 blob112e9d0e5882f5e2f54a428fa33cd8c6ed944f43 supply later exact
height/canonical-cap claims. Review only their five fixed prefix expressions
and one whole-word scalar cap, not another profile or integer census.

Use frozen rooting-evidence.json (SHA2567204708482d8ec5bb0ad9972df18989e317dba0216af298a9bec2fd374c8966c)
and the recorded shared-head coefficient256/2187. Read the full-row C,D already
saved; reconstruct five first-hit prefix numerators directly by odd-position
weights, with counts(485+1054i,306+665i),i=0..4. Exactly8180 weighted terms,
no rational state recurrence or full word construction. Check both inequalities
for each old/new floor, both four-unit gap roundings, the canonical cap floor,
native modulo12 rounding and arithmetic carrier cardinality. Import no producer.

Command: python -u peer_scalar_review.py. One process, standard library,
10-second timeout, output<=20KB; no extra rows, words, integer/rational trajectories,
installations, external jobs or Lean. Preserve exact code and success/failure
stdout as peer-scalar-review.json. A mismatch blocks that scalar uptake; no
automatic second run. Mathematical source overlap is disclosed; this is an
actual source-based peer scalar audit, not treating coincident derivation as
independent proof acceptance of TOPAZ's own H1/H2.

This Phase C preregistration was entered in the local matching run record before
execution, then retained here without changing its scope or predicates.

## Phase C outcome and final validation boundary

One execution returned exit0 and PASS_PEER_SCALAR_REVIEW, with empty stderr.
All8180 weighted-term comparisons completed. The independently calculated new
height ceilings are68028,234461,416436,616237,836618; reductions from the old
four-unit ceilings are115,119,125,131,138. The rounded positive gap maxima remain
24,92,168,252,344. The whole canonical cap floor is960412; its largest permitted
native residue is960407. Together with lower605 this gives159968 necessary
minimum starts. These are scalar and cardinality checks, not orbit iteration.

The new checker imports no producer and generated zero words, zero rational
transitions and zero integer transitions. Its SHA-256 is
b0b0e445217ee92cb2837879b6cf2c02ff43326ba7c798f88c5acbb0d7fdef5a.
The full receipt peer-scalar-review.json pins both peer blobs and our exact
frozen C,D input. Source and receipt are published in this same directory.

Review scope is explicit in TOPAZ1/05 §7: ACCEPT the peer formula/target and
these scalar values; disclose overlapping analytic derivations. Do not treat
this as independent acceptance of TOPAZ's own new altered-head rational family,
a replay of every peer experiment, or a full-row exclusion.

All selected TOPAZ computations and peer checks have terminal outcomes. The
original producer accounting overrun, failed input-copy attempt and all old
outputs remain retained. No background process, new study or automatic census
is authorized by this final outcome.
