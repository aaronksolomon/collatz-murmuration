# What this edition contains

[Start here](../../README.md) · [Papers](../../papers/README.md) · [Theory](../research/theory-result-index.md) · [Observations](../research/empirical-result-index.md)

Use this edition to read the arguments and follow their development. A status such as “proved” or “adopted” records the project's assessment at the time. This edition does not independently certify those claims. Some sources and supporting records are unavailable. A surviving summary, citation or review cannot replace the missing evidence.

## Proofs and sources

| Where to look | Limits on verification |
|---|---|
| [Native alignment](../research/integer-admissibility/direct-exclusion/actual-orbit-packing/results/LR03-native-alignment-results.md) | LRNA-R1 cites boundary estimates and LRNA-R3 cites a padding argument. Some original derivations and reviews are missing. Check any use of those results against their stated hypotheses. |
| SR03 transport | The full profile-transport proof is unavailable. The related discussions and reviews give only a partial record. |
| [Selector phase](../research/integer-admissibility/direct-exclusion/selector-phase/results/selector-phase-results.md) | The historical outline and a separate explainer are unavailable. The retained lemmas have their own stated scope. They do not prove cycle exclusion. |
| Other supporting material | Some source audits, historical snapshots, working bibliographies, alternative derivations, comparison notes and the early H2 formulation are absent. Check citations against the original editions before relying on an imported claim. |

## Computation and data

- [Native placement](../research/integer-admissibility/direct-exclusion/actual-orbit-packing/results/SR01-native-placement-results.md) cites checks for SRNP-R1 through R3 and R8. Several verification scripts are missing. The combined verification run cannot be replayed in full here.
- The two Precise Return texts refer to an example checker for three fixed cases. It is unavailable here. Those examples illustrate the construction and do not establish the limiting statements.
- ER1 retains [reference tables](../../data/README.md). An earlier explanation, some local run summaries and some other large inputs are absent. The [primitive cycle table](../../data/3xq_cycle_fiber_map_primitive_n_le_12.csv) and its [generator](../../tools/map_3xq_cycle_fibers.py) survive. The interactive maps are omitted.
- Some notebooks are absent. Two illustration tools require the missing closure-geometry notebook. Retained notebooks may lack interactive displays, including observations recorded only in plots. Do not infer a negative result from an absent plot. Other saved outputs may include errors.
- Historical Lean manifests and code references can name earlier commit IDs. Formal checks and research runs have not been repeated for this edition. Dependency alerts remain under review. Installation and execution are unsupported.

## History and collaboration

This edition continues work developed as `Collatz_Project`. The filtered history preserves the sequence of work, including objections and unsuccessful approaches. Some commits now contain no file changes. Earlier commit identifiers, signatures, names and paths may no longer correspond to this edition. Archive tags mark historical work without endorsing its conclusions.

Historical instructions, role records and handoffs confer no assignment, access or permission to run research. Some initial contributions and required readings are missing, especially for LR03. Any continuation needs a current assignment and verified evidence. Cite the specific paper edition or the commit and path you used in this repository.
