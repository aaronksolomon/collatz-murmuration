# A Finite Cycle-Length Bound for the Collatz Problem

## Abstract

We prove that every positive integer Collatz cycle other than the trivial
$\{1,2\}$ cycle has length greater than $114{,}208{,}327{,}603$.  The argument
combines three ingredients: a sharp minimax theorem identifying the extremal
parity structure of any cycle (the AB minimax theorem), a direct geometric
envelope bounding the extremal value in terms of a single Diophantine
approximation gap, and an exact rational certificate closing that gap over the
entire claimed range.  The numerical component of the proof — the verification
that all positive integers below $2^{71}$ reach $\{1,2\}$ — is due to Barina
(2025).

---

## 1. Background and Setting

### 1.1. Rational cycles and parity vectors

The accelerated Collatz map is defined on the positive integers by

```math
C(x) =
\begin{cases}
(3x+1)/2 & x \text{ odd,} \\
x/2 & x \text{ even.}
\end{cases}
```

A *cycle* of length $n$ is a finite orbit $x_0, x_1, \ldots, x_{n-1}$ with
$C(x_{n-1})=x_0$.  The only known positive integer cycle is $\{1,2\}$, reached
from $1$ in one step.

Lagarias (1990) observed that the Collatz map extends naturally to the ring
$\mathbb{Q}_{\text{odd}}$ of rationals with odd denominator, and that every
binary parity word

```math
b = (b_0, \ldots, b_{n-1}) \in \{0,1\}^n
```

determines a *unique* closed rational orbit of length $n$ with that sequence of
parities.  Writing $u = \sum_i b_i$ for the number of odd steps and

```math
D(n,u) = 2^n - 3^u,
```

the cycle coordinate at position $k$ is

```math
x_k(b) = \frac{\rho_k(b)}{D(n,u)},
```

where $\rho_k(b)$ is the *cyclic numerator*

```math
\rho_k(b) = \sum_{j=0}^{n-1} b_{(k+j)\bmod n}\; 2^j\; 3^{\,\sum_{\ell=j+1}^{n-1} b_{(k+\ell)\bmod n}}.
```

Because $2^n \ne 3^u$ for any positive integers $n, u$ (the two primes are
multiplicatively independent), $D(n,u)$ is never zero, so the rational solution
always exists and is unique.

**The integer cycle problem.**  A parity word $b$ yields a *positive integer*
cycle if and only if $D(n,u) > 0$ and $D(n,u)$ divides $\rho_k(b)$ for every
rotation $k$, with the quotient having the correct parity.  This reformulation
converts the problem into a question about the divisibility and size of the
numerators $\rho_k(b)$.

### 1.2. The minimax problem

For fixed $(n,u)$ with $D(n,u) > 0$, define the *row maximum-minimum*

```math
M(n,u) = \max_b \min_k x_k(b),
```

where the maximum is over all cyclic parity words with length $n$ and one-count
$u$.  Any positive integer cycle with parameters $(n,u)$ must have some
coordinate equal to $x_k(b) \le M(n,u)$.  If $M(n,u)$ is small enough, that
coordinate lies in a computationally verified range and must reach $\{1,2\}$,
ruling out any other cycle.

Our goal is to bound $M(n, u(n))$ over the range $2 \le n \le N$, where

```math
\lambda = \log_2 3, \qquad
u(n) = \left\lfloor \frac{n}{\lambda} \right\rfloor, \qquad
N = 114{,}208{,}327{,}603.
```

The one-count $u(n)$ is the largest value for which $D(n,u) > 0$; controlling
the top row is sufficient by the monotonicity result below.

---

## 2. Imported Results

Two results proved elsewhere in this project are invoked as black boxes.

### 2.1. AB Minimax Theorem

Define the two *Collatz blocks*

```math
A = 10, \qquad B = 110
```

