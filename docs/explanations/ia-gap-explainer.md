The first important correction is: $\boldsymbol\gamma$ does not merely record gaps between runs. It records the number of zeros after every individual one. Zero entries preserve consecutive ones, so the encoding is lossless.

## 1. Two different clocks

For a binary word there are two indices:

| Index | Meaning |
|---|---|
| $j=0,\ldots,n-1$ | Physical position in the binary word |
| $t=0,\ldots,u-1$ | Which one-bit/odd step we are visiting |

The gap formalism mostly uses $t$, the odd-step clock.

For example, consider

```text
w = 1 1 0 1 1 0 1 0
    0 1 2 3 4 5 6 7   physical positions j
```

It has $n=8$, $u=5$ ones, and $z=3$ zeros. The one-bits occur at physical positions

```math
j_0=0,\quad j_1=1,\quad j_2=3,\quad j_3=4,\quad j_4=6.
```

Here $t=2$ means “the third one-bit,” not physical position $2$.

## 2. The gap word $\boldsymbol\gamma$

Define $\gamma_t$ to be the number of zeros after the $t$th one and before the next one, cyclically.

For the example,

```text
1 | 1 0 | 1 | 1 0 | 1 0
```

so

```math
\boldsymbol\gamma=(0,1,0,1,1).
```

Interpretation:

- $\gamma_0=0$: the first one is immediately followed by another one;
- $\gamma_1=1$: one zero follows the second one;
- $\gamma_2=0$: the third and fourth ones are consecutive;
- $\gamma_3=1$: one zero follows the fourth one;
- $\gamma_4=1$: one zero follows the last one before wrapping around.

Necessarily,

```math
\sum_{t=0}^{u-1}\gamma_t=z.
```

Given a rooted $\boldsymbol\gamma$, the rooted binary word can be reconstructed as

```text
1, gamma_0 zeros, 1, gamma_1 zeros, ..., 1, gamma_(u-1) zeros.
```

Thus entries equal to zero are essential: they encode one-runs.

## 3. The prefix count $P(t)$

Define

```math
P(t)=\sum_{i=0}^{t-1}\gamma_i,
\qquad
P(0)=0.
```

So $P(t)$ is the number of zeros encountered before reaching the $t$th one.

For the example,

| $t$ | $P(t)$ | Meaning |
|---:|---:|---|
| 0 | 0 | before the first one |
| 1 | 0 | no zeros before the second one |
| 2 | 1 | one zero before the third one |
| 3 | 1 | one zero before the fourth one |
| 4 | 2 | two zeros before the fifth one |
| 5 | 3 | all three zeros after one complete circuit |

This explains the physical-position formula

```math
\boxed{j_t=t+P(t).}
```

Before the $t$th one, there are exactly:

- $t$ preceding one-bits; and
- $P(t)$ preceding zero-bits.

Hence its physical position is their sum. In the example,

```math
j_t=t+P(t)=(0,1,3,4,6).
```

The endpoint values are always

```math
P(0)=0,
\qquad
P(u)=z,
\qquad
j_u=u+z=n.
```

The final $j_u=n$ represents returning to the initial one after one full period.

## 4. Why center the gap walk?

A word distributes $z$ zeros among $u$ odd-step gaps. The average number of zeros per odd step is

```math
\frac zu.
```

After $t$ odd steps, perfectly uniform distribution would have accumulated

```math
\frac{tz}{u}
```

zeros. The actual accumulation is $P(t)$. Their difference is the centered gap walk:

```math
S(t)=P(t)-\frac{tz}{u}.
```

An integer-scaled version is often more convenient:

```math
H_t=uP(t)-tz=uS(t).
```

Its increments are

```math
H_{t+1}-H_t=u\gamma_t-z.
```

So each gap $\gamma_t$ moves the walk according to whether it supplies more or fewer zeros than the average $z/u$.

Because $P(u)=z$,

```math
H_0=H_u=0.
```

Thus it is a cyclic bridge: after one complete trip it returns to its original height.

For the example,

```math
P(t)=(0,0,1,1,2,3),
```

so

```math
H_t=5P(t)-3t=(0,-3,-1,-4,-2,0).
```

The walk fluctuates around its average-zero-supply line while returning to zero after the full word.

## 5. What “root at a cyclic maximum” means

A cyclic word has no inherent starting position. Rotating the gap word changes the displayed prefix walk.

Start with any cyclic gap word and consider its centered cumulative walk around the cycle. Choose a starting one-bit at which this walk is maximal. After shifting that point to time $t=0$, every subsequent centered prefix lies at or below the starting level:

```math
P(t)-\frac{tz}{u}\le0.
```

Since $P(t)$ is integral, this is equivalent to

```math
\boxed{
P(t)\le\left\lfloor\frac{tz}{u}\right\rfloor.
}
```

This is why the maximum-root convention is useful: it turns the difference from the mechanical staircase into a nonnegative quantity.

If several cyclic positions attain the same maximum, the repository uses an additional deterministic tie-break involving the rooted numerator $F_i$. That tie-break chooses a canonical root, but it is not needed to understand the basic gap geometry.

## 6. The mechanical staircase

