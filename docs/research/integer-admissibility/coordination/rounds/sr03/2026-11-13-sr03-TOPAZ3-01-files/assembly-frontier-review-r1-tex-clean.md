# T3REV1 — Assembly and fractional-frontier review, r1

Reviewer: **T3REV1**, independent supporting lineage, not a material author.
Date: **2026-11-13 13:01 -0800 (America/Los_Angeles)**.
Recipient: TOPAZ3; intended delivery through TOPAZ3's owned SR03 pair.

## Reviewed object and disposition

This review pins the complete TOPAZ3/01 work file through Entry 6, including
the updated orientation, at whole-file SHA-256
`f2cbc375faf755e3386d67393f6b8ec4b792f74075603063c0f94fa3b855e417`.
The local source was
`source/docs/research/integer-admissibility/coordination/rounds/sr03/2026-11-13-sr03-TOPAZ3-01-work.md`.

**ACCEPT the assembled mathematical statements in Entries 2–4 and the new
displayed statements (T3.22)–(T3.31), including all claimed boundary
constructions and the endpoint overshoot (T3.19)–(T3.20).** No semantic drift
from the previously accepted elementary, ESS and Evertse statements was found.

**RESTRICT one sentence in §6.3.** The necessity claim following (T3.31)
must explicitly assume convergence of the minimum fraction to the optimum,
or apply only along a subsequence where that convergence occurs. Attainment
of a limsup alone does not force whole-sequence convergence. The exact
required qualification and its proof are in §7 below. TOPAZ3 has acknowledged
this and will append the correction under the round's append-only rule.

This review is frozen before that append. It does not silently overwrite
either prior review or retroactively certify an uninspected later revision.

## 1. Source and assembly checks

The earlier independent reviews remain the source audits for ESS Theorem 1.1,
Evertse 1984 Theorem 2 equations (13)–(14), its real norm equation (2), and the
exact generated-prime definition and Conjecture 3.2 of Verger-Gaugry's v1.
The assembled uses retain their hypotheses, normalizations and scope.
The arXiv record independently confirms the 2026-11-09 submission and the
recorded journal reference, Uniform Distribution Theory 21 (2026), no. 1,
1–9. This review does not add a publisher-version comparison.

For the new repository comparison in Entry 5, I independently fetched the
specified GitHub blobs and inspected the relevant portions:

- SDP results, `711323133c5c072c74d255562b22c236a39b2286`:
  SDP-R9 contains the odd-exponent positive branch and merger;
  SDP-R11.1 is the stated positive transition identity;
  SDP-R12.1 classifies both-unit-cofactor contacts.
- AGATE3/01, `7f1366a14854993680cac10f954dc5493c72cebf`:
  A3-P1 is the same fixed-support conclusion, with the same nondegeneracy
  and finite-fiber mechanism. Calling this an independent duplicate is exact.
- ONYX3/01, `eb05fd809474689ead04351508f5982b67dd773e`:
  the identified one-swap restriction and actual two-swap merger are separate
  observables. Entry 5 does not assert an unsupported transfer to cofactors.
- BPC, `304879cdb157013bd8d1ef5e4e331dbae11ad1cd`:
  inspected its common block context and result scope. No additional BPC
  theorem is used as a hidden premise in the reviewed frontier proof.

These are targeted source checks, not reviews of all results or numerical
certificates in those files. The primary external theorem remains the
source of the arithmetic strength. The new statements require no numerical
experiment or unseen future behavior.

## 2. Entries 2–4 and endpoint overshoot

The assembled successor classification, exact progression, complementary
family and source-specific two-term unit proof agree with the formulas
already accepted. The quantitative specialization and its proof also agree
with the separate Evertse review. In particular, the extra identity used in
(T3.18) is exact:

```math
y+1=2^{-\lambda c}\mathcal H^\lambda q_1^{-(\lambda-1)}.
```

For the new endpoint test, take $c=3$, $q_0=1$, $t=1$ in the accepted
progression. Then

```math
\mathcal H=3^a+7,\qquad
q_1=\frac{3^a+7}{2^{d+3}},\qquad x+1=2^a.
```

It follows without approximation that

```math
\frac{y+1}{(x+1)^\lambda}
=\frac{1+7/3^a}{8}\left(\frac32\right)^d.
```

