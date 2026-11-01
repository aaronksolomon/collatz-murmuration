# QZALT2 — Connected first descent with matching prescribed finite windows

Internal successor appendix for QUARTZ2, 2026-10-31 America/Los_Angeles. New candidate mathematics developed by QUARTZ2 and QZALT2; neither is its independent reviewer. Preserve `resume-alternative.md` as the earlier reviewed-core object. No numerical execution or remote writes. This appendix is ready for QZNUM's independent review.

## Orientation

The construction below pays **one complete connected native middle** and the same prescribed finite past/future words at its two endpoints. It keeps every proper middle state above its entrance, has a uniformly bounded relative forward peak, and has arbitrarily small relative descent along nearcritical count pairs. It relinquishes the target's bounded numerical root and exact cyclic return. Its endpoint gap is an explicitly large positive multiple of the common finite-window modulus.

The exponential-sized entrance is a **sufficient choice in this family**, not a proved necessity for every balanced-word native realization. No monotone compulsory-loss law or new closing invariant is asserted.

## 1. Exact hypotheses and formal first-hit completion

Write $\lambda=\log_2 3$. Fix:

- a nonempty binary head $H$ of length $h$ and weight $a$, such that **every nonempty prefix, including all of $H$**, has coefficient strictly greater than one;
- a nonempty binary tail $B$ of length $t$ and weight $k$, such that **every nonempty suffix** has coefficient at most $\beta<1$.

The words and $\beta$ remain fixed while the total odd count may vary. Take an integer $A\ge2$, and put

```math
N=\lceil A\lambda\rceil,\quad
D=2^N-3^A>0,\quad R=3^A/2^N,\quad \delta=1-R.
```

Require $R>\beta$ and the nonnegative middle counts

```math
b=A-a-k\ge0,\qquad
e=N-A-h+a-t+k\ge0.
```

In particular $N\ge h+t$, so the fixed head and tail do not overlap. Let $f_j=\lfloor j\lambda\rfloor$. Retain the prescribed odd positions of $H$ and the absolute prescribed tail positions $N-t+q_\ell$, where $q_\ell$ are $B$'s own odd positions. For each middle odd index $a\le j<A-k$, set

```math
p_j=\min\{f_j,\ N-t-(A-k)+j\}.
```

Call the resulting word $W_A$. The position formula is borrowed from Q2-H. Its original safe-tail guard was $3/4$; the proof below explicitly generalizes feasibility to the weaker requirement that every suffix coefficient is at most a fixed $\beta<R$. This changed hypothesis requires the present independent delta review and is not covered merely by citing the unchanged Q2-H review.

### Feasibility and first-hit proof

Since the full head expands, $h<a\lambda$, hence $h\le f_a$. The count conditions give $N-t-b\ge h$. Thus the first middle position is at least $h$. Both sequences inside the minimum increase by at least one, so all middle positions strictly increase; the last is at most $N-t-1$. They follow $H$ and precede the fixed tail.

The head expands by hypothesis. The middle positions satisfy the first-hit deadlines $p_j\le f_j$. Within the tail, at any proper boundary the accumulated full-word coefficient equals $R$ divided by the coefficient of the nonempty remaining suffix, and is therefore at least $R/\beta>1$. This also proves expansion at the boundary before the whole tail. Between the last middle odd and that boundary, the coefficient only decreases to a value greater than one. Hence every nonempty proper prefix of $W_A$ expands, and its full coefficient $R<1$ contracts. The case $b=0$ uses the same head/tail argument without middle positions.

In particular **every** odd position of $W_A$ satisfies $p_j\le f_j$, including those in the fixed tail. No numerical connector has yet been inferred from this symbolic word.

## 2. A coefficient bound independent of total odd count

Let

```math
K_H=\max_{0\le s\le h}\frac{3^{a_s(H)}}{2^s},\qquad
K=\max\{K_H,3\,2^t\}.
```

For every middle odd index,

```math
N-t-(A-k)+j\ge f_j-t,
```

because $N-A+k+j>j\lambda\ge f_j$. Thus $p_j\ge f_j-t$. Tail odd positions also obey this lower bound: they are at least $N-t$, while $f_j\le N-1$. For every odd input outside the head, the coefficient just after that input is consequently

```math
\frac{3^{j+1}}{2^{p_j+1}}
\le 2^t\frac{3^{j+1}}{2^{f_j+1}}<3\,2^t.
```

Even steps only decrease the coefficient. Every prefix coefficient of $W_A$ is at most $K$, which depends on the fixed windows but not on $A$.

For its exact affine profile, let

