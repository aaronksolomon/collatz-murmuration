# Exact Certificate For The Sixteen Pinned Head Roots

Date: 2026-09-19. Status: independently verified exact integer certificate
for [TRA-S127.2](../results/tra-head-closure-results.md#tra-s127--exclusion-of-the-adjacent-mechanical-head-downset).
This discharges the complete finite-root obligation in TRA-S116; it is not
a sample of roots or a general convergence claim.

## Finite statement and witnesses

```math
x^{(i)}=\frac{7005\,2^{70}-1568693}{7153}+i2^{71},\quad0\le i\le15,
\qquad P=(1101101101011011010)^\infty[0:70].
```

The quotient defining the base is an integer. For the physical map
$T(x)=(3x+1)/2$ on odd $x$ and $T(x)=x/2$ on even $x$, the first $N_i$
departure parities of $x^{(i)}$ form $P\eta_i$ in the table below. Their
one-count is $A_i$, and $d_i=65A_i-41N_i$.

| $i$ | $\eta_i$ | $N_i$ | $A_i$ | $d_i$ |
|---:|:---|---:|---:|---:|
| 0 | 100 | 73 | 46 | −3 |
| 1 | 11001101101111101100101111110001000 | 105 | 66 | −15 |
| 2 | 10110100 | 78 | 49 | −13 |
| 3 | 1111100011100110010 | 89 | 56 | −9 |
| 4 | 100 | 73 | 46 | −3 |
| 5 | 11010101111010111111100110000111101000 | 108 | 68 | −8 |
| 6 | 10100 | 75 | 47 | −20 |
| 7 | 111001010110101101111000 | 94 | 59 | −19 |
| 8 | 100 | 73 | 46 | −3 |
| 9 | 11000 | 75 | 47 | −20 |
| 10 | 101111010110001100 | 88 | 55 | −33 |
| 11 | 1111000100 | 80 | 50 | −30 |
| 12 | 100 | 73 | 46 | −3 |
| 13 | 1101110011000 | 83 | 52 | −23 |
| 14 | 1010101100 | 80 | 50 | −30 |
| 15 | 11101100010 | 81 | 51 | −6 |

Every $N_i$ is the first positive length with nonpositive density, and each
displayed density is strictly negative. The table contains 1,328 physical
transitions and has maximum prefix length 108. No state-$1$ or repeated-state
certificate is needed.

## Integer verification

1. Divide $7005\,2^{70}-1568693$ by $7153$ and check zero remainder.
   Form the sixteen distinct roots by adding $i2^{71}$.
2. For each table row initialize $X=x^{(i)}$ and $A=0$. Read the bits of
   $P\eta_i$ in order. For each bit $b$, check $X\bmod2=b$; replace $X$
   by $(3X+1)/2$ when $b=1$, or by $X/2$ when $b=0$; then set $A=A+b$.
3. At each positive prefix length $N<N_i$, check $65A-41N>0$. At the final
   length, check $N=N_i$, $A=A_i$, and $65A-41N=d_i<0$.

These checks use only integer arithmetic and the data displayed here. They
are sufficient to reproduce TRA-S127.2 independently of the collector.
The independent saved-record audit additionally verified all state chains,
the affine composition identity, CSV/JSONL agreement, root and run summaries,
complete index coverage, stopping conditions, and frozen source hashes:
16,193 checks passed with no failures. It generated no unrecorded transition.

## Reduction to the theoretical obligation

**Imported: TRA-HC and TRA-S116.** On the domain

```math
n=u+z,\quad0<z<u,\quad\gcd(u,z)=1,\quad D=2^n-3^u>1,\quad
u\ge64,\quad\frac{19}{12}<\frac nu<\frac{65}{41},\quad
m_{\mathrm{mech}}(n,u)<2^{75},
```

every hypothetical zero in $\operatorname{PrefDown}_{25}$ has root
$x^{(i)}$ for some table index. Its actual parity word repeats a canonical
legal word of length $n$ and weight $u$. If $A_N$ counts odd departures,
write $N=kn+t$, $0\le t<n$. Legality and repetition give

```math
A_N=ku+A_t,\qquad nA_N-uN=nA_t-ut\ge0.
```

Since $u/n>41/65$, every $N\ge1$ must have $65A_N-41N>0$, contradicting
its table row. No bound $N_i\le n$, minimum-state rooting, least-period
assumption, or general convergence assertion enters the deduction.

## Audit provenance

The full saved-record audit and checker are preserved with the local
[validation record](../../../../../../working_data/descent-completion/mcc-barrier/pinned-01/validation.json)
and [independent checker](../../../../../../working_data/descent-completion/mcc-barrier/notes/validate-pinned-01.py).
The displayed certificate and verification algorithm remain self-contained
if these operational files are unavailable.

| Frozen artifact | SHA-256 |
|---|---|
| Transition JSONL | `9c6311a341d36fa8c72c7e8f3cd6f936ad293b90b5fa8bb52287603bf2c98e69` |
| Root summaries | `492bca530af7e78f33fcde49034ab6fb5739fad2e97ee324c85ad73a760d3842` |
| Independent checker | `7517dfc19f67f7eb468e75efe8422352581b4a28955486f7dcba3d88b09a392e` |
| Collector | `89bc16d6ac4cbb760f45b9738c2030630bd055b35acd00357d1f2db9007d67b1` |
| Preregistration | `924a24ee5ab7c9ef96676e06feeaa73ee7bdf197381f0a261a5c7e7da224209a` |
| TRA head source before this promotion | `f14caf48ee2cb8356f2240d12572a29860612811e03ddf8c57180236cb7b6610` |

The source hash records the imported pre-promotion theorem file; appending
TRA-S127 intentionally changes that file's current hash.
