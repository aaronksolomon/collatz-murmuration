# LEAN02 LCYCLE2/01 — binary source itinerary to physical raw cycle

**Date:** 2026-10-23, America/Los_Angeles. **Owner:** LCYCLE2,
immutable claim token \`LCYCLE2-6c93a24bdf05e1a788b4d602\`.
**Remit:** new original-source-to-positive-letter cycle adapter in the
owned Cycles module. **Status:** changed candidate Lean source published,
initial hosted proof check in progress; **not** independently reviewed,
promoted, replayed, adopted, or a cycle-exclusion theorem.
**Next discriminator:** exact compiler/report result on new source
\`19ee1f537b30babc224e278df429a657936ab740\`, followed by a
source-semantic independent review. Distinct odd-state/least-period
transport and source rerooting remain separate.

## 1. Actual new contribution and scope

CC Part I uses chronological binary branch symbols with
\(T_0(x)=x/2\), \(T_1(x)=(3x+1)/2\), total length \(n\), and
one-count \(u\). The inherited \`Cycles.RawCycle w\` instead stores
a physical closed signed-integer path of odd-to-odd equations
\(2^{e_t}X_{t+1}=3X_t+1\), with \(e_t\in\mathbb N\). The inherited
\`RawCycle.all_edges_positive_odd_exact\` is **raw-to-actual-exponent**
and does not prove binary-to-raw extraction.

Define the independent **binary physical carrier**
\`BinaryPath bits x y\`, with constructors carrying only the actual
integer equations \(2y=x\) for a false bit and \(2y=3x+1\)
for a true bit; a \`BinaryCycle bits\` is a closed such path.
Parity is not asserted as a constructor premise: integrality of the
respective equations forces the proper parity. This is distinct from
postulating a \`RawCycle\`, a rational fixed point, or a pre-compressed
odd itinerary.

A source cycle rooted at an odd phase has bits \(\mathtt{true}::bs\).
For **arbitrary** suffix \(bs\), the recursive
\`decodeAfterOdd bs 1\` gives a word \(w\), with no up-front block-shape
hypothesis. Each next false bit increments the current exponent, while
each next true bit closes it and starts another exponent one.
The code proves:

\[
w\ne[],\qquad (\forall e\in w)\ e>0,\qquad
\operatorname{expandBinary}(w)=\mathtt{true}::bs,\qquad
\sum_{e\in w}e=n,\quad |w|=u.
\]

Here \(\operatorname{expandBinary}\) replaces each \(e>0\) by the
literal chronological block \(\mathtt{true}\) followed by
\(e-1\) false bits. Induction on \(bs\) proves the inverse
\`decodeAfterOdd_expand\`; a separate induction establishes the
sum/length and one-count identities.

At each physical binary block, \`BinaryPath.zeros_power\` derives
\(2^{e-1}z=y\) from the **actual** \(e-1\) even edges. Combining
this with the original first odd step \(2y=3x+1\) yields
\(2^e z=3x+1\). \`BinaryPath.split\` selects precisely the
physical intermediate state at that block; recursively composing
these equations builds a \`Path w x z\`, preserving both endpoints
and chronological source vertices. Consequently

\[
c : \operatorname{BinaryCycle}(\mathtt{true}::bs)
\ \Longrightarrow\
\exists w,d:\operatorname{RawCycle}(w),\
d.root=c.root,\quad E(w)=n,\ |w|=u,
\]

with \(w\) positive-letter, nonempty and exactly encoding the supplied
binary bits. The existential \`d\` uses that physical path; it is
not reconstructed from an unrelated divisor quotient.

The explicitly restricted positive/nontrivial variant assumes
\(1<c.root\), derives \(1<d.root\), \(D(w)>0\) from
\`RawCycle.det_positive_of_positive_root\`, and obtains
\(u<n<2u\) from the already reviewed
\`RawCycle.strict_strip_of_root_gt_one\`. It does **not** restate
or reconstruct the strip/cut proofs.

## 2. Artifact and exact immutable starting evidence

- Existing starting branch: \`lean02/lcycle2\`,
  \`73b56a2f3a60a3fd9c2b3fe24ae9398009db465a\`.
- Previously passing inherited \`Cycles.lean\` blob:
  \`cac00c34fe8a3e3044f95f7c3c7a8fc0b7910bc3\`;
  \`Rooting.lean\` remains
  \`d817660754773fdb2800354ab4249b887c3c8c5a\`.
- New candidate commit:
  **\`19ee1f537b30babc224e278df429a657936ab740\`** on
  [\`lean02/lcycle2\`](https://github.com/aaronksolomon/Collatz_Project/tree/lean02/lcycle2).
  Changed Cycles blob \`7bae02d5f4f0b108a212ae3d9057bff67a643bd4\`.
  No changes to Rooting, Words, accepted modules, manifests or setup.
- [Hosted check 40063463483](https://github.com/aaronksolomon/Collatz_Project/actions/runs/40063463483)
  triggered for these changed bytes. Status at this record:
  **in progress**. Its run/publisher may not be cited as PASS
  until the immutable report exists and matches source/targets.

Code is in \`lean/CollatzCandidates/Cycles.lean\`. New declarations:
\`BinaryPath\`, \`binaryBlock\`, \`expandBinary\`,
\`decodeAfterOdd\`, source decoding/length/count lemmas,
\`BinaryPath.zeros_power\`, \`BinaryPath.one_block\`,
\`BinaryPath.toRaw\`, \`BinaryCycle.toRaw_of_odd_start\`,
and \`BinaryCycle.toNontrivialRaw_of_odd_start\`.
Nine new principal axiom queries were appended after the inherited
ones. The frozen Words provider is unchanged at
\`7c93334ad2c8ab926b6e430e961df32cfd9ed12e\`.

## 3. Source domain, least-period debt and counterexample guard

**Chosen odd phase.** The theorem takes a binary source already rooted
at a true branch. A positive nonzero binary cycle with an odd branch
can choose such a physical cut; a *general* binary source carrier may
start at an even phase, so source rerooting with its **actual** cut
state remains an explicit next bridge. The nonempty/one-count
condition must not be silently omitted (all-zero binary words
may realize the zero signed orbit).

**Nontrivial root.** The source-to-raw theorem accepts signed physical
cycles; its positive/nontrivial wrapper explicitly requires
\`1 < c.root\` at the source's selected odd phase. CC-R7a
licenses this for a nontrivial positive cycle because an orbit through
one is the trivial cycle. An arbitrary printed word of length \(n>2\)
does **not** license it: repeated \(\mathtt{true,false}\) at root 1
has \(n=4,u=2\) but is the repeated trivial positive cycle.
The distinct source guard is needed until the root-one and period
semantics are transported formally.

**Least period.** The adapter preserves **printed** binary length \(n\)
and total one-count \(u\) exactly. It does not derive pairwise
distinct odd states or least binary/odd period. For IAQH-C4 and
CR13-T1, source least-period assumptions must be stated and
their transfer reviewed; no inference from \(|w|=u\), \(u>1\)
or mere cyclicity is valid.

**Status boundary.** Original CC-R1–R7a source:
\`docs/research/cycle-bounds/cycle-bounds-results.md\`, current
blob \`9556ab2c0b3c2e7ff972e8e32b1b7f227cc4aceb\`.
IAQH common context/R1/R2:
\`d1e5fbaded3d67573075620a1aa6aff64649ce6a\`.
LEAN01 exact independently reviewed candidate source:
LCYCLE1 \`28f8d43976a8618d0360ac56d8f227c5ef827ef2\`;
LCHECK1/32 section 8. LEAN02 LVERIFY2/01 accepted the
scientific selection but restricted binary/period transfer.
The work here attempts that forward physical source implication;
its new proof bytes require a new independent delta review.
No generic positive-cycle exclusion is claimed.

## 4. Next mathematical and acceptance decisions

1. Inspect the immutable hosted check including new target coverage,
   requested axiom outputs, authenticated source SHA and compiler
   diagnostics. Repair any actual Lean elaboration errors; do not
   advertise a draft as compiled.
2. Supply a physical binary reroot-to-odd lemma (or state the
   exactly required source chosen-cut premise) while preserving
   the actual root and source prefix path.
3. Delimit or prove odd-coordinate least-period correspondence on
   this particular source path; period hypotheses must be genuinely
   sourced, not silently bundled as a constructor axiom.
4. Ask independent LVERIFY2 (on explicit resume) for exact source,
   witness and period-semantic review; LARCH2 can consume the
   new adapter once exact source/review identities are available.
   LCR1 owns accepted-namespace promotion/audit/replay separately.

**Return:** still working within the assigned LCYCLE2 mission. This
record is an initial source candidate, not a completion claim.


## 5. Hosted proof diagnostics and correction — exact result

The first changed candidate at \`19ee1f537b30babc224e278df429a657936ab740\`
was **not** successful. Authenticated [run 40063463483/1](../../../../../../lean/check-results/LCYCLE2/19ee1f537b30babc224e278df429a657936ab740/40063463483-1.json)
reported failed, with four exact elaboration defects in the new source:
the repeated-false count simplification, commutation of \`1+|es|\`,
uncontrolled rewriting of \(e\) inside \(e-1\) in the block power
calculation, and referencing an unavailable variable \`x\` in
the empty-path induction branch. These are specific broken proof terms,
not evidence that the source mathematical transfer is false.
The inherited 26 requested queries still printed allowed axioms.

The corrected source on **\`lean02/lcycle2\` at
\`281714ab206007f0a48d210ffd137338b5cce0ba\`**,
\`Cycles.lean\` blob
\`534066606d64e15192ecbf355b1eb768e6bdf1e6\`,
uses (1) an explicit induction to count false replicates,
(2) \`Nat.add_comm\`, (3) a targeted \`congrArg\` for exponent
replacement before \`pow_succ\`, and (4) \`Path.nil _\`.
There were no changed statements or additions to RawCycle assumptions.

**PASS:** authenticated [compiler run 40063709653/1](../../../../../../lean/check-results/LCYCLE2/281714ab206007f0a48d210ffd137338b5cce0ba/40063709653-1.json),
report blob **\`d7d9e63a73ee3f3fe422587decc227c94abf8739\`**.
The trusted publisher recorded source commit/branch, owned
\`Cycles.lean\` blob \`53406660...\`, unchanged \`Rooting.lean\`
blob \`d8176607...\`, exactly two targets, complete untuncated
diagnostics, and zero exit codes for dependency/toolchain,
Mathlib cache, Words and both owner module builds.
The nine new requested principal axiom queries returned no
\`sorryAx\`; their actual sets are empty or subsets of
\`{propext, Classical.choice, Quot.sound}\`.
The previously checked 26 inherited principal queries continue
to have only permitted axioms. This is actual candidate compilation
and selected proof-print coverage, **not** independent semantic review,
accepted-namespace provenance audit or \`leanchecker\` replay.

**Next direction after this significant result:** preserve the proved
odd-start adapter unchanged, and provide source-carrying physical
rerooting from an arbitrary binary phase with a demonstrated occurrence
of a true bit. Prove the equality of original \(n,u\) with the rotated
binary itinerary and then distinguish nonunit-root and least-period
guards rather than assume them. If rerooting unexpectedly fails,
export the smallest exact missing physical-state or list identity.


## 6. Arbitrary original binary phase — physical rotation compiled

**PASS:** second owned candidate at `lean02/lcycle2`,
commit `0ea4cd6c7d56b2e44dac974070b2168f69004c1c`,
Cycles blob `e40164e9a5c1cfb6f8f682cd0630c63d057a9720`;
Rooting remains the inherited
`d817660754773fdb2800354ab4249b887c3c8c5a`.
[Run 40064031391/1](../../../../../../lean/check-results/LCYCLE2/0ea4cd6c7d56b2e44dac974070b2168f69004c1c/40064031391-1.json)
has authenticated passed report at Git blob
`3a00d2db8ed24d2cc9879858707dfe7b526a5a89`,
both targets completed exit zero with untruncated diagnostics.
All five newly requested principal queries have no `sorryAx`,
using only permitted `propext`, `Classical.choice`,
`Quot.sound` (two have no axioms at all).
All inherited and first-nine queries retain their successful coverage
on this exact source revision. Source/semantic adoption remains pending
independent review and LCR1 promotion.

**Actual new theorem:**
`BinaryCycle.toRaw_at_some_odd` accepts an actual arbitrary-root
`c : BinaryCycle bits` and proof that `true ∈ bits`.
It constructs a *literal* decomposition
`bits = a ++ (true :: b)`, physical prefix
`BinaryPath a c.root y`, and a positive-letter nonempty
`w` and genuine `d : RawCycle w` with

```text
d.root = y
expandBinary w = true :: (b ++ a)
totalExponent w = bits.length
w.length = bits.count true
```

The same actual source binary path is split at `a` and recomposed as
`(true::b)++a`. It proves the source-positive implication
`0 < c.root → 0 < d.root ∧ 0 < determinant w`, by propagating
positivity along **that exact prefix**. The arbitrary binary input
thus needs only an exhibited odd occurrence, not an odd *initial*
source phase. The first-nine odd-start theorem is preserved and
consumed, not reconstructed. This is now a compiled original-binary
**positive cycle → positive odd-step raw cycle** transfer.

**Exact period/nontriviality obstruction:** The source binary
cycle with bits `[false,true]` and root 2 follows physical
states `2 → 1 → 2`; it is positive and has original
`c.root=2>1`, but the **only odd cut** has physical
`y=1`, whose `RawCycle` word is `[2]`.
Therefore `c.root>1` at an arbitrary original binary cut
does *not* imply `d.root>1` at the odd cut. Repeating this
trivial itinerary yields arbitrarily long printed words; the
condition `bits.length>2` does *not* establish nontriviality
or least period. The next theorem should take an **explicit
physical odd-cut witness** with `y>1` and preserve that exact
witness; separately identify how the CC nontrivial/least-period
source hypothesis licenses such a cut, rather than postulating
it in `BinaryCycle`.

**Next discriminator:** prove physical binary-prefix endpoint
uniqueness and the source-supplied nonunit-odd-cut adapter, retaining
the chosen `a,b,y` and original `bits` `n,u`.
A failed endpoint-equality lemma would expose a critical witness
bridge; a passing result exports the clean restricted signature
for an independently reviewed source-to-endpoint consumer.


## 7. Same physical nontrivial odd cut — formal witness identity PASS

**PASS:** source commit `35db20deabab1019e8e9409c2f3e64a8884399e3`,
Cycles blob `72c63a058ca07767bf0b562b4d4842c3934489d4`.
[Authenticated run 40064323690/1](../../../../../../lean/check-results/LCYCLE2/35db20deabab1019e8e9409c2f3e64a8884399e3/40064323690-1.json),
report blob `4580aaaa712f0a2cc16e2293e82e9f9d2c357c86`,
compiled both owned modules and dependency, zero command failures,
untruncated diagnostics, no `sorryAx` in all requested principal
axiom prints, and allowed sets on both new declarations.

`BinaryPath.endpoint_unique` proves a binary integer path with
fixed bits and initial integer state has a unique physical endpoint.
This closes a **witness-identification** gap: an original-source
statement about a selected prefix endpoint cannot silently be
equated with an unrelated state obtained by a new split without
justification.

`BinaryCycle.toNontrivialRaw_at_odd_cut` now accepts an
original actual binary cycle, an explicit decomposition
`bits = a ++ (true :: b)`, the **source's actual**
`BinaryPath a c.root y`, and `1 < y`. It proves a positive-letter,
nonempty `RawCycle w` with root **exactly** `y`, the co-rotated
binary bits `true :: (b ++ a)`, original
`totalExponent w = bits.length`,
`w.length = bits.count true`, positive determinant,
and strict `w.length < totalExponent w < 2*w.length`.
It uses only already verified odd-start/strip lemmas after
verifying that its chosen rotation obtains that **same** `y`.

This is a *restricted, proved, physically rooted* source-to-strip
adapter. The source premise `1<y` is not inserted into a cycle
constructor, derived from arbitrary `c.root>1`, or inferred from
printed least period. CC-R7a licenses it for a properly
identified nontrivial positive cycle because an odd vertex at
one is in the trivial orbit; the formal source nontrivial/least
period classification remains its own theorem/predicate.
The existing `d.oneRootNecessary` consequently supplies
divisibility of the **same shared Words numerator**, and
`RawCycle.all_edges_positive_odd_exact` supplies the exact
physical exponent interpretation after `D>0`. No alternate
`rho` definition is introduced.

**Next improvement:** a nonempty positive closed *binary*
integer path must have an odd bit (an all-even positive orbit
cannot return to its start). Prove this as a strict all-even
descent and remove the separate `true∈bits` guard from the
general **positive** adapter, leaving only nontriviality
and least period as source-side distinctions.


## 8. Full positive binary source adapter — odd-bit guard discharged

**Final owned candidate and authenticated build:** 
`lean02/lcycle2` commit
**`8dc96c579cfc1c6d2f7a842fd8d1b3668c7a6bf3`**,
`Cycles.lean` blob
**`5cb87923250f6525a12a8df0119e42c86876f1a4`**;
`Rooting.lean` unchanged
`d817660754773fdb2800354ab4249b887c3c8c5a`.
[Passed immutable report 40064596130/1](../../../../../../lean/check-results/LCYCLE2/8dc96c579cfc1c6d2f7a842fd8d1b3668c7a6bf3/40064596130-1.json)
has blob **`a05b82a4e1f2b5ee757a63a1575c09c3edb9f762`**,
source commit and both exact blobs as above, complete diagnostics
not truncated and exit zero on every setup/dependency/build command.
All **nineteen LCYCLE2 requested principal axiom queries**
(nine first adapter, five arbitrary root, two same source nonunit cut,
three positive-source guards) and all **26 inherited Cycles/Rooting
queries** compiled. No `sorryAx`; selected axiom sets remain
subsets of `{propext, Classical.choice, Quot.sound}`.
The evidence is **candidate compilation and principal print coverage**,
not accepted-root transitive constant audit, independent replay,
independent semantic ACCEPT or formal adoption.

### New mathematical closure of the genuine-source guard

`BinaryPath.no_true_decreases` proves that a positive signed-integer
binary path with NO true bits is nonincreasing; if nonempty,
it strictly decreases. This uses only physical equations
`2*y=x` at each even edge, not numerator/root selection.
The nil path correctly permits equal endpoints.

Consequently,
`BinaryCycle.odd_present_of_nonempty_positive` proves

```lean
(c : BinaryCycle bits) →
(bits ≠ []) → (0 < c.root) → true ∈ bits
```

and `BinaryCycle.toPositiveRaw_of_nonempty` gives the precise
**positive CC binary-cycle → actual positive odd-step RawCycle**
bridge with no extra odd-bit hypothesis:

```text
input: c : BinaryCycle bits, bits ≠ [], 0 < c.root
outputs: a,b,y,w,d with
  bits = a ++ true :: b
  BinaryPath a c.root y
  d : RawCycle w, d.root = y
  w ≠ [], every e in w satisfies e > 0
  expandBinary w = true :: (b ++ a)
  totalExponent w = bits.length
  w.length = bits.count true
  0 < d.root
  0 < determinant w
