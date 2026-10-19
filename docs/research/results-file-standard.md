# Research Results File Standard

Status: canonical documentation standard

Adopted process update, 2026-09-21: connected readers may use authoritative
source sections directly. Compact companions are task/reuse-triggered; existing
covered exports must be updated/reviewed or marked stale when their sources
change. Routine state-packet maintenance is retired; preserved packets are
checked fallback sources. See the [compact standard](compact-theory-standard.md).

Results files are the stable theorem-facing layer of the research repository.
They primarily contain analytic or symbolic mathematics and admit only
exceptional theorem-level exact computational certificates. They sit between
append-only work and formal proof files:

```math
\text{analytic/symbolic derivation or exceptional exact certificate}
\longrightarrow
\text{results file}
\longrightarrow
\text{formal proof or downstream import}.
```

An optional compact companion exports a reviewed statement interface without
creating a second theorem authority. Results retain derivations; selected source
sections or reviewed compacts supply focused inputs. No companion must be created
merely because a result is new or revised.

### Accepted Lean coverage

An accepted Lean declaration formalizes only its exact reviewed statement and
imports. The repository results file remains the mathematical source, with its
hypotheses, derivation and status. Record formal coverage, source freshness,
independent semantic review, proof-check evidence and adoption separately in
the Lean crosswalk; a compiled theorem with stronger hypotheses covers only
that conditional scope. A correction to a source result can make formal
coverage stale without invalidating the old checked proof. Lean adoption does
not promote a new mathematical result or automatically formalize a whole
source family. The first scoped adoption and evidence are in
[LEAN01 LCR1/07](integer-admissibility/coordination/rounds/lean01/2026-10-18-lean01-LCR1-07-int.md).

## 0. Reserved Terminology

- **Probe outcome:** the factual output of a completed computation, including
  negative, null, partial, and inconclusive runs.
- **Supporting evidence:** a probe outcome that has not crossed either result
  promotion threshold; it remains in `working_data/` and the work ledger.
- **Empirical result:** a reviewed computational finding promoted to a
  workspace empirical-results file or consolidated program-level compute
  report and the empirical result index.
- **Theoretical result:** an analytic/symbolic theorem, or an exceptional
  closure-critical or landmark exact certificate, promoted to a standard
  results file and the theory result index.

Use **result** without qualification only for promoted empirical or theoretical
claims. Use **probe outcome** for run-level reporting. This terminology applies
prospectively; legacy artifact filenames and append-only historical entries are
not renamed merely for vocabulary consistency.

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
   hypotheses for another results, proof, or focused theory input to cite them
   without reconstructing local prose.
6. **Separated from strategy.** Research recommendations belong in a current
   directions file; chronological development belongs in a work ledger.
7. **Formula-first.** Theoretical results state quantified hypotheses and
   conclusions in compact symbolic notation. Prose is limited to definitions,
   proof steps, and scope qualifications needed to make the statement true.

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

Central open conjectures may appear when clearly labeled. Retain material
falsified/discarded analytic claims when they clarify the surviving scope or
prevent reuse of a false route; do not erase them merely to shorten presentation.

## 2. Canonical Layout

Use this order, omitting only sections that genuinely do not apply:

1. Title.
2. Date and document status.
3. Scope paragraph and links to the governing proof, work, or source files.
4. A top-level `## Common Result Context` stating the domain, sign regime,
   standing inequalities, integrality, gcd assumptions, and other hypotheses
   shared by multiple results. A result inherits this context unless it
   explicitly narrows or overrides it.
5. Problem setting and notation not already contained in the common context.
6. Imported foundations, each with source and exact status.
7. Named results in dependency order.
8. For each result:
   - stable label and descriptive name;
   - status;
   - exact hypotheses and conclusion, written formula-first and carrying stable
     equation tags on every reusable displayed statement;
   - a literal `**Bound Result.**` label when the principal conclusion is a
     quantitative bound;
   - proof or derivation;
   - scope note when misuse is plausible;
   - provenance pointer when useful;
   - when computation must be cited, one literal `**Compute Support.**` block
     containing only the certified obligation/domain and durable references.
9. Consequences and interfaces to other programs.
10. Open boundary: the shortest precise account of what the file does not
   prove.
11. Source map.

## 3. Level Of Detail

The governing test is independent checkability, not length.

