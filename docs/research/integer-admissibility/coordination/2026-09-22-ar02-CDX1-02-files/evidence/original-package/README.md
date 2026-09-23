# Collatz AR-02 research return — 22 September 2026

Start with **AR02-research-return.md**. The main new finite result excludes every positive integer below `2^75` with the 45-bit mechanical head. Together with the repository's TRA-HC assumptions, it gives `FirstShift <= 43` and first support `r <= 28`. It is not full-row exclusion.

## Files

- `AR02-research-return.md`: hypotheses, proofs, exact finite certificate domain, a scoped seam collision, conditional mixed-radix closing, and remaining limits.
- `sources.json`: repository source paths and the exact consulted Git blob identities.
- `screen.cpp`: independent flat exact root traversal.
- `prefix_tree.cpp`: exact radix/cylinder traversal.
- `verify.py`: Python arbitrary-precision audit; optional full C++ rerun.
- `evidence/`: full first-rejection histograms, auxiliary branch checks, and exact seam-control data.
- `SHA256SUMS`: hashes of the packaged source and evidence files.

The two C++ implementations were both run over the complete `2^30`-root cylinder. Their full first-rejection histograms agree. There were no overflows or unresolved cases. The maximum first-rejection depth is 482.

## Run the independent small audit

```sh
python3 verify.py
```

This checks the reference entrance and prefix, the equality and coverage counts of the retained exhaustive histograms, two extremal witnesses, all 640 roots of the exact `s=65,67` classes, 1,002 deterministic samples from the larger cylinder, the first-shift conversion, and the exact rational seam-control calculation. It uses Python's unbounded integers and fractions.

**This default command does not rerun the exhaustive billion-root computations.**

## Reproduce both exhaustive checks

Requires a C++17 compiler with unsigned `__int128` support, such as GCC or Clang. No third-party Python packages or downloaded data are needed.

```sh
python3 verify.py --full
```

This recompiles both supplied programs, executes each on the complete finite domain, and checks the entire histogram against the retained data. The proof note explains the arithmetic bounds and the coverage invariant.

Equivalent manual commands:

```sh
c++ -O3 -std=c++17 prefix_tree.cpp -o prefix_tree
./prefix_tree 45 737824103419 > tree-rerun.json

c++ -O3 -std=c++17 screen.cpp -o screen
./screen 44 737824103419 1073741824 10000 > flat-rerun.json
```

The flat program's first argument is `s=p-1`, a legacy interface from its first-mismatch tests: `44` means a prefix length of **45**, not a first-mismatch assertion. The supplied entrance for this run is the unflipped mechanical-head residue. Use the fixed arguments above for this certificate. The compact C++ sources are research checkers, not hardened general-purpose command-line libraries; their pre-singleton arithmetic safety proof is for the documented input range.

For each rerun require: the complete histogram agrees with `evidence/prefix_tree_45.json`, covered/rejected count is `1073741824`, maximum depth is `482`, and both `overflow` and `unresolved` are zero. An overflow, an unresolved case, or a nonmatching histogram invalidates that rerun; it must never be counted as a rejection.

The Python wrapper's two compiler invocations and executable runs operate in a temporary directory. The packaged files are not modified.

## Verification scope

This is a reproducible computer-assisted result, not a Lean proof or a repository promotion. Independent source/logic audit remains appropriate. No GitHub files were changed by the research session.

The seam collision deliberately uses a legal nonzero-phase rational parent with integer **responses**, not an integer Collatz cycle. Its missing full-zero hypothesis is part of the result's scope, not an omitted assumption.
