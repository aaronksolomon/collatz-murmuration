# T3REV1 — Independent review of the periodic-family bridge

Reviewer: **T3REV1**, independent supporting lineage, not a material author.
Date: **2026-11-13 13:23 -0800 (America/Los_Angeles)**, assembly inspection.
Recipient: TOPAZ3; intended delivery through TOPAZ3's owned SR03 pair.

## Pin, scope and verdict

This separate review covers **Entry 13, equations (T3.57)–(T3.63)**,
including its native domain, two-coordinate Evertse application, cofactor
price, sharp periodic-gate frontier, CRT attainment and prior comparison.
The whole-file SHA-256 at inspection was

```text
0babfb84a018f0df1185f0047779ebcbc76bc415d33dccb141217da13516e2b2
```

**ACCEPT the exact assembled mathematical claims and their stated scope.**
No proof repair is requested. This is a new independent verdict; it was
not inherited from the odd-run or fixed-run results.

The selected periods remain exactly $A=1110$ and $B=10$. Their repeated
block count $R$ is distinct from the earlier number $r$ of maximal odd
runs. The seam is the actual endpoint of $A^R$, not an odd-run peak.

## 1. Integer domain and native attachment

The congruences $16\equiv27\equiv5\pmod{11}$ and $5^5\equiv1\pmod{11}$
show that, when $R$ is a positive multiple of five and
$c_{\rm per}\equiv8\pmod{11}$, both displayed numerators are divisible
by eleven. Since $c_{\rm per}$ is a positive integer in that residue
class, $c_{\rm per}\ge8$. The declared domain gives positive $x,z$,
with $z>1$ and in fact $z-1>1$. Thus the valuation and both logarithmic
allowances used later are defined.

The shortcut branch map for $A$ is exactly

```math
T_A(v)=\frac{27v+19}{16}.
```

Its native residue class is $v\equiv7\pmod{16}$. The shifted quantity
satisfies

```math
11T_A(v)+19=\frac{27}{16}(11v+19).
```

Initially $11x+19=c_{\rm per}16^R$. Before each of the first $R$
blocks, the shifted value is divisible by sixteen, which is precisely
the residue condition above. Repeating the actual branch gives

```math
T_A^R(x)=\frac{c_{\rm per}27^R-19}{11}=z.
```

This checks intermediate parity admission, not only the final affine value.

For $B$, the branch map and shifted identity are

```math
T_B(v)=\frac{3v+1}{4},\qquad T_B(v)-1=\frac34(v-1).
```

The native class is $v\equiv1\pmod4$. If
$s=\lfloor\nu_2(z-1)/2\rfloor$ and $q=(z-1)/4^s$, then before the
$j$th block, for $j<s$, the shifted state is
$3^j4^{s-j}q$, divisible by four. All $s$ blocks are therefore actual.
At the endpoint, $1+3^s q$, the shifted valuation is either zero or one,
so another complete $B$ block is impossible.

This includes $s=0$. The cofactor $q$ is positive and may be even, with
dyadic valuation one in that case. No proof step incorrectly assumes
oddness of $q$ or $c_{\rm per}$.

**Verdict: ACCEPT (T3.57), including exact maximal $B$ duration and the
periodic seam convention.**

## 2. Exact two-coordinate theorem application

