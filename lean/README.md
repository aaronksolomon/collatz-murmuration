# Lean library scaffold

> **Reading edition.** Some historical pins require translation. The checks described below have not been rerun for this edition. [Evidence and availability](../docs/release/availability.md)

This directory prepares the repository for the
[Lean integration strategy](../docs/research/planning/lean-integration-strategy.md).
Words and the generic Incoming consumer are adopted under `Collatz/` at the
27 declaration scopes recorded in `crosswalk.json`. The cycle-to-endpoint
chain remains candidate work. The environment uses
Lean 4.34.1 and Mathlib v4.34.1, pinned to commit
`d13f23b723b8a846827a245b89c10fc7d3f11612`. Lake records the resolved dependency
closure in `lake-manifest.json`. `CollatzSetup.lean` is a small Mathlib import
and arithmetic smoke check, separate from both research library roots.

## Package boundaries

- `Collatz.lean` is the root of the default `Collatz` target. Accepted modules
  will live under `Collatz/` and must never depend on `CollatzCandidates` modules.
- `CollatzCandidates.lean` is the root of the separate `CollatzCandidates`
  target. Candidate modules will live under `CollatzCandidates/` and may reuse
  accepted modules. Building this target does not adopt its contents.
- `crosswalk.json` records source identities and revisions, declarations and
  revisions, proof state, independent semantic review, adoption, freshness and
  unresolved premises separately. Its entries distinguish scoped accepted coverage from candidate work.

