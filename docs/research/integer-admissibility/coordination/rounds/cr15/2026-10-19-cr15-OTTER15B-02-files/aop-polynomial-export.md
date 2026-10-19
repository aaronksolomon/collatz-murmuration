# Proposed AOP result — polynomial two-free-block boundary classification

**Destination:** append after AOP-R61 in direct-exclusion/actual-orbit-packing/results/AOP-integrality-results.md, with canonical ID assigned by Codex. Not adopted. Source: HERON15/02 §§8–11, Git blob e7379a4f5061cd2b5e33887f0a759d04e50d1c62 (reviewed mathematical prefix c8d7f291e09559b653e56fbd2c26d41b2ff0a987). Source proof polynomial-support.md; independent polynomial-assembly-review.md and polynomial-delta-review.md in HERON15/02-files. This NEW compact requires a delta review.

**Theorem.** Let two fixed nonempty native block maps be $F(s)=as+b$, $G(t)=ct+d$, with positive coefficients, $a\ne1$, $c\ne1$, $ac\ne1$; native slopes are ratios of positive powers of 3 and 2. Suppose $r,z,s,t$ are eventually positive real polynomials in an unbounded parameter, with $s,t$ nonconstant and
~~~math
zF(s)G(t)=rst,\qquad z+F(s)+G(t)=r+s+t. \tag{P1}
~~~
These are exact product and first-moment BOUNDARY equations, without an asserted actual integer outside history $r\to z$. Writing $S=\deg s$, $T=\deg t$, necessarily
~~~math
\deg r=\deg z=\max(S,T),\qquad
\max(S,T)\le3\min(S,T). \tag{P2}
~~~

If $F(s)=(3s+1)/p$ and $G(t)=(3t+1)/q$ for powers of two $p,q\ge2$, $T=3S>0$, the family is eventually positive and even one specialization has $s,z$ ordinary integers, necessarily $(p,q)=(4,2)$, up to exchange of BOTH source/map positions. This is only the extremal ratio-three singleton case.

For $F(s)=(3s+1)/4$, $G(t)=(3t+1)/2$ and $\deg s=1<\deg t$, reparameterize by $s$. Exactly two eventually positive polynomial families satisfy (P1):

| Family | $t$ | $z$ | $r$ |
|---|---|---|---|
| Cubic; $A=s^2+3s-16$ | $(3s+1)A/48$ | $(3s-8)A/12$ | $(9s^3+6s^2-215s+360)/32$ |
| Quadratic | $(3s+1)(s-4)/12$ | $(s-4)(3s-14)/3$ | $(3s-14)(3s-11)/8$ |

They admit positive odd three-unit boundary specializations with exact free native singleton exponents. Actual outgoing order at $z$ is residue-dependent, and can differ from the ordering of the two ASSIGNED free pieces. An attempted canonical placement of $r$ at phase zero with either ordering of the terminal $(1,2)$ pair is illegal when $n/u>\log_2 3$, because $L_{u-2}=3-\lceil2n/u\rceil<0$. Any different canonical placement requires its own original phase caps and real outside history.

**Proof of degree bound.** Set $U=F(s)$, $\delta=U-s$, $h=s-cU$, $J=d-h$, $C=1-c$, $K=d+\delta$, $\mathcal D=ht-dU$. Elimination of $r$ in (P1) yields $\mathcal Dz=st(Ct-K)$ and the exact polynomial remainder
~~~math
\mathcal D\,[h^2z-s(C\mathcal D+2CdU-Kh)]=sdU\delta J. \tag{P3}
~~~
The right-hand side is nonzero and has degree $4S$: $a\ne1$ makes $\delta\ne0$ and $ac\ne1$ makes $J\ne0$ with degree $S$. Also $\deg\mathcal D=S+T$ since $ht$ dominates $dU$. Divisibility forces $T\le3S$, and swapping two maps yields $S\le3T$. The product gives equal endpoint degrees $R$ and leading coefficient ratio $ac$. Unequal $S,T$ force $R=\max(S,T)$ by moment. If $S=T$ and $R<S$, then the nonzero polynomial $r-acz=z(ad/t+bc/s+bd/(st))>0$ tends to zero, impossible. This proves (P2).

**Proof of singleton and fixed-map classification.** At $T=3S$, the degree-$4S$ $\mathcal D$ is proportional to the quartic remainder. Put $H=pq-9$. Evaluating at a complex root of $s-3/H$ and solving the polynomial identities gives the explicit formulas of HERON15/02 §9; in particular the numerator of its $z$ is $-p^3q(q-3)$ modulo $H$. Thus ordinary integer $z$ forces $H\mid q-3$ since $\gcd(H,pq)=1$. For $pq\ge16$, $|H|>|q-3|$; for $pq=4$ the divisibility fails; $pq=8$ leaves only $(2,4)$ and $(4,2)$, and the first has negative leading $z$. For the remaining $(4,2)$ pair with linear $s$, the exact remainder is $s(3s+1)(1-s)(s+7)$, four distinct linear factors. Divisors of degree three or four give the displayed cubic and four quadratic candidates; three quadratics have negative eventual $t$, and the fourth is the displayed quadratic. Direct substitution proves both remaining identities. Denominator and local valuation checks for the stated ordinary specializations are in HERON15/02 §10.2; canonical suffix legality is the displayed $L_{u-2}$ calculation. QED.

**Dependent original-cap corollary.** For one actual positive source vector with exact product and $0<\eta$, any source value $s$ gives $M<u(s+1/3)$. When $0<\eta<1/u$ this implies $u<3s$, $M<3s^2+s$. Proof: the mechanical formula gives $M<u2^\eta/[3(2^\eta-1)]$ and exact product gives $2^\eta=\prod_j(1+1/(3x_j))>1+1/(3s)$. Thus a capped outside source $r<2^{L_r+1}M$ in a polynomial family forces original height $L_r\ge(\max(S,T)-2\min(S,T))\log_2\tau-O(1)$ when the degree ratio exceeds two. No bounded-height cubic attachment exists in that sector on this chosen construction, but unbounded-height, nonpolynomial and general-map candidates are unclassified.

**Boundary.** The complete outside integer trajectory is not attained, and (P1) is not a normal form for an arbitrary cycle. The canonical-r attempted suffix fails BEFORE applying a cap; that forbidden placement cannot be counted again as a new cap exclusion. No generic Collatz cycle is excluded.