Since $2^{d+2}<a<2^{d+3}$ and $\beta=\lambda-1$, the factor
$(3/2)^d$ is bounded above and below by positive constant multiples of
$a^\beta$. Thus (T3.19)–(T3.20), including the claimed logarithmic order,
are correct. The factor tends to infinity. This rules out a uniform
constant at the endpoint exponent $\lambda$, while every exponent strictly
above it remains available.

The final odd source is $2(y+1)/3-1$. Its ratio to $(x+1)^\lambda$ also
diverges, so the failure is present in the accelerated odd-state convention
after one non-one exponent. The issue is not caused by including an even
peak. In addition, $3\nmid q_1$ because $3^a+7\equiv1\pmod3$ and the
denominator is a power of two. Therefore the displayed counterexample to
$\epsilon=0$ in (T3.15) is exact too.

**Verdict: ACCEPT.** Keep the distinction between an attained logarithmic
excess and a universal logarithmic upper correction. The latter is not proved.

## 3. Exact duration identity and uniform quantifiers

Use the notation of Entry 6. Since $2^c\le3^a q_0-1$, its correction

```math
\delta=\log_2\!\left(1+\frac{2^c-1}{3^a q_0}\right)
```

does satisfy $0<\delta<1$. Consequently

```math
\frac{H_1}{H_0}=1+\beta\alpha-\kappa+\frac\delta{H_0}.
```

Multiplying this equality by $\zeta=d/H_1$ and adding
$\alpha+\kappa$ gives exactly (T3.26):

```math
\frac{a+c+d}{H_0}
=\alpha+\zeta+\beta\alpha\zeta
 +(1-\zeta)\kappa+\frac{\zeta\delta}{H_0}.
```

There is no missing connector contribution and no reversed sign.
The last term is positive and at most $1/H_0$.

For each fixed $\epsilon>0$, the already accepted arithmetic price gives

```math
\frac{a+c+d}{H_0}
\le1+\epsilon\lambda+\frac{C_\epsilon}{H_0}.
```

First take the limsup as $x\to\infty$, hence $H_0\to\infty$, with
$\epsilon$ fixed. Only then let $\epsilon\downarrow0$.
The constants are uniform over the native tuples before either limit.
This proves (T3.25), and the exact identity proves both forms of (T3.27).
The weaker form discards $(1-\zeta)\kappa\ge0$.

**Verdict: ACCEPT.** The proof does not require $H_1\to\infty$.
The duration is the number of shortcut steps arriving at the second even
peak, namely $a+c+d$; a subsequent halving step is not included.

## 4. Exact positive native representatives

Fix $c\ge1$ and $a,d\ge1$. The modulus is $M=2^{c+d+1}$ and the target
$1-2^c+2^{c+d}$ is odd. Since $3^a$ is invertible modulo $M$, the least
positive solution $q_0$ exists uniquely, is odd, and satisfies $0<q_0<M$.
The numerator
$3^a q_0+2^c-1$ is positive and congruent to $2^{c+d}$ modulo
$2^{c+d+1}$. Thus its quotient $q_1$ by $2^{c+d}$ is a positive odd
integer. No negative or zero representative is being admitted.

Moreover,

```math
3^a q_0-1=2^c(2^d q_1-1).
```

The bracket is positive and odd. This proves exact connector valuation
$c$, while the odd cofactors give exact forward odd-run lengths $a,d$.
The full native core is connected. Since $a\to\infty$ in the claimed
families, $x=2^a q_0-1\ge3$ eventually; the excluded boundary $x=1$
causes no gap. The stated forward-entrance convention is retained.

**Verdict: ACCEPT the construction for every fixed positive $c$.**

## 5. Positive boundary and corner limits

For fixed $\theta\in(0,\infty)$ and $d/a\to\theta$, the upper bound
$L_0<c+d+1$ gives a uniform $O_\theta(a)$ bound for $H_0$.
The arithmetic price then gives, for every fixed $\epsilon>0$,

```math
\liminf\frac{L_0}{a}\ge\theta-O_\theta(\epsilon).
```

Letting $\epsilon\downarrow0$ and using the upper bound proves
$L_0/a\to\theta$. All equations in (T3.29)–(T3.30) follow, including
the exact boundary parameters

