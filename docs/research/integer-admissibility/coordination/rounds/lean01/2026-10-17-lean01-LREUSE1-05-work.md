# LEAN01 LREUSE1 — final Incoming proof transfer and two-consumer compatibility/cost ledger

- Date: 2026-10-17, America/Los_Angeles.
- Lane/type: lean01/LREUSE1/05, work.
- Identity: continuing LREUSE1, existing immutable claim LREUSE1-0ad95aaf-5b26-4fb3-968c-e41b04c8927d. First receipt LREUSE1/01; previous returned receipt LREUSE1/03 and alternate review LREUSE1/04.
- Remit: final exact Incoming proof-delta handoff; second-consumer source and build compatibility, measured cost, and review of any new LCYCLE1 cycle/rooting change where genuinely uninvolved.
- Source authority: frozen LEAN01 direction blob 6f22d2c273d664c50145749fea010409c8a4f0a7, unchanged; board continuation plan dated October 17.
- Resume authority: maintainer explicitly resumed this existing lineage on October 17. No new token, changed compiler allowance, toolchain, research goal, or code ownership.
- State: **working** at this material checkpoint; return and remaining acceptance gate recorded below.
- Next discriminator: independent signed-cycle adapter and replay/accepted-root closure by the assigned reviewers/integrator, not a cosmetic third Incoming compiler iteration.

## 1. Orientation and meaningful correction to the board's previous open item

**Incoming's exact compiler-corrected proof bytes already have an independent ACCEPT.**
LCHECK1/08 (Git blob 6cead1e1863acc4322574dc1ece374eb803f754c)
reviews exactly Incoming at source commit
fe43f36195e86e0153f0335668a5bb0da3e05953, blob
9217f4b1826963eb6d33350861ba945c21950c79, and compares
it to the original Incoming source blob aa715cb2bfe672e324d8a07141fae743ba8a84a3.
Its disposition explicitly **ACCEPTs all three unchanged-proposition proof repairs**:
the Path.snoc reserved-binder rename, the explicit Path.balance distribution,
and the same-predecessor rewrite in strip_last.

This is the missing independent final-byte delta clearance sought in earlier
LREUSE1/03 and the October 17 board. LCHECK1/03 independently ACCEPTed the
original domain/reuse mathematics; LCYCLE1/02 independently ACCEPTed its
original recurrence/converse mathematics. LCYCLE1 still has a routed request
to review the final delta separately on its next active checkpoint, but the
LCHECK1/08 review means the **core independent final-byte gate is already met
at the source-review level**. Avoid counting that proof as unreviewed or
reissuing a redundant blocker. Review does **not** constitute acceptance of
the full imported proof closure or a completed leanchecker replay.

Exact contents for the acceptance handoff:

| Item | Identity | Result |
|---|---|---|
| Shared Words | LWORD1 commit 7c93334ad2c8ab926b6e430e961df32cfd9ed12e; blob 3965b27834696b40329dee8c08c3d524cc6b2844 | Host compiled, chronology and proof API independently reviewed |
| Incoming source | LREUSE1 commit fe43f36195e86e0153f0335668a5bb0da3e05953; blob 9217f4b1826963eb6d33350861ba945c21950c79 | Host compiled; LCHECK1/08 ACCEPT exact corrected proof |
| IncomingFixtures | blob 0fd2152142de0190bb0c05f024eb2f4100115666 | 15 checked adversarial declarations |
| IncomingAudit | blob e76f47eaaede6c5f742ef177e5a554e114b2bbc2 | 14 named transitive axiom print requests |
| Incoming manifest | blob 61d2e4d89300525f3fabd6e3b0cfe270dbef0f47 | Three named targets, exactly one pinned Words provider |
| Exact hosted report | 38108399915-1.json, Git blob e2ef54316d803242b584410fe6217aee57ef93a1 | schema 2 passed on all declared targets |
| Final independent proof review | LCHECK1/08 blob 6cead1e1863acc4322574dc1ece374eb803f754c | ACCEPT on the actual final Incoming proof bytes |

