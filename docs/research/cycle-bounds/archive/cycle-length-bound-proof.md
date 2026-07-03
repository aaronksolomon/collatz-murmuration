# Finite Cycle-Length Bound

This note proves the finite-range coordinate bound needed after the AB minimax
theorem. The broader computational and exploratory material is preserved in
`cycle-length-bounds-reference.md`.

## Statement

Let

```math
\lambda=\log_2 3,
\qquad
u(n)=\left\lfloor \frac{n}{\lambda}\right\rfloor,
\qquad
D(n,u)=2^n-3^u.
```

For a fixed positive-denominator row $(n,u)$, define

```math
M(n,u)=\max_b \min_k x_k(b),
\qquad
x_k(b)=\frac{\rho_k(b)}{D(n,u)},
```

where the maximum runs over cyclic parity words with length $n$ and one-count
$u$.

Set

```math
N=114{,}208{,}327{,}603.
```

**Theorem.** For every $2\le n\le N$,

```math
M(n,u(n))\le 2^{71}.
```

Consequently, using the AB minimax theorem, Lemma M, and Barina's 2025
verification through $2^{71}$, no positive integer Collatz cycle other than the
known $\{1,2\}$ cycle can have length at most $N$.

The proof has three parts:

1. reduce the AB minimum to a direct geometric envelope;
2. reduce the finite range to one best upper rational approximation of
   $\lambda$;
3. certify the needed continued-fraction data by exact rational arithmetic.

## Imported Results

We use two results proved elsewhere in this project.

1. **AB minimax theorem** (`../ab-minimax/ab-minimax-proof.md`). On every row in the strip

   ```math
   v\le u<2v,
   \qquad
   v=n-u,
   \qquad
   D(n,u)>0,
   ```

   the balanced AB necklace maximizes $\min_k x_k(b)$.

2. **Lemma M.** If $u'<u\le u(n)$, then

   ```math
   M(n,u')<M(n,u).
   ```

   Hence for a fixed $n$, it is enough to bound the top positive row
   $u(n)$.

For $n\ge4$, the top row lies in the AB strip. Indeed,
$3/2<\lambda<5/3$, so $u(n)<2n/3$; also $u(n)\ge n/2$ for all $n\ge4$
(the even case is immediate from $\lambda<2$, the odd case follows from
$n/\lambda>3n/5>(n+1)/2$ for odd $n\ge7$, with $n=5$ checked directly).
The exceptional small rows $n=2,3$ are direct checks and are far below the
bound.

## Lemma 1: Direct AB Envelope

Choose the lower mechanical binary representative of the AB necklace. Its one
positions are

```math
p_j=\left\lfloor \frac{jn}{u}\right\rfloor,
\qquad
j=0,\ldots,u-1.
```

Indeed, since $n/u\in(3/2,2)$ on the AB rows used here, successive gaps
$p_{j+1}-p_j$ are either $1$ or $2$. A gap of length $1$ contributes a $B$
block, a gap of length $2$ contributes an $A$ block, and the floor sequence is
the standard balanced mechanical arrangement of those two gap lengths. Thus it
is a rotation of the AB necklace.

At that root,

```math
\rho_0
  =
\sum_{j=0}^{u-1}2^{p_j}3^{u-1-j}.
```

**Lemma.** On a positive AB row,

```math
M(n,u)\le \frac{1}{3(2^{n/u}/3-1)}.
```

**Proof.** Since $p_j\le jn/u$, write

```math
r=\frac{2^{n/u}}{3}>1.
```

Then

```math
\rho_0
  \le
3^{u-1}\sum_{j=0}^{u-1}r^j
  =
3^{u-1}\frac{r^u-1}{r-1}
  =
\frac{2^n-3^u}{3(r-1)}
  =
\frac{D(n,u)}{3(2^{n/u}/3-1)}.
```

The AB minimum is at most any chosen AB coordinate, so

```math
M(n,u)
  =
\min_k x_k(b_{\text{AB}})
  \le
\frac{\rho_0}{D(n,u)}
  \le
\frac{1}{3(2^{n/u}/3-1)}.
```

$\square$

Define

```math
\varepsilon(n,u)=\frac{n}{u}-\lambda.
```

Since $2^{n/u}/3=2^{\varepsilon(n,u)}$, Lemma 1 becomes

```math
M(n,u)\le \frac{1}{3(2^{\varepsilon(n,u)}-1)}.
```

Thus it is enough to prove a finite lower bound on $\varepsilon(n,u(n))$.

## Lemma 2: Finite Best-Approximation Reduction

