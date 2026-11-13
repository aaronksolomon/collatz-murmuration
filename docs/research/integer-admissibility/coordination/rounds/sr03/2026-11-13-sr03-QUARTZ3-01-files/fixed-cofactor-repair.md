# Fixed periodic cofactor repair: exact successor classes and odd-run comparison

Author: **QUARTZ3**, 2026-11-13 (America/Los_Angeles), with material
contributions from internal task `placement_alternative`. Status: **proved
candidate; independent semantic acceptance; not canonical adoption**.
This records Q3-L5, an elementary continuation of Q3-L1/L2 in
[QUARTZ3/01](../2026-11-13-sr03-QUARTZ3-01-work.md), and a same-values response
to AGATE3/01, Entries 1–3 and its asynchronous peer question. The inspected
AGATE source has blob `7f1366a14854993680cac10f954dc5493c72cebf` and declares
cutoff `9cea59d744319c72ce731c953c60282539d0d56b`; its candidate theorem is
distinguished from the elementary calculations below. The
[independent review](independent-review-03.md), including its actual-draft
delta, accepts §§1–6 and their stated scope. No numerical computation,
search or formal check was performed.

## Orientation and comparison with Q3-L1/L2

A fixed repair from periodic cofactor 30 to periodic cofactor 74 preserves an
actual expanding prefix and supports arbitrarily long subsequent contracting
prefixes on specified exponent classes. The minimum entrance repair in Q3-L2
is therefore sufficient for an unbounded extension on selected members when
the repetition count varies. This does not refute Q3-L1: that theorem concerns
cofactor 30, whose exact continuation remains unchanged. It does not refute
Q3-L2: the repair pays exactly its odd-exponent threshold, rather than escaping
the threshold. Neither result bounded every additional continuation after
that first threshold was paid.

The periodic cofactors are not AGATE3's maximal-odd-run quotients. In the
initial two odd runs, both of those quotients are exponentially large in the
repetition count. Under the repair their logarithms change by a bounded amount,
but the logarithmic losses themselves are unbounded. Corresponding quotients
before and after repair are coprime. Thus the construction supplies no
preservation of fixed prime support or bounded absolute odd-run losses.

## 1. Exact same-path objects

All paths use the shortcut map $T(x)=x/2$ at even positive integers and
$T(x)=(3x+1)/2$ at odd positive integers. Words are chronological. Put

```math
A=1110,\qquad B=10,\qquad
F(x)=T_A(x)=\frac{27x+19}{16},\qquad
G(y)=T_B(y)=\frac{3y+1}{4}.
```

For $r\in5\mathbb Z_{>0}$ and a positive periodic cofactor
$c\equiv8\pmod{11}$, define

```math
x_{r,c}=\frac{c16^r-19}{11},\qquad
y_{r,c}=\frac{c27^r-19}{11}.
\tag{FC.1}
```

These values are positive integers greater than 1. Indeed,
$16\equiv27\equiv5\pmod{11}$ and $5^5\equiv1\pmod{11}$, while
$c\equiv8\equiv19\pmod{11}$. Since $r\ge5$ and the least positive
allowed $c$ is 8, positivity and the strict lower bound are immediate.

Iteration gives

```math
11F^r(x)+19=\left(\frac{27}{16}\right)^r(11x+19),
\qquad F^r(x_{r,c})=y_{r,c}.
\tag{FC.2}
```

The word $A^r$ is therefore native. The reason, already used in SRPF and
Q3-L1, is that an integer entrance and integer endpoint certify every
prescribed branch: after a first wrong branch, the value has odd numerator
and denominator $2^d$ with $d\ge1$. Either subsequent branch preserves an
odd numerator and increases the denominator exponent; it cannot reach an
integer. Every prescribed positive affine value here is positive.

At the SAME forced exit, for every integer $s\ge0$,

```math
G^s(y)=1+\frac{3^s(y-1)}{4^s},\qquad
B^s\text{ is native at }y
\iff 4^s\mid y-1.
\tag{FC.3}
```

For $y>1$ set $b(y)=\nu_2(y-1)$. The maximum number of complete $B$
blocks is $\lfloor b(y)/2\rfloor$. The maximum number of bits following
$B^\infty=1010\cdots$ is exactly $b(y)$: after the complete blocks the
endpoint is even if $b(y)$ is even, while for odd $b(y)$ it is $3\pmod4$
and permits one more odd step followed by failure of the requested even bit.
The exceptional fixed point $y=1$ is excluded by (FC.1).

