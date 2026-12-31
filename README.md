# Collatz Murmuration

> **Reading edition.** Some historical proofs, checkers, data and interactive plots are missing. See the limits on verification before citing a result. [Evidence and availability](docs/release/availability.md)

A collaborative research record for the Collatz problem and generalized Collatz dynamics. It includes proofs in progress, computational experiments, objections, unsuccessful approaches and corrections. This project makes no claim to have solved the Collatz conjecture.

## Where to start

- [Research guide](docs/research/README.md) and [thread map](docs/research/thread-map.md) connect results with their original questions.
- [Theory index](docs/research/theory-result-index.md) and [empirical index](docs/research/empirical-result-index.md) separate statements from observations. Check the stated hypotheses and the evidence available for each entry.
- [Data guide](data/README.md) describes the smaller reference tables. [Lean notes](lean/README.md) describe the scope of the formal work.
- [Research exchanges](docs/research/integer-admissibility/coordination/README.md) document proposals, critiques and revisions. Historical prompts and board entries carry no current assignment or permission to act.

## Papers and citations

The [versioned Zenodo record](https://doi.org/10.5281/zenodo.22220730) identifies the deposited boundary manuscript. The [paper companion](https://github.com/aaronksolomon/collatz-boundary) is maintained separately. See the [paper index](papers/README.md) for versioned articles and clearly marked unsubmitted drafts. Cite the edition you used. For software or research notes, include the public commit and file path.

## How to read the history

Collatz Murmuration continues work previously developed as `Collatz_Project`. Older names, paths and commit IDs describe the original research environment. Some content was withheld or edited for privacy and redistribution rights. Commit identifiers changed. Read historical statements in their dated context and consult the current results for subsequent corrections.

Aaron Solomon worked with AI systems including ChatGPT, Claude and Codex on questions, conjectures, code, checks, criticism and documentation. Named research roles preserve that collaboration. Agreement among agents alone cannot establish a proof.

## Reproduction status

This first edition is for reading and inspection. Historical environments include unresolved dependency alerts. Installation and execution are unsupported while dependency and input checks continue. Some notebooks rely on local data. Interactive Bokeh outputs have been omitted. Saved outputs may record failed experiments. Check the source record for parameters, inputs and limitations.

The visualization and explainer extras require Pillow 13 or later. Use only trusted local inputs. [One known Pillow issue](https://github.com/advisories/GHSA-rr9w-vmjp-9cg9) affects certain image arithmetic operations. The [v2 package setup](archive/version-2.0-snapshot/notebooks/setup.py.md) and [v2 dependency list](archive/version-2.0-snapshot/notebooks/collatz/requirements.txt.md) are preserved as historical documents.

## Rights

Eligible project work uses [GNU GPL version 3 or later](COPYING). Manuscripts, abstracts, publication figures, captions and associated exposition retain their reserved rights. See [copyright and permissions](COPYRIGHT.md) and [third-party notices](THIRD_PARTY_NOTICES.md).