The uniformly distributed reference prefix is

```math
P_{\mathrm{mech}}(t)
=
\left\lfloor\frac{tz}{u}\right\rfloor.
```

Its individual gaps are the first differences

```math
a_t
=
\left\lfloor\frac{(t+1)z}{u}\right\rfloor
-
\left\lfloor\frac{tz}{u}\right\rfloor.
```

In the current IA strip, $0<z/u\le1$, so

```math
a_t\in\{0,1\}.
```

For $(u,z)=(5,3)$,

```math
\left\lfloor\frac{3t}{5}\right\rfloor
=(0,0,1,1,2,3),
```

and therefore

```math
\boldsymbol a=(0,1,0,1,1).
```

In this example, $\boldsymbol a$ is exactly the gap word of the balanced mechanical word `11011010`.

## 7. The bridge height $L_t$

Once the word is rooted at a centered-walk maximum, define

```math
\boxed{
L_t=
\left\lfloor\frac{tz}{u}\right\rfloor-P(t).
}
```

Thus $L_t$ measures how many zeros the actual prefix is behind the mechanical staircase at odd-step time $t$.

Because of the maximum-root condition,

```math
L_t\ge0.
```

The endpoints are

```math
L_0=L_u=0.
```

For the mechanical word itself,

```math
P(t)=\left\lfloor\frac{tz}{u}\right\rfloor,
```

so

```math
L_t=0
```

at every time. This is the zero bridge.

The centered walk and bridge height are related by

```math
H_t=uP(t)-tz
=-(tz\bmod u)-uL_t.
```

So $L_t$ is not exactly $-H_t/u$: the remainder $tz\bmod u$ records the fractional part of the ideal average line.

## 8. Recovering the gaps from $L$

Since

```math
P(t+1)-P(t)=\gamma_t
```

and

```math
\left\lfloor\frac{(t+1)z}{u}\right\rfloor
-
\left\lfloor\frac{tz}{u}\right\rfloor
=a_t,
```

taking differences in the definition of $L$ gives

```math
\boxed{
\gamma_t=a_t+L_t-L_{t+1}.
}
```

This identity says that $L$ is not just a statistic: together with the row's mechanical gaps $\boldsymbol a$, it reconstructs the original word exactly.

Since $\gamma_t$ must be nonnegative, bridge legality is

```math
L_{t+1}\le L_t+a_t.
```

In the binary-increment strip:

- if $a_t=0$, the bridge cannot rise;
- if $a_t=1$, it may rise by at most one;
- it may fall by more than one, provided the resulting $\gamma_t$ remains nonnegative.

A rise means the actual word has supplied fewer zeros than the mechanical schedule at that step. A fall means it supplies extra zeros and catches up.

## 9. A nonzero-bridge example

Keep $(u,z)=(5,3)$, with

```math
\boldsymbol a=(0,1,0,1,1).
```

Take

```math
L=(0,0,1,0,0,0).
```

Here $L$ is indexed from $0$ through $u=5$. It has one positive site, so it is a singleton bridge.

Using

```math
\gamma_t=a_t+L_t-L_{t+1},
```

we get

```math
\boldsymbol\gamma=(0,0,1,1,1).
```

This reconstructs the word

```text
11101010
```

with one-bits at positions

```math
(0,1,2,4,6).
```

Its prefix-zero counts are

```math
P(t)=(0,0,0,1,2,3),
```

while the mechanical staircase is

```math
\left\lfloor\frac{3t}{5}\right\rfloor
=(0,0,1,1,2,3).
```

Their difference is exactly

```math
L=(0,0,1,0,0,0).
```

At $t=2$, the actual word has accumulated zero zeros, while the mechanical schedule has accumulated one. Hence $L_2=1$.

## 10. The complete dictionary

| Object | Definition | Interpretation |
|---|---|---|
| $w$ | Binary parity word | Full physical itinerary |
| $n$ | Number of bits | Physical period |
| $u$ | Number of ones | Number of odd steps |
| $z=n-u$ | Number of zeros | Total even steps |
| $t$ | $0,\ldots,u-1$ | Odd-step index |
| $\gamma_t$ | Zeros after the $t$th one | Gap word |
| $P(t)$ | $\sum_{i<t}\gamma_i$ | Zeros accumulated before the $t$th one |
| $j_t$ | $t+P(t)$ | Physical position of the $t$th one |
| $S(t)$ | $P(t)-tz/u$ | Centered gap walk |
| $H_t$ | $uP(t)-tz$ | Integer-scaled centered walk |
| $a_t$ | Difference of consecutive $\lfloor tz/u\rfloor$ values | Mechanical gap word |
| $L_t$ | $\lfloor tz/u\rfloor-P(t)$ | Deficit below the mechanical staircase |
| legality | $L_{t+1}\le L_t+a_t$ | Ensures reconstructed $\gamma_t\ge0$ |

One notation warning: older AB-minimax work also uses a “gap vector” counting numbers of `A=10` blocks between `B=110` blocks. That is a specialized block-level encoding. The current canonical $\boldsymbol\gamma$ used in the bridge program is the more fundamental odd-step zero-gap word described here.
