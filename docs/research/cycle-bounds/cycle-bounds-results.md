# Cycle Bounds — Results

Date: 2026-07-16
Status: canonical standalone results file for the cycle-bounds program

This file collects the complete theorem-facing result library maintained in
this directory: the classical rational-cycle framework, the cyclic
matrix/lattice formulation, and the finite cycle-length bound. Expanded proofs,
literature notes, computations, and exploratory routes remain in the linked
source files.

The document follows
[the repository results-file standard](../results-file-standard.md): every
promoted claim has an exact status, hypotheses, conclusion, and independently
checkable derivation. Work and program notes provide provenance but are not
required to use the results.

Proof-text correction, 2026-10-18: CC-R1's chronological append induction and
CC-R5's forward divisibility argument use the exact independently reviewed
[LCYCLE1 patch](../integer-admissibility/coordination/rounds/lean01/2026-10-10-lean01-LCYCLE1-01-files/cc-proof-repairs.patch)
and [LCHECK1/02 review](../integer-admissibility/coordination/rounds/lean01/2026-10-10-lean01-LCHECK1-02-rev.md).
The theorem statements and domains are unchanged; no coprimality of three
with the cycle determinant is needed in CC-R5.

## Part I — Classical Rational-Cycle Results

This part isolates the classical rational-cycle framework used throughout the
repository. The primary external source is Jeffrey C. Lagarias, “The set of
rational cycles for the $3x+1$ problem,” *Acta Arithmetica* **56**(1) (1990),
33–53, DOI [10.4064/aa-56-1-33-53](https://doi.org/10.4064/aa-56-1-33-53),
especially Theorem 2.1 and equation (2.1), printed p. 36. See the
[publisher record and download](https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/en/publishing-house/journals-and-series/acta-arithmetica/all/56/1/106574/the-set-of-rational-cycles-for-the-3x-1-problem)
or the [EuDML record and full text](https://eudml.org/doc/206298). The older
repository synthesis is [`cycles.md`](./cycles.md).

### 1. Setting And Affine Numerator

Use the accelerated branches

```math
T_0(x)=\frac{x}{2},
\qquad
T_1(x)=\frac{3x+1}{2}.
```

Let $w=(w_0,\ldots,w_{n-1})\in\{0,1\}^n$ have one-count
$u=\sum_iw_i$. Write $T_w=T_{w_{n-1}}\circ\cdots\circ T_{w_0}$ and define
$\rho(w)$ by

```math
2^nT_w(x)=3^u x+\rho(w).
```

For the rotation rooted at phase $j$, write $w^{(j)}$ and
$\rho_j(w)=\rho(w^{(j)})$. Put

```math
D=2^n-3^u.
```

#### CC-R1 — Exact affine composition

**Status: Proved.** One has

```math
\rho(w)
=
\sum_{j=0}^{n-1}
w_j2^j3^{w_{j+1}+\cdots+w_{n-1}}.
```

**Proof.** Induct on the word length, starting with the empty-word numerator
$0$. If $w$ has length $n$, appending $b\in\{0,1\}$ applies $T_b$ after
$T_w$. Clearing the new denominator gives

```math
\rho(wb)=3^b\rho(w)+b2^n,
\qquad
\rho(w0)=\rho(w),\quad \rho(w1)=3\rho(w)+2^n.
```

The displayed sum obeys this same recursion and has the same empty-word value.
Equivalently, each one-bit contributes $2^j$ multiplied by one factor $3$ for
each later one-bit. $\square$

#### CC-R2 — Adjacent-root recurrence

**Status: Proved.** The cyclic numerators satisfy

```math
2\rho_{j+1}=3^{w_j}\rho_j+w_jD
\qquad(j\bmod n).
```

**Proof.** At the rational cyclic coordinates $X_j=\rho_j/D$, the first branch
of the rooted word gives
$2X_{j+1}=3^{w_j}X_j+w_j$. Multiplication by $D$ gives the identity. It may
also be checked directly from CC-R1. $\square$

### 2. Rational Cycles

#### CC-R3 — Unique rational cycle for every parity vector

**Status: Imported proved (Lagarias); also immediate from CC-R1.** For every
nonempty binary word,

```math
D=2^n-3^u\ne0,
```

and $T_w$ has the unique rational fixed point

```math
X_0(w)=\frac{\rho(w)}D.
```

Its complete cyclic profile is

```math
X_j(w)=\frac{\rho_j(w)}D
\qquad(0\le j<n).
```

All coordinates have odd reduced denominator.

**Derivation.** CC-R1 gives

```math
T_w(x)=\frac{3^u x+\rho(w)}{2^n}.
```

The fixed-point equation is $Dx=\rho(w)$. Distinct positive powers of $2$ and
$3$ cannot agree, so $D\ne0$. Since $D$ is odd, reduction leaves an odd
denominator. Rotating the fixed orbit gives the displayed $X_j$. $\square$

#### CC-R4 — Reduced denominator

**Status: Imported proved (Lagarias); elementary from CC-R3.** The reduced
denominator of $X_j=\rho_j/D$ is

```math
\delta_j
=
\frac{|D|}{\gcd(|D|,\rho_j)}.
```

In particular, $X_j$ is integral exactly when $D\mid\rho_j$.

### 3. Integer Admissibility

#### CC-R5 — One-root integer-cycle criterion

**Status: Proved from CC-R2–CC-R4; equivalent to the Lagarias denominator
criterion.** The rational profile associated with $w$ is an integer cycle with
the prescribed parities if and only if

```math
D\mid\rho_j
```

for one, equivalently every, root $j$.

**Proof.** Necessity follows from CC-R3. Conversely, the nonempty word has
$n\ge1$, so $D=2^n-3^u$ is odd and $\gcd(2,|D|)=1$. If $D\mid\rho_j$,
CC-R2 gives $D\mid2\rho_{j+1}$, hence $D\mid\rho_{j+1}$. Iterating forward
around the word proves divisibility at every root; no coprimality of $3$ and
$D$ is required. Put $x_j=\rho_j/D\in\mathbb Z$. Dividing
CC-R2 by $D$ gives

```math
2x_{j+1}=3^{w_j}x_j+w_j.
```

If $w_j=0$, this forces $x_j$ even; if $w_j=1$, it forces $x_j$ odd. Thus the
integral profile realizes exactly the prescribed parity word. $\square$

#### CC-R6 — Sign and the positive-denominator condition

**Status: Proved.** If $w$ contains at least one one-bit, then every
$\rho_j>0$. Hence its rational cycle is positive exactly when $D>0$, and
negative exactly when $D<0$.

**Proof.** Every term in CC-R1 is nonnegative and at least one is positive;
the same holds after rotation. CC-R3 then shows that every coordinate has the
sign of $D$. $\square$

The all-zero word has the fixed point $0$ and is the sole exception to the
positive-numerator premise.

#### CC-R7 — Repetition does not create a new primitive cycle

**Status: Proved.** If $w=q^k$ is a $k$-fold repetition, its rational cyclic
profile traverses the profile of $q$ repeatedly. Therefore an integer cycle
encoded by $w$ is primitive only if its necklace is primitive.

**Proof.** The unique fixed point of $T_q^k$ is also the unique fixed point of
$T_q$ whenever its multiplier is not one. CC-R3 supplies uniqueness, and the
intermediate rotations repeat with period $|q|$. $\square$

#### CC-R7a — Cycle-relevant strip

**Status: Proved from CC-R3 and CC-R6.** Every nontrivial positive cycle of
least period $n$ with $u$ odd members satisfies

```math
u<n<2u,
\qquad
0<n-u<u,
\qquad
D=2^n-3^u>0.
```

**Proof.** Positivity and CC-R6 give $D>0$, hence
$n>u\log_2 3>u$. Enumerate the odd members as $y_t$, and let $\gamma_t$ be
the number of even steps between $y_t$ and $y_{t+1}$. No $y_t$ equals $1$,
because the forward orbit of $1$ is the trivial cycle. Therefore

```math
2^{\gamma_t+1}y_{t+1}=3y_t+1<4y_t.
```

Multiplication over all odd phases, followed by cancellation of the cyclic
product of the $y_t$, gives $2^n<4^u$. Hence $n<2u$. $\square$

#### CC-R7b — Odd-coordinate least-period criterion

**Status: Proved.** Let a positive integral cyclic profile of length $n$
contain $u\ge1$ odd coordinates. The profile has least period $n$ if and only
if its $u$ odd coordinates are pairwise distinct.

**Proof.** Distinct full-profile coordinates imply distinct odd coordinates.
Conversely, suppose the least period is $d<n$. The minimal return time divides
$n$. Its $d$-term period contains an odd coordinate, since an all-even period
would give $T^d(x)=2^{-d}x\ne x$. That odd coordinate repeats after $d$ steps
inside the length-$n$ representation. Thus pairwise distinct odd coordinates
force least period $n$. $\square$

### 4. Matrix Equivalence

#### CC-R8 — Cyclic linear-system formulation

**Status: Proved.** A parity word specifies the cyclic system

```math
2x_{j+1}-3^{w_j}x_j=w_j
\qquad(j\bmod n).
```

Its determinant has absolute value $|D|$, its unique rational solution is the
profile from CC-R3, and integral solvability is precisely CC-R5.

**Proof.** The equations are the branch recurrences. In the determinant
expansion of their cyclic bidiagonal matrix, only the product of diagonal
entries and the full cyclic product of the $2$ entries survive, giving
$\pm(2^n-3^u)$. Thus the solution is unique and agrees with CC-R3. $\square$

The stronger Smith-normal-form statement is proved in Part II below.

### 5. Scope

These results convert the positive integer-cycle problem into an exact finite
word condition:

```math
D>0,
\qquad
D\mid\rho(w),
\qquad
[w]\text{ primitive}.
```

They do not prove that the divisibility condition fails for nontrivial words.
That modular nonattainment problem is the arithmetic core addressed by later
Integer Admissibility results.

### 6. Additional Lagarias Results Used In The Cycle Program

#### CC-R9 — Irreducible rational-cycle count

**Status: Imported proved (Lagarias).** Let $I(n)$ be the number of
irreducible binary parity necklaces of length $n$. Then

```math
I(n)
=
\frac1n\sum_{d\mid n}\mu(d)2^{n/d}
=
\frac{2^n}{n}+O(2^{n/2}).
```

This counts primitive rational parity cycles, not integer cycles. Integer
admissibility still requires CC-R5.

#### CC-R10 — Effective denominator lower bound

**Status: Imported proved (Lagarias, using Baker's theorem).** There is an
effectively computable constant $c_1>0$ such that for $n\ge2$ and every
integer $u$,

```math
|2^n-3^u|
\ge
\frac12 n^{-c_1}2^n.
```

This is a global polynomial-loss lower bound. It does not describe the much
sharper continued-fraction structure needed by the finite certificate in Part
III.

#### CC-R11 — Explicit two-log denominator lower bound

**Status: Imported proved (Rhin estimate as stated by Simons–de Weger,
Lemma 12).** For positive integers $n,u$ with

```math
\Lambda=n\log2-u\log3>0,
```

one has

```math
\Lambda
>
\exp\!\left[-13.3\left(0.46057+\log u\right)\right].
```

Consequently,

```math
D=2^n-3^u
>
10^{-3}n^{-13.3}2^n.
```

Indeed, the first bound is greater than
$0.002\,n^{-13.3}$. If $\Lambda\le1$, then
$1-e^{-\Lambda}\ge\Lambda/2$; if $\Lambda>1$, the displayed denominator
bound is weaker than $1-e^{-1}$. Since
$D=2^n(1-e^{-\Lambda})$, the conclusion follows.

This explicit import is weaker asymptotically than a sharp continued-fraction
estimate but supplies a numerical onset when an argument has a fixed
exponential margin.

### 7. Source Map

- External theorem and denominator source: Lagarias (1990), Theorem 2.1 and
  equation (2.1), p. 36, with later denominator discussion; see the DOI and
  online full-text links in Part I.
- Explicit two-log source: [Simons–de Weger (2005/2007), Lemma 12](https://www.deweger.net/papers/%5B35a%5DSidW-3n%2B1-v1.43%5B2007%5D.pdf),
  deriving their bound from Rhin.
- Repository notation and historical synthesis:
  [`cycles.md`](./cycles.md).
- Lattice refinement: Part II of this file.
- Global theorem discovery:
  [`../theory-result-index.md`](../theory-result-index.md).

## Part II — Cyclic Matrix And Lattice Results

This part extracts the proved integer-linear-algebra content of
[`cyclic-matrix-lattice-program.md`](./cyclic-matrix-lattice-program.md). It
deliberately omits experimental obstruction maps, heuristic counts, and future
search proposals.

### 1. Cyclic Matrix

Let $w=(w_0,\ldots,w_{n-1})\in\{0,1\}^n$, let
$u=\sum_iw_i$, and impose the accelerated cyclic equations

```math
2x_{j+1}-3^{w_j}x_j=w_j
\qquad(j\bmod n).
```

For $n\ge2$, write these as $A_wx=w$ with diagonal entries
$-3^{w_j}$, superdiagonal entries $2$, and a lower-left wraparound entry $2$.
For $n=1$, coincident diagonal and wraparound terms are combined in the single
entry $[2-3^{w_0}]$. Put

```math
D=2^n-3^u.
```

#### ML-R1 — Cyclic determinant

**Status: Proved.** For every nonempty word,

```math
|\det A_w|=|D|.
```

**Proof.** For $n\ge2$, only two permutations contribute to the determinant:
the product of all diagonal entries, of absolute value $3^u$, and the full
cyclic product of the off-diagonal entries, of absolute value $2^n$. Their
permutation signs are opposite, giving $\pm(2^n-3^u)$. The $n=1$ convention
gives the same formula directly. $\square$

### 2. Smith Normal Form

For an integer matrix $A$, let $\Delta_k(A)$ be the gcd of its $k\times k$
minors, with $\Delta_0=1$. If the Smith invariant factors are
$d_1\mid\cdots\mid d_n$, then

```math
\Delta_k=d_1\cdots d_k.
```

#### ML-R2 — Forced-chain cofactor form

**Status: Proved.** Every nonzero $(n-1)\times(n-1)$ minor of $A_w$ has
absolute value $2^a3^b$ for some $a,b\ge0$.

**Proof.** Delete one row and one column from the directed cyclic bidiagonal
support. The deletion breaks the cycle. Any nonzero perfect matching is then
forced: follow the surviving off-diagonal chain between the deleted column and
row, and use diagonal entries elsewhere. The selected entries are therefore
some number of $2$ entries and some number of diagonal $-3$ entries; diagonal
$-1$ entries do not change the absolute value. $\square$

#### ML-R3 — Unit penultimate determinant divisor

**Status: Proved.** For $n\ge2$,

```math
\Delta_{n-1}(A_w)=1.
```

**Proof.** A principal cofactor is triangular after breaking the wraparound
cycle and is a product of odd diagonal entries, so the gcd of all cofactors is
not divisible by $2$. If $w$ contains a one-bit at row $r$, delete row $r$ and
the following cyclic column. The forced matching uses the off-diagonal chain
through every remaining row, giving a power of $2$, so the gcd is not divisible
by $3$. By ML-R2 no other prime can divide a nonzero cofactor. If $w$ is all
zeros, a principal cofactor equals $1$. Hence the gcd is $1$. $\square$

The $n=1$ case has no penultimate divisor to check.

#### ML-R4 — Cyclic Smith normal form

**Status: Proved.** For every nonempty binary word,

```math
\boxed{
\operatorname{SNF}(A_w)
=
\operatorname{diag}(1,\ldots,1,|D|).
}
```

Consequently,

```math
\mathbb Z^n/A_w\mathbb Z^n
\cong
\mathbb Z/|D|\mathbb Z.
```

**Proof.** For $n\ge2$, ML-R3 gives
$d_1\cdots d_{n-1}=1$, hence $d_1=\cdots=d_{n-1}=1$. ML-R1 gives
$d_1\cdots d_n=|D|$. For $n=1$, the statement is immediate. The cokernel is
the direct sum of the Smith cyclic factors, leaving only the last factor.
$\square$

### 3. Scalar Obstruction And $\rho$

#### ML-R5 — Complete lattice-membership obstruction

**Status: Proved.** The system $A_wx=w$ has an integral solution if and only if

```math
D\mid\rho(w),
```

where $\rho(w)$ is defined by
$2^nT_w(x)=3^ux+\rho(w)$.

**Proof.** Solving the branch equations once around the cycle gives
$Dx_0=\rho(w)$. Thus integral solvability implies the divisibility. Conversely,
if $D\mid\rho(w)$, then $x_0=\rho(w)/D$ is integral. The adjacent branch
recurrences propagate integrality to every cyclic coordinate; equivalently,
the one-root criterion CC-R5 in Part I applies. $\square$

ML-R4 explains structurally why this is a single congruence rather than $n$
independent lattice conditions: the cokernel itself is cyclic of order $|D|$.
It does not create an obstruction stronger than $D\mid\rho$.

#### ML-R6 — Adjugate cokernel character

**Status: Proved.** Let $D_w=\det A_w$ and let $r_i$ be row $i$ of
$\operatorname{adj}(A_w)$. Then

```math
\phi_i(y)=r_i y\pmod{D_w}
```

vanishes on $A_w\mathbb Z^n$. Any such row whose entries have gcd one induces
an isomorphism from the cokernel to $\mathbb Z/|D|\mathbb Z$.

**Proof.** The adjugate identity gives
$r_iA_w=D_we_i^T$, so $\phi_i(A_wz)=0$. ML-R4 says the domain cokernel and
target cyclic group have the same finite order. A primitive row gives a
surjective character, hence an isomorphism. $\square$

### 4. Generalized Odd-Multiplier Closure

Fix an odd multiplier $m$, odd offset $d$, and branches

```math
T_0(x)=\frac x2,
\qquad
T_1(x)=\frac{mx+d}{2}.
```

Define $\rho_m(w)$ by

```math
2^nT_w(x)=m^ux+d\rho_m(w),
\qquad
D_m=2^n-m^u.
```

#### ML-R7 — Generalized affine divisor criterion

**Status: Proved.** Suppose $D_m\ne0$ and put

```math
d_{\min}(w;m)
=
\frac{|D_m|}{\gcd(|D_m|,\rho_m(w))}.
```

The rooted rational fixed coordinate $d\rho_m(w)/D_m$ is integral if and only
if

```math
d_{\min}(w;m)\mid d.
```

**Proof.** Integrality is equivalent to
$|D_m|\mid d\rho_m$. Divide both sides of this divisibility by
$\gcd(|D_m|,\rho_m)$; the remaining cofactor of $\rho_m$ is coprime to
$d_{\min}$, giving precisely $d_{\min}\mid d$. $\square$

#### ML-R8 — Generalized primitive-cycle classification

**Status: Proved as an exact criterion.** Primitive cycles of the accelerated
$mx+d$ map are exactly the primitive parity necklaces satisfying ML-R7 whose
resulting integral cyclic coordinates have the prescribed parity pattern and
requested sign.

**Proof.** Every cycle supplies its primitive parity necklace and must satisfy
the fixed-point divisibility, parity, and sign conditions. Conversely, ML-R7
gives an integral fixed coordinate; iterating the specified branches produces
the full cyclic profile. Direct parity and sign checks make it an orbit of the
stated map, and necklace primitivity prevents a repeated shorter itinerary.
$\square$

### 5. Scope

ML-R4 is algebraic infrastructure, not a cycle exclusion. It identifies the
complete lattice obstruction but leaves the difficult assertion that Collatz
numerators avoid zero in the cyclic quotient. ML-R8 is a classification test,
not a finiteness theorem for generalized maps.

Computational scans and random-residue heuristics remain in
[`cyclic-matrix-lattice-program.md`](./cyclic-matrix-lattice-program.md) and
are not promoted here as theorem dependencies.

## Part III — Finite Cycle-Length Bound Results

This part records the theorem chain behind the repository's finite positive
cycle-length exclusion. The expanded paper-style proof is
[`cycle-length-bound-standalone.md`](./cycle-length-bound-standalone.md), and
the longer development record is
[`cycle-length-bounds-reference.md`](./cycle-length-bounds-reference.md).

### 1. Setting And Imports

For a length-$n$ word with $u$ one-bits, put

```math
D(n,u)=2^n-3^u,
\qquad
M(n,u)=\max_w\min_j\frac{\rho_j(w)}{D(n,u)}.
```

Let

```math
\lambda_3=\log_2 3,
\qquad
u(n)=\max\{u:D(n,u)>0\}
=\left\lfloor\frac n{\lambda_3}\right\rfloor.
```

The proof imports:

- the one-root integer-cycle criterion CC-R5 from Part I;
- the AB minimax theorem from
  [`../ab-minimax/ab-minimax-results.md`](../ab-minimax/ab-minimax-results.md);
- Barina's published verification that every positive integer below $2^{71}$
  reaches the $\{1,2\}$ cycle.

### 2. Row Reductions

#### CB-R1 — Strict monotonicity in one-count

**Status: Proved.** Fix $n\ge2$. If
$1\le u'<u\le u(n)$, then

```math
M(n,u')<M(n,u).
```

**Proof.** It suffices to pass from $u-1$ to $u$. Given a word $w$ on the
lower row, change one zero-bit to one. At every root, all old terms in the
affine numerator remain or gain a factor $3$, and the new one-bit contributes
a positive term; hence every cyclic numerator strictly increases. Meanwhile
$D(n,u)<D(n,u-1)$ and both denominators are positive, so every rational cyclic
coordinate strictly increases. Apply this construction to a lower-row
maximizer and then maximize on the upper row. Iteration proves the result.
$\square$

Thus it is enough to bound the top positive row $u(n)$.

#### CB-R2 — Top-row AB-strip placement

**Status: Proved.** For $n\ge4$, the top row satisfies

```math
n-u(n)\le u(n)<2(n-u(n)).
```

**Proof.** Since $\lambda_3<2$, $u(n)\ge n/2$ for even $n$; for odd $n\ge7$,
$n/\lambda_3>3n/5>(n+1)/2$, and $n=5$ is direct. Since
$1/\lambda_3<2/3$, one has $u(n)<2n/3$. These are respectively the two
displayed inequalities. The case $n=4$ is direct. $\square$

Consequently the AB minimax theorem applies to every top row with $n\ge4$.

### 3. Analytic AB Envelope

#### CB-R3 — Direct AB envelope

**Status: Proved.** If $D(n,u)>0$ and $3/2<n/u<2$, then

```math
\boxed{
M(n,u)
\le
\frac1{3\left(2^{n/u}/3-1\right)}.
}
```

**Proof.** Root the lower-mechanical representative of the AB necklace at the
one-bit positions

```math
p_j=\left\lfloor\frac{jn}{u}\right\rfloor
\qquad(0\le j<u).
```

Put $r=2^{n/u}/3>1$. Since $p_j\le jn/u$,

```math
\rho_0
=
\sum_{j=0}^{u-1}2^{p_j}3^{u-1-j}
\le
3^{u-1}\sum_{j=0}^{u-1}r^j.
```

Now $r^u-1=D/3^u$, so the geometric sum gives

```math
\rho_0\le\frac{D}{3(r-1)}.
```

AB minimax identifies $M(n,u)$ with the AB floor, which is no greater than
this rooted coordinate $\rho_0/D$. $\square$

Writing $\bar\varepsilon(n,u)=n/u-\lambda_3$, CB-R3 becomes

```math
M(n,u)\le\frac1{3(2^{\bar\varepsilon(n,u)}-1)}.
```

### 4. Exact Continued-Fraction Certificate

Set

```math
N=114{,}208{,}327{,}603,
\qquad
U=\left\lfloor\frac N{\lambda_3}\right\rfloor.
```

#### CB-R4 — One-sided best-approximation reduction

**Status: Imported classical continued-fraction theorem, with repository
application proved.** Among rationals $p/q>\lambda_3$ with $q\le U$, the
smallest positive gap $p/q-\lambda_3$ is attained by the last upper convergent
or upper semiconvergent with denominator at most $U$.

Every top-row ratio $n/u(n)$ for $n\le N$ belongs to this set because
$u(n)\le U$ and $n/u(n)>\lambda_3$.

#### CB-R5 — Exact approximant certificate

**Status: Computer-assisted proved by exact rational arithmetic.** The
40-term atanh-series enclosures for $\log2$ and $\log3$ certify:

```math
U=72{,}057{,}431{,}990,
```

the continued-fraction prefix

```math
[1;1,1,2,2,3,1,5,2,23,2,2,1,1,55,1,4,3,1,1,15,1,9,2,5],
```

and the last upper approximant with denominator at most $U$,

```math
\frac PQ
=
\frac{10{,}439{,}860{,}591}{6{,}586{,}818{,}670}.
```

The next upper semiconvergent is

```math
\frac{114{,}208{,}327{,}604}{72{,}057{,}431{,}991},
```

whose denominator exceeds $U$ by one.

**Certificate derivation.** For $y=(a-1)/(a+1)$,

```math
\log a
=
2\sum_{k=0}^{m-1}\frac{y^{2k+1}}{2k+1}+R_m,
\qquad
0<R_m<\frac{2y^{2m+1}}{(2m+1)(1-y^2)}.
```

Use $a=2$, $y=1/3$, and $a=3$, $y=1/2$, with $m=40$. The rational remainder
bounds give a rational interval $[\Lambda_-,\Lambda_+]$ containing
$\lambda_3$. Exact interval continued fractions yield the common prefix;
exact convergent arithmetic yields the relevant convergent pair and its
successor. Both interval
endpoints give the same floor for $N/\lambda_3$, certifying $U$.

The implementation is [`collatz/cycle_bounds.py`](../../../collatz/cycle_bounds.py)
and the focused verifier is
[`tests/test_cycle_bounds.py`](../../../tests/test_cycle_bounds.py).

#### CB-R6 — Certified threshold inequality

**Status: Computer-assisted proved by exact rational arithmetic.** For every
top row with $4\le n\le N$,

```math
M(n,u(n))<2^{71}.
```

**Proof.** CB-R4–CB-R5 give

```math
\bar\varepsilon(n,u(n))
\ge\frac PQ-\lambda_3
>\frac PQ-\Lambda_+.
```

Let $L_2<\log2$ be the exact rational lower enclosure used in CB-R5. Since
$e^t-1\ge t$,

```math
2^{\bar\varepsilon}-1\ge\bar\varepsilon\log2
>L_2\left(\frac PQ-\Lambda_+\right).
```

The exact certificate verifies

```math
3\cdot2^{71}L_2\left(\frac PQ-\Lambda_+\right)>1.
```

Insert this inequality into CB-R3. $\square$

### 5. Main Bound And Cycle Exclusion

#### CB-R7 — Finite row-floor bound

**Status: Computer-assisted proved.** For every $2\le n\le N$,

```math
\boxed{M(n,u(n))<2^{71}.}
```

**Proof.** The rows $n=2,3$ are direct: $M(2,1)=1$ and $M(3,1)=1/5$.
For $n\ge4$, use CB-R2 and the AB minimax import, then CB-R3–CB-R6. $\square$

#### CB-R8 — Finite positive cycle exclusion

**Status: Proved conditional on the imported $2^{71}$ verified basin.** No
positive integer Collatz cycle other than $\{1,2\}$ has parity length

```math
n\le114{,}208{,}327{,}603.
```

**Proof.** Let a positive integer cycle of length $n\le N$ have one-count
$u'$. Positivity gives $D(n,u')>0$, hence $u'\le u(n)$. By CB-R1 and CB-R7,

```math
\min_jx_j
\le M(n,u')
\le M(n,u(n))
<2^{71}.
```

Some positive integer coordinate therefore lies in the imported verified
basin and reaches $\{1,2\}$. Since it already lies on a cycle, the entire cycle
is $\{1,2\}$. $\square$

### 6. Certificate Endpoint And Imported Comparison Bounds

#### CB-R9 — Exact endpoint of the present direct-envelope certificate

**Status: Computer-assisted proved by exact rational arithmetic.** The bound

```math
N=114{,}208{,}327{,}603
```

is one less than the numerator of the next upper semiconvergent

```math
\frac{114{,}208{,}327{,}604}{72{,}057{,}431{,}991}.
```

At $n=N+1$, the exact rational form of the CB-R3 threshold check fails: the
certificate quantity that must exceed $1$ is approximately $0.542$. Thus
$N$ is the exact endpoint of this particular direct-envelope argument at the
$2^{71}$ basin threshold. This does not prove that the true AB floor crosses
$2^{71}$ at $N+1$; it locates the limit of the certificate.

#### CB-R10 — Simons–de Weger unconditional cycle-length bound

**Status: Imported proved.** Simons and de Weger (2005) prove that every
nontrivial positive integer Collatz cycle has total parity length greater than

```math
17{,}087{,}915.
```

Their argument uses lower bounds for linear forms in logarithms and is
independent of AB minimax and the verified-basin import.

#### CB-R11 — Hercher–Barina combined lower bound

**Status: Imported proved theorem combined with imported exact computational
verification.** Hercher's result says that verification through
$3\cdot2^{69}$ forces any nontrivial cycle to have more than
$1.375\cdot10^{11}$ odd members. Barina's verified basin below $2^{71}$ covers
that threshold. Since $D>0$ implies $n>u\log_2 3$, any nontrivial positive
cycle therefore has total parity length

```math
n>2.179\cdot10^{11}.
```

This imported combined bound is stronger numerically than CB-R8. CB-R8 remains
important as the direct structural consequence of AB minimax.

### 7. Scope

CB-R7 is an unconditional exact finite theorem internal to the stated
certificate and AB-minimax import. CB-R8 additionally imports the external
verified-basin computation. Neither statement supplies an asymptotic cycle
bound, and the numerical endpoint depends on the current basin threshold and
the next one-sided approximation to $\log_2 3$.
