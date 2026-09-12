# SZA Height-Stratified Primal--Dual Spectrum Preregistration

Date: 2026-08-09

Status: preregistered active Spike G; no output inspected at registration

Governing direction:
[`Directions 01`](./directions/sza-directions-01.md)

## Question And Exact Input

On the completed exact spectral rows

```math
(n,u)\in\{(12,7),(13,8),(18,11),(21,13)\},
```

does height normalization $k_H=[k2^{-H}]_D$ compress the selected coherent
frequencies into a small, held-out-stable family of bounded dual residual
words $\mathbf d^{(k_H)}$ or dual-corridor seams?

The immutable inputs are the corresponding 2026-08-08 bridge and full-spectrum
CSVs in `working_data/sparse_zero_avoidance/`.

## Preregistered Frequency Selection

For each row, take the union of:

1. the sixteen nonzero frequencies of largest $|Z_\chi(k)|$;
2. the sixteen nonzero frequencies of largest target-normalized real
   contribution; and
3. the sixteen nonzero frequencies of smallest target-normalized real
   contribution.

Ties are broken by increasing frequency. Selection is made from the existing
full spectrum before any dual-word statistic is computed.

## Recorded Data And Exact Check

For every selected $(k,H)$ record $k_H$, the full word
$\mathbf d^{(k_H)}$, support size, longest cyclic dual-zero corridor, its
typed seam $h_I^\vee$ when nonempty, additive order, bridge count, and the
height-stratified target contribution. For every bridge in that stratum verify
the exact integer form of `SZA-R8.8`:

```math
k(\chi(L)-r_*)
\equiv
\sum_t R_t^{(k_H)}q_t^{\mathrm{snap}}(L)
\pmod D.
```

## Decision Boundary

The classifier is supported on this finite panel only if selected
frequency--height pairs collapse to a small repeated set of exact dual words
or short typed seams whose complexity remains stable on both held-out rows.
It is falsified as a bounded-language classifier on this panel if the held-out
rows retain mostly distinct, high-support, row-specific words without a
repeated seam type. Intermediate behavior triggers a narrower Spike H keyed
to the observed repeated strata. No finite outcome is an asymptotic theorem.

## Detached Run

- session: `sza_height_dual_20260809`
- launcher: `tools/run_sza_height_dual_spectrum_20260809.zsh`
- log: `working_data/sparse_zero_avoidance/sza_height_dual_spectrum_20260809.log`
- outputs: `working_data/sparse_zero_avoidance/sza_height_dual_*_20260809_*`
- launch: `screen -dmS sza_height_dual_20260809 /bin/zsh tools/run_sza_height_dual_spectrum_20260809.zsh`
- status: the initial detached session exited before opening the log; the same
  launcher completed during immediate diagnostic invocation, with all
  checkpoints marked complete
