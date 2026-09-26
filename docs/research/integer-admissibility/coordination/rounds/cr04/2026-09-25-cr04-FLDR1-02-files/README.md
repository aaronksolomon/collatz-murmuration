# CR04 selective integration package

Prepared by FLDR1 for Codex. Intake/review cutoff:
`80af0183e1b98b7a34823ff3cc6d5a71084d4449`.

Start with [the review and twelve-agent dispositions](../2026-09-25-cr04-FLDR1-02-rev.md).
This package proposes THREE result families, not automatic promotion of all CR04
work. Source mathematics and completed exact checks are documented in that review;
Codex still checks the final restatements and placement diff. No canonical files
have been changed by producing the package.

## Delivery

The supplied ZIP has repository-relative paths under the existing CR04 folder.
Extract it at the checkout root without overwriting existing files (`unzip -n`).
GitHub reads worked during this review, but the available connector exposed no write
action and the local environment had no usable authenticated Git transport. Thus
this package is delivered as an archive, NOT a claimed GitHub commit.

The only proposed canonical changes are:

| Action | Destination |
|---|---|
| Create | `docs/research/integer-admissibility/descent-completion/relative-response/results/RR-rigidity-results.md` |
| Create | `docs/research/integer-admissibility/descent-completion/relative-response/results/RR-integer-island-results.md` |
| Create | `docs/research/integer-admissibility/descent-completion/relative-response/results/RR-root-prefix-results.md` |
| Append three grouped entries | `docs/research/theory-result-index.md` |
| Append Entry 10 | `docs/research/integer-admissibility/descent-completion/relative-response/work/relative-response-work.md` |

The three result candidates contain full statements and proofs. Their relative links
are authored for those FINAL locations, not their staging directory. Do not move the
review/evidence away from the CR04 paths referenced by the canonical candidates.
No ordinary compact, new workspace, navigation update, direction rewrite, empirical
result duplication, shared library change or census extension is included.

## Commands from the checkout root

```bash
P=docs/research/integer-admissibility/coordination/rounds/cr04/2026-09-25-cr04-FLDR1-02-files
python "$P/code/test_installer.py"
python "$P/code/apply_integration.py" --repo . --check
# After the focused final statement/scope review:
python "$P/code/apply_integration.py" --repo . --apply
git diff --check -- docs/research/integer-admissibility/descent-completion/relative-response/results docs/research/integer-admissibility/descent-completion/relative-response/work/relative-response-work.md docs/research/theory-result-index.md
```

Use the repository's existing Python environment; no dependency installation is
needed. The first command runs nine synthetic-checkout installer tests only. It is
not the repository test suite. The preflight is read-only and is also the default
when neither mode flag is supplied. `--apply` writes five files, does not run research,
and neither commits nor pushes. A repeat application makes no further changes.
Review untracked new result files as well as tracked-file diffs before committing.

The manifest pins selected source blobs, the unchanged index/work preimages and all
package assets. Unexpected source changes, existing result-ID use, changed payloads,
conflicting working/staged target content, merge conflicts and unsafe paths cause a
stop, not a guessed merge. Reconcile a real difference with the review; do not bypass
hash checks to force placement. Unrelated dirty/untracked files are untouched.

## Exact verification evidence

`run.md` records each research check before execution and its completed outcome.
The code/output pairs are:

- `independent_prefix_audit.py` / `prefix-replay.json`: literal byte-identical replay
  of RAVN2/04's independently authored checker (attribution retained in code/review).
- `released_prefix_audit.py` / `released-prefix-replay.json`: newly independent
  FLDR1 list-of-plateau implementation of FOX2 F1's changed final boundary.
- `fixed_checks.py` / `fixed-checks.json`: three exact inequalities and 3616 small
  interval-list regressions. The general graph theorem has an analytic proof.

Checkers can be rerun into a temporary output path; do not overwrite the recorded
outputs or run Python with `-O`. No rerun is required merely to reproduce the staging
operation. The RAVN source is copied here for standalone reproduction; canonical
RR-R50 links the original RAVN source already in the repository, not a new library.

All count streams completed within their recorded limits. No larger root ceiling,
all-row census, hidden-integer search, paid model or external computation ran. The
new canonical assembly is proposed: source acceptance, final presentation review,
placement and strategy adoption are separate dispositions.
