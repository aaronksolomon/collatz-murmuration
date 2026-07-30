# CTF Theory-Handoff Prompt Standard

This folder contains dated prompts prepared for direct user submission to a
theory agent. A prompt packages the current mathematical question and the
new evidence needed to address it; it is not a work ledger, directions file,
or process log.

Reference examples:

- [`ctf-post-pilot-data-review-2026-07-29.md`](./ctf-post-pilot-data-review-2026-07-29.md)
  for complete per-computation reporting;
- [`ctf-closure-handoff-2026-07-30.md`](./ctf-closure-handoff-2026-07-30.md)
  for a continuation prompt that imports a named prior state.
- [`ctf-rapid-cycle-review-2026-07-30.md`](./ctf-rapid-cycle-review-2026-07-30.md)
  for a compact continuation packet that preserves complete per-computation
  data and keeps repository provenance in a matched companion.

## Submission contract

- Name the exact prior prompt or state packet already supplied to the agent.
  Restate every new symbol, theorem interface, result, and boundary needed
  for the present task.
- If the prompt moves to a fresh theory thread, supply the named prior packet
  with it. The complete submission unit must not depend on repository access,
  unrecorded chat, or local shorthand.
- Mark the artifact `prepared` and `not submitted` until the user submits it.
  Do not create runner scripts, model logs, output placeholders, or detached
  sessions for a direct handoff.

## Recommended structure

| section | required content |
|---|---|
| Prior context and requested review | Name the inherited state and ask the broad theoretical question. |
| Exact setting | Define the problem, current symbols, domains, and distinctions needed by the new material. |
| New proved interfaces | State exact hypotheses, conclusions, and limitations; do not promote proposal language. |
| Computation snapshot | Give one subsection for every probe or exact stopped preflight since the inherited state. |
| Evidence boundary | State what was not exercised or proved and preserve important nonimplications. |

Every computation subsection should use the following pattern:

1. **Computed.** State the exact population, reconstruction or method,
   arithmetic model, controls, and selection rule.
2. **Data stats.** Give the complete counts and the row-, modulus-, stage-, or
   family-level tables needed to see the result. Do not replace a structured
   result with one headline aggregate.
3. **Specific cases.** Record informative concentrations, exceptions, empty
   branches, counterexamples, and exact negative cases.
4. **Boundary and authority.** Identify finite scope, validation status, and
   which run is authoritative.

Report an empty preflight when it explains why a planned probe could not
exercise its predicate. Report a superseded implementation briefly, including
whether its mathematical totals agreed, but do not present it as a separate
empirical result. Focused tests and integrity checks support a probe; they are
not additional probes.

## Style and theory neutrality

- Ask for conceptual understanding, an organizing principle, or a proof
  opening. Allow the theory agent to strengthen, combine, redirect, reject,
  or replace the apparent routes.
- Do not turn observations into a menu of required conjectures or prescribe
  one architecture. A requested response format should enforce claim status,
  hypotheses, and proof debts—not Codex's preferred theory.
- Keep factual computation agnostic. Put interpretation in the review
  question, not into empirical labels or table captions.
- Permit small local calculations. Discourage a large search, while allowing
  the agent to propose a tractable computation with a clear purpose or
  falsification target.

## Compactness and exactness

**Compress inherited exposition, not new evidence.** Name an already supplied
state instead of repeating it, use tables for repeated fields, and omit
routine workflow history. Preserve:

- exact finite or sampled domains and why they are complete;
- full versus projected, native versus homogenized, and raw versus normalized
  distinctions;
- zero counts and absent antecedents;
- pinned input hashes when dataset identity matters;
- exact claim status and theorem hypotheses; and
- enough data to recover the pattern without opening repository artifacts.

Use the canonical symbol glossary, `$...$` inline math, fenced `math` display
blocks, and code spans for schema names.

## Matched provenance file

Keep repository-only information in a same-stem companion named
`<prompt-stem>-provenance.md`. The companion should link back to its prompt,
be marked `local provenance companion; not part of the theory-agent
submission`, and contain the governing results, preregistrations, summaries,
raw records, commands, logs, or tool hashes needed for repository audit.

Do not append repository paths to the theory-facing prompt. The agent cannot
use them, and the mathematical and empirical digest must already be readable
on its own. A pinned input hash may remain in the prompt when it identifies
the exact dataset underlying a reported result; otherwise keep hashes in the
provenance companion.

## Final check

Before handoff, verify:

- every new probe and stopped preflight has a disposition;
- all promoted empirical findings appear with their decisive tables and
  cases;
- proved, conditional, conjectural, refuted, and finite empirical claims are
  distinguishable;
- no projected or normalized observation is described as a full result;
- the request remains open to an unanticipated theory architecture; and
- the prompt has a matched local provenance companion; and
- notation, companion links, and stated counts pass repository checks.