(as binary strings, encoding one even step and one odd step, respectively).
The *AB block counts* forced by $(n,u)$ in the positive-denominator strip
$v \le u < 2v$, $v = n - u$, are

```math
a = 2v - u, \qquad b = u - v.
```

The *upper mechanical necklace* $b_{\mathrm{AB}}$ is the cyclic arrangement of
$a$ copies of $A$ and $b$ copies of $B$ in which the $B$ blocks are spaced as
evenly as possible — specifically, the $j$th gap (number of $A$ blocks after
the $j$th $B$ block) is

```math
g_j^\uparrow = \left\lceil \frac{(b-j)\,a}{b} \right\rceil - \left\lceil \frac{(b-j-1)\,a}{b} \right\rceil.
```

**Theorem (AB Minimax).** *On every row satisfying $v \le u < 2v$ and
$D(n,u) > 0$,*

```math
\min_k x_k(b_{\mathrm{AB}}) = \max_b \min_k x_k(b).
```

The proof (given in full in `../ab-minimax/ab-minimax-proof.md`) proceeds in two stages.
First, any parity word with a double-zero run or a one-run of length at least
three admits a count-preserving local move that strictly raises its minimum
coordinate.  Repeating such moves shows every row maximizer must be a cyclic
$A/B$ word.  Second, among all $A/B$ necklaces with the forced block counts
$(a,b)$, the upper mechanical arrangement attains the largest minimum: every
gap necklace has some boundary whose predecessor arc sums dominate the
ceiling profile $\lceil \ell a/b \rceil$, while the upper mechanical necklace
attains those ceiling sums exactly at its trough root.

### 2.2. Lemma M: Monotonicity in $u$

**Lemma M.** *Fix $n \ge 2$ and let $1 \le u' < u \le u(n)$ with both
$D(n,u), D(n,u') > 0$.  Then $M(n,u') < M(n,u)$.*

*Proof.*  It suffices to show $M(n,u-1) < M(n,u)$.  Let $b^+$ be obtained from
any $(n,u-1)$-word $b$ by changing one zero bit to one.  The new odd bit
contributes a positive term to every cyclic numerator, and every pre-existing
odd bit gains an extra factor of $3$.  Hence $\rho_k(b^+) > \rho_k(b)$ for
every $k$.  At the same time, $D(n,u) < D(n,u-1)$, so every coordinate
strictly increases:

```math
x_k(b^+, u) = \frac{\rho_k(b^+)}{D(n,u)} > \frac{\rho_k(b)}{D(n,u-1)} = x_k(b, u-1).
```

Taking the minimum over $k$ and maximizing over all words with the respective
one-counts gives $M(n,u-1) < M(n,u)$.  Induction completes the proof. $\square$

**Consequence.**  For a fixed length $n$, it suffices to bound the top
positive row $M(n, u(n))$.

---

## 3. Main Theorem and Proof

### Statement

**Theorem.** *For every $2 \le n \le N = 114{,}208{,}327{,}603$,*

```math
M\!\left(n,\, u(n)\right) \le 2^{71}.
```

### Placing the top row in the AB strip

For $n \ge 4$, we need $u(n)$ to lie in the AB strip $v \le u < 2v$ where
$v = n - u(n)$.  The upper bound $u(n) < 2n/3$ follows from
$u(n) < n/\lambda$ and $1/\lambda = \log_3 2 < 2/3$.  The lower bound
$u(n) \ge n/2$ follows from $\lambda < 2$ (for even $n$, $u(n) \ge n/2$
directly; for odd $n \ge 7$, we use $n/\lambda > 3n/5 > (n+1)/2$; the case
$n = 5$ is checked directly).  The small rows $n = 2, 3$ are handled
separately at the end.

### Lemma 1: Direct AB envelope

**Lemma 1.** *On a positive AB row with $D(n,u) > 0$ and $n/u \in (3/2, 2)$,*

```math
M(n,u) \le \frac{1}{3\left(2^{n/u}/3 - 1\right)}.
```

