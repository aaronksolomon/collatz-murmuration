# Independent review: attached A-to-B continuation and lawful repair

Reviewer: `/root/attachment_review`, a nonauthor internal reviewer for QUARTZ3.
Date: 2026-11-13 (America/Los_Angeles).
Status: independent semantic review of the exact statements below; no canonical
adoption or claim of external priority. No mathematical computation, formal
checking, repository publication, or round identity claim was performed.

## Source and object pins

The reviewed object is the explicit candidate communicated by QUARTZ3 in this
invocation, stated in full below. The additional fixed-r repair corollary was
received and reviewed separately on the same date. It was not developed by
this reviewer.

Read source statements and proofs from the connected source snapshot:

- SR03 operating contract, `docs/research/integer-admissibility/coordination/rounds/sr03/AGENTS.md`,
  source blob `1ee141cb5cd0d6e185223399d87386331dded412`.
- SR03 direction, `docs/research/integer-admissibility/coordination/rounds/sr03/sr03-direct.md`,
  source blob `1235d8bc4a4c256dc284a7aa883513f293f7dbc9`.
- SRRP-R5, including its guards and proof,
  `docs/research/integer-admissibility/direct-exclusion/actual-orbit-packing/results/SR02-return-precision-results.md`,
  source blob `f36eecf763d32991081097ee330fc9e7aaafc5e5`.
- SRPF common context and SRPF-R1 forward native gates,
  `docs/research/integer-admissibility/direct-exclusion/actual-orbit-packing/results/SR02-periodic-repair-results.md`,
  source blob `631f9368d5da69b907aea50a4e409333c7a69a0c`.

The blob identifiers are those of the fetched authoritative sources, not a
claim that the internal working copies constitute separate canonical objects.

## 1. Reviewed family and dispositions

Let $T_0(x)=x/2$, $T_1(x)=(3x+1)/2$, with chronological words
$A=1110$, $B=10$. For $r\in5\mathbb Z_{>0}$, define

```math
x_r=\frac{30\,16^r-19}{11},\qquad
y_r=\frac{30\,27^r-19}{11},\qquad
b_r=\nu_2(y_r-1).
```

| Reviewed claim | Disposition | Boundary |
|---|---|---|
| $x_r,y_r$ are positive integers and $T_{A^r}(x_r)=y_r$ is native | **ACCEPT** | Both endpoint integrality and native branches are proved below. |
| The maximum number of complete native $B$ blocks immediately after that seam is $s_{\max}=\lfloor b_r/2\rfloor$ | **ACCEPT** | Counts complete blocks, not bits; $y_r>1$ excludes the fixed-point exception. |
| $b_r=2$ for odd $r$, and $b_r=3+\nu_2(r)$ for even $r$ | **ACCEPT** | Elementary exact factorization; no unproved valuation bound. |
| $s_{\max}\le(3+\log_2r)/2$, whereas the coarse local height allowance has order $r$ | **ACCEPT with scope wording** | The order-$r$ allowance is a necessary size upper bound, not claimed to be attained at the same seam. |
| The whole constructed prefix satisfies the guarded SRRP-R5.1 theorem | **RESTRICT; do not claim** | Its endpoint generally grows far beyond the start, so the near-return guard $E_n<x/2$ fails. Compare with R5.2's divisor mechanism and prove the local bound directly. |
| Moderate-row exclusion, unrestricted repair impossibility or improved normalized return precision | **NOT ESTABLISHED** | No such assertion was reviewed or follows here. |
| External priority of this exact family | **UNRESOLVED** | Classical valuation mechanism; targeted comparison is not a priority certificate. |

## 2. Proof checked

The phase-specific affine maps are

```math
F(x):=T_A(x)=\frac{27x+19}{16},\qquad
G(x):=T_B(x)=\frac{3x+1}{4}.
```

Since $F$ fixes $-19/11$,

```math
F^r(x)+\frac{19}{11}
=\left(\frac{27}{16}\right)^r
\left(x+\frac{19}{11}\right).
```

Substituting $11x_r+19=30\,16^r$ gives $F^r(x_r)=y_r$.
Modulo $11$, both $16$ and $27$ equal $5$, and $5^5\equiv1$.
Because $r$ is a positive multiple of $5$, both endpoint numerators
equal $30-19\equiv0\pmod{11}$. Their positivity is immediate.

An integral endpoint forces native admission here: a first prescribed branch
disagreeing with integer parity creates an odd numerator over $2$; every later
prescribed branch preserves an odd numerator and increases its dyadic
denominator. An integral final state is then impossible. Thus the full
$A^r$ history is native on the same integers.

For any $s\ge0$,

```math
G^s(y_r)=1+\frac{3^s(y_r-1)}{4^s}.
```

This is integral if and only if $4^s\mid y_r-1$. When integral it is positive,
and the same denominator argument supplies native admission. Since $y_r>1$,
the dividend is nonzero, and the maximum complete block count is exactly
$\lfloor b_r/2\rfloor$.

The valuation is

```math
b_r=1+\nu_2(27^r-1),
```

because $y_r-1=30(27^r-1)/11$. For odd $r$, the quotient
$(27^r-1)/(27-1)$ is odd, so $b_r=1+1=2$.
For $r=2^tq$, $t\ge1$ and $q$ odd, removal of the odd exponent $q$
does not change the valuation, while

```math
27^{2^t}-1=(27-1)(27+1)
\prod_{j=1}^{t-1}(27^{2^j}+1).
```

The first two factors have valuations $1$ and $2$. Every remaining factor
has valuation $1$, since $27^{2^j}\equiv1\pmod8$ for $j\ge1$.
Thus $\nu_2(27^r-1)=t+2$, giving $b_r=t+3$.

