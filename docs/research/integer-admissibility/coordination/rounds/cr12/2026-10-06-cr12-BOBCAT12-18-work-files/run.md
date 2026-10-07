# BOBCAT12 / 18 bounded mixed-prime packing preregistration

Status: preregistered before execution.

## Domain

Only the exceptional BOBCAT \(k=4\) rung

\[
T=1277,\qquad E=2024,\qquad c=852,
\]
and exactly the previously failed active cells

\[
0\le h\le6,\qquad
r\in\{h+40,h+41,h+42\}\cap\{1,\ldots,47\}.
\]

There are 20 cells.  No other rung, shell, row, root, state, word or cycle is
included.

## Predicate

Let
\[
H=2^{2024}-3^{1277},\qquad\beta=H/2^{2024},
\]
\[
N=
\left\lceil
\frac6{300}2^{h+74-r}
\right\rceil,
\qquad
\varepsilon=852\,2^{h-r-2}.
\]

For each cell and for \(p=2,3,\ldots,8\), compute exactly
\[
\mu_3\!\left(
\left\lfloor\frac{N}{3(p-1)}\right\rfloor
\right)
:=
\min_{1\le q\le\lfloor N/[3(p-1)]\rfloor}
\|3q\beta\|.
\]

The first \(p\) satisfying
\[
\mu_3\ge\varepsilon
\]
proves at most \(p-1\) passing starts in each allowed \(n\bmod3\) class, hence
at most \(2(p-1)\) actual starts total.  Record the least such bound.
If no \(p\le8\) fires, record that exact failure; do not extrapolate.

## Method / limits

Python 3 standard-library exact integer arithmetic only.  Compute the continued
fraction of
\[
(3H\bmod2^{2024})/2^{2024}
\]
once, then use its convergents for the declared \(Q\)-values.

Checks:

- source numerator nonzero and odd;
- exact rational reconstruction;
- increasing convergent denominators ending at \(2^{2024}\);
- direct residue scan for any declared \(Q\le10000\), stopping on mismatch;
- stop on any domain/index-span mismatch.

At most \(20\times7=140\) comparisons.  No state/word/cycle enumeration,
network, installation or external job.

Append outcomes here before theorem use.


## Outcomes

Execution completed exactly on the 20 preregistered exceptional cells.

Integrity checks:

- \(3H\bmod2^{2024}\) was nonzero and odd;
- its exact continued fraction reconstructed the source rational;
- convergent denominators strictly increased and terminated at \(2^{2024}\);
- no declared \(Q\)-value was at most \(10000\), so the direct-scan checkpoint
  had no applicable case;
- every cell obtained a certified packing bound with \(p\le3\); no
  preregistered failure occurred.

The continued-fraction length of
\[
(3H\bmod2^{2024})/2^{2024}
\]
was \(1164\).

For every height \(h\), the result depends only on \(r-h\):

\[
\boxed{
\begin{array}{c|c|c}
r-h&\text{capacity in each allowed }n\bmod3\text{ class}
&\text{total actual-start capacity}\\ \hline
40&2&4\\
41&1&2\\
42&1&2.
\end{array}}
\]

At offset \(40\), the \(p=2\) test fails but \(p=3\) passes.
At offsets \(41,42\), the \(p=2\) test already passes.

Combined with BOBCAT12/17's ordinary singleton result, the exact \(T=1277\)
capacity on the active deep-renewal domain is therefore

\[
\boxed{
\operatorname{cap}_{1277}(h,r)\le
\begin{cases}
4,&r=h+40,\\
2,&r=h+41\text{ or }h+42,\\
1,&r\ge h+43.
\end{cases}}
\]

No cycle, state, exponent-word or root enumeration was performed.
