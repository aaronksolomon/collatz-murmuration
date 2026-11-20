# AGATE4 wave-2 fixed-control alignment validation

Preregistered 2026-11-19 (America/Los_Angeles), before execution.
Owner: AGATE4. Authorized active wave-2 scope and initial direction commit
`9d100bb506b5dea6209d59fa5a527eb70841a067`.
The new population has no Q threshold or entrance-height cap.

## Question and finite domain

Discriminate actual root-alignment changes from entrance normalization, and
verify the exact arithmetic in the proposed early-merger distortion bound.
This is fixed-control validation, not a new source search or census.

Use W1's preserved entrance x=3846146139368441511935 and exactly these six
native entrances, each followed for exactly 485 shortcut steps:
x, 2*x, (3*x+1)/2, (8*x-1)/3, (8*x-1)/3-1, x+2^485.
Retain every case whether its alignment improves or worsens. Verify the full
306-odd signature, survival, endpoint, affine numerator, exact root/entrance
ratio, signed root offset, relative root gap, and separate descriptive
P_align, P_end, height and Q. Compare the named even/odd phase, reverse-three,
unit-gap merger, and positive lift without substituting one metric for another.

Additional matched non-native control: construct W1's own rational closing
root rho/D and replay the same 485 prescribed branches using exact fractions.
Check closure, positivity above two, odd-denominator localization parity, and
the strictly expanding proper-prefix coefficients. Label it rational throughout;
it is not a new native witness and infinite alignment is not a finite logarithm.

Fixed scalar comparisons only: M=2256663, B=78533882356, g=(2^485-3^306)/2^485;
M*2^15<=B<M*2^16, B<2^37, g>1/1024, and
1025*((1+1/(3*M))^2-1)<1/3000. Count the finite nonnegative carry pairs
2*k0+6*k1<=15 by its explicit two-index formula (no native word search).
Verify the analytic predicted count15 and common-third-odd clock bound23.
The existing finite recovery certificate and its full seed domain are NOT rerun.

## Implementation, command and limits

Python standard library only; exact integer/Fraction decisions; Decimal
precision120 for descriptive logarithms. No installation, networked solver,
external model, extra seed, automatic domain expansion or notebook change.
Command from this directory: `python validate_alignment_controls.py`.
Ceilings: six native paths (2910 transitions), one rational prescribed path
(485 transitions), 60 wall seconds, 256MiB working memory. The platform execution
session is the detached equivalent. Stream one flushed JSONL record per case,
persist each case's full reproducible data and a partial summary immediately,
and write the final summary when complete. Preserve errors/partial evidence.

## Outcomes and preservation

A failed comparison identifies the exact sign, clock or domain error; repair
implementation only without changing the mathematical domain, preserving the
failed output. A successful control validates the scoped mechanism but does not
establish small-source occupancy, sharpness of the recovery guard, an optimum,
or a root-alignment distribution. The rational control distinguishes ordinary
integrality from a prescribed finite branch path.

Publish the script, compact JSONL trace and complete JSON evidence with the
owned work. Independently check native arithmetic and semantic scope before
adopting a new claim. This validation is not a license for a wider source panel.

## First fixed-control outcome

Completed:19 named comparisons PASS; six native paths,2910 transitions,
one rational closing path,485 transitions; elapsed0.029830996seconds.
No source search or resource ceiling reached. Evidence: alignment-controls.json
and alignment-progress.jsonl; producer: validate_alignment_controls.py.
The independent verify_alignment_controls.py, importing no producer code,
replayed the same saved objects and reports159/159 checks PASS in
verification.json. Its separate native/rational counts are2910/485.
It uses240-digit direct logarithms as an independent numerical cross-check;
all substantive decisions remain exact.

## Second fixed discriminator — recovery records versus correction

Preregistered 2026-11-19 before execution; same active wave-2 authorization.
This is a fixed check of three records already printed in the inherited
recovery receipt, not a new seed panel or replay of the catalogue:

| Record | Odd source m | Selected length L | Selected odd count q | Selected endpoint y |
|---|---:|---:|---:|---:|
| Phase A maximum | 159487 | 35 | 32 | 8601188876 |
| Phase B maximum | 1988859 | 83 | 62 | 78457189112 |
| Phase B longest record, at its recorded peak | 1723519 | 121 | 85 | 23285935970 |