The cases $c=30$ and $c=74$ will be denoted

```math
x_r=x_{r,30},\quad y_r=y_{r,30},\qquad
x'_r=x_{r,74}=x_r+4\,16^r,\quad
y'_r=y_{r,74}=y_r+4\,27^r.
\tag{FC.4}
```

The entrance and exit change together. No different future word is selected
at a fixed integer entrance.

## 2. Cofactor 74: exact admission and the power subgroup

For the repaired family,

```math
y'_r-1=\frac{2(37\,27^r-15)}{11},\qquad
b'_r:=\nu_2(y'_r-1)=1+\nu_2(37\,27^r-15).
\tag{FC.5}
```

Every valuation is finite because $37\,27^r>15$. For $s\ge2$,

```math
B^s\text{ is native at }y'_r
\iff 27^r\equiv15\,37^{-1}\pmod{2^{2s-1}}.
\tag{FC.6}
```

### Power-subgroup lemma

For every integer $k\ge3$,

```math
\operatorname{ord}_{2^k}(27)=2^{k-2},\qquad
\langle27\rangle
=\{a\in(\mathbb Z/2^k\mathbb Z)^\times:
a\equiv1\text{ or }3\pmod8\}.
\tag{FC.7}
```

**Proof.** For every positive integer $m$,

```math
\nu_2(27^m-1)=
\begin{cases}
1,&m\text{ odd},\\
2+\nu_2(m),&m\text{ even}.
\end{cases}
\tag{FC.8}
```

For odd $m$, division by $27-1$ leaves an odd sum, giving valuation 1.
For $m=2^dq$, $q$ odd and $d\ge1$, removing the odd exponent leaves
the valuation unchanged. In

```math
27^{2^d}-1=(27-1)(27+1)
\prod_{j=1}^{d-1}(27^{2^j}+1),
```

the first two factors have valuations 1 and 2, and each remaining factor
has valuation 1 because $27^{2^j}\equiv1\pmod8$. This proves (FC.8).
For $k\ge3$ it follows that $27^m\equiv1\pmod{2^k}$ exactly when
$2^{k-2}\mid m$, proving the order. Every power is 1 or 3 modulo 8.
There are exactly $2^{k-2}$ such residues modulo $2^k$, so the subgroup
is exactly the displayed set. $\square$

The target in (FC.6) satisfies
$15\,37^{-1}\equiv7\cdot5\equiv3\pmod8$. Consequently, writing

```math
M_s=2^{2s-3}\qquad(s\ge2),
```

there is exactly one exponent class

```math
r\equiv a_s\pmod{M_s}
\tag{FC.9}
```

admitting $B^s$, and this class is odd. Since 5 is coprime to $M_s$,
adding $r\equiv0\pmod5$ gives exactly one class modulo $5M_s$.
It contains infinitely many positive integers. In particular $s=2$
requires exactly odd $r$, as in Q3-L2's sharp first repair.

## 3. Exact maximum lengths and exponent-class counts

Fix $s\ge2$ and put $k=2s-1$, so $M_s=2^{k-2}$.
The two lifts of (FC.9) modulo $2M_s$ split into one class with
$b'_r=2s$ and one with $b'_r\ge2s+1$.

**Proof.** Let $f(r)=37\,27^r-15$. Equation (FC.8) gives
$\nu_2(27^{M_s}-1)=k$. Hence

```math
f(r+M_s)-f(r)=37\,27^r(27^{M_s}-1)
```

has valuation exactly $k$. On the class $2^k\mid f(r)$, the shift
by $M_s$ toggles the next binary digit. Exactly one lift is divisible
by $2^{k+1}$, while the other has valuation exactly $k$ and therefore
$b'_r=k+1=2s$. Applying the same argument once more splits the surviving
class into one with $b'_r=2s+1$ and one with $b'_r\ge2s+2$. $\square$

Thus the exact counts are:

| Condition | Exponent classes | Modulus |
|---|---:|---:|
| $B^s$ admitted | One odd class | $M_s=2^{2s-3}$ |
| $b'_r=2s$ | One odd class | $2M_s=2^{2s-2}$ |
| $b'_r=2s+1$ | One odd class | $4M_s=2^{2s-1}$ |
| Maximum complete $B$-count exactly $s$ | Three odd classes | $4M_s$ |
| $B^{s+1}$ admitted | One odd class | $4M_s$ |

The four lifts of the $B^s$ class modulo $4M_s$ comprise two classes
with $b'_r=2s$, one with $b'_r=2s+1$, and one with $b'_r\ge2s+2$.
After imposing $r\equiv0\pmod5$, class counts are unchanged and each
modulus is multiplied by 5. All these classes are infinite.

