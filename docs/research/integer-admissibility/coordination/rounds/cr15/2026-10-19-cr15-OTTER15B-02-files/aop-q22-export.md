# Proposed AOP result — Q22 same-history height exclusion and exact PIN depth

**Destination:** after the proposed polynomial-boundary result in direct-exclusion/actual-orbit-packing/results/AOP-integrality-results.md, with Codex-assigned canonical ID. Separate theorem from the algebraic-only degree result. Not adopted. Source HERON15/02 §§12–13,15–16.1, Git blob e7379a4f5061cd2b5e33887f0a759d04e50d1c62, mathematical prefix blob c8d7f291e09559b653e56fbd2c26d41b2ff0a987. Noncoauthor ACCEPT receipts: quad22-review.md, quad22-assembly-review.md, weighted-height-review.md, height-one-carrier-review.md, pin-depth-review.md under HERON15/02-files. The changed compact still needs delta review.

## Conditional Q22 carrier and weighted-height theorem

Let $F(v)=(3v+1)/4$, $s=2016k+1$ for $k\in\mathbb Z_{\ge1}$, and define
~~~math
t=\frac{(3s+1)(7s-4)}{12},\qquad
z=\frac{(7s-4)(3s+4)}{21},\qquad
r=\frac{(21s-5)(3s+4)}{112}. \tag{Q1}
~~~
All of $r,z,s,t,F(s),F(t)$ are positive odd ordinary three-units, and the two ASSIGNED native singleton exponents are both two. The exact SCALAR equalities are
~~~math
zF(s)F(t)=rst,\qquad z+F(s)+F(t)=r+s+t. \tag{Q2}
~~~
All three assigned boundary joins are false; no outside history is supplied. At the DIFFERENT actual terminal source $z$, the deterministic next two exponents are both two, with
~~~math
F(F(z))=r-378k. \tag{Q3}
~~~
Thus, **conditionally on an actual positive odd outside history $r\to z$**
whose word is followed by two exponent-two steps, the actual orbit
follows the COMPLETE proposed exponent word for that first turn and
returns to $r-378k$. It need not pass through the separately assigned
$s,t$. Product and moment are exact on the assigned vector obtained by
telescoping the true outside path with (Q2); this does not make the last
two assigned joins true.

Now impose the additional, DIFFERENT hypotheses that the full word has
length $u\ge3$, is canonical with $u<n<2u$ and
$0<\eta=n-u\log_2 3<1/u$, and the original phase-$u-1$
free-source cap $t<2M$ holds. The last two ordinary heights are
$L_{u-2}=L_{u-1}=0$. Define
~~~math
\omega_j=\frac{3^{u-1-j}2^{m_j}}{\rho_{\rm mech}}>0,\quad
\sum_j\omega_j=1,\quad
\theta=\frac{q_0}{M}=\sum_j\omega_j2^{-L_j},\quad
d=378k. \tag{Q4}
~~~
Every ACTUALLY ATTACHED Q22 carrier with those hypotheses must satisfy
~~~math
\theta<\Theta(s):=
\frac{1071s^2+2349s-732}{112(3s+1)(7s-4)}<\frac12. \tag{Q5}
~~~
Consequently **NO** such carrier can have all ordinary heights
$0\le L_j\le1$. This conclusion does not require root cap $r\le M$,
other phase caps, basin, state distinctness, higher PIN, coprimality or
global overlap. It is not an exclusion of all binary height-two words.

If $W_{\ge2}=\sum_{j:L_j\ge2}\omega_j$, then necessarily
~~~math
W_{\ge2}>1-2\Theta(s),\qquad
\liminf W_{\ge2}\ge5/56 \tag{Q6}
~~~
on any unbounded such carrier family. If also $L_j\le2$ for all
$j$, the sharper bound is
~~~math
W_2:=\sum_{j:L_j=2}\omega_j>2-4\Theta(s),\qquad
\liminf W_2\ge5/28. \tag{Q7}
~~~
These are **mechanical-numerator-weighted height proportions**, not
counts of sites, quotient-height densities, or independently chargeable
product resources.

## Proof

For $s\equiv1\bmod2016$, direct substitution in (Q1) gives integer
odd three-unit boundaries with $s,t\equiv1\bmod8$; at $s=1$
the rational formulas all equal one, and the step preserves the
denominators and residues. Factoring proves (Q2). Writing
$z=1+5568k+4064256k^2\equiv1\bmod32$ verifies its two actual
exponents, while exact affine expansion gives (Q3). The two actual
terminal states must not be identified with $s,t$.