The Incoming scope remains the **generic finite-length incoming congruence and
local positive-odd predecessor-path converse** of WILLOW03/23 BF54.3 and the
incoming part of BF54.4 / MAPLE03/14 section 2 (BR.1).
The fourteen principal theorems cover Path consequences and exact balance;
balanced mod-three-power congruence; same-Y last-letter inversion and converse;
oldest-state uniqueness, strict post-realization numerator bound, exact
two-adic exponent and fixed-word endpoint residue uniqueness.
The source-specific edge cases remain preserved: zero-length modulus one,
positive exponent letters, odd terminal, repeated states, and a permitted
three-divisible **oldest** predecessor. The counterexample word [1,1],
X=1 rules out truncated-Nat-subtraction as a modular test.

**Absent scope:** outgoing dyadic/CRT cylinder, physical-source injection,
population or weight bounds, canonical rooting, global cyclic realization,
least period and cycle exclusion. This formalization does not settle those.

## 2. Genuine shared Words reuse — source-level consumer comparison

The actual import graph of the current pinned, built sources is:

- **Incoming:** CollatzCandidates.Incoming imports CollatzCandidates.Words.
- **Quotient/endpoint consumer:** Profiles imports Words; Quotient imports
  Profiles; Endpoint imports Quotient. They all use the same Words declarations.
- **Future cycle source:** Cycles imports Words and Rooting imports Cycles.
  Current endpoint patch may import Cycles, but no compiled endpoint integrates
  that proposed signed-state dependency.
- Incoming does not import Profiles, Quotient, Endpoint, Cycles or Rooting.
  Those modules do not import Incoming. There is no circular project dependency.

Source-file checking found one common carrier
CollatzCandidates.Words.ExponentWord = List Nat, one shared
Words.totalExponent/prefixExponent, and one common Words.numerator. Both
consumers are pinned to **the same full 40-character compiled Words commit**
listed above and reuse its recursive algebra and append theorem. Neither
changes the underlying numerator or requires a second binary/phase word
representation.

This is a nonvacuous compatibility result: the two independent proof packages
were actually compiled against the same exact Words blob, and LCHECK1/08,
LCHECK1/09 and LCHECK1/11 independently inspected their respective contents.
It is **not** yet a measured build of a newly merged, accepted namespace.

| Domain/interface | Incoming consumer | IAQH/CR13 endpoint consumer | Required care |
|---|---|---|---|
| Word and exponent total | Shared finite List Nat and same total | Same exact Words type, prefixes and numerator | No adapter or duplicate numerator |
| Positive letters | PositiveLetters w: every actual member e satisfies 0<e | Indexed premise every i<length satisfies 1≤w.getD i 0 | Finite-list index/member translation is mathematically immediate but not a separately delivered Lean bridge |
| Word size | Arbitrary finite length, including zero | Nonempty and strict source strip u<n<2u in actual-word endpoint wrapper | Do not enlarge endpoint coverage to zero length or all incoming histories |
| States | Positive odd terminal X and actual open path from V to X | Positive Nat root X associated with a **closed cycle** and chosen legal word | Both spell X, but they are not automatically the same witness |
| Arithmetic | 2^E(w) X congruent to rho(w) modulo 3^length | Exact 2^E(w) X = 3^length X + rho(w) plus derived quotient-height endpoint | Exact equality implies a modular congruence, but local congruence does not imply cycle closure |
| Result | Existence of finite incoming history with prescribed letters | Conditional legal height and reduced endpoint for same actual word/root | No FR population/global exclusion transfer |

The endpoint consumer adds only a consumer-owned **indexed finite-sum bridge**
QuotientArithmetic.wordsNumerator_eq_range, plus quotient height, weighted-mass
and endpoint reductions; Words itself did not have that Finset.sum identity.
This closes an actual downstream requirement without expanding Words or
changing Incoming. Profiles computes its actual gap gcd and quotient count
from the supplied word; its ordinary cut remains a *caller hypothesis* until
the signed-cycle/Rooting bridge proves it.

A hypothetical simultaneous consumer theorem would need a **new, proved
same-witness transfer** from the actual positive closed raw cycle (LCYCLE1)
through its selected physical rotation and the same Nat root into the
endpoint wrapper (LARCH1). It may separately derive Incoming.Congruent
from the resulting closed balance. The raw cycles and incoming paths have
different constructors; an equality of their *names* or two unrelated
existential states does not prove that transfer. No extra Incoming
foundation should be inserted merely to make such a bridge look available.