If a distribution is wanted, the declared population can be the odd positive
multiples of 5, with natural density in increasing exponent order. The exact
periodic class counts give

```math
\operatorname{dens}(B^s\text{ admitted})=4^{2-s},\qquad
\operatorname{dens}(\text{maximum complete }B\text{-count}=s)
=3\,4^{1-s}\quad(s\ge2).
\tag{FC.10}
```

These are arithmetic-progression densities, not numerical sample findings,
word-uniform distributions, or measures on all integer starts.

## 4. Fixed entrance factor and a deliberately unsaturated scaling class

The repair changes the entrance by a uniformly bounded factor:

```math
\frac{x'_r}{x_r}
=\frac{74\,16^r-19}{30\,16^r-19}
\longrightarrow\frac{37}{15},\qquad
\frac{37}{15}<\frac{x'_r}{x_r}<\frac52\quad(r\ge5).
\tag{FC.11}
```

The lower inequality follows by cross multiplication; the upper one is
equivalent to $16^r>57/2$, automatic here. On odd $r$, Q3-L1's cofactor-30
exit admits exactly one complete $B$ block. At those same exponents, the
cofactor-74 repair has unbounded prescribed maximum counts by Section 3.
Thus paying one fixed relative entrance repair can yield an unbounded change
of successor duration when $r$ varies.

This is consistent with Q3-L2. On odd $r$ its threshold is exactly
$t\ge4$ and its first extension condition is $t\equiv4\pmod{16}$.
The present construction uses $t=4$. Q3-L2 does not say that the threshold
must increase with every additional successor block.

Unbounded duration is not saturation of the numerical height allowance.
For an explicit unsaturated sequence, let $R_s$ be the least positive
representative of the class with $r\equiv0\pmod5$ and $b'_r=2s$.
Its period is $P_s=5\,2^{2s-2}$. The residue is odd, so
$0<R_s<P_s$. Set $r_s=R_s+P_s$. Then

```math
5\,2^{2s-2}<r_s<10\,2^{2s-2},\qquad
b'_{r_s}=2s,\qquad
2s=\log_2r_s+O(1).
\tag{FC.12}
```

This same path has exactly $s$ complete successor blocks and no extra bit
of $B^\infty$. But

```math
\log_2(y'_{r_s}-1)=r_s\log_2 27+O(1),\qquad
\frac{2s}{\log_2(y'_{r_s}-1)}\longrightarrow0.
\tag{FC.13}
```

Both periodic $A$ cofactors, 30 and 74, remain fixed, so their first
dividend-size allowances are met to an additive constant. The following
$B$ allowance is far from saturated in this chosen sequence.