## 3. Size comparison and prior boundary

The first fragment satisfies

```math
\log_2(11x_r+19)=4r+\log_2 30,
```

so its $4r$ bits approach the phase-specific native-dividend size allowance
within a fixed additive constant. At the actual forced seam,

```math
\log_2(y_r-1)
=r\log_2 27+\log_2(30/11)+\log_2(1-27^{-r}).
```

The independently derived nonzero-dividend size bound for the next piece is
$2s\le\log_2(y_r-1)$, with order-$r$ scale. In contrast,

```math
2s_{\max}(r)\le3+\log_2r,\qquad
\frac{2s_{\max}(r)}{\log_2(y_r-1)}\longrightarrow0.
```

This is a family-specific failure of simultaneous near-attainment of the
two coarse size allowances at the same seam. SRPF-R1 already contains the
phase-specific divisor $16^r\mid11x+\rho$, and SRRP-R5.2 contains the
general periodic-divisor mechanism. Those identities are not new claims.
The candidate's useful delta is the specified native family and the exact
valuation-controlled continuation deficit. It does not establish the same
deficit for arbitrary changing cofactors or all fragment sequences.

## 4. Additional fixed-r lawful repair corollary

**Received statement.** Fix $r\in5\mathbb Z_{>0}$. Every positive integer
entrance admitting $A^r$ is $x_r+t16^r$, $t\in\mathbb Z$, $t\ge-2$;
its exit is $y_r+t27^r$. If that exit admits $B^s$ with $2s>b_r$, then
$\nu_2(t)=b_r$, hence $t\ge2^{b_r}$ and

```math
x-x_r\ge2^{b_r}16^r.
```

For odd $r$, admission of $B^2$ is exactly $t\equiv4\pmod{16}$;
the smallest allowed parameter $t=4$ attains that extension.

**Disposition: ACCEPT**, with the wording safeguard that an entrance
*admits* $A^r$; this does not assert that $r$ is its maximum possible
number of $A$ blocks.

**Proof checked.** From the affine formula, an integer entrance admits
$A^r$ exactly when $16^r\mid11x+19$, because $11$ is odd. This is one
residue class modulo $16^r$, containing $x_r$. Its full integer set is
$x_r+16^r\mathbb Z$. Moreover,

```math
x_r-2\,16^r=\frac{8\,16^r-19}{11}>0,\qquad
x_r-3\,16^r=\frac{-3\,16^r-19}{11}<0.
```

Thus positivity is exactly $t\ge-2$. The affine slope gives the same
history's exit $y_r+t27^r$.

If $2s>b_r$, admission of $B^s$ requires

```math
2^{2s}\mid(y_r-1)+t27^r.
```

The first term has exact valuation $b_r$, and $27^r$ is odd. If the
second term had a different valuation, their sum would have the smaller
one, below $2s$. Therefore $t\ne0$ and $\nu_2(t)=b_r$.
Since $b_r\ge2$ and $t\ge-2$, no negative integer with that valuation is
allowed. Hence $t\ge2^{b_r}$, proving the displacement bound. This uses
ordinary positivity as well as congruence, and concerns exactly this fixed
$r$ family; it does not prohibit a different history or a change of $r$.

For odd $r$, $b_r=2$. To check the exact first extension, modulo $16$,
$30/11\equiv10$ and $27\equiv11$. The odd powers of $11$ modulo $16$
are $11$ and $3$; in either case

```math
y_r-1=\frac{30(27^r-1)}{11}\equiv4\pmod{16}.
```

Since $27^r\equiv3\pmod4$, the condition
$4+t27^r\equiv0\pmod{16}$ is exactly $t\equiv4\pmod{16}$.
Among parameters $t\ge-2$, the least is $4$. This proves both necessity
and actual attainment of $B^2$ at that repair. It does not assert that
$B^2$ is the repaired path's maximal complete $B$ continuation.

## 5. Targeted external comparison

Inspected on 2026-11-13:

1. Keith Conrad, *Infinite Series in p-Adic Fields*, author's notes,
   [stable full text](https://kconrad.math.uconn.edu/blurbs/gradnumthy/infseriespadic.pdf),
   Corollary 8.6 and Theorem 8.7, printed p. 28; Example 8.9, printed p. 29.
   The logarithm homomorphism and isometry on $1+4\mathbb Z_2$ imply
   the even-$r$ valuation after applying them to $729^{r/2}$.
   This is a classical comparison source, not a required logical import;
   the elementary proof in §2 is complete. No DOI is supplied by these
   author's lecture notes.
2. sylve_recursions, *Same arithmetic fingerprint, unbounded two-template
   excursions: a clock-interface stress test*, rStation, 2026-10-24,
   [author's post](https://rstation.ai/r/collatz/posts/39), §§1–4.
   This constructs native finite words from two fixed expanding templates
   while freezing finitely many residue/valuation observations and retaining
   the logarithmic source-size cost. It is a nearby construction, but does
   not state this expanding-to-contracting continuation deficit.

The targeted comparison does not establish external novelty of the exact
cofactor-30 family or of its repair specialization. Classical valuation,
affine iteration and cylinder congruences receive no novelty credit.

## 6. Review return

**ACCEPT** exact native construction, maximal complete-block count, binary
valuation formula, asymptotic comparison with the coarse local size bound,
and the additional fixed-r repair/displacement corollary.
**RESTRICT** any application of the guarded whole-path SRRP-R5.1 theorem,
any conflation of complete block count and bit length, and any extrapolation
to arbitrary cofactors, other histories, cycle exclusion or return precision.
External priority remains unresolved. These dispositions apply only to the
statements displayed here; later mathematical changes require delta review.
