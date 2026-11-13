# Independent review: fixed-cofactor repair and unbounded B continuation

Reviewer: `/root/attachment_review`, nonauthor internal semantic reviewer for
QUARTZ3. Date: 2026-11-13 (America/Los_Angeles).
Status: **ACCEPT** the precisely scoped statements below. External novelty
remains unresolved. No research computation, numerical search, formal checking
or repository publication was performed.

## Object and source cutoff

This review initially addresses the exact fixed-cofactor-74 construction and
the general fixed-cofactor classification communicated by QUARTZ3 from
`placement_alternative`. The mathematical statements are reproduced below;
the verdict does not silently cover later stronger or altered statements.

The source mechanisms were already read for independent review 01:
SRRP-R5, source blob `f36eecf763d32991081097ee330fc9e7aaafc5e5`, and
SRPF common context/phase-specific native gates, source blob
`631f9368d5da69b907aea50a4e409333c7a69a0c`. The original cofactor-30
family and fixed-r repair corollary were independently accepted in that review.

## 1. Precise construction and verdicts

Use chronological words $A=1110$, $B=10$ for shortcut branches
$T_0(x)=x/2$, $T_1(x)=(3x+1)/2$. For $r\in5\mathbb Z_{>0}$, put

```math
x'_r=\frac{74\,16^r-19}{11},\qquad
y'_r=\frac{74\,27^r-19}{11},\qquad
b'_r=\nu_2(y'_r-1)
=1+\nu_2(37\,27^r-15).
```

| Claim | Disposition |
|---|---|
| Positive integer $x'_r$ admits native $A^r$ with exact exit $y'_r$ | **ACCEPT** |
| For integer $s\ge1$, $B^s$ is native from $y'_r$ iff $27^r\equiv15/37\pmod{2^{2s-1}}$ | **ACCEPT**; division means the inverse of the odd unit $37$ |
| For $s\ge2$, this is one odd class of $r$ modulo $M_s=2^{2s-3}$ | **ACCEPT** |
| The class has infinitely many positive multiples of $5$ | **ACCEPT**, by CRT |
| $b'_r=2s$ is one class modulo $2M_s$, and $b'_r=2s+1$ one class modulo $4M_s$ | **ACCEPT**, for $s\ge2$ |
| Exact maximal complete-$B$ count $s$ occupies three classes modulo $4M_s$; the fourth lift of the $B^s$ class admits $B^{s+1}$ | **ACCEPT**, for $s\ge2$ |
| The same fixed change of cofactor gives unbounded extensions of the original one-$B$ continuation, with $37/15<x'_r/x_r<5/2$ | **ACCEPT**, along the admitted odd-$r$ classes |
| These constructions disprove a general $o(r)$ bound on the next $B$ count | **NOT CLAIMED; would be unsupported** |
| No general $o(r)$ bound is established by this work | **ACCEPT as scope** |

Here $x_r=(30\,16^r-19)/11$ is the original cofactor-30 entrance.
All references to a count of $B$ blocks mean COMPLETE blocks; their bit
length is twice that count.

## 2. Native admission and absence of fixed-point exceptions

The affine maps are

```math
F(v)=T_A(v)=\frac{27v+19}{16},\qquad
G(v)=T_B(v)=\frac{3v+1}{4}.
```

For any cofactor $c>0$ with $c\equiv8\pmod{11}$, define

```math
x_{r,c}=\frac{c16^r-19}{11},\qquad
y_{r,c}=\frac{c27^r-19}{11}.
```

Since $16\equiv27\equiv5\pmod{11}$ and $5^5\equiv1$, both are
integers for $r\in5\mathbb Z_{>0}$. The least allowed positive $c$
is $8$, and $r\ge5$, so both are positive and $y_{r,c}>1$.
The identity

```math
F^r(v)+\frac{19}{11}
=\left(\frac{27}{16}\right)^r
\left(v+\frac{19}{11}\right)
```

gives $F^r(x_{r,c})=y_{r,c}$. Integral endpoint equality forces every
prescribed branch native by the uncancellable dyadic-denominator argument.

Also

```math
G^s(y)=1+\frac{3^s(y-1)}{4^s}.
```

Thus $B^s$ is native exactly when $4^s\mid y-1$. For this family,
$y_{r,c}-1=(c27^r-30)/11$ is positive and nonzero. In particular no
infinite continuation at $y=1$ is hidden in a finite valuation or a class
count. Even without the lower size estimate, $c27^r=30$ is impossible
for positive integer $c$ and $r\ge1$, since $27\nmid30$.

At $c=74$, division by the odd unit $11$ gives

