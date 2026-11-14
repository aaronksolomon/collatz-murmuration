# T3REV1 — Independent review of TOPAZ3/02 Entry 5

Reviewer: **T3REV1**, continuing independent nonauthor lineage.
Date: **2026-11-13 16:20 -0800 (America/Los_Angeles)**.
Scope: exact Entry 5, candidate T3-O, equations (T3.83)–(T3.93),
including the adjacent merger attachment.
TOPAZ3 and T3JNT1 are the authors; this reviewer supplied no construction.

## Pin and disposition

Reviewed whole work-file SHA-256:

```text
8663a0528bcfc41d249aac84f00bac4504ed837c9784efdcd62a340d8bb6d2d0
```

Publication identifiers supplied by TOPAZ3:

```text
Git blob: fcbb59cbe6934c1c6c14d42e097e5c5b65f2e7ff
Commit:   3d3887e28f2ac5125770af7e5039a490446c56ac
```

**ACCEPT Entry 5 as written.** The exact critical-profile classification,
the native attaining construction including the zero profile, the
absolute count detuning, the depth sharpness statement, and the paired
merger attachment are correct. No mathematical proof repair is requested.

This verdict is separate from the earlier physical-profile and
growing-count receipts. It confers no acceptance on the prospective
joint fraction/endpoint projection in Entry 6.

The adopted sources inspected for this delta are:

- SRRP common context, R1, R2 and their proofs, blob
  f36eecf763d32991081097ee330fc9e7aaafc5e5;
- SRRF-R2 and its proof, blob
  b2dfe0d01fd3df2d88eab2e6fbd484ee8fc0a722;
- the inherited native-cylinder interface /01 (T3.52), at frozen blob
  7ffaa28c6a1efb75acb968b04e9813517868f557, with its existing review;
- the previously reviewed /02 physical-profile law and lift mechanism.

The imported logarithmic-separation result inside SRRP is reused as
an adopted premise; it is not newly proved or independently recertified
by this receipt.

## 1. Necessity of the critical slice and absolute count detuning

The run count is fixed, the physical-coordinate limits exist, the
initial source is odd and grows, and the selected endpoint is the
last even peak. Relative return implies

```math
\log_2(y+1)-\log_2(x+1)\longrightarrow0.
```

The leading height identity gives $V=\beta U$, while the fixed-run
duration theorem gives $U+V\le1$. Thus (T3.83) is necessary.

The stronger minimum-height conclusion uses SRRP-R2.1 on this same
actual path. Its logarithm is exactly

```math
\log_2(z_{\min}+1)
\ge\eta H+\lambda^{-1}\log_2(y+1)-\eta N.
```

Since $N/H\le1+o(1)$ and the endpoint logarithm is $H+o(1)$,
the right side is at least $(1/\lambda-o(1))H$. In particular,
the minimum includes all actual states and tends to infinity at
a polynomial scale in the initial source.

Here $B\le N=O(H)$. Therefore the positive correction in the exact
product identity is bounded by a quantity tending to zero:

```math
0<\mathcal C<\frac{B}{3z_{\min}}\longrightarrow0.
```

Together with $\ln(y/x)\to0$, this proves the absolute, rather than
merely normalized, condition $N-\lambda B\to0$. If $B$ stayed bounded
on a subsequence, this condition would also bound $N$, leaving only
finitely many nonzero integer linear forms. Irrationality excludes
zero among them, a contradiction. Thus $B\to\infty$.

The exclusion of $r=1$ is correct: without intervening halvings,
even a single odd step has endpoint/source ratio greater than
$3/2$, and additional odd steps cannot make a relative return.
A zero normalized duration profile would not repair that fact.

## 2. Approximation pairs and exact reservoir totals

The pigeonhole proof supplies infinitely many pairs with unbounded
positive $b_k$ and $|n_k-\lambda b_k|<1/b_k$. Passing to an unbounded
subsequence makes $n_k$ positive and $C_k=n_k-b_k$ positive,
with $C_k\sim\beta b_k$.

For $U>0$, the critical equality gives $V>0$, so both required
reservoir indices exist. Each nonreservoir length is at least
$s_k=\lfloor\sqrt{b_k}\rfloor$. The two reservoirs satisfy

```math
a_{i_*,k}=\frac{u_{i_*}}U\,b_k-O_r(\sqrt{b_k}),\qquad
c_{j_*,k}=\frac{v_{j_*}}V\,C_k-O_r(\sqrt{b_k}).
```

