# Sparse Zero-Avoidance Empirical Results

Date: 2026-08-10

Status: active reviewed empirical-result layer for a completed program

This file follows the workspace empirical-results rules in the
[`Research Results File Standard`](../../../../results-file-standard.md). It records
finite computational findings only; no asymptotic or universal Fourier claim
is made.

## SZA-E1. Fixed Bounded-Seam Fourier-Inverse Failure Panel

**Status: Exact census on the displayed finite domain.**

**Result Statement.** On

```math
(n,u)\in\{(12,7),(13,8),(18,11),(21,13)\},
```

the preregistered inverse-envelope computation exhausted $25$ occupied
heights, $295{,}681$ canonical conjugacy-reduced frequencies,
$4{,}635{,}286$ nonzero $(k,H)$ evaluations, and $111{,}246{,}864$
threshold evaluations over

```math
(S,K)\in\{1,2,3,4\}\times\{1,2,4,8,16,32\}.
```

No threshold qualified. At the broadest threshold $(S,K)=(4,32)$, the
pooled unclassified $L^1$ masses were respectively

```math
0.8538286,
\quad0.9376595,
\quad0.9961625,
\quad0.9993657,
```

and the unclassified envelope attained the full row envelope on every row.
Thus the declared fixed bounded-complement/bounded-seam classifier failed on
the complete finite panel. This does not exclude growing-complexity inverse
mechanisms, other Fourier architectures, or any asymptotic theorem.

### Definitions And Method

For every occupied height and nonzero frequency,

```math
Z_H(k)=
\sum_{\operatorname{ht}(L)=H}
e^{2\pi i k(\chi(L)-r_*)/D}.
```

With $k_H=[k2^{-H}]_D$, every maximal zero corridor $I$ of the dual word was
reduced to $(s_I,|h_I^\vee|)$, and its coordinatewise-minimal frontier
$\mathcal P(k,H)$ was computed. A frequency was classified at $(S,K)$ only
if some $(s,h)\in\mathcal P(k,H)$ satisfied $s\le S$ and $h\le K$.
Rows $(12,7),(13,8)$ were the calibration panel; the held-out rows were
opened after the calibration selection `no_calibration_threshold` was
written. Maximum conjugacy and complete-spectrum discrepancies were
$4.55\times10^{-13}$ and $1.36\times10^{-12}$.

### Row Statistics

| $(n,u)$ | heights | frequencies | nonzero $(k,H)$ | threshold evaluations | $L^1$ mass at $(4,32)$ | envelope ratio |
|---:|---:|---:|---:|---:|---:|---:|
| $(12,7)$ | $5$ | $954$ | $9{,}540$ | $228{,}960$ | $0.8538286$ | $1$ |
| $(13,8)$ | $5$ | $815$ | $8{,}150$ | $195{,}600$ | $0.9376595$ | $1$ |
| $(18,11)$ | $7$ | $42{,}498$ | $594{,}972$ | $14{,}279{,}328$ | $0.9961625$ | $1$ |
| $(21,13)$ | $8$ | $251{,}414$ | $4{,}022{,}624$ | $96{,}542{,}976$ | $0.9993657$ | $1$ |

### Reproduction And Raw Artifacts

- compact report:
  [`sza-compute-return-03-2026-08-09.md`](../prompts/sza-compute-return-03-2026-08-09.md)
- factual run report:
  `working_data/sparse_zero_avoidance/sza_fourier_inverse_envelope_round_20260809.md`
- raw calibration and held-out files: prefixes
  `working_data/sparse_zero_avoidance/sza_fourier_inverse_envelope_calibration_20260809`
  and
  `working_data/sparse_zero_avoidance/sza_fourier_inverse_envelope_heldout_20260809`
- full log:
  `working_data/sparse_zero_avoidance/sza_fourier_inverse_envelope_20260809.log`
- preregistration:
  [`sza-fourier-inverse-envelope-preregistration.md`](../preregistrations/sza-fourier-inverse-envelope-preregistration.md)
- implementation and focused tests:
  `tools/probe_sza_fourier_inverse_envelope.py` and
  `tests/test_probe_sza_fourier_inverse_envelope.py`