```math
\nu_2(y'_r-1)=1+\nu_2(37\,27^r-15),
```

and for $s\ge1$ the exact $B^s$ condition is the stated congruence
modulo $2^{2s-1}$.

## 3. Power subgroup and exact lift counts

For $h\ge3$, the residue of $27$ has order exactly $2^{h-2}$ modulo
$2^h$. Indeed, for every integer $k\ge1$,

```math
\nu_2(27^{2^k}-1)=k+2,
```

by the elementary factorization already checked in review 01. Odd
exponents do not give $1\pmod8$. Consequently the order is precisely
$2^{h-2}$.

Every power of $27$ is congruent to $1$ or $3\pmod8$. There are exactly
$2^{h-2}$ units modulo $2^h$ in those two classes. Hence the generated
subgroup is EXACTLY

```math
\langle27\rangle\pmod{2^h}
=\{v\in(\mathbb Z/2^h\mathbb Z)^\times:
v\equiv1\text{ or }3\pmod8\}.
```

For $c=74$, the target satisfies $15/37\equiv3\pmod8$.
With $h=2s-1\ge3$, it is therefore attained at exactly one exponent
class modulo $2^{h-2}=M_s$, and that class is odd. Since $M_s$ is a
power of two, CRT with $r\equiv0\pmod5$ gives one class modulo
$5M_s$, containing infinitely many positive integers.

For the exact finite valuations, write
$V(r)=\nu_2(37\,27^r-15)$. Within the admitted class modulo $M_s$,
the change in the numerator when $r$ is increased by $M_s$ has exact
valuation

```math
\nu_2\bigl(37\,27^r(27^{M_s}-1)\bigr)=2s-1=h.
```

Thus its two lifts modulo $2M_s$ have respectively $V=h$ and
$V\ge h+1$. The first is exactly $b'_r=2s$. Increasing by $2M_s$
changes the numerator with exact valuation $h+1$, so the second class
has two lifts modulo $4M_s$: one with $V=h+1$, and one with
$V\ge h+2$. These are exactly $b'_r=2s+1$ and $b'_r\ge2s+2$.

Consequently the first exact-valuation class contributes two residues
modulo $4M_s$, the second contributes one, and the remaining residue
admits $B^{s+1}$. The three exact-count residues remain three distinct
infinite classes after imposing divisibility by $5$ via CRT. No
uniform distribution assumption is used.

For completeness, even $r$ gives $37\,27^r-15\equiv6\pmod8$,
so $b'_r=2$ and the maximal complete count is $1$. Odd $r$ gives
$b'_r\ge4$. This is consistent with the classes above and does not
leave a missing parity sector.

## 4. Fixed repair factor and meaning of the construction

At the SAME $r$,

```math
x'_r=x_r+4\,16^r,\qquad
y'_r=y_r+4\,27^r.
```

This is the fixed $t=4$ repair previously reviewed; it is the smallest
positive allowed repair to $B^2$ when $r$ is odd. Let $N=16^r$.
Then

```math
\frac{x'_r}{x_r}=\frac{74N-19}{30N-19},\qquad
\frac{x'_r}{x_r}-\frac{37}{15}
=\frac{418}{15(30N-19)}>0,
```

and

```math
\frac52-\frac{x'_r}{x_r}
=\frac{2N-57}{2(30N-19)}>0,
```

because $r\ge5$. This checks both strict inequalities.

For every $s\ge2$, choose an odd positive multiple of $5$ in one of the
three exact-count classes from §3. The original cofactor-30 path has
maximal complete $B$ count $1$, while the repaired cofactor-74 path has
count exactly $s$. Both retain the full same-$r$ native $A^r$ history
at their respective positive integer entrances, and the entrance ratio
stays below $5/2$.

This proves unbounded successor-block extension under a bounded entrance
factor in the declared changing-$r$ family. It does not bound the least
positive $r$ needed to attain a given $s$ sharply enough to compare $s$
with $r$ at linear scale. In particular it neither proves nor refutes
an $o(r)$ upper bound. The CRT modulus alone must not be turned into
an assertion that $s$ is comparable with $r$.

## 5. General fixed-cofactor classification

**Reviewed statement.** Fix a positive integer $c\equiv8\pmod{11}$.
The maximal complete $B$ counts after $A^r$ in the family of §2 are
unbounded as $r$ ranges over positive multiples of $5$ if and only if

```math
c\equiv10\text{ or }14\pmod{16}.
```

The unbounded branch uses odd $r$ for $c\equiv10$, and even $r$ for
$c\equiv14$. For every other allowed $c$, the complete count is at
most $1$ for every $r$. Within the allowed progression $c\equiv8\pmod{11}$,
the least positive cofactor with an unbounded odd branch is $74$, and
the least with an unbounded even branch is $30$.