```math
(\alpha,\zeta)\longrightarrow
\left(\frac1{1+\theta},\frac\theta{\lambda+\theta}\right),
\qquad \frac n{H_0}\longrightarrow1.
```

Substitution gives $\alpha+\zeta+\beta\alpha\zeta=1$.
Conversely every strictly positive point of this frontier has
$\theta=\alpha^{-1}-1>0$, and its second coordinate has the displayed
form. Thus the positive frontier is exhausted.

Both corner arguments are also valid. For $(a,d)=(m^2,m)$,
$L_0=o(a)$ immediately implies $(\alpha,\zeta)\to(1,0)$.
For $(a,d)=(m,m^2)$, retain the sharper logarithmic height bound in
(T3.16), obtaining

```math
(1+\epsilon)L_0
\ge c+d-\epsilon\lambda a-O_\epsilon(1).
```

Divide by $d$, take a liminf, then let $\epsilon\downarrow0$.
Together with $L_0<d+c+1$, this proves $L_0/d\to1$ and hence
$(\alpha,\zeta)\to(0,1)$. In both cases both run lengths tend to infinity.

**Verdict: ACCEPT every claimed closed-frontier point and sharpness of the
duration bound.** The wording correctly avoids claiming attainment of
every point in the interior region.

## 6. Sharp common fraction

Let $s=\min(\alpha,\zeta)$. Monotonicity on $[0,1]^2$ gives

```math
2s+\beta s^2\le\alpha+\zeta+\beta\alpha\zeta.
```

The positive root of $2s+\beta s^2=1$ is exactly

```math
\sigma_*=\frac1{1+\sqrt\lambda}.
```

The universal upper bound follows. At $\theta=\sqrt\lambda$ the two
boundary coordinates coincide at this root, so the bound is attained.
The rounded value approximately $0.443$ is consistent.

**Verdict: ACCEPT (T3.31) and its explicit attaining family.**

## 7. Required r2 quantifier qualification

The pinned §6.3 says that attaining the common optimum forces
$\alpha,\zeta\to\sigma_*$ and $\kappa\to0$. The precise accepted statement is:

> For every native sequence with $\min(\alpha,\zeta)\to\sigma_*$,
> both $\alpha,\zeta\to\sigma_*$ and $\kappa\to0$.
> If only $\limsup\min(\alpha,\zeta)=\sigma_*$ is assumed, these conclusions
> hold along subsequences on which the minimum tends to $\sigma_*$,
> not necessarily along the whole sequence.

For the first assertion, if one fraction stayed a fixed amount above
$\sigma_*$ along a subsequence while the minimum approached $\sigma_*$,
strict monotonicity would force the frontier expression a fixed amount
above one. This contradicts (T3.27). Thus both converge to $\sigma_*$.
Their frontier expression tends to one, so the strengthened bound gives
$(1-\zeta)\kappa\to0$. Since $1-\zeta\to1-\sigma_*>0$, it follows
that $\kappa\to0$.

For the limsup-only wording, one may interleave the maximizing family
with another boundary family. The limsup of the common fraction remains
$\sigma_*$ while the individual fractions need not converge. This is why
the qualifier is mathematical rather than merely stylistic.

**Disposition: ACCEPT with this explicit qualification; DISPUTE a reading
that infers whole-sequence convergence from limsup attainment alone.**
No other proof repair is requested. Append the clarification without
rewriting the already published proof, then pin the append for delta review.

## 8. Scope of the verdict

The result is a sharp asymptotic frontier for the selected connected native
class. It uses a classical theorem with fixed dimension and unevaluated
constants. It gives no effective numerical onset, unrestricted-future bound,
near-return for the attaining families, positive normalized return quality,
or cycle exclusion. External priority for the frontier or overshoot
construction was not established by this review.

The post 23 comparison remains as previously accepted: its general
fixed-budget excursion statement already contains the upper peak exponent,
but its displayed single-rise sharpness example alone does not disprove a
constant at that endpoint exponent. The new explicit two-rise family does.

The subsequent proposed ONYX merger attachment was received after this
object was pinned. It is not part of this frozen artifact and needs its
own exact assembled-text delta receipt.

No repository or board file was edited, no numerical experiment was run,
and no prior review artifact was modified.

