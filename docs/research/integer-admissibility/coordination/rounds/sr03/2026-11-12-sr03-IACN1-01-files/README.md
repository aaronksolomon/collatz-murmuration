# IACN1 fixed-witness evidence

Companion to [IACN1/01](../2026-11-12-sr03-IACN1-01-rev.md).

- `witnesses.json`: 15 exact words, roots, native starts/endpoints and fit diagnostics.
- `check_witnesses.py`: Python 3.12, standard library only. Run `python3 check_witnesses.py` from this directory (or pass its absolute path). Uses affine composition/modular inversion independently of the collection decoder.
- `check-output.txt`: saved successful replay. This is implementation verification by the author, not independent semantic review.
- `panel-summary.json`: selected aggregate panels from 5,463 local rows; duplicates explicitly counted. Checker does not regenerate these aggregate samples.
- `trend-prereg.md`: frozen copy of the owning-workspace preregistration.
- `provenance.json`: exact source baseline, source/data hashes, collection/replay counts and timings.

The full run, original and corrected CSVs, code snapshots and logs remain local-only under `working_data/ia-closure-notebook/trend-adversaries/`. Earlier saved native witnesses come from `native-1000/` and `word-panels-100/` under the same owner. No remote availability of these ignored directories is implied. Fixed witness mathematics can be replayed without them or the notebook's uncommitted code. No external novelty check or canonical promotion is asserted.
