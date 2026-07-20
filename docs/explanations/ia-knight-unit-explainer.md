A **Knight unit** is a special invertible residue $\gamma$ modulo the row denominator

```math
D=2^n-3^u
```

that represents both $2$ and $3$ as powers of one common element:

```math
\boxed{\gamma^u\equiv2\pmod D},
\qquad
\boxed{\gamma^n\equiv3\pmod D}.
```

It exists when the row is coprime:

```math
\gcd(n,u)=1.
```

## Construction

Coprimality lets us choose Bézout integers $q,k$ such that

```math
qu-kn=1.
```

Equivalently, $q$ is the inverse of $u$ modulo $n$:

```math
qu\equiv1\pmod n.
```

Define

```math
\boxed{\gamma=2^q3^{-k}\pmod D.}
```

The inverse $3^{-k}$ exists because $D$ is coprime to $3$; similarly, $\gamma$ is a unit because $D$ is coprime to both $2$ and $3$.

“Unit” here means **invertible modulo $D$**, not a number of absolute value one.

## Why its two powers work

Because

```math
2^n\equiv3^u\pmod D,
```

we get

```math
\begin{aligned}
\gamma^u
&=2^{qu}3^{-ku}\\
&=2^{kn+1}3^{-ku}\\
&=2\left(\frac{2^n}{3^u}\right)^k\\
&\equiv2\pmod D.
\end{aligned}
```

Similarly,

```math
\begin{aligned}
\gamma^n
&=2^{qn}3^{-kn}\\
&\equiv3^{qu-kn}\\
&=3\pmod D.
\end{aligned}
```

Different Bézout choices produce the same residue modulo $D$, because changing $(q,k)$ by

```math
(q,k)\longmapsto(q+\ell n,k+\ell u)
```

multiplies $\gamma$ by

```math
\left(\frac{2^n}{3^u}\right)^\ell\equiv1\pmod D.
```

## What it accomplishes

Every mixed $2$–$3$ monomial becomes a power of $\gamma$:

```math
\boxed{
2^a3^b\equiv\gamma^{ua+nb}\pmod D.
}
```

This converts arithmetic involving two exponential bases into one-variable polynomial arithmetic.

For example, a numerator composed of terms

```math
2^{a_1}3^{b_1}+2^{a_2}3^{b_2}-2^{a_3}3^{b_3}
```

becomes

```math
\gamma^{ua_1+nb_1}
+\gamma^{ua_2+nb_2}
-\gamma^{ua_3+nb_3}
\pmod D.
```

That is why the bridge can be encoded by a Laurent polynomial $\mathcal P_L(Y)$ and integer admissibility becomes

```math
\mathcal P_L(\gamma)\equiv0\pmod D.
```

Algebraically, $\gamma$ is the distinguished common solution of

```math
Y^u=2,
\qquad
Y^n=3
\pmod D,
```

and evaluation at $\gamma$ gives

```math
\mathbb Z[Y,Y^{-1}]/(Y^u-2,Y^n-3)
\cong
\mathbb Z/D\mathbb Z.
```

## Example: row $(n,u)=(8,5)$

Here

```math
D=2^8-3^5=256-243=13.
```

Solve

```math
5q-8k=1.
```

One solution is

```math
q=5,\qquad k=3.
```

Therefore

```math
\gamma=2^5\,3^{-3}\pmod{13}.
```

Since $3^3=27\equiv1\pmod{13}$,

```math
\gamma\equiv32\equiv6\pmod{13}.
```

Now check:

```math
6^5\equiv2\pmod{13},
\qquad
6^8\equiv3\pmod{13}.
```

So powers of $6$ simultaneously represent all powers of $2$ and $3$ relevant to this row.

## Why “Knight”?

The same modular inverse

```math
q\equiv u^{-1}\pmod n
```

appears in Knight’s reversal argument: rotation by $q$ aligns the upper-Christoffel high-cycle word with its reversal. In extending that calculation to singleton defects, the repository found that the associated Bézout monomial $\gamma$ compresses Knight’s multi-monomial residual into a one-variable polynomial.

Thus the name records its origin in Knight’s reversal alignment. Its current use is broader: it is now the distinguished arithmetic coordinate for every coprime bridge, not only the exact high-cycle word.

For noncoprime rows, $\gcd(n,u)>1$, there is no equation $qu-kn=1$, so this single Knight unit does not exist. Those rows require the separate reduced-block and cyclotomic-cofactor treatment.
