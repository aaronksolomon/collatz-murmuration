# Collatz Boundary Release Strategy

Lean supersession notice, 2026-10-09: at the maintainer's direction, the
[repository Lean integration proposal](../research/planning/lean-integration-strategy.md)
supersedes this document's manuscript-first Lean scope, target selection and
sequencing, including the Z1 prerequisite for Lean work and §§5–6. Integration
now prioritizes foundations used by current coordination work and eventual
repository-wide coverage. Detailed implementation remains proposed. The
publication, Zenodo, Palomar and outreach controls remain in force. The earlier
plan below is preserved as the historical baseline for the superseded portions.

Status: active baseline skeleton
Opened: 2026-08-31
Immediate objective: publish the current manuscript on Zenodo with a DOI as
quickly as the identity and author-signoff gates allow

## 1. Purpose and boundary

This plan coordinates four related but distinct activities:

1. preserve a citable manuscript version on Zenodo;
2. build one reusable Lean library for the manuscript theorem spine;
3. register selected research-level Lean results with Palomar; and
4. conduct staged mathematical outreach from progressively stronger public
   evidence.

It is a release and information-sharing plan, not an IA research direction.
It must not change theorem scope, select the active proof program, or import
post-manuscript results into the released paper. The canonical manuscript,
release version, submission checks, and research mathematics remain governed
by their existing source files.

## 2. Current baseline

- The local manuscript source is
  `docs/research/integer-admissibility/manuscript-v5/source/manuscript-review.md`.
- `release.json` records manuscript version `0.11.2`, dated 2026-08-28.
- The v5 workspace describes the arXiv bundle as machine verified and awaiting
  author upload/signoff.
- The paper-site plan records a first public release at
  `aaronksolomon/collatz-boundary`.
- The theorem inventory contains 30 numbered results with a clean dependency
  spine, including 10 core results.
- Canonical symbols, consolidated results, state packets, exact computation,
  and manuscript-specific theorem inventories already exist.
- Consult the [artifact register](artifact-register.md) for recorded Zenodo,
  Lean and Palomar identities/status. A reserved DOI is not a published deposit;
  verify external state as part of an actual release task.

The first public site release means Zenodo will be the durable archival record
for the current manuscript, not its first public appearance. That chronology
should be stated accurately.

## 3. Governing sequence

```mermaid
flowchart LR
    A[Freeze Zenodo candidate] --> B[Reserve DOI]
    B --> C[Put DOI in PDF]
    C --> D[Rebuild and hash]
    D --> E[Publish Zenodo v1]
    E --> F[Sync citations and public site]
    E --> G[Build Lean library]
    G --> H[Formalize advanced targets]
    H --> I[Register selected Palomar entries]
    I --> J[Verification-backed outreach]
```

The number-theorist reading request can begin after the Zenodo DOI resolves;
it need not wait for Lean. Outreach that relies on formal verification should
wait until at least one important Palomar result is registered.

## 4. Milestone Z1 — Minimum viable Zenodo release

This milestone has priority over expanding the Lean plan.

### Z1.1 Freeze the candidate

Use the current approved manuscript version unless a real pre-deposit defect
requires a change. Confirm:

- canonical manuscript version and date;
- approved page format;
- exact public title and creator spelling;
- minimal AI-assistance and review-status wording;
- article rights or licence choice; and
- whether the existing verified source archive accompanies the PDF.

For speed and reproducibility, the preferred deposit contains the approved
PDF, the already-supported source archive rebuilt from the same source, and a
small checksum manifest. Do not add research data, notebooks, unpublished
results, or the private repository history.

### Z1.2 Reserve and embed the DOI

The author creates the Zenodo draft and reserves its DOI. Record the DOI in
`artifact-register.md`, then add it to the manuscript build metadata and title
page, rebuild the PDF and source archive, and regenerate their SHA-256 hashes.

Adding only release metadata may retain the manuscript version under the
repository's versioning rules. Any substantive manuscript edit requires the
appropriate version bump and new release date before rebuilding.