**Proof.**  The lower mechanical binary representative of the AB necklace has
its one-bits at positions

```math
p_j = \left\lfloor \frac{jn}{u} \right\rfloor, \qquad j = 0, \ldots, u-1.
```

Since the ratio $n/u \in (3/2, 2)$, successive gaps $p_{j+1} - p_j$ are $1$
or $2$.  A gap of $1$ contributes an $A = 10$ block and a gap of $2$
contributes a $B = 110$ block, so this is precisely the balanced mechanical
arrangement of the two gap sizes — a rotation of $b_{\mathrm{AB}}$.

The cyclic numerator at this root is

```math
\rho_0 = \sum_{j=0}^{u-1} 2^{p_j} \cdot 3^{u-1-j}.
```

Setting $r = 2^{n/u}/3 > 1$ and using $p_j \le jn/u$, so $2^{p_j} \le r^j \cdot 3^j$,

```math
\rho_0 \le 3^{u-1} \sum_{j=0}^{u-1} r^j = 3^{u-1} \cdot \frac{r^u - 1}{r - 1}.
```

Since $r^u = 2^n/3^u$, we get $r^u - 1 = (2^n - 3^u)/3^u = D(n,u)/3^u$, and so

```math
\rho_0 \le 3^{u-1} \cdot \frac{D(n,u)/3^u}{r - 1} = \frac{D(n,u)}{3(r-1)} = \frac{D(n,u)}{3\left(2^{n/u}/3 - 1\right)}.
```

Since the AB minimax theorem identifies $M(n,u) = \min_k x_k(b_{\mathrm{AB}})
\le \rho_0 / D(n,u)$, the result follows. $\square$

**Corollary.**  Writing $\bar\varepsilon(n,u) = n/u - \lambda$, so that
$2^{n/u}/3 = 2^{\bar\varepsilon(n,u)}$,

```math
M(n,u) \le \frac{1}{3\left(2^{\bar\varepsilon(n,u)} - 1\right)}.
```

The bound $M(n,u(n)) \le 2^{71}$ is therefore implied by the lower bound
$\bar\varepsilon(n, u(n)) \ge \eta_{71}$, where $\eta_{71} = \log_2(1 + 1/(3 \cdot
2^{71}))$.  The remaining lemmas establish this Diophantine lower bound over
the entire range.

*Remark.*  The elegance of Lemma 1 is that it reduces a combinatorial
extremal problem — comparing all parity necklaces at a given $(n,u)$ — to a
single real-analytic inequality in the one quantity $\bar\varepsilon = n/u - \lambda$
that measures how close the row ratio is to the irrational $\lambda$.  All of
the complexity of the AB minimax structure is absorbed into the envelope, and
what remains is a classical problem in Diophantine approximation.

### Lemma 2: Best-approximation reduction

**Lemma 2.** *Let $U = \lfloor N/\lambda \rfloor$.  For every $n \le N$, the
top-row ratio $n/u(n)$ is a rational greater than $\lambda$ with denominator
$u(n) \le U$.  Among all rationals $p/q > \lambda$ with $0 < q \le U$, the
infimum of $p/q - \lambda$ is attained by the last upper convergent or upper
semiconvergent of $\lambda$ with denominator at most $U$.*

**Proof.**  Since $n \le N$, we have $u(n) = \lfloor n/\lambda \rfloor \le
\lfloor N/\lambda \rfloor = U$.  The ratio $n/u(n) > \lambda$ because
$u(n) = \lfloor n/\lambda \rfloor < n/\lambda$.  The final statement is the
classical theorem on one-sided best rational approximations: the rationals
$p/q > \lambda$ with $q \le U$ that minimize $p/q - \lambda$ are exactly the
upper convergents and upper semiconvergents of $\lambda$ with denominator at
most $U$.  (This follows from the three-distance theorem and the theory of
Farey sequences; see, e.g., Hardy–Wright, Ch. X.) $\square$

