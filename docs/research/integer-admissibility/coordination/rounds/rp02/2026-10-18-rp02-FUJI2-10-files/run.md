# FUJI2/10 bounded analytic-expression check

Preregistered: 2026-10-18, America/Los_Angeles.
Purpose: evaluate the explicit rank-banded Gibbs expression in FUJI2/10
(H1G.2)–(H1G.4) after replacing the accepted DGB type-110 price \(9/8\) by
the adopted R7.B height-one \((1,1)\) price \(7/8\).

## Domain and discriminator

Constants:
\[
\alpha=\log_2(3/2),\quad
c_{10}=1-\alpha,\quad
c_{11}=2\alpha-1,\quad
C_0=5.3663051.
\]

Price kernels:
\[
k_{10}(x)=\ln(2)2^{-x},\qquad
k_{11}^{H1}(x)=\frac74\ln(2)2^{-x}.
\]

Primary check: \(s=8,t=4\). Compute \(I_s^{H1}(t)\) and
\[
\delta_{s,t}^{H1}
=
t^{-1}\left[(1+\alpha)/C_0-I_s^{H1}(t)\right].
\]
Success for the inherited fixed pair means
\(\delta_{8,4}^{H1}>0.045\).

If and only if the inherited pair does not clear \(0.045\), run the declared
bounded diagnostic grid
\[
s\in\{8,16,32\},
\qquad
t\in\{1,1.25,1.5,\ldots,8\},
\]
and report the maximum sampled floor. The grid is diagnostic only; any
mathematical theorem will pin one explicit pair and retain an independent
analytic/numeric audit obligation.

## Command and limits

Use Python standard-library \`math\` only. No packages, installation,
network, row enumeration, word generation, randomness, or optimization
library. At most \(3\times29\) grid pairs after the one primary pair.

Planned pseudocode:

\`\`\`python
alpha = log2(1.5)
for (s,t):
    I = sum over ell=1..s of the two displayed log2(1+2**(-t*k)) terms
    delta = (((1+alpha)/C0) - I)/t
\`\`\`

Record all primary values and, if used, the complete bounded grid maximum,
including \((s,t)\). No enlargement beyond this grid without a new
authorization/preregistration.

## Successor by outcome

- If a pinned pair has floor \(>0.045\): return to the analytic proof and
  state the strict margin; do not infer finite Wu–Wang onset.
- If no sampled pair clears \(0.045\): record the scoped method failure and
  retain the short-component grammar as a precise surviving class; do not
  enlarge the search automatically.


## Outcome

Executed exactly the preregistered standard-library calculation. No rows,
words, cycles, moduli, random samples, external data, or enlarged parameter
sets were used.

Primary inherited pair:
\[
(s,t)=(8,4),
\]
gave
\[
I_8^{H1}(4)=0.11722327805797844,
\]
\[
\delta_{8,4}^{H1}=0.0445328120572155.
\]
Thus the inherited eight-band pair does **not** clear \(0.045\), triggering
the declared bounded grid.

The complete declared grid
\[
s\in\{8,16,32\},\qquad
t\in\{1,1.25,\ldots,8\}
\]
was then evaluated. Its maximum sampled floor is
\[
\boxed{
(s,t)=(32,4),\qquad
I_{32}^{H1}(4)=0.1149154885788416,
}
\]
\[
\boxed{
\delta_{32,4}^{H1}
=
0.04510975942699971
>
0.045.}
\]
At the comparison cost \(0.045\), the corresponding DGB information side is
\[
\frac{C_0}{1+\alpha}
\left[I_{32}^{H1}(4)+4(0.045)\right]
=
0.9985135230073552<1,
\]
with numerical margin
\[
1-0.9985135230073552
=
0.001486476992644814.
\]

No parameter search beyond the preregistered grid was run. The theorem
candidate therefore pins the explicit fixed pair \((32,4)\). The decimal
evaluation is supporting evidence only; an independent semantic/numeric audit
of this fixed elementary expression remains required before canonical use.