- Prefer $\forall$, $\exists$, $\Longrightarrow$, $\iff$, inequalities,
  congruences, and explicit parameter domains to verbal restatement. Remove
  narrative transitions and commentary that do not affect truth, scope, or a
  nontrivial proof step.
- State repeated hypotheses once in `## Common Result Context`; do not repeat
  them result by result. Typical context includes $D<0$ or $D>0$, parameter
  domains, gcd branches, positivity, integrality, rooting conventions, and
  definitions used throughout the file. Any exception must be stated beside
  the affected result.
- Every named result has a stable result code, and every reusable displayed
  statement carries a matching `\tag{CODE}` or source-preserving subtag. Tags
  are part of the import interface: focused inputs should be able to select the
  common context and tagged statements without copying surrounding narrative.
- A result or named subresult whose principal content is an inequality,
  asymptotic estimate, threshold, cardinality limit, finite horizon, or
  exhaustive numerical bound must be introduced by the literal label
  `**Bound Result.**`. This label classifies the conclusion; it does not replace
  the result code or proof-status label.
- Elementary algebra should normally be shown.
- A reusable combinatorial or arithmetic step should be stated as a named
  lemma and proved, rather than hidden in prose.
- A long proof may be compressed only when the compression still identifies
  the complete logical route. The formal proof file remains canonical for
  line-by-line numbering and audit bookkeeping.
- Imported literature may be quoted only as a precisely cited theorem with
  its hypotheses. Repository-specific reformulations must include the
  translation into local notation.
- Computational findings default to `working_data/` and the work ledger.
  Promote an exact certificate to a standard results file only when it meets
  at least one exceptional theorem criterion:
  1. **Closure-critical:** it discharges an explicitly named necessary finite
     obligation in an active closure proof, so a downstream theoretical result
     needs the certified statement as a direct premise; or
  2. **Landmark:** it establishes a genuinely novel and major standalone bound
     or exhaustive exclusion, such as a materially stronger cycle-length
     floor or complete exclusion of a significant precisely defined row
     population.
- Exact arithmetic, a large search, or zero observed counterexamples is not by
  itself enough. A promoted certificate must state its finite domain, reduction
  from the theoretical obligation, audit status, and boundary. Put checker,
  arithmetic-model, reproducibility-command, and artifact details in a durable
  certificate or report referenced from a `**Compute Support.**` block.
- Supporting computation never appears in the theorem statement or derivation.
  If it is directionally useful, the `**Compute Support.**` block may give only
  the supported obligation or bound, its exact domain, and links to the durable
  certificate/report. Exclude run history, exploratory discussion, census
  narration, tables, and raw counts from the results file.
- Results may retain useful mathematical explanation of the argument,
  construction, abstraction or scope in a literal `**Discussion.**` block.
  Research strategy and chronological narrative remain in their own layers.
  An optional compact companion supplies a minimal theorem interface; do not remove
  proof steps or helpful mathematical explanation merely to shorten a future
  prompt. Unlabeled discussion is not permitted inside a named result.

These layout and labeling requirements apply prospectively to new results and
to results materially revised after adoption. Do not perform retroactive
results-file rewrites solely for conformance.

A results file is therefore more complete than proof-derivation notes and less
procedurally formal than a numbered proof file. Work files preserve discovery
history and source provenance; they are not required reading for theorem use.

## 4. Relationship To Other Research Documents

Use this promotion test:

| Destination | Required threshold |
|---|---|
| `working_data/` + work ledger | Default for every probe, census, sample, diagnostic, and supporting certificate. |
| Empirical-results layer + empirical index | A reviewed structural finding that future theory agents are expected to need over the long term, but that is not itself an exceptional theorem-level certificate. Use a workspace file or consolidated program-level compute report. |
| Standard results file + theory index | An exact certificate that is closure-critical or landmark: it directly discharges a named necessary closure-proof obligation, or proves a novel major bound/exhaustive exclusion. |

Choose the highest threshold actually justified, and do not duplicate one
finding across the empirical and theoretical result stacks.

- **Work ledger:** append-only provenance, failed routes, intermediate
  calculations, theory-agent pushes, and computation history.
- **Results file:** polished, standalone analytic or symbolic mathematical
  statements and exceptional theorem-level exact certificates meeting the
  closure-critical or landmark threshold.