```math
C_s=3^{a_s}/2^s,\qquad
\sigma_s=\sum_{j<a_s}\frac{2^{p_j}}{3^{j+1}}.
```

Then $x_s=C_s(x+\sigma_s)$ and $0\le\sigma_s\le A/3$. In fact $\sigma_s<A/3$ for $A\ge2$. Also

```math
0<\rho(W_A)<A3^{A-1}.
```

## 3. One CRT choice attains the entire connected itinerary

Let $F_A=W_AH$, of length $N+h$ and weight $A+a$, and let

```math
r_F=[-3^{-(A+a)}\rho(F_A)]_{2^{N+h}}
```

be its ordinary forward address. To realize the past $B$ and ensure its earliest ancestor is prime to three, choose either $c\in\{1,2\}$ and impose

```math
2^t x-\rho(B)\equiv c3^k\pmod{3^{k+1}}.
```

This has one residue class modulo $3^{k+1}$ because two is a unit. Its solutions make

```math
z_B=(2^t x-\rho(B))/3^k
```

an integer prime to three. This also covers $k=0$, when $B$ consists of zeros and the requirement simply makes $x$ prime to three.

Combine this ternary class with $x\equiv r_F\pmod{2^{N+h}}$. Put

```math
M=2^{N+h}3^{k+1},\qquad
0\le r<M,\qquad x=r+AM.
```

CRT supplies $r$, and

```math
AM\le x<(A+1)M.
```

The entire future $F_A$ is native at $x$, by its forward cylinder. The past $B$ is native too: both its entrance $z_B$ and exit $x$ are integers; any first wrong parity in an affine prescribed word would introduce an uncancellable dyadic denominator and prevent its final state being an integer. Thus every edge of

```math
B\ \longrightarrow\ x\ \xrightarrow{W_A}\ y\ \xrightarrow{H}
```

is a native ordinary-integer edge once positivity of the past is checked below. The earliest past state is a three-unit; all subsequent native states are therefore three-units as well.

### Positivity and ordering of the past

For a nonempty suffix $S$ of $B$, write its length and weight as $\ell,s$. By the tail hypothesis, $2^\ell-3^s$ is a positive integer. The ancestor at its beginning exceeds $x$ exactly when

```math
(2^\ell-3^s)x>\rho(S).
```

If $s=0$, its numerator is zero. If $s>0$, the elementary termwise bound gives $\rho(S)<3^k2^{t-1}$. The count conditions already give $N+h\ge t$, so

```math
x\ge M=2^{N+h}3^{k+1}>3^k2^{t-1}\ge\rho(S).
```

This proves the required inequality for every nonempty suffix. All actual past ancestors are strictly above $x$ and positive.

## 4. Exact connected conclusions

Let $y=T^N(x)$ on the actual word. Because $x\ge AM$ and $M\ge2^N$,

```math
0<\frac{\rho(W_A)}{2^Nx}
<\frac{R}{3M}
<\frac{\delta}{3}.
```

Consequently

```math
\boxed{
\frac23\delta<\frac{x-y}{x}<\delta,
\qquad Rx<y<x.}
```

Every proper state in the $W_A$ segment exceeds $x$. Thus its first numerical descent and first coefficient contraction both occur at its last step. Its forward peak obeys

```math
\boxed{
\max_{0\le s\le N}T^s(x)
<K\left(1+\frac1{3M}\right)x.}
```

This peak bound is stated **only for the forward segment from $x$ through $y$**. The appended future $H$ and the earlier past $B$ are not silently included in it.

The states from $x$ through $y$ are distinct. If an earlier state repeated, deterministic continuation would make $y$ equal an already encountered state at least $x$, contradicting $y<x$. No distinctness assertion is made after $y$ while the final $H$ is traversed.

### Matching two-sided windows and quantized endpoint gap

Both $x$ and $y$ have future $H$: at $x$ it is the head of $W_A$, and at $y$ it is explicitly appended. Both have actual past $B$: at $x$ it is supplied by the ternary choice, and at $y$ it is the end of $W_A$. Hence they share the central finite-window congruences

```math
x\equiv y\pmod{2^h},\qquad x\equiv y\pmod{3^k}.
```

Put $L=2^h3^k$. The same connected endpoints obey

```math
\boxed{x-y\in L\mathbb Z_{>0},\qquad x-y>2ADL.}
```

The strict lower bound follows from

```math
x-y>\frac23\delta x
\ge\frac23\frac{D}{2^N}AM
=2AD\,2^h3^k.
```

Thus matching actual finite windows and a connected middle do not force exact return. This family has excellent relative repayment only while its absolute error is explicitly large.