Let

```math
U=\left\lfloor \frac{N}{\lambda}\right\rfloor.
```

For every $n\le N$, the top-row ratio

```math
\frac{n}{u(n)}
```

is a rational number strictly greater than $\lambda$ whose reduced denominator
is at most $U$.

We use the standard continued-fraction theorem for one-sided best
approximations:

> Among rationals $p/q>\lambda$ with $0<q\le U$, the minimum of
> $p/q-\lambda$ is attained by the last upper convergent or upper
> semiconvergent of $\lambda$ whose denominator is at most $U$.

Therefore it is enough to identify that final admissible upper approximant.

## Lemma 3: Exact Continued-Fraction Certificate

Use the positive atanh expansion

```math
\log a
  =
2\sum_{k=0}^{m-1}\frac{y^{2k+1}}{2k+1}
  + R_m,
\qquad
y=\frac{a-1}{a+1},
```

with remainder

```math
0<R_m<
\frac{2y^{2m+1}}{(2m+1)(1-y^2)}.
```

For $a=2,3$ and $m=40$, all four resulting bounds are rational:

```math
L_2<\log 2<U_2,
\qquad
L_3<\log 3<U_3.
```

Hence

```math
\Lambda_-=\frac{L_3}{U_2}
<
\lambda
<
\frac{U_3}{L_2}
=\Lambda_+.
```

Applying the continued-fraction algorithm to the whole interval
$[\Lambda_-,\Lambda_+]$ gives the common certified prefix

```text
[1; 1,1,2,2,3,1,5,2,23,2,2,1,1,55,1,4,3,1,1,15,1,9,2,5].
```

The same rational interval gives

```math
U
=
\left\lfloor \frac{N}{\lambda}\right\rfloor
=
72{,}057{,}431{,}990.
```

Enumerating the upper convergents and semiconvergents from the certified prefix
shows:

```math
\frac{P}{Q}
=
\frac{10{,}439{,}860{,}591}{6{,}586{,}818{,}670}
```

is the last upper approximant with $Q\le U$, while the next upper
semiconvergent is

```math
\frac{114{,}208{,}327{,}604}{72{,}057{,}431{,}991},
```

whose denominator is already larger than $U$.

Therefore every top-row ratio with $n\le N$ satisfies

```math
\varepsilon(n,u(n))
  \ge
\frac{P}{Q}-\lambda
  >
\frac{P}{Q}-\Lambda_+.
```

All computations in this lemma are finite exact rational arithmetic. The same
certificate is reproduced in `collatz.cycle_bounds` and
`tests/test_cycle_bounds.py`.

## Lemma 4: Threshold Inequality

Since $e^t-1\ge t$ for $t\ge0$,

```math
2^\varepsilon-1
  =
e^{\varepsilon\log 2}-1
  \ge
\varepsilon\log 2.
```

Using $\log 2>L_2$ and Lemma 3, it is therefore enough to check

```math
3\cdot 2^{71}\cdot L_2
\left(
\frac{P}{Q}-\Lambda_+
\right)
>1.
```

This is an exact rational inequality. Direct exact arithmetic gives a value
approximately equal to

```math
10.886538728\ldots >1.
```

Hence, for every top row in the AB strip with $n\le N$,

```math
3\cdot 2^{71}\bigl(2^{\varepsilon(n,u(n))}-1\bigr)>1,
```

and so

```math
M(n,u(n))
  \le
\frac{1}{3(2^{\varepsilon(n,u(n))}-1)}
  <
2^{71}.
```

$\square$

## Proof of the Theorem

For $n=2,3$, direct evaluation gives

```math
M(2,1)=1,
\qquad
M(3,1)=\frac15.
```

Let
$4\le n\le N$. Then the top row lies in the AB strip, so the AB minimax theorem
identifies $M(n,u(n))$ with the AB minimum. Lemmas 1--4 give

```math
M(n,u(n))<2^{71}.
```

This proves the theorem. $\square$

## Corollary: Finite Cycle Exclusion

Let a positive integer cycle of length $n\le N$ have one-count $u'$. Positivity
forces $D(n,u')>0$, so $u'\le u(n)$. By Lemma M,

```math
\min_k x_k(b)
  \le
M(n,u')
  \le
M(n,u(n))
  <
2^{71}.
```

Thus some positive integer coordinate of the cycle is below $2^{71}$. By
Barina's 2025 verification, that coordinate reaches the known $\{1,2\}$ cycle,
so the original cycle cannot be distinct from $\{1,2\}$.

$\square$
