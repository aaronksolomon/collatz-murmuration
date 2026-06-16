# Small 3x+q Cycle Fiber Map

For a binary word $b$ of length $n$ with $u$ odd steps,

```math
T_{3,q}^b(x)=\frac{3^u x+q\rho(b)}{2^n},
\qquad
x=\frac{q\rho(b)}{2^n-3^u}.
```

The least absolute offset admitting an integer cycle for the word is

```math
q_0(b)=\frac{|2^n-3^u|}{\gcd(|2^n-3^u|,\rho(b))}.
```

The signed field `q_for_positive_cycle` is $q_0$ when
$2^n-3^u>0$ and $-q_0$ when $2^n-3^u<0$.
The all-zero word has only the zero fixed point and no positive entry.

This table excludes imprimitive repetitions such as `1010=(10)^2`
and `111=(1)^3`, which only repeat shorter cycle traversals.

Interactive plot: [3xq_cycle_fiber_map_primitive_n_le_12.html](../../data/3xq_cycle_fiber_map_primitive_n_le_12.html)

## Length Summary

| n | words | distinct $q_0$ | positive $q_0=1$ | positive-q words | negative-q words | max $q_0$ | median log2 $q_0$ |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 2 | 1 | 1 | 0 | 1 | 1 | 0.00 |
| 2 | 2 | 1 | 2 | 2 | 0 | 1 | 0.00 |
| 3 | 6 | 2 | 3 | 3 | 3 | 5 | 2.32 |
| 4 | 12 | 3 | 0 | 8 | 4 | 13 | 3.46 |
| 5 | 30 | 4 | 0 | 25 | 5 | 49 | 4.52 |
| 6 | 54 | 6 | 0 | 36 | 18 | 179 | 5.21 |
| 7 | 126 | 7 | 0 | 98 | 28 | 601 | 6.66 |
| 8 | 240 | 9 | 0 | 208 | 32 | 1,931 | 7.84 |
| 9 | 504 | 10 | 0 | 378 | 126 | 6,049 | 8.75 |
| 10 | 990 | 14 | 0 | 820 | 170 | 18,659 | 9.88 |
| 11 | 2,046 | 16 | 11 | 1,485 | 561 | 57,001 | 10.82 |
| 12 | 4,020 | 25 | 0 | 3,252 | 768 | 173,051 | 11.72 |

## Lowest Nontrivial Fibers By Length

Rows below exclude the all-zero word and show the smallest
`q0_abs` values for each length.