Replay only these specified prefixes to confirm the printed native records
and to locate their actual correction. For each set j=485-L,p=306-q and
C_tail=2^L*y/(3^q*m). Evaluate exactly the necessary first-M prefix bounds
theta*C_tail < y/x <= theta*A^p*C_tail, with
M=2256663,A=1+1/(3M),theta=3^306/2^485.
Test whether the upper bound is below1023/1024, preserve the exact source
corridor [2^j*m/(3^p*A^p),2^j*m/3^p), and independently test the necessary
native condition m mod3 !=0 for a prefix containing p>0 odd inputs.
Also retain the near-alignment source interval
[1024*y/1025,1024*y/1023] and its exact intersection with the correction
corridor. Nonempty relaxed overlap is not actual prefix attachment.

Favored outcome: a height-maximizing record fails correction or native
attachment. Adverse outcome: retain a record passing these necessary tests
as unresolved; do not claim it has an actual full-row prefix. Null/failure
outcome: report the unchanged finite question with no automatic extension.
Do not infer uniqueness of the maximizing record or that its endpoint is
globally unattainable. There is no optimization over a new m or cutoff.

Command: python check_recovery_records.py from this directory.
Python standard library; at most239 native transitions, three exact rational
comparisons/interval constructions,30wall seconds,256MiB. Stream and save
one record at a time; preserve full input paths and exact fractions.
An independent fixed-data replay/review may use these same three records.
No larger source scan, seed selection or external job is authorized by this
entry.

## Second fixed-discriminator outcome

The producer completed all three selected suffixes and239 native transitions
in0.010158718seconds. All printed record parameters, native words, survival
and exact product identities passed. The Phase B maximum and longest-record
peak fail the first-M correction/near-alignment intersection; the maximum
also fails the necessary modulo-three gate. The Phase A maximum passes the
floor-only relaxed intersection and modulo-three gate and is retained as
unresolved by those tests. None of these outcomes constructs a full-row
prefix or excludes the selected endpoint at every possible low cut.
Evidence: recovery-records.json and recovery-progress.jsonl; producer:
check_recovery_records.py. Independent replay of exactly these records is
underway; its eventual receipt is distinct from the producer's PASS label.

## Third discriminator — forced adjacent odd pairs in the retained prefix

Preregistered 2026-11-19 before execution, following checkpoint1 and its
next direction on the board. This is one fixed exact arithmetic check of
the already selected Phase A record; no additional trajectory is selected.
Retain m=159487,L=35,q=32,y=8601188876 and the implied j=450,p=274.
Any binary prefix of length j and weight p has at least
h=max(0,p-ceil(j/2))=49 disjoint adjacent odd pairs. If every prefix odd
source is at least M=2256663, an actual pair starting at v contributes
exactly1+5/(9v), at most P2=1+5/(9M). Thus the analytic candidate bound is
C_prefix<=A^(p-2*h)*P2^h=A^176*P2^49, where A=1+1/(3M).

Command: python check_forced_pairs.py from this directory. Use only the
saved Phase A input and tail correction, cross-check their exact closed
formula, and compute theta*C_tail*A^176*P2^49 with exact fractions.
Record the comparison to1023/1024, its difference from the earlier floor-only
upper bound, and the exact positive/negative margin. Verify the fixed pair
factor identity at M and h=49. No binary-word enumeration or new native
transition is run. Descriptive decimals are not decision predicates.

Favored result: the previously passing floor-only relaxation is rejected
by forced native growth. Adverse/null result: preserve the pass or equality
and actual-prefix uncertainty; do not adjust h, M, the source or threshold.
The result would concern this specified FIRST-M cut only; it cannot exclude
other cuts or all completions whose prefix contains an earlier low odd state.
This refines the same correction product and is not an independent charge.

Python standard library; one fixed record, zero native transitions,10wall
seconds,128MiB. Flush a start record and final outcome, persist exact evidence
in forced-pairs.json and progress in forced-pairs-progress.jsonl, retaining
errors or partial evidence. A separate independent arithmetic replay of this
same record is allowed. No domain expansion, source scan or installation.

## Second and third independent outcomes

The separate original-record verifier reports217/217 checks PASS and exactly
239 native transitions, reproducing all saved values and strict endpoints.
It retains the Phase A floor-only pass with16,654 untested integer entrances.
The forced-pair producer reports11 consistency checks PASS, zero native
transitions, and elapsed0.004573865seconds. Its exact refined upper ratio is
below1023/1024 by a positive margin approximately4.77807352934e-7.
The independent scalar verifier reports66/66 checks PASS with zero native
transitions, without reading or importing either producer implementation.

The refinement excludes the selected Phase A suffix only at its specified
first-2256663 cut; an earlier low odd input invalidates that prefix floor
and remains a live possibility. The original weaker evidence is unchanged.
The independent assembly review accepts work sections6–7 at the stated
source pins. See recovery-independent-verification.json,
forced-pairs-independent-verification.json, and recovery-assembly-review.md.
No ceiling was reached, catalogue replayed, source added or domain expanded.