The minimal target configuration follows the official
[Lake reference](https://lean-lang.org/doc/reference/latest/Build-Tools-and-Distribution/Lake/).
The Python package remains independent of this package. Plan narrow Mathlib and
project imports once the library version and shared mathematical interfaces are
selected. The smoke target imports `Mathlib.Data.Nat.Basic`; research imports
will be chosen by actual proof dependencies.

## Environment and acceptance work

With elan on PATH, run from this directory:

```sh
lake exe cache get Mathlib.Data.Nat.Basic
lake build Collatz CollatzCandidates CollatzSetup
lake env leanchecker Collatz CollatzCandidates CollatzSetup
```

The cache command fetches only the smoke import and its dependencies. As research
imports grow, fetch their cache or use `lake exe cache get` for the full library.
Dependency upgrades are separate reviewed changes; do not run `lake update`
as routine acceptance. Keep `.lake/` untracked.

From the repository root, structural metadata checks use Python 3.12 (for the
existing development environment):

```sh
uv run --no-sync python tools/check_lean_scaffold.py
uv run --no-sync python -m unittest discover -s tests -p test_check_lean_scaffold.py
```

The checker validates package structure and crosswalk record consistency.
Each future result records source path/revision/result ID, declaration, module,
Lean revision, proof status and proof-check receipt, semantic-review receipt,
adoption status, freshness and unresolved application premises. Accepted
conditional theorems can retain application obligations; their proofs must be
complete. Historical acceptance can remain recorded while source coverage is
stale. The checker does not verify declaration existence, proof validity,
reviewer independence or actual import closure.

The [CI workflow](../.github/workflows/lean.yml) runs structural checks, focused
unit tests, all three setup targets and project proof replay. It uses pinned
CI actions and verifies that tracked dependency pins did not drift. This checks
the package, not adoption of any research result.

Repository structural validation is not proof acceptance. Before any adoption,
use the independently reviewed `tools/check_acceptance.py` against the selected
research declarations and pinned toolchain. It must establish declaration coverage in
the accepted import closure, exclude candidate dependencies, build the accepted
library and affected consumers, audit transitive axioms, and retain exact
revision evidence. Only `propext`, `Classical.choice` and `Quot.sound` are allowed
without a separate trust-policy decision. Replay accepted proofs at adoption
checkpoints with a checker supported by that toolchain. Independently review
the encoded mathematics against its source and record explicit adoption;
successful compilation alone does not establish semantic fidelity.

## Team work

The five-agent hosted route uses
[candidate checks](../.github/workflows/lean-candidate.yml) on each owned
`lean01/<lowercase-ID>` branch. A strict `lean/cloud-check.json` manifest lists
owned candidate files, explicit Lean modules or `python-tests`, and peer files
at full commit pins. Trusted main infrastructure validates ownership and stages
only these exact sources into the pinned package; candidate package/workflow
configuration is not an execution input. Module dependencies build first.
LCHECK1's candidate Python tests run independently before Lean dependencies.

Immutable schema-2 reports on main under `lean/check-results/ID/` retain stdout,
stderr, target coverage, source and manifest identity, pinned peer revisions and
per-step outcomes. Full diagnostics are also Actions artifacts. The separate
[report publisher](../.github/workflows/lean-candidate-report.yml) uses trusted
main code, authenticates revisions and creates files without executing candidate
code. Read the exact source report; partial tests, fixtures, missing inputs and
upstream failures do not establish complete candidate success. See
[LCR1/05](../docs/research/integer-admissibility/coordination/rounds/lean01/2026-10-10-lean01-LCR1-05-int.md)
for ownership, manifests and bootstrap evidence, and the
[Phase II operating receipt](../docs/research/integer-admissibility/coordination/rounds/lean01/2026-10-20-lean01-LCR1-08-int.md)
for current resource and resume rules. Phase II removes the pilot's fixed
changed-check counts while retaining the per-run limits and all acceptance
gates. New candidate modules or owners require a reviewed update to the
trusted owner registry and workflow branch list before using this route. The
historical LWORD1 schema-1 reports remain readable.

[LEAN01 coordination](../docs/research/integer-admissibility/coordination/rounds/lean01/lean01-direct.md)
owns the initial pilot assignments and launch gates. LCR1 owns integration,
package configuration and shared crosswalk changes. Creating this scaffold
does not launch the five-agent team or transfer mathematical authority from
existing sources. Lean becomes canonical for each established result family
only after its reviewed adoption; mathematical notation and prose remain tools
of discovery and interpretation for agents and people.

## Staged pilot acceptance

`Collatz.Words` and `Collatz.Incoming` preserve the reviewed candidate proofs
with only `CollatzCandidates` → `Collatz` substitutions. All 27 theorem
crosswalk entries are accepted at their stated scope; `lean_revision` identifies
the exact promoted module Git blob. Prior source reviews are pinned in the
[LCR1 integration receipt](../docs/research/integer-admissibility/coordination/rounds/lean01/2026-10-18-lean01-LCR1-06-int.md).
The independent promoted mapping review and exact proof-check receipts are
linked from the crosswalk; a successful build alone would not supply them.

The exact reviewed acceptance tool and its 52-test suite are integrated from
LCHECK1 `448dd561ede955d495e8b12d613a5d530352ffea`, with independent
LWORD1/03 and /05 dispositions. Run `python tools/check_acceptance.py --help`
for the prepare/capture/check interface. `prepare` executes no Lean commands;
it writes the exact bounded build/audit/replay command plan. Accepted crosswalk entries are selected automatically; use `--proposed` only
for a staged candidate declaration under the accepted root.

The acceptance import policy excludes **every other configured project-local
library** from the actual `Collatz` transitive closure, including
`CollatzSetup` and `CollatzCandidates`. Apply this to the audit's real imported
module inventory, not just source-text imports. Preserve the pre-audit snapshot
digest in an independently held receipt before starting audit, then verify it
again after replay. The existing checker supplies mechanical consistency under
a trusted-integrator evidence model; it does not authenticate hostile logs.

The main CI builds the staged root, anchors a pre-audit snapshot in a separate
workflow step, audits every declaration and transitive axiom, checks all configured
local-library imports, and replays the root with the pinned checker. Run the same
mechanical sequence locally with `tools/run_lean_acceptance.py prepare` and
`audit`; `--help` shows the exact inputs. Source freshness, promoted-byte review and explicit adoption are recorded
separately in the crosswalk and LCR1/07 disposition.


LEAN02 successor preparation and the exact consolidated candidate baseline are
on the [LEAN02 board](../docs/research/integer-admissibility/coordination/rounds/lean02/lean02-role-status.md).
Trusted lane assignments now live in `tools/lean_cloud_registry.py`; new owner
branches remain gated on independent operations review and LCR1 readiness.
The original library/toolchain and accepted foundation are reused.