| n | rank | word | u | D | rho | q0 | signed q | x | period |
|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | 1 | `1` | 1 | -1 | 1 | 1 | -1 | 1 | 1 |
| 2 | 1 | `01` | 1 | 1 | 2 | 1 | 1 | 2 | 2 |
| 2 | 2 | `10` | 1 | 1 | 1 | 1 | 1 | 1 | 2 |
| 3 | 1 | `011` | 2 | -1 | 10 | 1 | -1 | 10 | 3 |
| 3 | 2 | `101` | 2 | -1 | 7 | 1 | -1 | 7 | 3 |
| 3 | 3 | `110` | 2 | -1 | 5 | 1 | -1 | 5 | 3 |
| 3 | 4 | `001` | 1 | 5 | 4 | 5 | 5 | 4 | 3 |
| 3 | 5 | `010` | 1 | 5 | 2 | 5 | 5 | 2 | 3 |
| 3 | 6 | `100` | 1 | 5 | 1 | 5 | 5 | 1 | 3 |
| 4 | 1 | `0011` | 2 | 7 | 20 | 7 | 7 | 20 | 4 |
| 4 | 2 | `0110` | 2 | 7 | 10 | 7 | 7 | 10 | 4 |
| 4 | 3 | `1001` | 2 | 7 | 11 | 7 | 7 | 11 | 4 |
| 4 | 4 | `1100` | 2 | 7 | 5 | 7 | 7 | 5 | 4 |
| 4 | 5 | `0111` | 3 | -11 | 38 | 11 | -11 | 38 | 4 |
| 4 | 6 | `1011` | 3 | -11 | 29 | 11 | -11 | 29 | 4 |
| 4 | 7 | `1101` | 3 | -11 | 23 | 11 | -11 | 23 | 4 |
| 4 | 8 | `1110` | 3 | -11 | 19 | 11 | -11 | 19 | 4 |
| 5 | 1 | `00111` | 3 | 5 | 76 | 5 | 5 | 76 | 5 |
| 5 | 2 | `01011` | 3 | 5 | 58 | 5 | 5 | 58 | 5 |
| 5 | 3 | `01101` | 3 | 5 | 46 | 5 | 5 | 46 | 5 |
| 5 | 4 | `01110` | 3 | 5 | 38 | 5 | 5 | 38 | 5 |
| 5 | 5 | `10011` | 3 | 5 | 49 | 5 | 5 | 49 | 5 |
| 5 | 6 | `10101` | 3 | 5 | 37 | 5 | 5 | 37 | 5 |
| 5 | 7 | `10110` | 3 | 5 | 29 | 5 | 5 | 29 | 5 |
| 5 | 8 | `11001` | 3 | 5 | 31 | 5 | 5 | 31 | 5 |
| 6 | 1 | `000011` | 2 | 55 | 80 | 11 | 11 | 16 | 6 |
| 6 | 2 | `000110` | 2 | 55 | 40 | 11 | 11 | 8 | 6 |
| 6 | 3 | `001100` | 2 | 55 | 20 | 11 | 11 | 4 | 6 |
| 6 | 4 | `011000` | 2 | 55 | 10 | 11 | 11 | 2 | 6 |
| 6 | 5 | `100001` | 2 | 55 | 35 | 11 | 11 | 7 | 6 |
| 6 | 6 | `110000` | 2 | 55 | 5 | 11 | 11 | 1 | 6 |
| 6 | 7 | `001111` | 4 | -17 | 260 | 17 | -17 | 260 | 6 |
| 6 | 8 | `010111` | 4 | -17 | 206 | 17 | -17 | 206 | 6 |
| 7 | 1 | `0000101` | 2 | 119 | 112 | 17 | 17 | 16 | 7 |
| 7 | 2 | `0001010` | 2 | 119 | 56 | 17 | 17 | 8 | 7 |
| 7 | 3 | `0010100` | 2 | 119 | 28 | 17 | 17 | 4 | 7 |
| 7 | 4 | `0100001` | 2 | 119 | 70 | 17 | 17 | 10 | 7 |
| 7 | 5 | `0101000` | 2 | 119 | 14 | 17 | 17 | 2 | 7 |
| 7 | 6 | `1000010` | 2 | 119 | 35 | 17 | 17 | 5 | 7 |
| 7 | 7 | `1010000` | 2 | 119 | 7 | 17 | 17 | 1 | 7 |
| 7 | 8 | `0001111` | 4 | 47 | 520 | 47 | 47 | 520 | 7 |
| 8 | 1 | `00011111` | 5 | 13 | 1688 | 13 | 13 | 1688 | 8 |
| 8 | 2 | `00101111` | 5 | 13 | 1364 | 13 | 13 | 1364 | 8 |
| 8 | 3 | `00110111` | 5 | 13 | 1148 | 13 | 13 | 1148 | 8 |
| 8 | 4 | `00111011` | 5 | 13 | 1004 | 13 | 13 | 1004 | 8 |
| 8 | 5 | `00111101` | 5 | 13 | 908 | 13 | 13 | 908 | 8 |
| 8 | 6 | `00111110` | 5 | 13 | 844 | 13 | 13 | 844 | 8 |
| 8 | 7 | `01001111` | 5 | 13 | 1202 | 13 | 13 | 1202 | 8 |
| 8 | 8 | `01010111` | 5 | 13 | 986 | 13 | 13 | 986 | 8 |
| 9 | 1 | `000111111` | 6 | -217 | 5320 | 31 | -31 | 760 | 9 |
| 9 | 2 | `001111110` | 6 | -217 | 2660 | 31 | -31 | 380 | 9 |
| 9 | 3 | `011111100` | 6 | -217 | 1330 | 31 | -31 | 190 | 9 |
| 9 | 4 | `100011111` | 6 | -217 | 3619 | 31 | -31 | 517 | 9 |
| 9 | 5 | `110001111` | 6 | -217 | 2485 | 31 | -31 | 355 | 9 |
| 9 | 6 | `111000111` | 6 | -217 | 1729 | 31 | -31 | 247 | 9 |
| 9 | 7 | `111100011` | 6 | -217 | 1225 | 31 | -31 | 175 | 9 |
| 9 | 8 | `111110001` | 6 | -217 | 889 | 31 | -31 | 127 | 9 |
| 10 | 1 | `0000111111` | 6 | 295 | 10640 | 59 | 59 | 2128 | 10 |
| 10 | 2 | `0001101111` | 6 | 295 | 7400 | 59 | 59 | 1480 | 10 |
| 10 | 3 | `0001111011` | 6 | 295 | 5960 | 59 | 59 | 1192 | 10 |
| 10 | 4 | `0001111110` | 6 | 295 | 5320 | 59 | 59 | 1064 | 10 |
| 10 | 5 | `0011001111` | 6 | 295 | 5780 | 59 | 59 | 1156 | 10 |
| 10 | 6 | `0011011011` | 6 | 295 | 4340 | 59 | 59 | 868 | 10 |
| 10 | 7 | `0011011110` | 6 | 295 | 3700 | 59 | 59 | 740 | 10 |
| 10 | 8 | `0011110011` | 6 | 295 | 3620 | 59 | 59 | 724 | 10 |
| 11 | 1 | `00011110111` | 7 | -139 | 18904 | 1 | -1 | 136 | 11 |
| 11 | 2 | `00111101110` | 7 | -139 | 9452 | 1 | -1 | 68 | 11 |
| 11 | 3 | `01110001111` | 7 | -139 | 11398 | 1 | -1 | 82 | 11 |
| 11 | 4 | `01111011100` | 7 | -139 | 4726 | 1 | -1 | 34 | 11 |
| 11 | 5 | `10001111011` | 7 | -139 | 12649 | 1 | -1 | 91 | 11 |
| 11 | 6 | `10111000111` | 7 | -139 | 7645 | 1 | -1 | 55 | 11 |
| 11 | 7 | `11000111101` | 7 | -139 | 8479 | 1 | -1 | 61 | 11 |
| 11 | 8 | `11011100011` | 7 | -139 | 5143 | 1 | -1 | 37 | 11 |
| 12 | 1 | `001101111011` | 8 | -2465 | 38420 | 29 | -29 | 452 | 12 |
| 12 | 2 | `011001101111` | 8 | -2465 | 36890 | 29 | -29 | 434 | 12 |
| 12 | 3 | `011011110110` | 8 | -2465 | 19210 | 29 | -29 | 226 | 12 |
| 12 | 4 | `011110110011` | 8 | -2465 | 18530 | 29 | -29 | 218 | 12 |
| 12 | 5 | `100110111101` | 8 | -2465 | 26435 | 29 | -29 | 311 | 12 |
| 12 | 6 | `101100110111` | 8 | -2465 | 25415 | 29 | -29 | 299 | 12 |
| 12 | 7 | `101111011001` | 8 | -2465 | 13175 | 29 | -29 | 155 | 12 |
| 12 | 8 | `110011011110` | 8 | -2465 | 18445 | 29 | -29 | 217 | 12 |