**Disposition: ACCEPT.** The restriction $c\equiv8\pmod{11}$ and
$r\in5\mathbb Z_{>0}$ must accompany the minimality claims.

**Proof checked.** If $c$ is odd, then $c27^r-30$ is odd, so no complete
$B$ block is admitted. If $4\mid c$, that difference has valuation
exactly $1$, again giving no complete block. Thus unbounded counts require
$c=2d$ with $d$ odd. Then

```math
\nu_2(y_{r,c}-1)=1+\nu_2(d27^r-15).
```

For $B^2$ or longer, the target $15/d$ must belong to the subgroup
$\langle27\rangle\pmod8=\{1,3\}$. The inverse of an odd unit
modulo $8$ is itself, so $15/d\equiv7d\pmod8$. This belongs to
$\{1,3\}$ exactly when $d\equiv7$ or $5\pmod8$, respectively.
These are $c\equiv14$ and $10\pmod{16}$. The target is $1\pmod8$
in the former case, requiring even $r$, and $3\pmod8$ in the latter,
requiring odd $r$.

In those two cases the exact power subgroup description in §3 applies at
EVERY modulus $2^{2s-1}$, and CRT with $5$ gives positive exponents
admitting arbitrarily long $B^s$. Outside those cases, even $B^2$ is
impossible, so the complete count is uniformly at most $1$.

Finally write $c=8+11j$, $j\ge0$. Since $11^{-1}\equiv3\pmod{16}$,

```math
c\equiv10\pmod{16}\iff j\equiv6\pmod{16},\qquad
c\equiv14\pmod{16}\iff j\equiv2\pmod{16}.
```

The least possibilities are $8+11\cdot6=74$ and $8+11\cdot2=30$.
The excluded exponent $r=0$ would introduce the fixed point $y=1$ at
$c=30$; it is not part of this statement, and all admitted positive
exponents have finite valuations.

## 6. Prior comparison and final scope

The affine iteration and exact native-divisor mechanism are already present
in SRPF and SRRP; binary lifting, multiplicative orders and CRT are classical.
They receive no novelty credit. The exact fixed cofactor, attached-path
compensation, class counts and restricted classification are the candidate
payload under review.