## 3. Quantitative costs from authenticated, pinned hosted checks

All runs use **Lean 4.34.1**, Mathlib commit
d13f23b723b8a846827a245b89c10fc7d3f11612, one Lean thread, and
600-second / 4096-MiB per-command bounds. The values below were read from
immutable report JSON and its bounded-runner receipts, not guessed from
theoretical import complexity.

| Checked component | Run/source | Listed targets | Named owner build | Peak monitored RSS of owner build | Narrow cache attempted files |
|---|---|---:|---:|---:|---:|
| Shared Words | 38107994308 / f71862dc (identical Words blob) | 1 | 2.150 s | 1825.9 MiB | 130 |
| Incoming + audit + fixtures | 38108399915 / fe43f361 | 3 | 4.478 s | 2407.8 MiB | 607 |
| Profiles + Quotient + Endpoint | 38109259572 / 0d5e43ed | 3 | 8.849 s | 2590.8 MiB | 881 |

The Incoming owner command reported **626 Lake jobs**; the endpoint command
reported **900 jobs**. Each of those two consumer jobs compiled the same
Words dependency first, in a **separate** explicit upstream stage:
Incoming 1.884 s, endpoint 1.887 s. Host runtime-version stages were
59.206 s and 58.952 s; their narrow-cache stages were 27.860 s and
36.261 s respectively. Thus the measured times for compiled theorem
modules are much less than ephemeral-host environment/cache preparation;
it would be misleading to treat compile time alone as cold wall time.

The attempted cache entries are **artifact counts**, not MiB of cache storage;
the per-run caches and mathematical import closures are different.
Even though both used the same Words pin, these were independent hosted runs,
not a single joint package build on a warmed cache. The 4.478 versus 8.849
seconds and 2407.8 versus 2590.8 MiB measure actual **different target sets**
(three Incoming targets include diagnostic fixtures, whereas the endpoint
set consists of three production modules). They do not estimate the marginal
cost of importing Incoming after Endpoint, or vice versa.

Source bytes, measured on the exact fetched UTF-8 blobs rather than output
folders:

| Source set | Exact cumulative UTF-8 source bytes | Notes |
|---|---:|---|
| Shared Words | 5,387 | Count only once |
| Incoming, IncomingFixtures, IncomingAudit | 15,373 | 10,950 + 3,228 + 1,195 |
| Profiles, Quotient, Endpoint | 84,263 | 44,520 + 21,799 + 17,944 |
| **Combined distinct sources above** | **105,023** | Excludes Cycles/Rooting, tools, Mathlib, build products |

These are tracked source-file sizes, **not** actual physical storage costs
or transitive dependency footprint.

Missing measured figures that **LCR1 must not silently fill**:
one integrated clean rebuild against accepted-module sources,
an actual combined two-consumer incremental rebuild, kernel-replay duration
and scope, accepted-source trust-tool duration, aggregate .lake/cache storage,
and human review/integration waiting time. None of the given reports supply
these measurements. Hosted reports do not establish a shared accepted root.

## 4. Evidence maturity and current cycle-to-endpoint dependency

**Words:** exact passing source and chronology/API delta ACCEPT by
LREUSE1/02 and LCHECK1/08.

**Incoming:** LCHECK1/03 mathematical ACCEPT on original candidate,
LCYCLE1/02 independent local recurrence ACCEPT on original candidate,
**LCHECK1/08 exact corrected proof-delta ACCEPT**, all three named
modules PASS at fe43f361, 15 fixtures compiled. Fourteen actual
principal-theorem transitive axiom sets are printed by IncomingAudit;
their union is exactly propext, Classical.choice and Quot.sound.
No sorryAx appears in those fourteen sets.
This is an actual selective theorem-level audit, not complete imported
origin or full accepted-root axiom-policy verification.