## 5. Fixed-window asymptotic scope and an optional bounded-peak head

For any fixed $H,B$ meeting the prefix/suffix conditions, the middle count inequalities hold for all sufficiently large $A$. Along any chosen sequence with $N-A\lambda\to0^+$, one also has $R>\beta$ eventually. The family then has relative drop tending to zero and a forward peak bounded by the fixed $K+o(1)$, while retaining the same two-sided words at the two actual connected endpoints.

The choice $H=1110$, $B=0$ has $h=4,a=3,t=1,k=0$, and meets the hypotheses when $A\ge3$ and $N-A\ge2$. Its completed word has positions $0,1,2$ for its first three odds and $f_j$ for every later odd index $j\ge3$. The head coefficient maximum is $27/8$; all subsequent coefficient peaks are strictly below three. Thus $K$ can be sharpened for this example to $27/8$, instead of the generic six.

This example changes the early first-hit reference word; it is not the unmodified reference that already fails the SRNP 21-bit cap gate. A separate exact short-address check is needed before attaching any supplied numerical 21-bit residue to this appendix. None was run here.

All its odd positions lie in the complete H1 language of SRNP-R5: only the third odd position advances by one. Consequently, on the full SR02 row it is already excluded as a closed full-period integer target. It is offered only as a bounded-peak **noncycle** control at the new large entrance, not as a survivor of the strongest target conditions. No short-address numerical claim is needed for that role.

## 6. Strongest-prior comparison and the polynomial-launch question

- **Q2-H:** the maximal-position formula is the previously reviewed one, with the same nonnegative middle counts. This appendix re-proves its first-hit feasibility under the generalized safe-suffix guard $\beta<R$, rather than importing the original $3/4$ hypothesis unchanged. The new assembly then uses its whole-word forward cylinder to attain a connected physical middle after choosing a large root.
- **IATI-R8.B:** the two-sided congruences and existence of a central arithmetic progression are prior infrastructure, not a new independent arithmetic cost. Its capped-overlap gluing requires actual capped representatives and sufficient shared modulus. Here the actual endpoints have a large separation in $L\mathbb Z$ and are not within that cap. No contradiction or new gluing theorem follows.
- **AOP-R42:** its coefficient-language completion does not itself assert whole-path native recurrence at its supplied root. The present construction supplies all native edges at a newly selected large root and preserves fixed finite endpoint windows. It does not upgrade the supplied bounded root in AOP-R42, nor assert an inexpensive repair at that same numerical root.
- **Current fixed-root repair exclusions:** this changes the numerical root and leaves bounded repetitive-fragment classes. It does not conflict with TOPAZ2/02's selected fixed-end fragment/exchange exclusion or AGATE2/03's bounded E64 overlap graph.

For the fixed completed word and finite windows, a polynomial-height realization would require its **actual full-word central CRT class** to meet a polynomial-sized interval with the required order/endpoint inequalities. For a prescribed height $H_A$, the modulus is eventually much larger than $H_A$; hence there is at most one positive representative below it for each permitted extra ternary digit. Whether that representative is present is an arithmetic phase/absolute-address fact, not a consequence of first-hit completion or overlap of separately selected local cylinders.

More explicitly, with $X_A=\rho(W_A)/D$, a first-descent realization in a desired range requires a representative in

```math
\{x\in\mathbb Z: X_A<x\le H_A,\
x\equiv r_F\pmod{2^{N+h}},\
2^t x-\rho(B)\equiv c3^k\pmod{3^{k+1}}
\text{ for }c\in\{1,2\}\}.
```

Additional relative-peak constraints can shrink that interval. For a complete class of balanced completions, the missing premise is a statement about the union of these **same-word** address sets across that declared class. This construction supplies neither a polynomial upper bound nor a universal exponential lower bound for that union. Counting a word's affine residual or the CRT identity again does not establish either bound.

If the polynomial-size realization must retain the additional requirement that every prescribed past ancestor exceed $x$, replace $X_A$ in this interval by

```math
\max\{X_A,X_B\},\qquad
X_B=\max_{\substack{S\text{ nonempty}\\S\text{ suffix of }B}}
\frac{\rho(S)}{2^{|S|}-3^{a(S)}}.
```

This is exact, and $X_B$ is a fixed finite constant for the prescribed safe tail. The large lift above automatically exceeds it; a small representative should not inherit that ordering without this check.

This is the exact remaining arithmetic question without launching a search. The high-lift family is a scoped connected compensation control; its sufficient large-root choice is not a lower bound on all possible native compensation.
