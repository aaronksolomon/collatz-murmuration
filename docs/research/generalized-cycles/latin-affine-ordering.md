# Latin Affine Ordering

## Status

Working note extracted from `notebooks/nb symbolic cosets/PCS affine ordering.ipynb`
and the fast probe in `tools/probe_latin_affine_ordering.py`.

## Object

Fix a depth $d$ and the target residue $x_0=2^d-1$.  For each odd
multiplier $m$ and odd offset $k$ with $1 \le m,k < 2^d$, iterate the
accelerated generalized map

```math
T_{m,k}(x)=
\begin{cases}
x/2, & x \equiv 0 \pmod 2,\\
(mx+k)/2, & x \equiv 1 \pmod 2.
\end{cases}
```

The selected branch is the length-$d$ parity word realized by the target
residue.  Since $x_0$ is odd, every selected word begins with `1`, so there are
$2^{d-1}$ possible branch indices.

## Observed Algebra

The old notebook built this table through symbolic power-coset expansion.  The
fast probe reproduces it by direct parity iteration:

```text
selected branch = parity word of 2^d - 1 under T_{m,k}.
```

For depths checked by tests, the branch-index table is Latin: fixing either
odd $m$ or odd $k$, the other parameter permutes all leading-one branch words.
This is consistent with a parity-cylinder explanation.  For fixed $(m,k)$,
each length-$d$ parity word determines one residue class modulo $2^d$; as an
odd parameter varies, the target class $2^d-1$ is carried through a bijective
affine congruence over the odd residue classes.

The first rows reproduced from the notebook are:

```text
d=3: [0, 3, 1, 2]
d=4: [0, 7, 2, 5, 1, 6, 3, 4]
d=5: [0, 15, 5, 11, 2, 12, 7, 9, 1, 14, 4, 10, 3, 13, 6, 8]
```

## Diagonal Structure

Cyclic diagonals group pairs with fixed row/column difference.  Since
$m=2c+1$ and $k=2r+1$, a diagonal corresponds to a fixed value of
$m-k=2(c-r)$ modulo $2^d$.  The probe therefore reports
`v2(m-k)` for each diagonal.

There is a useful first-step reduction.  Write $m=k+2\delta$ on a fixed
diagonal and start from $x_0=2^d-1$.  Then

```math
x_1
=
\frac{m(2^d-1)+k}{2}
\equiv
\frac{k-m}{2}
\equiv
-\delta
\pmod {2^{d-1}}.
```

So the first bit is always `1`, and the remaining suffix is the length-$(d-1)$
parity word generated from the fixed residue $-\delta \bmod 2^{d-1}$ while the
odd parameter $k$ varies along the diagonal.  This explains why diagonals can
collapse: some suffix seeds have parity futures that are insensitive to much of
the remaining odd-unit parameter.

At depth $6$, high $v_2(m-k)$ strongly reduces the number of distinct branch
values on a diagonal, but it does not fully determine the behavior:

```text
v2(m-k)=1: branch distinct min/median/max = 1/5/8
v2(m-k)=2: branch distinct min/median/max = 1/3/4
v2(m-k)=3: branch distinct min/median/max = 1/1.5/2
v2(m-k)>=4: branch distinct min/median/max = 1/1/1
```

So the diagonal collapse has a two-adic component, but odd-unit data within a
valuation class still matters.

The next target is to understand, for fixed suffix seed $s=-\delta$, when the
map

```math
k \mapsto \text{length-}(d-1)\text{ parity word of }s
\quad\text{under}\quad T_{k+2\delta,k}
```

is constant, low-rank, or fully varying.

For the checked depths, the maximum variation on one diagonal is
$2^{d-3}$ distinct suffixes.  Thus the current empirical classification is:

- `constant`: one selected branch value on the diagonal;
- `low_rank`: more than one but fewer than $2^{d-3}$ branch values;
- `full`: exactly $2^{d-3}$ branch values.

At depth $6$, the split is:

```text
constant: 10 diagonals
low_rank: 14 diagonals
full: 8 diagonals
```

The full diagonals include suffix seeds such as `29, 25, 21, 17, 13, 9, 5, 1`
modulo `32`; these are all odd and congruent to `1` or `5` modulo `8`.
However, not every odd suffix seed is full.  Seeds such as `31` and `15` are
constant at depth `6`, so the odd part of the seed is still carrying more
information than a simple parity or valuation class.

## Generalized Fiber Statistic

For each selected word $b$, the probe also computes

```math
D(b;m)=2^d-m^u,
\qquad
\rho_m(b)=\text{cyclic numerator for multiplier }m,
```

and the least positive offset fiber admitting the corresponding generalized
cycle:

```math
q_0(b;m)=\frac{|D(b;m)|}{\gcd(|D(b;m)|,\rho_m(b))}.
```

Low $q_0$ records concentrate in simple branch families such as all-ones,
alternating, and sparse periodic words.  The diagonal table also shows low
median `log2(q0)` on some high-agreement diagonals, but no one-variable
explanation from $v_2(m-k)$ alone.

## Next Algebra Target

Prove the Latin property directly:

1. For fixed odd $m$, the map $k \mapsto$ selected length-$d$ leading-one word
   is a permutation.
2. For fixed odd $k$, the map $m \mapsto$ selected length-$d$ leading-one word
   is a permutation.
3. Diagonal collapse is controlled first by $v_2(m-k)$, then by an odd-unit
   correction inside that valuation class.

The useful connection to the active cycle work is not direct $D\mid\rho$.
This is better treated as algebraic support for parity-cylinder selection and
as a structured source of generalized `mx+q` control rows.
