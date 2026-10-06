# Project Research History

This is a concise, evidence-based chronology of the Collatz research project.
It records preserved sources and development milestones rather than theorem
status. Commit hashes identify the earliest repository evidence currently
known; linked files are the present locations of associated material. Personal
context and the author's account of AI use are preserved separately in
[`personal-research-history.md`](./personal-research-history.md).

- **August 15, 2021 — earliest preserved project source.** The header of
  [`collatz/coll_functions.py`](../collatz/coll_functions.py) records that
  date. The file entered Git with the initial commit, `2d4ef1a`, on October 1,
  2023. The absence of AI assistance at the 2021 stage is the author's
  recollection; Git cannot independently establish it.

- **August--September 2023 — AI-assisted work begins.** Files preserved in the
  October 1 initial commit include GPT-oriented conversion code and notebooks
  recording GPT-assisted coding and mathematical exploration. Surviving
  examples include [`All GPT math.ipynb`](<../notebooks/archive/All GPT math.ipynb>)
  and the notebooks collected under [`notebooks/info/`](../notebooks/info/).

- **October 19--20, 2023 — cyclic systems and the fixed-row extremality
  observation.** Commit `6d0c3a9` records the cyclic matrix formulation and
  exhaustive fixed-row comparisons in
  [`sparse_cycle.ipynb`](<../notebooks/nb cycles/sparse_cycle.ipynb>).
  The checked rows include all `1,144` cyclic classes at $(n,u)=(17,10)$ and,
  in `c75a274`, all `335` classes at $(15,9)$. The computations identify the
  then-called "uniform AB" word as maximizing the minimum rational cycle
  coordinate over rotations. This was finite computational evidence, not yet
  a proof; the later terminology is balanced mechanical/Christoffel class.

- **November 8, 2023 — shifted-$\rho$ dyadic recurrence.** Commit `1b8fc11`
  adds [`rationals{1-2}.ipynb`](<../notebooks/rationals{1-2}.ipynb>). The
  notebook enumerates leading-one parity words, plots the shifted coordinate

  ```math
  X(w)=\frac{2^{n+3}-\rho(w)}{3^u},
  ```

  in word order and sorted order, and reconstructs consecutive dyadic layers
  using

  ```math
  X_{k+1}
  =
  \left\{2x+\frac13:x\in X_k\right\}
  \cup
  \left\{\frac{2x-1}{3}:x\in X_k\right\}.
  ```

  This is a recurrence for a shifted $\rho$-derived rational/preimage
  coordinate, not the later periodic coordinate $\rho/(2^n-3^u)$.

- **2024 — intermittent continuation rather than a 2023 stop.** Repository
  history records parity-ratio work in `23f6a73` (January 23), partition and
  alternate-base work in `7e4dab6` (March 6), a version transition in
  `31ab6ed` and `0a903eb` (April 10), and further organization and experiments
  through October 14. The preserved Git hiatus runs from October 14, 2024, to
  May 11, 2026.

- **May 11--18, 2026 — project return and AB formalization.** Commit `aa64bb1`
  begins the repository restart. Focused extraction and proof work follows in
  [`ab-minimax-proof.md`](research/ab-minimax/ab-minimax-proof.md). The AB
  minimax statement remained open in `b28878e` on May 16; commit `b70528c` on
  May 18 records the proved cycle-relevant AB-row theorem.

- **May 25, 2026 — integer-admissibility program begins.** Commit `06385dc`
  introduces the program recorded in
  [`integer-admissibility-defect-program.md`](research/hercher/integer-admissibility-defect-program.md).

- **May 27, 2026 — the 2023 recurrence is recovered and extended.** Commit
  `ad6097d` adds the provenance-preserving
  [`rho_dyadic_word_recursion.ipynb`](<../notebooks/nb rho functions/rho_dyadic_word_recursion.ipynb>)
  and the durable
  [`rho-dyadic-affine-cascade.md`](research/rho-cascade/rho-dyadic-affine-cascade.md).
  The accompanying
  [`rho-local-ladder-proof-work.md`](research/rho-local-ladder/rho-local-ladder-proof-work.md)
  moves from the word-layer recurrence to cyclic $\rho$ rotation recurrences
  and local perturbations.

- **June 9--14, 2026 — cyclic Green-kernel formulation.** The June 9 proof
  spike, committed in `c75737f` on June 11, subtracts two cyclic $\rho$
  recurrences, treats word changes as two impulse sources, and solves the
  periodic forced recurrence with a positive Green kernel. The development is
  preserved in
  [`ab-h2-deficit-proof-sequence.md`](research/archive/ab-h2-deficit-proof-sequence.md),
  the June 12 result in
  [`ab-h2-large-row-deficit-proof.md`](research/ab-minimax/ab-h2-large-row-deficit-proof.md),
  and the June 14 consolidation in
  [`ab-green-floor-loss-program.md`](research/ab-minimax/ab-green-floor-loss-program.md).
  The old dyadic recurrence and the Green recurrence are related stages of the
  development, but they are not the same equation.

- **July 2026 — current manuscript and independent comparison.** The project
  developed the bridge--boundary--factorization manuscript now summarized in
  [`research-synopsis.md`](research/integer-admissibility/archive/manuscripts/manuscript-v4/research-synopsis.md).
  The same fixed-row extremal phenomenon is stated independently, in broader
  combinatorial scope, in Theorem 7.3 of the July 24, 2026 arXiv preprint by
  Carlos Fernández and Santiago Ibáñez. This comparison should be described
  as an independent preprint result, not as the origin of the project's 2023
  finite observation.