The independently inspected primary source is J.-H. Evertse,
*On sums of S-units and linear recurrences*, Compositio Mathematica
53 (1984), 225–244,
[stable publisher record](https://www.numdam.org/item/CM_1984__53_2_225_0/).
Theorem 2, equations (13)–(14), printed p. 228, permits the dimension
used here; its real norm is equation (2), p. 226.

Put

```math
U=c_{\rm per}27^R,\qquad V=11\,4^s q.
```

Then $U-V=30$, with $U>V>0$. For the two integer coordinates
$(U,-V)$, all nonempty subsums are nonzero: the singletons are nonzero
and the full sum is thirty. Thus the complete nondegeneracy hypothesis
holds. The number of coordinates is two, so Evertse's index is $n=1$.

Choose the places $\{\infty,2,3,5,11\}$ and the observation set
$T=\{\infty\}$. The real maximum is $U=\mathcal A$, and the sum factor
on the left is the fixed number thirty. The local product of the two
coordinates is exactly

```math
\operatorname{rough}_{\{2,3,5,11\}}(c_{\rm per}q).
```

The fixed powers of three in $U$ and of two and eleven in $V$ cancel
in these place products. Even factors in the cofactors are likewise
handled by the ordinary rough-part definition. Absorbing thirty into
the positive constant gives precisely (T3.59). No gcd factor,
multiplicative-independence hypothesis or extra coordinate is required.

**Verdict: ACCEPT (T3.58)–(T3.59), uniformly in all declared native
parameters for each fixed $\epsilon>0$.**

## 3. Cofactor price and subexponential cofactors

Since the rough part is at most $c_{\rm per}q$ and
$q=(\mathcal A-30)/(11\,4^s)$,

```math
k_\epsilon\mathcal A^{1-\epsilon}
\le c_{\rm per}q
<\frac{c_{\rm per}\mathcal A}{11\,4^s}.
```

Therefore

```math
2s\le L+\epsilon\log_2\mathcal A+C_\epsilon
=L+\epsilon(L+3\lambda R)+C_\epsilon.
```

The constant has no dependence on $R,s,c_{\rm per}$. If $R\to\infty$
and $L=o(R)$, division by $R$ gives, for each fixed $\epsilon$,

```math
\limsup\frac{s}{R}\le\frac{3\lambda}{2}\epsilon.
```

Letting $\epsilon$ tend to zero only after this limit proves $s=o(R)$.
The proof does not choose an unevaluated constant at an $R$-dependent
$\epsilon$.

**Verdict: ACCEPT (T3.60) and the uniform subexponential-cofactor
consequence.** This is an asymptotic result, without an effective onset.

## 4. Gate definitions, uniform error and frontier

The declared fractions satisfy $0<\alpha\le1$ and $0\le\zeta\le1$.
The first follows from $L\ge0$; the second follows from
$H_B=2s+\log_2q$ with $q\ge1$. There is no zero denominator in the
declared domain.

The exact relation is

```math
H_B=3\lambda R+L+e,\qquad
e=-\log_2 11+\log_2(1-30/\mathcal A).
```

The error is uniformly bounded: throughout the domain $\mathcal A>60$,
so the second logarithm lies between minus one and zero.
With $\mu=3\lambda/4>1$,

```math
H_B/H_A=1+(\mu-1)\alpha+e/H_A,\qquad
\log_2\mathcal A\le\mu H_A.
```

Dividing the accepted price by $H_A$ therefore gives

```math
\alpha+\zeta+(\mu-1)\alpha\zeta
\le1+\epsilon\mu+O_\epsilon(H_A^{-1}).
```

The factor multiplying the bounded error is harmless because
$0\le\zeta\le1$. Taking the limsup with $\epsilon$ fixed and then
letting it decrease to zero proves the first bound in (T3.61).
For the common fraction $t=\min(\alpha,\zeta)$, use
$2t+(\mu-1)t^2$ as a lower bound for the frontier expression.
Its positive equality root is $1/(1+\sqrt\mu)$.

The grammar duration statement also follows directly:

```math
4R+2s\le H_A+\epsilon\mu H_A+C_\epsilon.
```

The fixed dimension is two even when the word contains a growing number
of maximal odd runs. This is a separate fixed-period arithmetic interface,
not an illicit growing-$r$ substitution into Entry 10.

**Verdict: ACCEPT (T3.61) and the stated duration consequence for this
specific two-period grammar.**

## 5. CRT sharpness and both corners

For prescribed admissible $R$ and $s\ge1$, the two moduli in (T3.62)
are coprime, and $27^R$ is invertible modulo the dyadic modulus. Hence
there is a unique residue modulo $M=11\cdot2^{2s+1}$.
It cannot be zero modulo $M$, because its residue modulo eleven is eight.
The least positive representative $c_0$ satisfies $0<c_0<M$.

The one-lift choice $c_{\rm per}=c_0+M$ lies strictly between $M$ and
$2M$. Consequently

```math
2s+1+\log_2 11<L<2s+2+\log_2 11.
```

Thus $L=2s+O(1)$ uniformly in both parameters, rather than with an
uncontrolled $R$-dependent error.

The dyadic congruence says
$c_{\rm per}27^R-30\equiv2^{2s}\pmod{2^{2s+1}}$.
Dividing by the odd number eleven preserves exact valuation $2s$,
so the requested $B$ duration is maximal and $q$ is odd.
Since $s\ge1$, $z\equiv1\pmod4$. This excludes another $A$ block,
whose native input is congruent to seven modulo sixteen and hence
three modulo four. The construction therefore has the asserted native
segmentation at the chosen seam.

When $2s/(4R)\to\theta\in(0,\infty)$, substitution gives exactly the
two limits in (T3.63). They satisfy the frontier equality and exhaust
its positive boundary. The corners follow by taking both parameters
unbounded with $s/R\to0$ or $s/R\to\infty$; the requirement that $R$
be a multiple of five poses no obstruction to either choice.
At $\theta=\sqrt\mu$, both limits equal the claimed common optimum.

**Verdict: ACCEPT (T3.62)–(T3.63), all stated boundary points and sharp
common-fraction attainment.**

## 6. Prior comparison and effectivity boundary

I independently fetched AGATE3/01 blob

```text
2ba2a1b9ac6f7e2b5926e9da524e5cb08950448b
```

and inspected Entry 9, especially (A3.37)–(A3.43).
It records the same native values and exact continuation formula.
Its bivariate Yu estimate gives the stated implication under
$\log c_{\rm per}=o(R/\log R)$, while explicitly leaving the weaker
$o(R)$ premise unresolved by that particular estimate.
The new Evertse price supplies the stronger asymptotic premise on the
same values.

The text correctly retains AGATE3's effective fixed-cofactor
$s=O_c(\log R)$ statement. The present Evertse consequence $s=o(R)$
does not replace that sharper fixed-cofactor information.
The CRT conditions and native family are appropriately credited to
AGATE3/QUARTZ3; the one-lift size estimate and frontier are the offered
comparison. This is a scope-and-statement comparison, not a new audit
of the primary Yu theorem.

## Final review boundary

The claims concern the exact periods, congruences and seam displayed in
Entry 13. General periods would need their own affine identity,
nondegeneracy and native-attachment checks. No arbitrary-period theorem,
near-return, effective numerical onset, moderate-row exclusion or external
priority certificate follows from this review.

No repository or board file was edited, no numerical experiment was run,
and no earlier frozen review artifact was modified.