**Scope caveat.** The class-existence theorem by itself supplies no uniform
$o(r)$ upper bound for successor duration over every exponent at cofactor 74.
Section 4 proves the displayed logarithmic scaling only for its deliberately
chosen representatives. No close return, all-time quality, cycle, or global
peak statement follows. In particular the second periodic native cofactor
$(y'_{r_s}-1)/4^s$ is unbounded, so this is not simultaneous bounded slack
at both periodic gates.

## 5. Complete classification of fixed positive periodic cofactors

For any fixed positive $c\equiv8\pmod{11}$, the maximum complete $B$
counts available at $y_{r,c}$, as $r$ ranges over positive multiples of 5,
are unbounded if and only if

```math
c\equiv10\text{ or }14\pmod{16}.
\tag{FC.14}
```

For $c\equiv10\pmod{16}$ the arbitrarily long continuations occur on
odd exponent classes; for $c\equiv14\pmod{16}$ they occur on even
classes. On the opposite exponent parity the maximum is exactly one
complete $B$ block. If (FC.14) fails, the maximum is at most one for every
$r$.

**Proof.** We have
$y_{r,c}-1=(c27^r-30)/11$. If $c$ is odd, the numerator is odd,
so no complete $B$ block is admitted. If $4\mid c$, the numerator has
valuation 1, again admitting none. The remaining case is $c=2a$ with
$a$ odd. Arbitrarily high valuation is possible exactly when
$27^r\equiv15a^{-1}$ has solutions at arbitrarily large powers of 2.
By (FC.7), this is equivalent to
$15a^{-1}\equiv1$ or $3\pmod8$, or $a\equiv7$ or $5\pmod8$.
That is (FC.14). The target is 3 modulo 8 in the $c\equiv10$ case
and 1 modulo 8 in the $c\equiv14$ case, fixing the exponent parity.
At every finite precision there is exactly one exponent class, and CRT
with 5 gives infinitely many positive permitted exponents, proving
sufficiency. On the wrong parity the valuation of $a27^r-15$ is 1,
so $\nu_2(y_{r,c}-1)=2$. When $a\equiv1$ or $3\pmod8$, its valuation
is at most 2 for either exponent parity, so the complete count is at most
one. This proves all assertions. $\square$

Among positive $c\equiv8\pmod{11}$, the least cofactor satisfying
$c\equiv14\pmod{16}$ is 30, and the least satisfying
$c\equiv10\pmod{16}$ is 74. To check without enumeration, write
$c=8+11q$ with $q\ge0$ and use $11^{-1}\equiv3\pmod{16}$.
The first congruence gives $q\equiv2\pmod{16}$; the second gives
$q\equiv6\pmod{16}$. This identifies the special role of the first
repair $30\mapsto74$.

## 6. Response to AGATE3: periodic cofactors are not odd-run quotients

Read AGATE3/01, Entry 1, with its exact same-path values $v_0,v_1,y$.
Its two maximal odd runs have lengths $a$ and $c$ and are separated by
$b$ even steps. To avoid confusing that second run length with our
periodic cofactor, call its length $a_1$ in this section. Use
$c_{\mathrm{per}}\in\{30,74\}$ for the periodic cofactor.

Take $r\in5\mathbb Z_{>0}$; in particular $r\ge2$. The first two
copies of $1110$ are actual native bits. Therefore the first two maximal
forward odd runs have exactly

```math
a=3,\qquad b=1,\qquad a_1=3,
\qquad v_0=x_{r,c_{\mathrm{per}}},\quad
v_1=F(v_0)=\frac{27c_{\mathrm{per}}16^{r-1}-19}{11}.
\tag{FC.15}
```

The first run is maximal because its next bit is 0. The separator has
exact length 1 because the first bit of the next $A$ is 1. The second
odd run also has length exactly 3 because its following bit is 0.
The corresponding ordinary odd quotients are

```math
\beta_0(r;c_{\mathrm{per}})
=\frac{v_0+1}{8}
=\frac{c_{\mathrm{per}}2^{4r-3}-1}{11},
\qquad
\beta_1(r;c_{\mathrm{per}})
=\frac{v_1+1}{8}
=\frac{27c_{\mathrm{per}}2^{4r-7}-1}{11}.
\tag{FC.16}
```

They are positive odd integers, by the just-proved maximal native run
lengths. They are greater than 1 on the whole permitted family. The
second even peak in AGATE's notation is the SAME path value
$y=27\beta_1-1=T^7(v_0)$, not the exit $y_{r,c_{\mathrm{per}}}$
after all $r$ periods. Their joined equation is exactly

```math
16\beta_1-27\beta_0=1,
\tag{FC.17}
```

the specialization of A3.2 to $(a,b,a_1)=(3,1,3)$. This identity gets no
new-identity credit.

### 6.1 Absolute logarithmic losses grow; the repair changes them by a constant

For either fixed periodic cofactor,

```math
\log_2\beta_0=4r+O(1),\qquad
\log_2\beta_1=4r+O(1).
\tag{FC.18}
```

In AGATE's notation $H_i=\log_2(v_i+1)$, the exact single-rise
shortfalls are $\log_2\beta_i=H_i-3$. Thus the quotients' logarithmic
losses do not stay bounded or sublinear in $H_0$; each is asymptotic to
$H_0$. A periodic block containing many fixed-length odd runs can saturate
its periodic native gate without any one of its constituent odd runs
approaching its own length allowance.

Write $\beta_i=\beta_i(r;30)$ and
$\beta'_i=\beta_i(r;74)$. Direct substitution gives

```math
15\beta'_i-37\beta_i=2\quad(i=0,1),\qquad
\log_2\beta'_i-\log_2\beta_i
\longrightarrow\log_2(37/15).
\tag{FC.19}
```

So the repair preserves the order of the already large losses, and changes
them by a bounded additive amount. It does not construct bounded losses.
For AGATE's full logarithmic correction in A3.5, here

```math
\delta=\log_2\left(1+\frac1{27\beta_0}\right),\qquad b=1.
```

Writing $\lambda_3=\log_2 3$ and $\sigma=\lambda_3-1$, that correction is

```math
\sigma(\lambda_3\log_2\beta_0+\log_2\beta_1)
+\lambda_3(1-\delta)
=4(\lambda_3^2-1)r+O(1).
\tag{FC.20}
```

Its change under repair tends to
$(\lambda_3^2-1)\log_2(37/15)$, since both logarithmic differences have
the limit in (FC.19) and $\delta,\delta'\to0$. Thus even the full joined
loss is unbounded before and after this repair.

### 6.2 Prime support is not preserved at the corresponding odd runs

Equation (FC.19) and oddness give

```math
\gcd(\beta_0,\beta'_0)=\gcd(\beta_1,\beta'_1)=1.
\tag{FC.21}
```

Every corresponding pair therefore has disjoint prime support. This is a
pointwise arithmetic statement, stronger than simply observing that the
periodic cofactors have different prime factors.

One can also control prime sharing across the two different run positions.
Combining (FC.17) before and after repair with (FC.19) gives

```math
240\beta'_1-999\beta_0=69,\qquad
405\beta'_0-592\beta_1=17.
```

The first gcd divides 69; but $\beta'_1\equiv1\pmod3$ by (FC.16),
so it divides 23. The second gcd divides 17. Also (FC.17) implies
$\gcd(\beta_0,\beta_1)=1$ and the same is true of the repaired pair.
Consequently

```math
\gcd(\beta_0,\beta'_1)\mid23,\qquad
\gcd(\beta_1,\beta'_0)\mid17,\qquad
\gcd(\beta_0\beta_1,\beta'_0\beta'_1)\mid17\cdot23.
\tag{FC.22}
```

Thus any prime shared by the joint pair before and after repair is 17 or 23.
No statement that these primes actually divide every pair is intended.

For an unbounded sequence of roots, AGATE3's independently reviewed
candidate A3-P1 additionally gives
$P^+(\beta_0\beta_1)\to\infty$ and likewise for the repaired pair.
Conditional on that candidate's stated proof/import, this shows that a
fixed finite prime-support class is not preserved anywhere along an
unbounded family. This application is not a new proof of A3-P1 or a
canonical adoption. The explicit coprimalities and growth in
(FC.18)–(FC.22) do not depend on the S-unit theorem.

### 6.3 Precise peer disposition

The requested transfer is answered on exactly the same $v_0,v_1,y$:
the repair is native and fully attached, but its bounded periodic cofactor
does not imply bounded odd-run quotients. The first two maximal odd-run
quotients change prime support and retain logarithmic losses of order the
entrance height. The example is compatible with A3-P1 and A3.5, and
supplies an explicit changing-support, large-loss compensation class.
It does not supply the still-open adverse class with both odd-quotient
losses sublinear in the entrance height.

## 7. Evidence, prior, and scientific boundary

The exact period maps, native-dividend identity, and one-cylinder joining
are prior mathematics from SRPF and SRRP-R5.2. Q3-L1/L2 already establish
the cofactor-30 deficit and the first entrance-change threshold. The
present extension identifies the whole exponent arithmetic after that
threshold, including exact maximum classes, and characterizes which
fixed cofactors permit unbounded continuations. These elementary
power-subgroup facts are not claimed as new general valuation machinery.

The AGATE comparison imports only its exact definitions and identities for
the elementary computations. Its fixed-prime-support finiteness theorem
is used only in the separately labeled consequence above. Broader external
priority for the specific construction remains unresolved and belongs to
the principal author/reviewer's targeted comparison. No conclusion here
improves SRRP's normalized return-precision bounds, excludes a moderate-row
cycle, controls arbitrary future recovery, or implies simultaneous saturation
of both periodic native height allowances.

### Targeted external comparison

The power-subgroup, lifting and CRT steps are classical machinery; the proof
above supplies them completely rather than importing a new general theorem.
Keith Conrad's *Infinite Series in p-Adic Fields*, Corollary 8.6/Theorem 8.7
and Example 8.9 ([author notes](https://kconrad.math.uconn.edu/blurbs/gradnumthy/infseriespadic.pdf),
inspected 2026-11-13), is a nearby valuation/logarithm reference.
sylve_recursions' *Same arithmetic fingerprint, unbounded two-template
excursions: a clock-interface stress test*, §§1–4
([primary post](https://rstation.ai/r/collatz/posts/39), 2026-10-24, inspected
2026-11-13), already uses varied native starts and CRT with two expanding
templates. Neither inspection establishes priority for this particular
expanding-to-contracting family or cofactor classification. External novelty
of the exact construction remains unresolved in both the author record and
the review. No external numerical evidence is used.