Their leading coefficients are positive. They are therefore positive
and grow linearly for all sufficiently large $k$. This remains true
when many target coordinates vanish or when there is only one
separator.

The reservoir subtraction gives the exact totals

```math
\sum_i a_{i,k}=b_k,\quad
\sum_j c_{j,k}=n_k-b_k,\quad N_k=n_k.
```

Thus rounding introduces no error into the approximating count pair.
The displayed coordinate ratios follow because all reservoir and
nonreservoir errors are sublinear in $b_k$.

## 3. Native lifts and every profile corner

For each prescribed set of lengths, the full-word congruence includes
the terminal even source. Its odd residue modulo
$Q_k=2^{N_k-a_{0,k}+1}$ supplies all intermediate integral, positive,
odd cofactors and the exact maximal runs. A positive representative
obtained by adding any integer multiple of $Q_k$ retains these facts.

For $S=\lambda U=1$, the one-lift choice gives
$N_k+1<H_k<N_k+2$, hence $H_k/b_k\to\lambda=1/U$.

For $0<S<1$,

```math
m_k-N_k
=b_k(1/U-\lambda)+O(1)\longrightarrow\infty.
```

Consequently the proposed power-of-two lift index is eventually an
integer. The residue is smaller than $Q_k$, so its relative contribution
to the padded cofactor is smaller than $2^{N_k-m_k}$ and tends to zero.
This gives $H_k=m_k+1+o(1)$ and again $H_k/b_k\to1/U$.

Combined with the exact reservoir ratios, these size estimates
recover every prescribed $u_i,v_j$.

For $U=0$, nonnegativity and the critical equality force every profile
coordinate to be zero. Even allocation of the exact odd and even totals
makes all lengths grow. The lift exponent $b_k^2-N_k$ tends to infinity,
and the same residue estimate gives $H_k=b_k^2+1+o(1)$.
All normalized lengths then vanish. The approximating multiplier is
retained; relative return is not being inferred solely from a zero
leading profile.

No least-representative property is used or asserted.

## 4. Direct actual minimum-height control

At each odd shortcut step the shifted state multiplies by $3/2$.
At an even step it decreases by a factor no smaller than $1/2$.
Every partial word uses at most $C_k$ even steps. Therefore, for every
actual intermediate time,

```math
T^t(x_k)+1\ge2^{-C_k}(x_k+1).
```

This proves (T3.88) for the actual minimum. For a positive target,
$C_k/H_k\to V=\beta U\le\beta/\lambda$; for the zero target the ratio
tends to zero. Hence

```math
H_k-C_k\ge(1/\lambda-o(1))H_k.
```

It follows that all actual states, not only the selected odd entrances,
grow. This also makes the product correction exponentially small in
$H_k$, with its polynomial factor $B_k=b_k$ harmless because
$H_k\ge N_k+1$ and $N_k\asymp b_k$.
For the zero profile, $H_k$ is larger still; no assertion
$H_k\asymp b_k$ is needed.

## 5. Relative return and the direction of the precision comparison

The exact product formula and the count approximation give

```math
\ln(y_k/x_k)=O(1/b_k).
```

Exponentiation yields $E_k/x_k=O(1/b_k)$. The source is odd and the
last peak is even, so $E_k>0$. Consequently

```math
\operatorname{Prec}(x_k;E_k)\ge\log_2b_k-O(1)\longrightarrow\infty.
```

No one-sided sign of the approximation error or of $y_k-x_k$ is needed.

The lift estimates give $N_k/\log_2x_k\le1+o(1)$. Since
$2<\lambda/\beta$, the adopted horizon
$L(x)=\lfloor2\log_2x\rfloor$ is valid and eventually contains the
selected time. The direction is exactly

```math
E_{N_k}(x_k)\ge E_{L(x_k)}(x_k)
\ge\frac{x_k}{4L(x_k)^\nu}>0.
```

Therefore the selected endpoint quality has the stated upper bound.
Relative return makes that quality positive eventually, so it tends
to zero by squeezing.

The argument uses neither a reversed minimum inequality nor a lower
bound on $E_*$. In fact $E_*\le E_L\le E_N$; the finite-horizon lower
bound cannot be transferred to the all-time minimum.

The comparison with SRRF-R2 is correctly limited. That adopted source
already supplies a special all-time relative-closeness family.
Entry 5 adds prescribed physical-profile attainment at a selected
finite endpoint, and does not identify an all-time closest endpoint.