**Consequence.**  It suffices to identify the last upper approximant of
$\lambda$ with denominator at most $U$ and verify the threshold inequality
at that single rational.

### Lemma 3: Exact continued-fraction certificate

**Lemma 3.** *All of the following data are certified by finite exact rational
arithmetic:*

1. *A rational interval $[\Lambda_-, \Lambda_+]$ enclosing $\lambda = \log_2 3$.*
2. *The continued-fraction prefix $[1;\, 1,1,2,2,3,1,5,2,23,2,2,1,1,55,1,4,3,1,1,15,1,9,2,5]$ of $\lambda$.*
3. *The value $U = \lfloor N/\lambda \rfloor = 72{,}057{,}431{,}990$.*
4. *The last upper approximant with denominator at most $U$:*

```math
\frac{P}{Q} = \frac{10{,}439{,}860{,}591}{6{,}586{,}818{,}670}.
```

5. *The next upper semiconvergent,*

```math
\frac{114{,}208{,}327{,}604}{72{,}057{,}431{,}991},
```

*has denominator $72{,}057{,}431{,}991 > U$.*

**Proof.**  Use the atanh series for the natural logarithm: for $y = (a-1)/(a+1)$,

```math
\log a = 2 \sum_{k=0}^{m-1} \frac{y^{2k+1}}{2k+1} + R_m, \qquad
0 < R_m < \frac{2y^{2m+1}}{(2m+1)(1-y^2)}.
```

For $a = 2$, $y = 1/3$; for $a = 3$, $y = 1/2$.  With $m = 40$ terms, the
partial sums and remainder bounds are all rational numbers, yielding rational
enclosures

```math
L_2 < \log 2 < U_2, \qquad L_3 < \log 3 < U_3,
```

and hence

```math
\Lambda_- = \frac{L_3}{U_2} < \lambda < \frac{U_3}{L_2} = \Lambda_+.
```

Running the continued-fraction algorithm on the interval $[\Lambda_-, \Lambda_+]$
with exact rational arithmetic produces the certified common prefix above.  (Any
rational $c/d$ strictly between $\Lambda_-$ and $\Lambda_+$ whose continued
fraction agrees with either endpoint on the first $m$ partial quotients must
share that CF prefix with $\lambda$.)

From the CF prefix, one enumerates the upper convergents and semiconvergents in
order of increasing denominator.  The denominator $U$ is computed from the
bounds $\Lambda_\pm$ as $\lfloor N/\Lambda_+ \rfloor \le \lfloor N/\lambda \rfloor
\le \lfloor N/\Lambda_- \rfloor$; both endpoints give the same integer value
$72{,}057{,}431{,}990$, confirming $U$ exactly.  The last upper approximant
with $Q \le U$ and the successor semiconvergent are then read off directly.
All arithmetic is exact and finite. $\square$

### Lemma 4: Closing the threshold inequality

**Lemma 4.** *For every top row with $4 \le n \le N$,*

```math
M(n, u(n)) < 2^{71}.
```

**Proof.**  By Lemma 2 and item 4 of Lemma 3, every top-row ratio satisfies

```math
\bar\varepsilon(n, u(n)) = \frac{n}{u(n)} - \lambda \ge \frac{P}{Q} - \lambda.
```

Since $\lambda < \Lambda_+$, we have the rational lower bound

```math
\bar\varepsilon(n, u(n)) > \frac{P}{Q} - \Lambda_+.
```

The elementary inequality $e^t - 1 \ge t$ gives $2^{\bar\varepsilon} - 1 =
e^{\bar\varepsilon \log 2} - 1 \ge \bar\varepsilon \log 2$.  Using $\log 2 > L_2$,

```math
3\bigl(2^{\bar\varepsilon(n,u(n))} - 1\bigr) > 3\,\bar\varepsilon(n,u(n))\,L_2
> 3\!\left(\frac{P}{Q} - \Lambda_+\right) L_2.
```