## First Read

The primitive filter removes the misleading repeated-cycle bands.  For example, `111` is `1^3`, not a new length-3 structure; it is the same `q=-1`, `x=1` cycle traversed three times.  Similarly, `1010=(10)^2` repeats the ordinary `q=1`, `x=1` cycle.

The notebook `notebooks/nb cycles/primitive_3xq_cycle_fiber_map.ipynb` adds the next quotient: one rooted representative per primitive cyclic word, chosen as the lexicographically least rotation.  For `n <= 12`, this reduces the `8032` primitive word rotations to `747` rooted primitive cycle representatives.  The notebook orders those representatives by concrete row `(n,u)` and word, then plots only the signed offset `q` for the positive cycle.

After this filter, positive $q_0=1$ hits up to length `12` occur only in the expected places:

- `n=1`: the one-point `3x-1` cycle at `x=1`;
- `n=2`: the ordinary `3x+1` cycle, with the two rotations `10` and `01`;
- `n=3`: the small `3x-1` cycle with rotations `110`, `101`, `011`;
- `n=11`: the known nontrivial `3x-1` cycle, with eleven rotations.

This is a useful sanity check for the fiber coordinate system.  It also clarifies why the reverse problem is hard: the map from words to their least offset $q_0$ is explicit, but fixing a small offset such as `q=1` or `q=-1` selects a very sparse residue layer inside the primitive word space.

## Hercher-Generalization Reading

Hercher-style arguments use integer-local structure: local minima, rise/fall blocks, positivity, reciprocal estimates, and congruence conditions.  The formula above is a rational normal form; it tells us where every primitive word lives as a `3x+q` cycle, but it does not preserve the integer constraints that make Hercher's method powerful.

The block method should generalize formally to `3x+q`: the same rise/fall block composition gives affine maps between local minima, with every additive block term scaled by `q`.  What changes is the admissibility layer.  For fixed small `q`, a candidate word must satisfy $q_0(b)\mid |q|$, and the local-minimum coordinates must be positive integers with the right block inequalities.  The primitive fiber map gives exact controls for that first filter.

The current $\rho$ diffusion work may become useful only if it enters through those integer-local variables.  A plausible bridge is:

```text
large or frontier rho structure
  -> diffuse rise/fall block contributions
  -> sharper Hercher reciprocal/load inequalities
  -> fewer fixed-q integer-admissible block profiles.
```

The missing link is still the first arrow into fixed small `q`.  Our probes so far say word diffusion and $\rho$ height do not reliably predict $q_0(b)\mid |q|$.  So the next Hercher-facing target should not be another broad rational plot; it should be a block-profile table over primitive words with small $q_0$, asking whether fixed-q survivors have distinctive local-minimum loads once repetitions are removed.