Let $\beta=D/2^n=1-2^{-\eta}$. The actual full-turn relation yields
$d=\beta(r-q_0)=\beta(r-\theta M)>0$, with $\beta<1/u$.
Exact product on the SAME full assigned vector gives
$M<u(s+1/3)$ by the adopted AOP product identity and mechanical
numerator (HERON VAL), while $t<2M$ implies
$u>t/[2(s+1/3)]=(7s-4)/8=1764k+3/8$. Therefore
~~~math
d<\frac{r-\theta M}{u}
<\frac{r-\theta t/2}{u}
<(s+1/3)(2r/t-\theta),
~~~
which after substituting (Q1) proves the first inequality (Q5).
The second follows from
~~~math
\frac12-\Theta(s)=
\frac{105s^2-2629s+508}{112(3s+1)(7s-4)}>0
~~~
for $s\ge2017$. If all $L_j\le1$, (Q4) gives
$\theta\ge1/2$, contradiction. For general heights,
$\theta\ge(1-W_{\ge2})/2$, yielding (Q6).
When heights are at most two, $\theta\ge1/2-W_2/4$,
yielding (Q7). The limits use
$\Theta(s)\to51/112$. QED.

## Exact all-phase ternary PIN depth on an attained outside attachment

This is a separate CONDITIONAL consequence, requiring only the same
actual Q22 outside $r\to z$ of length $u-2\ge1$, its full word ending in
$(2,2)$, and $D>0$. The ultra-close, canonical and $t$-cap premises
are NOT needed until the last inequality. Let $a=\nu_3(k)$.
For the full assigned vector consisting of the actual outside
sources followed by $s,t$, its reference differences satisfy
~~~math
\nu_3(r-q_0)=a+3,\quad
\nu_3(x_j-q_j)=a+3+j\ (0\le j\le u-3),\quad
\nu_3(z-q_{u-2})=a+u+1,
~~~
while
~~~math
\nu_3(s-q_{u-2})=\nu_3(t-q_{u-1})=a+1. \tag{Q8}
~~~
Consequently its **exact all-phase minimum original ternary residue
depth** is $a+1$, and depth $h\ge1$ holds at every assigned phase
if and only if
~~~math
h\le1+\nu_3(k). \tag{Q9}
~~~
Under the earlier canonical ultra-close and original $t$-cap
hypotheses, $u>1764k+3/8$, so additionally
~~~math
3^h\le3^{1+\nu_3(k)}\le3k<u/588. \tag{Q10}
~~~
This is a precise incompatibility only with stronger requested
all-phase congruence depth. It supplies no complete real capped past
genealogies or global agreement of overlapping pasts.

**Proof.** The full return gives
$r-q_0=2^n(378k)/D$ with exact ternary valuation $a+3$.
Actual affine forward propagation multiplies the difference by
$3^j/2^{E_j}$, giving the outside and terminal valuations.
The exact differences
$z-s=3k(1184+1354752k)$ and
$t-F(s)=3k(1568+2370816k)$
have valuation $a+1$. Meanwhile
$z-q_{u-2}$ has valuation $a+u+1$ and
$F(s)-q_{u-1}$ valuation $a+2$.
Unequal valuations preclude cancellation; hence the two free sources
have exact depth $a+1$. This proves (Q8)–(Q10). QED.

**Sharp local counterchallenge:** For EVERY fixed finite positive
exponent word of sum $N$ and every fixed $h\ge1$, infinitely many
positive Q22 parameters have exactly $\nu_3(k)=h-1$ and follow that
finite actual word from $r(k)$. Write
$r(k)=1+2f(k)$ with $f(k)=1755k+1143072k^2$.
Since
$f(k')-f(k)=(k'-k)(1755+1143072(k+k'))$
and the second factor is odd, $f$ is bijective modulo $2^N$.
The native cylinder gives one parameter class modulo $2^N$ for the
word; CRT combines it with $k\equiv3^{h-1}\bmod3^h$.
This pays a FINITE actual root prefix and the chosen congruence depth,
not the complete outside endpoint or any canonical/cap/history
conditions. It prevents promoting finite local residue feasibility
as global carrier attainment or global exclusion.

**Unpaid and residual class:** Neither the required actual $r\to z$
outside path nor an original canonical full word with height at least
two and all caps has been supplied. Even one such path would still
need root, basin, distinctness and overlapping-past checks.
Different polynomial maps/ratios, placements, unbounded heights and
nonpolynomial outside behavior are not covered. The closing
$Dx_0=\rho_0$ target branch remains. No general positive-cycle
exclusion follows.