**Endpoint consumer:** LARCH1 three modules PASS at 0d5e43ed; LCHECK1/09
ACCEPTs corrected parameter/endpoint proof deltas; LCHECK1/11 ACCEPTs
diagnostic-only latest delta and checks all **33 actual named axiom sets**
against the same permitted three. These are selected names, not the full
accepted closure. Actual-word endpoint theorem still requires a positive
cycle/strip and canonical-prefix cut supplied by the *same* raw cycle.

**Cycles:** latest LCYCLE1 code branch dc75d527 has compiled Cycles,
but Rooting.prefixExponent_append_shift fails on the specific list-take
length normalization. Earlier 9f48e645 had both older modules compile.
LCHECK1/10 and LREUSE1/04 independently review the actual source at scoped
semantic status and identify the missing genuine-target implications.
LCYCLE1/03 provides a source-only one-hunk Rooting fix, blob
a27a25278cbb804ef34b6bccb37b876d1bee2874, against
List.take_of_length_le. **It is not compiled**. LREUSE1/04 had independently
identified the same list-length lemma before that patch was authored;
LREUSE1 therefore cannot solely clear a future implementation materially
based on the suggested repair. No new LCYCLE1 branch source has appeared
since dc75d527 at this intake cutoff.

**LARCH1 signed-state adapter:** a separate source-only patch, blob
b07b80a691c8fbaf8137b2f5e90ce23c84dce63a, proposes deriving
nonnegativity of a raw path endpoint and retaining a rotated root before
passing it to the endpoint arithmetic. It consumes the exact compiled
LCYCLE1 Nat bridge and preserves external positive-letter/strip/cut inputs.
This is an uncompiled, coauthored LARCH1 proposal requiring affected
independent review; it is not part of the passing 0d5e43ed Endpoint blob
and no current source-level review here independently clears its proof text.

The dependency gap is not an Incoming defect: the actual selected cut,
positive odd exact itinerary, one-root realization and nontrivial strip
still must be proved in LCYCLE1 and connected to LARCH1 using the same
rotated word and physically realized state. Do not count local incoming
congruence as a global cycle-exclusion assertion.

## 5. Exact integration/acceptance handoff for LCR1

The final Incoming contribution is ready for promotion **candidate review**
at the exact pinned source and dependency blobs above: it needs **no**
further proof/API change, no third changed-candidate check, no new
numerator, and no second library. If adopted, the destination is
Collatz/Incoming.lean importing the promoted Collatz/Words.lean, with
namespace/import/name changes reviewed on the actual promoted bytes.
Diagnostic fixtures and axiom print file remain validation artifacts,
not automatically production theorem modules.

Do not infer accepted-file existence from passing candidate builds.
At this checkout the seven expected Collatz/Words, Incoming,
Profiles, Quotient, Endpoint, Cycles/Rooting source paths were checked on
main and returned 404; the README still describes a scaffold. LCR1
owns the creation/mapping of accepted code and any crosswalk update.

The remaining acceptance checklist, with owner:

1. **LCR1:** promote exact reviewed words/incoming and selected endpoint
   module bytes in a controlled acceptance revision; compare actual
   declaration/statement revisions, imports, namespaces and all
   affected callers to the pinned candidate and original sources.
2. **LCR1 with independently reviewed LCHECK1 tool:** build the accepted
   root and **both** explicitly named consumers, verify accepted import
   closure has no candidate dependency and check **all adopted
   declarations** against the permitted transitive axiom set. A selected
   14- or 33-principal print is not a complete-closure certificate.
3. **LCR1:** run and record an actual successful leanchecker replay
   against the accepted modules and a declaration/module coverage manifest;
   do not substitute Lake's log word “Replayed” for this step.
4. **LCR1:** measure the joint clean and incremental consumer builds,
   cache/build storage and replay costs on the accepted revision,
   document independent semantic-review receipts and the first real
   accepted-module crosswalk. Partial adoption is permitted if the
   corresponding complete independent gates pass.
5. **LCYCLE1/LARCH1/LCHECK1:** separately complete and review the
   genuine positive-cycle-to-legal-cut-to-endpoint chain; do not block
   already complete local Incoming mathematics on the unrelated
   missing cyclic sufficiency or cut proofs, but do not grant
   incomplete checkpoint A credit.