### Z1.3 Final identity gate

Before the author presses **Publish**:

- the PDF visibly contains the reserved DOI, manuscript version, and release
  date;
- the PDF and source archive build from the canonical source;
- filenames and hashes in the checksum manifest match the uploaded files;
- Zenodo title, creator, version, description, keywords, rights, and related
  identifiers match the files;
- the record does not overstate peer review, independent review, computation,
  or formal verification; and
- the author previews and approves both the record and PDF.

### Z1.4 Publish and synchronize

After publication:

- confirm the DOI resolves and the downloadable hashes match locally;
- complete the Zenodo row in `artifact-register.md`;
- update the public paper repository, website, `CITATION.cff`, and preferred
  citation with the DOI;
- record the synchronized public Git commit and release tag; and
- later add the arXiv identifier as related metadata when it exists.

Project policy should treat any changed manuscript files as a new Zenodo
version, even where Zenodo permits a short grace period for minor file
correction. Metadata-only corrections may use Zenodo's metadata editing.

### Z1 completion gate

Z1 is complete when the DOI resolves publicly, the archived files match the
recorded checksums, and the public citation surfaces point to the same
manuscript version.

## 5. Milestone L1 — Lean target map and repository skeleton

Begin this milestone immediately after Z1 is stable. Formalization order and
publication value are separate decisions: foundations come first in Lean,
while eventual Palomar entries should expose the strongest clean results.

### L1.1 Classify the theorem stack

Create `lean-target-matrix.md` from the current 30-result manuscript
inventory. For every result record:

- exact manuscript label and stable informal source;
- mathematical importance;
- estimated formalization difficulty;
- dependency depth and imported external results;
- statement stability and scope risk;
- usefulness as a reusable library interface; and
- Palomar research value.

Use a small ordinal scale with a written rationale. The matrix is a planning
instrument, not a claim that a theorem has been formalized or independently
verified.

Initial advanced candidates to assess are:

- Theorem 1.1, boundary representation, realizability, and orbit recovery;
- Theorem 4.1, principal evaluation kernel;
- Theorem 1.2 / Theorem 5.5, asymptotic and finite plateau complexity; and
- Theorem 6.5 / Corollary 6.6, singleton and one-swap exclusion.

Theorem 2.3 and Theorem 3.3 are likely foundational library milestones even
if a stronger downstream theorem becomes the first Palomar target.

### L1.2 Use one public formalization repository

Prefer a dedicated public repository, provisionally
`collatz-boundary-lean`, rather than exposing the private research repository
or mixing Lean implementation history into the paper-site companion.

A likely library decomposition is:

```text
CollatzBoundary/
├── Basic.lean
├── Words.lean
├── Cycles.lean
├── Bridge.lean
├── Profile.lean
├── Boundary.lean
├── Evaluation.lean
├── Orbit.lean
├── Plateau.lean
└── Singleton.lean
Palomar/
├── Representation/
├── EvaluationKernel/
├── PlateauComplexity/
└── SingletonExclusion/
```

The exact module graph follows the target matrix and Lean dependency audit;
this sketch is not an implementation commitment.

### L1.3 Formalization discipline

- Pin Lean, Mathlib, and all dependencies; commit `lake-manifest.json`.
- Give each Lean theorem an explicit crosswalk to the manuscript result and
  version it formalizes.
- Keep definitions, quantifiers, coercions, sign/gcd branches, and degenerate
  cases visible.
- Treat existing computation as regression support, not as a substitute for a
  Lean proof.
- Permit `sorry` only in explicitly marked development surfaces; release and
  Palomar Solution modules must contain none.
- Build continuously in CI and audit final axioms.
- Freeze a Git commit for every public claim.

L1 is complete when the public repository builds from a clean clone, the
target matrix and dependency graph are recorded, and the first foundational
module chain has no unresolved statement-design questions.