The quantity on the right is a positive rational number.  Direct exact rational
arithmetic gives

```math
3 \cdot 2^{71} \cdot L_2 \cdot \left(\frac{P}{Q} - \Lambda_+\right)
= 10.886538728\ldots > 1,
```

which is verified by the exact certificate in `collatz.cycle_bounds` and
`tests/test_cycle_bounds.py`.  Therefore $3 \cdot 2^{71}(2^{\bar\varepsilon} - 1) > 1$, i.e.

```math
M(n, u(n)) \le \frac{1}{3(2^{\bar\varepsilon(n,u(n))}-1)} < 2^{71}.
```

$\square$

### Proof of the Main Theorem

For $n = 2$: the unique positive-denominator row is $(n,u) = (2,1)$,
$D = 1$, and $M(2,1) = \rho_0 / 1 = 1 < 2^{71}$.

For $n = 3$: the unique positive-denominator row is $(n,u) = (3,1)$,
$D = 5$, and $M(3,1) = 1/5 < 2^{71}$.

For $4 \le n \le N$: the top row $u(n)$ lies in the AB strip, so the AB
minimax theorem applies and identifies $M(n,u(n))$ with the AB minimum.
Lemmas 1–4 yield $M(n, u(n)) < 2^{71}$. $\square$

---

## 4. Corollary: Finite Cycle Exclusion

**Corollary.** *No positive integer Collatz cycle other than $\{1,2\}$ has
length at most $N = 114{,}208{,}327{,}603$.*

**Proof.**  Let a positive integer cycle have parity word $b$, length $n \le N$,
and odd-step count $u'$.  Positivity of all coordinates requires $D(n,u') > 0$,
hence $u' \le u(n)$.  By Lemma M,

```math
\min_k x_k(b) \le M(n, u') \le M(n, u(n)) < 2^{71}.
```

Thus some cycle coordinate is a positive integer smaller than $2^{71}$.  By
Barina's 2025 computational verification — all positive integers below
$2^{71}$ are confirmed to reach $\{1,2\}$ — that coordinate lies on the
$\{1,2\}$ cycle.  Hence the original cycle coincides with $\{1,2\}$. $\square$

---

## 5. Discussion

### 5.1. Why the bound stops where it does

The bound $N = 114{,}208{,}327{,}603$ is not arbitrary: it is precisely one less
than the numerator of the *next* upper semiconvergent of $\lambda$,
$114{,}208{,}327{,}604 / 72{,}057{,}431{,}991$.  At $n = N+1$, the same direct
envelope already exceeds $2^{71}$ (the corresponding rational check gives
approximately $0.542$, below $1$).  The certificate thus reaches exactly as
far as the continued-fraction structure of $\lambda = \log_2 3$ allows at the
$2^{71}$ verification threshold.

This is a clean illustration of the general mechanism: running maxima of
$M(n, u(n))$ occur at lengths that are continued-fraction convergents or
semiconvergents of $\lambda$, because those are the lengths at which the
denominator $D(n,u(n)) = 2^n - 3^{u(n)}$ is anomalously small.  The
sequence of record-setting lengths begins $8, 65, 485, 24{,}727, \ldots,
10{,}439{,}860{,}591$, with $\log_2 M$ approximately $4.6, 9.8, 16.1, 27.6,
\ldots, 67.6$.

### 5.2. Relationship to existing results

The best unconditional lower bound on non-trivial cycle length is due to
Simons and de Weger (2005): any such cycle has length greater than
$17{,}087{,}915$.  That bound uses Baker's theorem on linear forms in
logarithms and is entirely independent of the present argument.