- **Compact companion:** the same covered theorem identities and truth
  conditions, stated minimally without derivations by default. Maintain and
  independently review it with its source under the companion standard; this
  is an export interface, not a new promotion or independent authority.
- **Empirical-results file:** `<workspace-folder-name>-emp-results.md`, reserved
  for reviewed computational findings that future theory agents are expected
  to need as durable structural constraints. Its mathematical body contains
  exact domains, predicates, values, essential statistics, and only minimal
  critical interpretation; a separate provenance companion carries methods,
  raw artifacts, hashes, and reproducibility paths. A program-level handoff may
  consolidate promoted findings from several owning workspaces into one report.
  Routine probes remain in work and `working_data/` summaries. Exceptional
  theorem-level certificates instead belong in the standard results file.
- **Proof file:** numbered formal assembly, explicit imports, and live proof
  debts. Proof-sequence files may be intermediate skeletons, explicitly labeled
  as such rather than formal proofs.
- **Directions file:** current priorities and conjectural routes.
- **Theory result index:** compact repository-wide discovery and status layer
  for analytic/symbolic results and exceptional theorem-level exact
  certificates; it points to results or proof files and does not replace them.
- **Empirical result index:** compact repository-wide discovery layer for only
  those computational findings that meet the durable promotion threshold.

When a theoretical or exceptional computer-assisted result is promoted,
synchronize its results file, any existing companion covering the changed claim,
formal proof if one governs the claim, and theory result index. A stale companion
must be marked unusable until reconciled; new companion creation is task/reuse-triggered.
Directions and navigation are reconciled
only at an explicit user-initiated checkpoint under the
[research rules](../workflow/research.md); mechanical repairs to already accepted
pointers do not reopen adoption. A companion update does not trigger a packet release or strategy revision. When an
empirical result is promoted, synchronize its empirical-results file and the
empirical result index. Historical work entries remain unchanged.

## 5. Empirical-Results File Standard

Create `<workspace-folder-name>-emp-results.md` only when the workspace has a
reviewed computational finding that future theory agents are expected to need
as a durable structural constraint beyond the current probe round. Use stable
labels such as `E1`, `E2`, and keep each entry standalone.

The empirical threshold is intentionally strict. A finding is not promotable
merely because the run was exact, large, reproducible, surprising, or useful
for selecting the next probe. It must preserve a reusable structural fact,
distribution, obstruction, or counterexample family that materially changes
the long-term theory search. Exceptional exact certificates meeting the
closure-critical or landmark theorem threshold belong in the standard results
file, not here. Everything below both thresholds remains only in
`working_data/` and the active work ledger and receives no stable result label
or index entry.

Every entry or consolidated program section uses this order:

1. **Status:** `Empirical — exhaustive on the stated finite domain` or
   `Empirical — sampled`.
2. A literal `**Result Statement.**` block immediately after status. State the
   exact domain, measured predicate or statistic, numerical outcome, and
   non-extrapolation boundary in the smallest self-contained mathematical or
   statistical form. For an exhaustive census, prefer cardinalities,
   proportions, extrema, or an exact compact table. For a sample, state the
   population and sampling frame, $n$, estimate, uncertainty interval or
   standard error, confidence/credible level and method, and material
   exclusions. Include counterexamples in the statement when they invalidate
   a reusable inference. This block is the theory-handoff import interface; it
   must not depend on later procedural prose.
3. Any indispensable definition not already present in the statement.
4. At most two or three material cases, only when they expose structure not
   visible in the aggregate values.
5. **Critical note:** only a non-obvious interpretation or non-extrapolation
   boundary needed to prevent misuse; omit it when the formulas suffice.

Do not include method narrative, arithmetic-model detail, tools, commands,
raw paths, hashes, logs, or audit history in the mathematical report. Put them
in a separately named provenance companion. For a theory handoff or program
checkpoint, prefer one compact consolidated report over separate mathematical
reports whose only distinction is workspace or run provenance. Raw artifacts
and operational manifests remain with their owning workspaces.

Do not duplicate ordinary work-ledger probe summaries. Promote only after a
multi-run or completed computation round has been reviewed for definitions,
reproducibility, and durable significance. Apply the result-first ordering to
new entries and entries materially revised after adoption; do not reorder
historical entries solely for stylistic conformance.