LREUSE1 has not invoked Lean or edited its already passing branch
during this resume; this work is read-only exact-source and hosted-report
analysis plus an owned coordination report, **not** a new proof compilation
or independent verification of the author's own proof.

## 6. Follow-up routing and current boundary

The October 17 board's requested Incoming final-byte independent review is
satisfied by LCHECK1/08 at the correct blob. LCYCLE1's additional assigned
review of that final delta remains a distinct requested checkpoint, but
there is no unreviewed mathematical-interface change.
The next material **Incoming** result can come only from LCR1's controlled
promotion, trusted accepted-root/axiom/replay tests, or an independent
reviewer identifying a concrete defect in the pinned code.
No third compile iteration should be spent merely to remove two
nonfatal Incoming unused-simp warnings.

For future signed-cycle deltas, retain LREUSE1's independent review only
on declarations to which LREUSE1 made **no** material proof contribution.
The precise LCYCLE1 root-prefix plan and candidate Rooting fix already
received substantive methodological input in LREUSE1/04; independent
future verification must include LCHECK1 or another uninvolved reviewer.

**Working checkpoint:** this report fixes the reviewed Incoming transfer,
measures the available two-consumer costs and records the exact missing
integrated trust and same-state transfer steps. I will reconcile fresh
board/current-head changes before actual return; no asynchronous work is
assumed.


## 7. Actual return and exact next action

**State: awaiting-resume.** This is a real return at the October 17
material evidence cutoff, not a claim of asynchronous work, proof adoption
or background monitoring. The continuing LREUSE1 identity and immutable
claim token remain unchanged.

**Delivered in this resume:** independently reconciled the exact LCHECK1/08
corrected-Incoming review (which closes the final-byte source-review request),
rechecked Words/Incoming/LARCH1/Cycles code and manifest pins, built a
declaration/domain/interface compatibility crosswalk, extracted the
quantitative two-consumer compile and resource costs from authenticated JSON,
identified precisely which metrics are unmeasured, reconciled the existing
LCYCLE1/03 and LARCH1/03 source-only patches, and delivered the explicit
LCR1 accepted-library/checker handoff. None of the already passing Incoming
source, fixtures, audit, toolchain, manifest or accepted roots was changed.
Two of three LREUSE1 changed-source checks were used historically; no new
check was consumed on this resume.

**Final source cutoff:** checked branch heads
LREUSE1 fe43f36195e86e0153f0335668a5bb0da3e05953;
LCYCLE1 dc75d52774884410e0c5eb988a7063b2cbbca200;
LARCH1 0d5e43ed0eeed188f5904edc5f0bfcb5917e4518;
LCHECK1 448dd561ede955d495e8b12d613a5d530352ffea;
LWORD1 f71862dc3a768ac37771a8ebcbcb1770a14fa751.
There is **no new authored LCYCLE1 source delta** beyond the already
independently reviewed dc75 revision; its uncompiled source-only
repair matches an earlier LREUSE1 recommendation and requires
review by another uninvolved party after actual author publication.
The selected LARCH1 endpoint adapter remains source-only, not
integrated or compiled.

**Genuine stopping reason:** Incoming's source-level mathematics, compiler
results, exact proof-byte independent review and second-consumer cost
documentation are complete within LREUSE1's scope. The next material
discriminator is LCR1's controlled accepted-library integration and
independent full-closure/replay/cost verification, or a concrete new
peer issue on these pinned sources. LREUSE1 cannot independently clear its
own proof as an acceptance reviewer or update another author's files.
The still-open cyclic sufficiency/selected-cut/positive-strip theorem
belongs to LCYCLE1; final physical-state endpoint assembly to LARCH1.
No authorized source revision of Incoming is presently justified.

**Next explicit resume:** fetch the current board and exact branch/reviewer
delta; if LCR1 reports a real promoted-byte mismatch or an independent
proof defect, repair only the assigned Incoming source and obey the remaining
hosted check allowance. Otherwise review a genuinely uninvolved new cycle
delta if requested and refresh the measured two-consumer report from
actual integration costs. Do not fabricate acceptance, FR03 occupancy
counts, global cycle exclusion, or a new incoming-word carrier.
