# SZA Compute Return 03 — Full Fourier Inverse Envelope

Date: 2026-08-09

## Computed Statement

For

```math
(n,u)\in\{(12,7),(13,8),(18,11),(21,13)\},
```

every occupied $H$, and every $k\in\{1,\ldots,D-1\}$, compute

```math
Z_H(k)
=
\sum_{\operatorname{ht}(L)=H}
e^{2\pi i k(\chi(L)-r_*)/D}.
```

For $k_H=[k2^{-H}]_D$, enumerate all maximal zero corridors $I$ of
$\mathbf d^{(k_H)}$, form

```math
(s_I,|h_I^\vee|),
\qquad s_I=u-|I|,
```

and retain the coordinatewise-minimal frontier $\mathcal P(k,H)$. For

```math
(S,K)\in
\{1,2,3,4\}\times\{1,2,4,8,16,32\},
```

compute

```math
E_H(S,K)
=
\max_{\substack{k\ne0:\\
\nexists(s,h)\in\mathcal P(k,H),\ s\le S,\ h\le K}}
|Z_H(k)|,
```

```math
\mathfrak M_H(S,K)
=
\frac{
\sum_{k\ne0}|Z_H(k)|
\mathbf1_{\nexists(s,h)\in\mathcal P(k,H):s\le S,\ h\le K}
}{
\sum_{k\ne0}|Z_H(k)|
}.
```

Calibration rows were $(12,7),(13,8)$. Held-out rows $(18,11),(21,13)$ were
opened only after the calibration selection file was written.

## Full Statistics

| panel | $(n,u)$ | heights | canonical dual frequencies | nonzero $(k,H)$ evaluations | threshold evaluations | qualifying thresholds |
|---|---:|---:|---:|---:|---:|---:|
| calibration | $(12,7)$ | $5$ | $954$ | $9{,}540$ | $228{,}960$ | $0$ |
| calibration | $(13,8)$ | $5$ | $815$ | $8{,}150$ | $195{,}600$ | $0$ |
| held out | $(18,11)$ | $7$ | $42{,}498$ | $594{,}972$ | $14{,}279{,}328$ | $0$ |
| held out | $(21,13)$ | $8$ | $251{,}414$ | $4{,}022{,}624$ | $96{,}542{,}976$ | $0$ |
| **total** |  | $25$ | $295{,}681$ | $4{,}635{,}286$ | $111{,}246{,}864$ | $0$ |

Calibration selection:

```text
no_calibration_threshold
```

At $(S,K)=(4,32)$:

| $(n,u)$ | surviving frequencies per height | nonzero frequencies | pooled surviving $L^1$ mass | row envelope ratio |
|---:|---:|---:|---:|---:|
| $(12,7)$ | $1{,}676$ | $1{,}908$ | $0.8538286$ | $1$ |
| $(13,8)$ | $1{,}550$ | $1{,}630$ | $0.9376595$ | $1$ |
| $(18,11)$ | $84{,}810$ | $84{,}996$ | $0.9961625$ | $1$ |
| $(21,13)$ | $502{,}678$ | $502{,}828$ | $0.9993657$ | $1$ |

Maximum conjugacy error: $4.55\times10^{-13}$.  
Maximum error against the existing complete spectra: $1.36\times10^{-12}$.

## Interesting Cases

At $(S,K)=(4,32)$:

| $(n,u)$ | $H$ | $k$ | $k_H$ | $\mathcal P(k,H)$ | $E_H/\max|Z_H|$ |
|---:|---:|---:|---:|---:|---:|
| $(13,8)$ | $2$ | $790$ | $1013$ | $\{(6,1)\}$ | $1$ |
| $(18,11)$ | $3$ | $21{,}249$ | $34{,}530$ | $\{(5,2)\}$ | $1$ |
| $(21,13)$ | $3$ | $188{,}561$ | $212{,}131$ | $\{(5,1)\}$ | $1$ |
| $(21,13)$ | $4$ | $188{,}561$ | $357{,}480$ | $\{(6,2)\}$ | $1$ |

Endpoint-height surviving maxima included $\mathcal P=\{(10,4075)\}$ on
$(18,11)$ and $\mathcal P=\{(11,17813),(12,9395)\}$ on $(21,13)$.

## Artifacts

- Full report:
  `working_data/sparse_zero_avoidance/sza_fourier_inverse_envelope_round_20260809.md`
- Calibration prefix:
  `working_data/sparse_zero_avoidance/sza_fourier_inverse_envelope_calibration_20260809`
- Held-out prefix:
  `working_data/sparse_zero_avoidance/sza_fourier_inverse_envelope_heldout_20260809`
- Log:
  `working_data/sparse_zero_avoidance/sza_fourier_inverse_envelope_20260809.log`
- Preregistration:
  `docs/research/integer-admissibility/sparse-zero-avoidance/sza-fourier-inverse-envelope-preregistration.md`