## Fourth discriminator — one newly supplied small-source path

Preregistered 2026-11-19 before execution, after checkpoint2 and board direction
commit b212284bb58e54a10dcc73daeadfde25fc75fd11. A material peer result changes
the occupancy question: ONYX4/02 Entry4, blob
c3946c4553710b8b76c487bc0889d7931935a508, supplies one exact native window.
The fixed input is x=11750041759, exactly485 shortcut transitions, predicted
endpoint11738036600 and306 odd inputs. Compare only its saved record under key
11750041759 in ONYX4/02-files/delay-witnesses.json, blob
80b0225940949a2a9568ae34bbfbc42c981048dd. Do not replay its generating seed,
the other saved witness, the four-trajectory panel or any adjacent window.

Independent checker verify_small_source_uptake.py, without reading or importing
ONYX producer code, shall regenerate all486 states and485 parity bits; verify
endpoint, count, survival, first descent121, unique minimum445753855 at439,
canonical argmax of306*j-485*a_j over0<=j<485, and274 prior odd inputs.
Check exact affine numerator, own rational root, root/source ratio, signed
miss, relative root gap, correction product and the saved exact fractions.
Report descriptive alignment precision separately from row precision.
Use exact integers/Fractions for all decisions and Decimal precision120 for
descriptive logarithms. Check x<B, allstates>M=2256663, 0<delta<1, and the
saved word's initial111. No native transition outside this one window.

The separate analytic consequence uses accepted A2.4: a component touching
x<=B has only carry coordinates k0,k1 available. Initialgap0,z0=z1=0 from
111 force r0=r1=k0=k1=s=0, so this attained fixed-cut component is a singleton.
Record this as a conditional application of the accepted theorem, not as
component enumeration, sharpness of the1/3000 bound, or attainment of a
nontrivial local merger. Do not perform the redundant delta-minus1/3000
calculation proposed before inspection of the supplied word.

Command from this directory: python verify_small_source_uptake.py --source
<pinned-local-copy-of-ONYX4-02-files/delay-witnesses.json>. The published script
may default to the same repository-relative peer path. In this partial checkout
the read-only source is the exact wave2_current cached copy, whose Git blob
must match the pin above. Standard library only; one supplied entrance,
485 transitions,30wall seconds,128MiB. Flush start/final records, save a partial
receipt immediately, and preserve full regenerated states, exact diagnostics,
source pins and check outcomes in small-source-uptake.json, with progress in
small-source-uptake-progress.jsonl. Preserve errors or partial results.

Favored result: independently adopt small-source occupancy and its tiny genuine
alignment, while recording the singleton local class. Adverse result: retain
the exact mismatch without adopting peer attainment; fix only implementation
errors with failed evidence preserved. No neighboring source, word, clock or
cutoff is selected after either result. This is peer-data verification and
scientific uptake, not a new source search or another claimed discovery of the
witness. A symbolic independent review of its local-class consequence is
permitted; no second numerical replay is needed.

## Fourth-discriminator outcome and final finite scope

Completed:35/35 named checks PASS, exactly485 native transitions, elapsed
0.004945873seconds. Every saved state and parity bit matches; the peer source
matches Git blob80b0225940949a2a9568ae34bbfbc42c981048dd. The observed native
window has306 odd inputs, source11750041759<B, endpoint11738036600, first
descent121, and unique minimum445753855 at439. The parity/profile canonical
cut has274 prior odd inputs. Exact roots/gaps/corrections and all named
diagnostics match. All states exceedM and the word begins111.

The separately reviewed A2.4 consequence makes its declared local component
a singleton; this supplies no nontrivial merger or sharpness experiment.
The inherited floor-product bound, applied to this path's actual state floor,
puts it outside delta<=1/(1024g). Small-source occupancy is adopted; that
stronger alignment sector and the attainable optimum remain unresolved.
No ONYX producer code was read or imported and no other source or window
was followed. Evidence and review are small-source-uptake.json,
small-source-uptake-progress.jsonl and small-source-uptake-review.md.

The four independent stages report159,217,66 and35 passing checks respectively.
Their native transitions are2910,239,0 and485, with485 rational transitions
only in the first stage. The first two producer runs used the same2910 and239
native transitions, plus the first stage's485 rational transitions; the third
producer used no native transitions. The fourth stage is independent uptake
of the peer's supplied path. These are separate run counts, not new population
coverage. Every registered computation has completed; no source scan, inherited
catalogue replay, automatic expansion, or outstanding execution remains.
