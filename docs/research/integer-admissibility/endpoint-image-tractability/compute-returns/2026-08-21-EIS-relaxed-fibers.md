# EIS Relaxed-Modulus Fibers — Compute Return

Date: 2026-08-21

Status: complete finite probe outcome; supporting evidence only

## Compute Statement

For the seven `EIS-crit-01` rows, the probe exhaustively measured

```math
H_{M,r}^{\mathrm{crit}}(\vartheta)
=
\#\{w:\operatorname{ctype}_M(w)=\vartheta,
\ \rho(w)\equiv r\pmod M\}
```

at the true determinant $M=D=2^n-3^u$ and four pinned nearby admissible
same-bit-length controls.  It completed all $35$ moduli and
$13{,}945{,}100$ exact modulus-word evaluations.

## Exact Statistics

Every one of the $35$ moduli had at least one generalized critical fiber of
multiplicity at least three.  Across the full panel there were:

```math
201{,}587\text{ fibers of multiplicity at least }2,
\qquad
2{,}744\text{ fibers of multiplicity at least }3,
```

including $63$ fibers of multiplicity $4$ and none of larger multiplicity.
The total third falling-factorial moment was $17{,}598$.

The exact triple-fiber counts by modulus offset $M-D$ were:

| $(n,u)$ | lower controls | $M=D$ | upper controls |
|---:|---:|---:|---:|
| $(17,10)$ | $6,4$ | 1 | $6,1$ |
| $(18,11)$ | $48,12$ | 17 | $33,19$ |
| $(19,11)$ | $3,2$ | 5 | $22,7$ |
| $(21,13)$ | $181,843$ | 128 | $145,172$ |
| $(22,13)$ | $144,19$ | 44 | $26,28$ |
| $(23,13)$ | $69,28$ | 19 | $45,94$ |
| $(23,14)$ | $88,118$ | 122 | $110,135$ |

Thus all seven determinant/nonzero flags and all $28$ control/all-target
flags fired.  The true determinant moduli contributed $336$ nonzero-target
triple fibers, all of multiplicity $3$.

The smallest displayed determinant witness occurs at $(n,u)=(17,10)$,
$D=72{,}023$, type $(\sigma,k)=(11,7)$, and residue $32{,}771$:

```math
\begin{aligned}
w_1&=10110101100111001,&\rho(w_1)&=320{,}863,\\
w_2&=01010110100101111,&\rho(w_2)&=969{,}070,\\
w_3&=00111100110101101,&\rho(w_3)&=536{,}932,
\end{aligned}
```

with all three numerators congruent to $32{,}771\pmod{72{,}023}$.

At residue $r=0$, no multiplicity-three flag fired.  The seven true
determinants had no zero-target word, agreeing with `EIS-crit-01`.  Exactly
two control moduli had one zero-target word each:

```math
(n,u,M)=(21,13,502{,}831),
\qquad
(22,13,2{,}599{,}975).
```

All other control zero fibers were empty.  Hence the maximum measured
$H_{M,0}^{\mathrm{crit}}(\vartheta)$ was $1$.

All word-coverage, critical-depth, type-count, rank-unranking, numerator,
type, residue, and determinant-zero agreement gates passed.

## Artifacts And Scope Boundary

- zero-target records:
  `working_data/endpoint-image-tractability/EIS-relax-01-zero.csv`, SHA-256
  `77768be6ef6d50776631af45992dfdfe21106b7b712753b8f4b9745e445cdecf`;
- triple fibers:
  `working_data/endpoint-image-tractability/EIS-relax-01-triples.csv`, SHA-256
  `9b0f99bb81f8521cdbc23c0351bb9ce081fd6ce21196ec240fc22d55fb8673fe`;
- modulus summaries:
  `working_data/endpoint-image-tractability/EIS-relax-01-moduli.csv`, SHA-256
  `f5cf502ec7d97df749d71bd66fff2ea1f475e5ca40add28454fea8072acd7062`;
- events: `working_data/endpoint-image-tractability/EIS-relax-01-events.jsonl`,
  SHA-256
  `013d8e4d8a83b462fc895c6e626898aa7a12f204e201eeb87c1ddd1e48d182f2`;
- terminal checkpoint:
  `working_data/endpoint-image-tractability/EIS-relax-01-checkpoint.json`,
  SHA-256
  `a178a0691789d7871c62d5147088953c615b2e0e11b04ce79cabbb39f7315a50`;
- log: `working_data/endpoint-image-tractability/EIS-relax-01.log`, SHA-256
  `1dec7ebe797ad1d914c6288f28ce0a5d0d219b723232e50fb50eac69b06160ce`;
  and
- operational manifest:
  `working_data/endpoint-image-tractability/EIS-relax-01-summary.md`.

The generalized triples exclude a list-two conclusion based only on
critical geometry and determinant modulus while ignoring the target.  They
do not contradict the determinant-zero list-two conjecture.  The finite
control-zero counts do not separate a generic zero-target effect from an
effect special to $D=2^n-3^u$.  No asymptotic statement or empirical/theory
result is promoted.
