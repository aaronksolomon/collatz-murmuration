# AR-02 head-45 verification outcome

Status: PASS
Completed: 2026-09-22 21:18:07 -07:00 (America/Los_Angeles)
Session: `ia-ar02-head45` (detached; exited normally)

The supplied package is the previously missing artifact set for the
45-bit/$2^{30}$ return. All 19 entries named by its `SHA256SUMS` file match;
the package has 20 files including that manifest.

The supplied Python arbitrary-precision audit passed its reference arithmetic,
stored histogram comparison, all 640 exact $s=65,67$ roots, 1,002 deterministic
45-bit-cylinder samples, extremal witnesses and seam-control checks.

Both exhaustive C++ implementations were compiled locally with Apple Clang 17
using `-O3 -std=c++17` and replayed:

| Implementation | Coverage | Max first failure | Overflow | Unresolved |
|---|---:|---:|---:|---:|
| Exact radix/cylinder | 1,073,741,824 | 482 | 0 | 0 |
| Flat, 32 disjoint chunks | 1,073,741,824 | 482 | 0 | 0 |

The two complete first-failure histograms agree with each other and with both
retained package histograms. All checker stderr files are empty. The exact
domain is

```math
x_i=737824103419+i2^{45},\qquad0\le i<2^{30}.
```

Every root has an $N\le482$ with
$65\operatorname{OddCount}_{x_i}(N)-41N\le0$. Combined with the independently
reviewed TRA-S127.4--.5 prefix inequality and TRA-S113 first-departure
conversion, this verifies on TRA-HC

```math
\operatorname{PrefDown}_{16}\cap\mathcal Z_{u,z}=\varnothing,
\qquad
L\in\mathcal Z_{u,z}\Longrightarrow
r\le28,\quad\operatorname{FirstShift}(L)\le43.
```

This is a computer-assisted theorem-level certificate, not full-row exclusion
or a proof of the Collatz conjecture.

Tracked compact replay evidence:

- `../evidence/rerun-tree.json`
- `../evidence/rerun-flat.json`
- `../evidence/rerun-verification.json`
- `../evidence/default-audit.txt`
- `../evidence/rerun-transcript.txt`
- `../evidence/tracked-sha256.json`

The 32 flat chunk records and local binaries remain under
`working_data/integer-admissibility/ar02-head45-verify/`.
