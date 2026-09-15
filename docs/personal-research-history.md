# Personal Research History and AI Context

This companion to the factual
[`Project Research History`](./project-research-history.md) preserves the
personal context behind the project. Dates and repository artifacts are linked
where possible; statements about motivation, education, and personal AI use
are the author's recollections rather than claims established by Git history.

- **Background.** I returned to mathematics recreationally after a long hiatus.
  I had stopped graduate study in computer science in 2002, and I am an amateur
  mathematician working outside academia.

- **2021 beginnings.** I began this Collatz project recreationally in 2021.
  The earliest preserved source is dated August 15, 2021 in
  [`collatz/coll_functions.py`](../collatz/coll_functions.py). I did not use AI
  systems in this early work.

- **AI-assisted exploration in 2023.** By August--September 2023 I was using
  GPT tools for coding support and mathematical exploration. Preserved examples
  include [`All GPT math.ipynb`](<../notebooks/archive/All GPT math.ipynb>) and
  material under [`notebooks/info/`](../notebooks/info/).

- **Two autumn 2023 lines of work.** Fixed-row computations led me to
  conjecture that the balanced mechanical word maximizes the minimum rational
  cycle coordinate over rotations. This was finite computational evidence, not
  a proof; the surviving work is in
  [`sparse_cycle.ipynb`](<../notebooks/nb cycles/sparse_cycle.ipynb>). In
  November, while plotting a shifted $\rho$-derived rational coordinate over
  parity words, I found an exact two-branch affine recurrence across dyadic
  word layers in
  [`rationals{1-2}.ipynb`](<../notebooks/rationals{1-2}.ipynb>).

- **Intermittent work through 2024.** I continued related experiments during
  2024 and then set the project aside. The preserved Git hiatus begins after
  October 14, 2024.

- **Return in May 2026.** Experience using newer AI systems on other coding
  projects suggested that they might help me formalize the earlier work and
  pursue deeper mathematical development. I returned to the repository on May
  11. By May 18, an AI-assisted process had produced the cycle-relevant AB-row
  proof recorded in
  [`ab-minimax-proof.md`](research/ab-minimax/ab-minimax-proof.md); the
  integer-admissibility program began on May 25.

- **From the old recurrence to the boundary formulation.** The 2023 affine
  recurrence was recovered on May 27 in
  [`rho_dyadic_word_recursion.ipynb`](<../notebooks/nb rho functions/rho_dyadic_word_recursion.ipynb>).
  It reopened a recurrence-based line of work. Later canonical bridge
  coordinates, dyadic gauge changes, level-set decomposition, and residue
  ordering eventually produced the dyadic profile and boundary-polynomial
  formulation used in the manuscript. The intermediate recurrence-to-Green
  step is summarized in
  [`discovery-context.md`](research/integer-admissibility/archive/manuscripts/manuscript/discovery-context.md),
  and the boundary itself is defined in
  [`central-bridge-results.md`](research/integer-admissibility/direct-exclusion/central-bridge/results/central-bridge-results.md).

- **A related, distinct modular normalization.** A July 16 AI theory update
  introduced the Bézout unit that places the powers of $2$ and $3$ in one
  modular coordinate, with $\xi^u=2$ and $\xi^n=3$. It shares the recurrence
  work's underlying $2$--$3$ arithmetic but is not documented as a direct
  deduction from the 2023 recurrence. Its provenance is preserved in
  [`constrained-rho-families-work-03.md`](research/integer-admissibility/direct-exclusion/constrained-rho-families/work/constrained-rho-families-work-03.md).

- **Human responsibility and AI contribution.** I have directed the research,
  selected which AI proposals to pursue, and made the final mathematical and
  editorial decisions. GPT-based OpenAI systems and Anthropic Claude systems
  have contributed materially to exploration, computation, proof development
  and criticism, drafting, and exposition. I review what I circulate to the
  best of my ability, but that review is not independent expert verification.
  No AI system is an author.