For the external machinery, reuse the primary-source comparison inspected
on 2026-11-13: Keith Conrad, *Infinite Series in p-Adic Fields*,
[author's notes](https://kconrad.math.uconn.edu/blurbs/gradnumthy/infseriespadic.pdf),
Corollary 8.6 and Theorem 8.7, printed p. 28; Example 8.9, printed p. 29.
The elementary factorization here is complete and requires no analytic import.
The nearby construction in sylve_recursions, *Same arithmetic fingerprint,
unbounded two-template excursions: a clock-interface stress test*,
[rStation post 39](https://rstation.ai/r/collatz/posts/39), 2026-10-24,
§§1–4, supports comparison of the general cylinder-construction machinery,
not an external novelty verdict for this exact family or classification.

**Final disposition: ACCEPT** all displayed native, valuation, class-count,
bounded-ratio and fixed-cofactor classification statements in their stated
domains. No required mathematical correction was found. Preserve the
distinction between unbounded count and count relative to $r$, and between
a complete block count and bit length. No near-return theorem, all-time
precision claim, moderate-row exclusion or unrestricted repair law follows.
External priority remains unresolved; later strengthened statements need
delta review.

## 7. Written-draft and AGATE-comparison delta review

Date: 2026-11-13 (America/Los_Angeles). The author draft
`drafts/fixed-cofactor-repair.md` is now available and has been independently
read in full, including §6. Its reviewed SHA-256 is
`b9ffb91e8d4280aa18028f5275be1e9ae64d50896b792b013f9bf8a33c074eb7`.
This closes the earlier written-source-availability limitation for those bytes.

**Written §§1–5: ACCEPT.** The exact class statements match the communicated
object above. The additional full-$B^\infty$ bit count, arithmetic-progression
densities and deliberately unsaturated representative sequence also check:

- If $b(y)=2s$, after $s$ complete blocks the state is even and the next
  required odd bit fails. If $b(y)=2s+1$, that state is $3\pmod4$;
  one additional odd step is allowed and gives an odd state, where the
  next required even bit fails. Thus the maximal bit count is exactly $b(y)$.
- Relative to odd positive multiples of $5$, one odd class modulo $M_s$
  has density $2/M_s=4^{2-s}$, and three odd classes modulo $4M_s$ have
  density $3/(2M_s)=3\,4^{1-s}$. These are exact periodic densities in
  the declared exponent population, not sample estimates.
- With $P_s=5\,2^{2s-2}$ and the least positive odd representative
  $0<R_s<P_s$ of an exact-$b'=2s$ class, $r_s=R_s+P_s$ lies strictly
  between $P_s$ and $2P_s$. Hence $2s=\log_2r_s+O(1)$ and the
  displayed vanishing fraction of the seam height follows. This is a
  constructed sequence only; the author retains the uniform-bound caveat.

### 7.1 Same-path odd-run coordinates

The AGATE source read was `2026-11-13-sr03-AGATE3-01-work.md`, its original
Entries 1–4, with declared source cutoff
`9cea59d744319c72ce731c953c60282539d0d56b` and original fetched source blob
`7f1366a14854993680cac10f954dc5493c72cebf`. No later quantitative AGATE
law is applied. The definitions (A3.1), joined equation (A3.2), exact loss
identity (A3.5), and candidate A3-P1 are distinguished below.

For $c\in\{30,74\}$ and $r\in5\mathbb Z_{>0}$, the first two
copies of $A=1110$ certify maximal forward odd-run lengths $3$ and $3$
with an exact one-even-step separator. Their entrances are

```math
v_0=\frac{c16^r-19}{11},\qquad
v_1=\frac{27c16^{r-1}-19}{11}.
```

Consequently the corresponding AGATE odd quotients are exactly

```math
\beta_0(r;c)=\frac{c2^{4r-3}-1}{11},\qquad
\beta_1(r;c)=\frac{27c2^{4r-7}-1}{11}.
```

They are positive odd integers greater than one. They satisfy
$16\beta_1-27\beta_0=1$, and the second even peak is
$27\beta_1-1=T^7(v_0)$. It is not the full-$r$ exit $y_{r,c}$.
**ACCEPT** the exact attachment, indexing and identity comparison.

### 7.2 Logarithmic losses

For each fixed $c$, both $\log_2\beta_i=4r+O(1)$. Since
$H_i=\log_2(v_i+1)=3+\log_2\beta_i$, the single-rise losses are
unbounded and each is asymptotic to $H_0$. For before/after repair write
$\beta_i=\beta_i(r;30)$ and $\beta'_i=\beta_i(r;74)$. Directly,

```math
15\beta'_i-37\beta_i=2,\qquad
\log_2\beta'_i-\log_2\beta_i\longrightarrow\log_2(37/15).
```

For the old AGATE identity (A3.5), $a=3$, $b=1$, second run length $3$
and $\delta=\log_2(1+1/(27\beta_0))$. With
$\sigma=\lambda_3-1$, its loss is therefore

```math
\sigma(\lambda_3\log_2\beta_0+\log_2\beta_1)
+\lambda_3(1-\delta)
=4(\lambda_3^2-1)r+O(1).
```

Its change under repair tends to
$(\lambda_3^2-1)\log_2(37/15)$, because $\delta,\delta'\to0$.
**ACCEPT** all these exact/asymptotic comparisons. The bounded change of
already large losses must not be described as bounded absolute losses.

### 7.3 Prime-support comparison

The relation $15\beta'_i-37\beta_i=2$ and oddness show
$\gcd(\beta_i,\beta'_i)=1$. The joined equations additionally give

```math
240\beta'_1-999\beta_0=69,\qquad
405\beta'_0-592\beta_1=17.
```

Since $\beta'_1\equiv1\pmod3$, the first cross gcd divides $23$;
the second divides $17$. Each within-path pair is coprime by its joined
equation. Thus

```math
\gcd(\beta_0,\beta'_1)\mid23,\qquad
\gcd(\beta_1,\beta'_0)\mid17,\qquad
\gcd(\beta_0\beta_1,\beta'_0\beta'_1)\mid391.
```

**ACCEPT** these elementary statements; they do not depend on S-unit
finiteness. Corresponding same-index quotients have nonempty disjoint
prime supports because all quotients exceed one.

The separate assertion $P^+(\beta_0\beta_1)\to\infty$ along each
unbounded family is a correct application CONDITIONAL on AGATE's A3-P1
and its stated proof/import. This review does not reprove or canonically
adopt that external S-unit result. The author's conditional label is
retained. No new quantitative AGATE statement is used.

### 7.4 Delta verdict

**ACCEPT** the inspected fixed-cofactor draft at the SHA-256 above,
including its explicit §6 response to the original AGATE comparison.
The construction supplies changing support and large odd-run losses,
not bounded or sublinear absolute losses. External novelty remains
unresolved. This written-source receipt supersedes only the earlier
availability limitation; all earlier scope restrictions remain in force.