## 6. Milestone L2 — Formalize toward advanced results

The provisional dependency order is:

1. finite words, cyclic rotation, branch composition, and prescribed-parity
   realization;
2. mechanical paths, canonical rooting, and bridge reconstruction;
3. residue order, profile, boundary polynomial, and support/plateau language;
4. quotient-ring evaluation kernel, integral lift, and orbit recovery;
5. finite and asymptotic plateau complexity; and
6. singleton and one-swap exclusions, including imported explicit bounds.

After each layer, compare the Lean statement—not just the proof idea—with the
versioned manuscript statement and its exact hypotheses. If Lean exposes a
missing assumption or changes mathematical content, repair the manuscript
through its ordinary versioning process; do not silently make Lean prove a
different theorem.

L2 is complete when at least one advanced, research-facing result has a
machine-checked proof and a short auditable statement surface.

## 7. Milestone P1 — Palomar registration

The formalization repository contains the substantive development. Each
Palomar target exposes a small Challenge/Solution pair, a Comparator
configuration, targeted `formalization.yaml` metadata, and an exact informal
account.

One Palomar entry corresponds to one Comparator configuration. Several entries
may share one repository and commit, but each configuration is submitted and
reviewed separately. Register strong forward-facing claims selectively rather
than every implementation lemma.

Before submission, confirm the then-current Palomar requirements, including:

- public GitHub repository and full 40-character commit SHA;
- pinned toolchain and dependencies;
- short human-auditable Challenge source;
- exact Challenge/Solution type agreement;
- permitted-axiom and independent-kernel checks;
- unambiguous repository licence matching metadata; and
- accurate provenance, source relationship, limitations, classification, and
  AI-use reporting.

Do not describe Palomar as peer review, novelty certification, or validation
of the informal manuscript proof. State exactly what it records: the formal
proof at a pinned commit satisfies the registered formal statement under its
mechanical and editorial checks.

P1 is complete when at least one important result has a public Palomar ID and
the artifact register links that ID to the manuscript version, Lean commit,
Comparator path, and Zenodo DOI.

## 8. Milestone O1 — Staged outreach

### After Zenodo

Write the number-theorist friend with a small reading request. Ask for
mathematical interest, clarity, likely audience, and possible introductions;
do not ask for certification. Supply the DOI and identify the exact version.

### After one important Palomar registration

Approach Terence Tao with a concise note centered on the mathematical object,
the archived manuscript, the exact formalized result, and the bounded question
on which his judgment is sought. Avoid asking him to verify a large
AI-generated manuscript.

### Later targeted circulation

Tailor separate messages to researchers in Collatz/arithmetic dynamics,
formal mathematics, combinatorics on words, and AI-assisted mathematics.
Preserve the exact artifact version supplied and keep private correspondence
and permissions out of the public artifact register.

## 9. Decision points

Only the following decisions are needed before Zenodo publication:

1. which approved PDF layout is the archival PDF;
2. whether the verified source archive accompanies it;
3. the article rights or licence statement; and
4. confirmation that manuscript version `0.11.2` remains the deposit version.

Repository name, Lean module boundaries, first proof target, and Palomar entry
set are deliberately deferred until after the DOI is live. They must not delay
Z1.

## 10. Authoritative external requirements

Platform behavior should be rechecked at each submission. Current primary
references:

- [Zenodo: reserve a DOI](https://help.zenodo.org/docs/deposit/describe-records/reserve-doi/)
- [Zenodo: manage versions](https://help.zenodo.org/docs/deposit/manage-versions/)
- [Zenodo: manage files](https://help.zenodo.org/docs/deposit/manage-files/)
- [Palomar submission requirements](https://github.com/PalomarRegistry/PalomarPolicy/blob/main/CONTRIBUTING.md)
- [Palomar scope and verification model](https://palomar-registry.org/about.html)

The paste-ready deposit baseline is maintained separately in
[`zenodo-metadata.md`](./zenodo-metadata.md).