Hercher (2023) gives a stronger conditional comparison for the current
verification regime.  His work shows that verification through
$3\cdot 2^{69}$ suffices to force any nontrivial cycle to have
$K>1.375\cdot 10^{11}$ odd members.  Since Barina's present verified range is
$2^{71}$, that condition is met; positive denominator then implies
$n>\log_2(3)K>2.179\cdot 10^{11}$.

The results are therefore complementary but not numerically symmetric:

- **Simons–de Weger**: no positive integer cycle of length at most
  $17{,}087{,}915$ other than $\{1,2\}$ exists (unconditional).
- **Hercher + Barina**: current integer-cycle admissibility results already
  force total length above $2.179\cdot 10^{11}$.
- **This paper**: no positive integer cycle of length at most
  $114{,}208{,}327{,}603$ other than $\{1,2\}$ exists, conditional on Barina's
  2025 computational verification.

The present theorem is therefore best viewed as a clean structural consequence
of the AB minimax theorem, not as the current strongest integer-cycle exclusion.
To improve the state of the art, the AB method would need to be combined with
the integer-admissibility restrictions summarized in `../hercher/hercher.md`.

### 5.3. The role of the AB theorem

The AB minimax theorem is the structural core that makes the direct envelope
of Lemma 1 possible.  Without it, one could only say that $M(n,u)$ is bounded
by some function of $n$ and $u$; the AB theorem pins down the *exact* row
maximizer, and the explicit formula for the one-positions of that maximizer is
what permits the clean geometric series bound.  The Diophantine approximation
in Lemmas 2–4 is then purely downstream: it converts the analytic inequality
$\bar\varepsilon > \eta_{71}$ into a finite rational certificate.

---

## References

**[Lagarias 1990]** Jeffrey C. Lagarias, “The set of rational cycles for the
$3x+1$ problem,” *Acta Arithmetica* **56**(1) (1990), 33–53. DOI:
[10.4064/aa-56-1-33-53](https://doi.org/10.4064/aa-56-1-33-53). Online full
text: [publisher record and download](https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/en/publishing-house/journals-and-series/acta-arithmetica/all/56/1/106574/the-set-of-rational-cycles-for-the-3x-1-problem),
[EuDML](https://eudml.org/doc/206298). Primary reference for
the rational-cycle framework: existence and uniqueness of rational cycles
(Theorem 2.1), the denominator $\delta(v) = D(v)/\gcd(N(v), D(v))$, the
Baker lower bound $|2^n - 3^\ell| \ge \frac{1}{2} n^{-c_1} 2^n$, and the
integer cycle criterion $D \mid \rho_k(b)$ for all $k$.

**[Simons–de Weger 2005]** J. Simons and B. de Weger, "Theoretical and
computational bounds for $m$-cycles of the $3n+1$ problem," *Acta Arithmetica*
117 (2005), 51–70.  Unconditional lower bound: any non-trivial positive integer
Collatz cycle has length greater than $17{,}087{,}915$.

**[Hercher 2023]** C. Hercher, "There are no Collatz $m$-Cycles with
$m\le 91$," *Journal of Integer Sequences* 26 (2023), Article 23.3.5.
Proves every nontrivial cycle has at least $92$ local minima and shows that
verification through $3\cdot 2^{69}$ suffices to force
$K>1.375\cdot 10^{11}$ odd members.

**[Barina 2025]** D. Barina, "Convergence verification of the Collatz
problem," 2025.  All positive integers below $2^{71}$ verified to reach
$\{1,2\}$.

**[Perrin–Restivo 2012]** D. Perrin and A. Restivo, "A note on Sturmian
words," *Theoretical Computer Science* 429 (2012), 265–272.  The
consecutive-conjugate theorem for Christoffel words used in the proof of the
AB minimax theorem.

**[AB Minimax Theorem]** Proved in `../ab-minimax/ab-minimax-proof.md` (this project).

**[Lemma M, numerical certificates]** Developed and verified in
`cycle-length-bounds-reference.md` and `collatz/cycle_bounds.py` (this
project).
