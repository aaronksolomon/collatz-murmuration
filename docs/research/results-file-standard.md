# Research Results File Standard

Status: canonical documentation standard

Results files are the stable theorem-facing layer of the research repository.
They sit between append-only work ledgers and formal proof files:

```math
\text{work and computation}
\longrightarrow
\text{results file}
\longrightarrow
\text{formal proof or downstream import}.
```

## 1. Required Properties

A results file must be:

1. **Standalone.** It defines its domain, notation, hypotheses, and imported
   facts well enough to be read without the work ledger.
2. **Status-explicit.** Every named result is labeled `Proved`, `Imported
   proved`, `Computer-assisted proved`, `Proved conditional`, `Conjectural`,
   or `Falsified`.
3. **Derivation-bearing.** A proved claim includes a complete mathematical
   derivation or a compact proof that identifies every nontrivial step. A
   pointer to a work file is provenance, not a substitute for justification.
4. **Scope-safe.** The conclusion states exactly what has and has not been
   excluded. Conditional interfaces and unresolved hypotheses are visible
   beside the result that uses them.
5. **Importable.** Named statements have stable labels and sufficiently exact
   hypotheses for another results or proof file to cite them.
6. **Separated from strategy.** Research recommendations belong in a current
   directions file; chronological development belongs in a work ledger.

### Result-Code Namespaces

Canonical external result codes must be globally unambiguous.  Use a short
workspace prefix followed by the workspace's stable local family and ordinal,
for example `CBR-R18`, `CRF-R14`, `RLL-R3`, or `WFE-W8`.  A namespace-only
migration preserves the existing family letter and ordinal; semantic changes
such as `F` to `N` or `W` to `R` require a separate reviewed migration.

When modernizing a legacy bare-code results file, state the namespaced codes
at the top of the file and retain the former bare codes as explicit legacy
aliases.  Update current theorem-facing documents, but do not rewrite frozen
packets, archives, snapshots, or earlier append-only work-ledger entries.

## 2. Canonical Layout

Use this order, omitting only sections that genuinely do not apply:

1. Title.
2. Date and document status.
3. Scope paragraph and links to the governing proof, work, or source files.
4. Problem setting and notation.
5. Imported foundations, each with source and exact status.
6. Named results in dependency order.
7. For each result:
   - stable label and descriptive name;
   - status;
   - exact hypotheses and conclusion;
   - proof or derivation;
   - scope note when misuse is plausible;
   - provenance or verification pointer when useful.
8. Consequences and interfaces to other programs.
9. Open boundary: the shortest precise account of what the file does not
   prove.
10. Source map.

## 3. Level Of Detail

The governing test is independent checkability, not length.

- Elementary algebra should normally be shown.
- A reusable combinatorial or arithmetic step should be stated as a named
  lemma and proved, rather than hidden in prose.
- A long proof may be compressed only when the compression still identifies
  the complete logical route. The formal proof file remains canonical for
  line-by-line numbering and audit bookkeeping.
- Imported literature may be quoted only as a precisely cited theorem with
  its hypotheses. Repository-specific reformulations must include the
  translation into local notation.
- Computer-assisted results must state the finite domain, exact certificate or
  checker, arithmetic model, verification command or source, and the boundary
  beyond which nothing is claimed.
- Empirical observations belong in the workspace's separate empirical-results
  file when they meet its long-term promotion threshold; they must never appear
  in a proved theorem's dependency chain.

A results file is therefore more complete than proof-derivation notes and less
procedurally formal than a numbered proof file. Work files preserve discovery
history and source provenance; they are not required reading for theorem use.

## 4. Relationship To Other Research Documents

- **Work ledger:** append-only provenance, failed routes, intermediate
  calculations, theory-agent pushes, and computation history.
- **Results file:** polished, standalone mathematical statements and their
  derivations.
- **Empirical-results file:** `<workspace-folder-name>-emp-results.md`, reserved
  for durable, program-shaping empirical findings with exact domains, methods,
  raw artifacts, and reproducibility paths. Routine probes remain in work and
  `working_data/` summaries. Exact finite certificates proving a finite claim
  remain in the ordinary results file.
- **Proof file:** numbered formal assembly, explicit imports, and live proof
  debts.
- **Directions file:** current priorities and conjectural routes.
- **Theory result index:** compact repository-wide discovery and status layer;
  it points to results or proof files and does not replace them.

When a result is promoted, synchronize the relevant results file, formal proof
if one governs the claim, theory result index, directions/debt documents, and
navigation README. Historical work entries remain unchanged.

## 5. Empirical-Results File Standard

Create `<workspace-folder-name>-emp-results.md` only when the workspace has a
durable empirical finding that is expected to constrain or orient future
theory beyond the current probe round. Use stable labels such as `E1`, `E2`,
and keep each entry standalone.

Every entry must include:

1. **Status:** `Empirical — exhaustive on the stated finite domain` or
   `Empirical — sampled`.
2. **Question and definitions:** the exact predicate and quantities measured.
3. **Domain:** complete parameter bounds, exclusions, sample construction, and
   random seed where applicable.
4. **Method:** exact versus floating arithmetic, algorithm, tool, and command.
5. **Artifacts:** durable raw CSV/JSONL, log, plot, and summary paths.
6. **Finding:** the observed statement, including counterexamples and extrema.
7. **Research significance:** why this result is expected to shape long-term
   work.
8. **Boundary:** what is not established and why the entry is not a theorem.

Do not duplicate ordinary work-ledger probe summaries. Promote only after a
multi-run or completed computation round has been reviewed for definitions,
reproducibility, and durable significance.