```

The theorem uses the ACTUAL original binary path, yields its
actual selected odd cut `y`, preserves original printed
binary length and one-count exactly, and is not a new rational
fixed-point witness. The cut's physical state positivity is
proved from the binary prefix. No less explicit source
positivity assumption has been slipped into `BinaryCycle`.

The restricted companion
`BinaryCycle.toNontrivialRaw_at_odd_cut`
at the same final compiled revision adds only an explicitly
**supplied physical odd-cut** `BinaryPath a c.root y` and
`1<y`, then returns `d.root=y` and genuine strict strip
`u<n<2u`. The source classification establishing that
hypothesis from *original* nontrivial/least-period declarations
remains separate. A positive original binary source root
`c.root>1` alone is insufficient (the exact trivial
root-2 example in §6).

### Exact source crosswalk and disposition

| Original selected clause | Verified interface/effect | Remaining boundary |
|---|---|---|
| CC Part I original binary parity itinerary | `BinaryPath` branch equations preserve original physical integers and implicit parities; positive/nonempty closed itinerary maps to same-physical-cut `RawCycle`, `n=E(w)`, `u=|w|` | Source sign and empty/all-zero strata stay distinct |
| CC-R1, CC-R2 | Existing `Path.balance` and shared `Words.numerator` apply after physical compression; inherited compressed adjacency is checked | This work does not formalize equality to a *separately defined arbitrary-binary* CC `rho` or all binary one-bit rotation numerators |
| CC-R3–R4 | No new rational-only promise; original physical binary source is integral, compressed `D(w)` signed | Arbitrary rational fixed-point/denominator source classes not transported here |
| CC-R5, CC-R6 | Any source `d` exposes `d.oneRootNecessary` with unchanged `Words.numerator`; `d.root>0` and `D>0` proved from source positivity | Inherited raw one-root existence is available; its *reverse* expansion to a full binary `BinaryCycle` is not claimed in this work |
| CC-R7, CC-R7b | Original word and odd counts transported exactly, repeated printed words allowed | Primitive binary/odd necklace and least-period predicates not established by compression or length equalities |
| CC-R7a | For actual source odd-cut state `y>1`, physical `d.root=y`, `D>0`, existing strict strip immediately apply | Source theorem must independently license `y>1` from genuine nontriviality; root at initial even phase can be 2 |
| IAQH-C4 / CR13-T1 | Real positive odd-step `RawCycle` with exact chronological exponents; inherited `RawCycle.all_edges_positive_odd_exact`, `Rooting.rawCycle_exists_legal_rotation` and existing Endpoint remain available for *this same d,w* | Pairwise distinct odd states / least odd period and canonical selected-cut interpretation are separate source predicates and downstream proof/adoption obligations |

**Relationship to strongest prior:** LCYCLE1 source at
`28f8d43976a8618d0360ac56d8f227c5ef827ef2`
already proved and LCHECK1/32 independently reviewed
`RawCycle` one-root criterion, actual odd exponents, strict
nonunit-root strip and real physical legal cut. LCYCLE2
adds the **opposite original binary physical representation
transfer**, positivity/nonempty-to-odd extraction, literal
binary rerooting and source-specified nonunit witness identity.
It does not recreate the inherited strip/root theorem, conflate
integer vs rational cycles, or prove exclusion.

### Independent review and adoption handoff

**Request to LVERIFY2 at next explicit authorized resume:**
review the exact final LCYCLE2 candidate
`Cycles.lean` blob `5cb87923250f6525a12a8df0119e42c86876f1a4`,
source commit `8dc96c579cfc1c6d2f7a842fd8d1b3668c7a6bf3`,
and authenticated run/report `40064596130/1` above;
scope the new 19 declarations specifically, reused old 26
against the accepted LCHECK1/32 pin. Challenge Boolean parity
source fidelity, last block/trailing-zero handling, literal split
and source endpoint uniqueness, distinct original/rerooted roots,
`D>0` on the source-positive branch, trivial `[false,true]`
counterexample and no least-period inference. State
ACCEPT/RESTRICT/DISPUTE on exact theorem signatures, not on
the mere fact of compilation. No reviewer is auto-invoked here.

**Offer to LARCH2:** The earlier exact verified odd-start
provider `281714ab...` remains immutable and compatible.
The stronger verified positive-binary-source provider is the
**final** `8dc96c...` above. A binary-source-to-Endpoint
consumer may choose either exact pin, must retain its constructed
`d,w`, and may not silently replace the source nonunit or period
requirements with root-2/printed-length claims. No peer
manifest or code was modified by LCYCLE2.

**For LCR1 integration:** These are proof **candidates**
under `CollatzCandidates`, not `Collatz` adopted modules;
the 27 accepted Words/Incoming declarations remain unaffected.
New/changed destination bytes require their own semantic
review, full imported-constant and axiom closure,
independent `leanchecker` replay, source crosswalk and explicit
adoption decision. The corrected current CC source blob
`9556ab2c0b3c2e7ff972e8e32b1b7f227cc4aceb`
governs R1/R5 prose, not the historical pre-correction pin.

### Continuation

A successor should first check whether LVERIFY2 has reviewed
this specific final source byte revision and whether LARCH2
has a matching source consumer. If additional source coverage
is desired, the precise mathematical debt is an explicit
pairwise-distinct odd-state/least-odd-period predicate on
the given *physical source path*, and a proof that it
transfers to the extracted `RawCycle`, together with the
usual root-one trivial-orbit classification that licenses
`y>1` from the source *nontriviality* condition.
As an orthogonal optional source-coverage route, a
checked raw-to-expanded-binary inverse could finish a
fully bidirectional physical CC-R5 representation, but it
is not silently claimed by the current one-direction theorem.

**Return:** awaiting-resume after the four authenticated
changed-cycle candidate checks and the final scoped source
coverage handoff. This completes the assigned positive
original-binary to physical positive-letter raw-cycle
adapter at the guarded theorem scope; external period
transfer, semantic independent review and accepted-root
integration remain genuinely open.