## 6. Sharpness of the depth exponent

For the stated two-run profile,

```math
u_0=0,\quad u_1=1/\lambda,\quad v_0=\beta/\lambda,
```

the height recurrence gives
$H_1/H_0\to1-v_0=1/\lambda$.
The constructed actual middle entrance bounds the path minimum from
above, while the necessary depth inequality bounds it from below.
Thus

```math
\frac{\log_2(z_{\min}+1)}{H_0}\longrightarrow1/\lambda.
```

This proves the claimed sharpness on the declared class. It is a
sharpness example for the joined duration/depth consequence, not
an additional independent arithmetic charge.

## 7. Merger attachment: counts and congruence

Each prefix in (T3.92) has three shortcut steps, one odd source and
two even sources. The chosen tail totals are therefore exactly right:

```math
N^{\rm tail}=N-3,\qquad
B^{\rm tail}=B-1,\qquad
C^{\rm tail}=C-2.
```

They are positive and admit the same reservoir allocation for large
indices. Bounded changes do not alter any limiting physical coordinate
or the positive growth of the allocated lengths.

The tail cylinder modulus is a power of two, hence invertible modulo
three. Among three consecutive lift indices there is exactly one
giving $q_0\equiv0\pmod3$. The lift remains positive and in the same
odd cofactor residue class.

At the one-lift scale, adding at most two to the lift index changes
height by a bounded amount. At a padded scale the index tends to
infinity, so the logarithmic change tends to zero. These are exactly
the size controls required to retain the tail profile.

The resulting $w=2^{a_0}q_0-1$ is odd and congruent to two modulo
three. Thus $t=(w-2)/3$ is a positive odd integer for large indices.

## 8. Merger attachment: native paths and source normalization

Substitution verifies both paths without an affine-only inference:

```math
8t+4\ \mapsto\ 4t+2\ \mapsto\ 2t+1\ \mapsto\ 3t+2=w,
```

```math
8t+5\ \mapsto\ 4w\ \mapsto\ 2w\ \mapsto\ w.
```

All parity requirements hold. The two entrances are adjacent, and
appending the same tail gives the same selected even endpoint.

The tail multiplier is

```math
3^{B-1}2^{-(N-3)}
=\frac83\,3^B2^{-N}\longrightarrow\frac83.
```

Its high-state correction tends to zero, so the tail endpoint ratio
indeed tends to $8/3$. Meanwhile

```math
u=\frac{8w-4}{3},\qquad
u'=\frac{8w-1}{3},
```

and the corresponding prefix ratios tend to $3/8$.

Alternatively, using the full path's exact counts gives directly
the same near-critical detuning as before. All prefix states are
comparable to $w$, and the tail has the polynomial minimum bound,
so the full correction is negligible. This proves both estimates
in (T3.93) relative to their own original sources.

The shifted logarithmic heights of $u,u'$ and $w$ differ by $O(1)$.
Thus the tail profile survives source normalization. Also
$N/\log_2u$ and $N/\log_2u'$ are at most $1+o(1)$, which is sufficient
for the same horizon argument. They need not satisfy a stronger
finite-index inequality $N\le\log_2u$.

SRRP's common context permits even as well as odd initial integers.
It therefore excludes eventual exact return for the even source $u$,
where parity alone would not suffice. Parity already excludes equality
for odd $u'$. Both nonzero endpoint errors have positive bit precision
tending to infinity and normalized quality tending to zero.

## 9. Segmentation and final scope

The segmentation qualifications are correct:

- the $u'$ branch begins with one maximal odd step and exactly two
  halvings before the tail;
- the $u$ branch has exactly two initial halvings, followed by one odd
  step that joins the first odd run of the tail;
- every tail odd run and separator grows, while the extra odd run of
  length one on the $u'$ branch does not;
- all entrance values and all actual states still grow.

Accordingly the attachment is not a claim that the two complete words
have identical maximal-run decompositions, or that every full-path
odd run grows.

The construction supplies the sources together with their common tail.
It does not solve a prescribed-source attachment problem. It gives
weak relative return at the selected endpoint, and the adopted
short-horizon theorem excludes fixed positive power precision in
this regime. It does not specify the all-time closest point.

No repository, board, canonical source or owned work file was edited.
No numerical or formal run was performed. All acceptance in this receipt
is tied to the exact Entry 5 assembly pinned above.

