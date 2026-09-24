# CR03 verified integration package — REX1/04

Source snapshot: `99ece6eb561bcbf39b9e5a1e0c7807e5d522a290`. Mathematical review and dispositions are in `../2026-09-24-cr03-REX1-04-rev.md`. This package is proposed placement, NOT a canonical integration already performed.

## Codex: one bounded placement operation

From the repository root:

```bash
P=docs/research/integer-admissibility/coordination/rounds/cr03/2026-09-24-cr03-REX1-04-files
python "$P/code/test_place_integration.py"
python "$P/code/place_integration.py" --check
python "$P/code/place_integration.py" --stage
# Inspect the eight proposed result files under "$P/proposed/" and the audit.
python "$P/code/place_integration.py" --apply
python "$P/code/place_integration.py" --check
```

After application the check must report `pending_before: 0`. Inspect `git diff --check` and commit ONLY the eight result files and four index/ledger targets listed by the helper. No need to commit the duplicate staging directory. The helper never invokes Git, accesses the network, calls a model, runs mathematical searches, or commits/pushes. Do not override a hash or namespace conflict: inspect the changed source/target and reconcile the affected item.

`integration-plan.json` contains complete exact section-assembly recipes, literal context where needed, explicit identifier translations, source blob guards, and all index/work-ledger additions. It uses the already delivered, independently reviewed proof texts; Codex does not need to reconstruct proofs from chat. The resulting files include full derivations. Link rebasing preserves original fragment provenance. Each new untagged math display receives a file-local stable auxiliary tag. The eight files comprise one unnumbered CR03-R0 definition and seven consolidated results GC-R12–R13, DX-R26 and RR-R43–R46.

The prior CR02 metadata plan is still unapplied at the audited snapshot. This helper checks that plan's exact blob and source dependencies, applies its missing index/ledger suffixes first, and then applies CR03's suffixes. It also accepts the state where CR02's suffixes were already applied exactly. It does not duplicate them or rewrite historical bytes. New ledger entries are GC3, DX22 and RR8. Unexpected changes stop the operation before writing. No directions, READMEs, packets, other agents' returns or old mathematical files are changed.

## What was verified here

`code/verify_cr03.py` is an independently written standard-library checker, NOT the authors' program with their counters relabeled. `data/summary.json` gives the actual results of six completed stages and discloses two earlier resource-limited attempts. `data/progress.jsonl` and the two timeout receipts preserve that history. Commands to reproduce an individual stage are:

```bash
python "$P/code/verify_cr03.py" small /tmp/cr03-review
python "$P/code/verify_cr03.py" identities /tmp/cr03-review
python "$P/code/verify_cr03.py" wide /tmp/cr03-review
python "$P/code/verify_cr03.py" narrow /tmp/cr03-review
python "$P/code/verify_cr03.py" spacer /tmp/cr03-review
python "$P/code/verify_cr03.py" moments /tmp/cr03-review
```

A replay is not required merely to place unchanged reviewed mathematics. No large-row root search is run by these commands. `narrow` reconstructs whole-word roots and the required short arcs, not all 190537 common Green edges. The analytic asymptotic assertions and whole-fiber proofs were checked as proofs, not inferred from these computations. The stage files distinguish rational calibration mixtures from real integer-seed witnesses. The resource-limited attempts were reviewer implementation costs, not mathematical counterexamples.

Eight focused synthetic tests exercise placement path guards, source-hash refusal, exact extraction, tag/status normalization, link rebasing, old-byte preservation, idempotence and conflict-before-write behavior. A local authenticated repository checkout was not available in this review environment: full rendering/path validation on the actual checkout is therefore performed by Codex's `--check`/`--stage`, not misreported as already executed. The mathematical source sections, identifiers and target homes were inspected directly through the GitHub connector.

## Evidence status

Supporting numerical checks do not become separate theorem/empirical entries. Canonical statements are analytic, including the explicit symbolic constructions. Finite witness values remain in the round's evidence and Compute Support references. A commit, renderer check or successful script is not formal proof verification. Original source authorship and the exact omitted-global-test boundary are retained throughout.
