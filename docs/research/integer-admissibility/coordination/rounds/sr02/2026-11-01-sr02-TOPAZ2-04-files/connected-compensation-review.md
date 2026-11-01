# Independent review of the connected high-sector correction control

Reviewer: TOPAZ2 internal task `capacity_theory`, 2026-11-01.
The reviewer did not author the reviewed construction. This task authored
the separate fragment-correction note; that does not supply an independent
review of its own theorem.

## Exact source and verdict

Reviewed [connected-compensation-analysis.md](connected-compensation-analysis.md),
SHA-256
`cc3007f575b4f9ae2dcbaa5522c609d06a89eb41af5a607c6f7ff921c436155f`.

**ACCEPT the stated analytic construction and method-limit conclusion.**
The specified full-first-hit word has one connected positive rational affine
profile, with its minimum strictly between 332049 and 480243, paying the
fixed-row correction entirely above the E64 ceiling. The same specified
word is proved not to close at an ordinary integer. Its cylinder lifts are
genuine unbounded native integer first-descent paths, with the stated exact
endpoint deficit and correction shortfall.

This acceptance reuses the cited adopted scalar facts
\(n=\lceil u\log_2 3\rceil\), \(\eta<1/604\),
\(\eta>733/640000\), \(F/D<960000\), and the selected full-hit
scalar cap. It is not a fresh numerical reproduction or a blanket review
of the papers from which those scalars were imported. No research code,
trajectory execution, or new numerical experiment was performed.

## 1. Word positions, first hit, and the exact numerator

With \(\lambda=\log_2 3>3/2\), for t>=2 one has
\(t\lambda>t+1\), hence \(f_t-1\ge t\). Thus the claimed
\(p_t=\max(t,f_t-1)\) equals the displayed separate definition at all
indices, rises strictly, and obeys \(p_t\le f_t\). There is no head
collision at t=2.

At a proper nonempty prefix boundary j with a<u odd sources, the next odd
position is \(p_a\ge j\). A coefficient at most one would require
\(j\ge a\lambda\). Equality is impossible for positive a by
irrationality, and the a=0 case is precluded by p_0=0. Therefore
\(j>a\lambda\), contradicting \(p_a\le\lfloor a\lambda\rfloor\).
For a=u, \(j\le n-1=\lfloor u\lambda\rfloor<u\lambda\).
Every proper nonempty prefix coefficient is consequently greater than one.

For t>=2, advancing the odd position by one divides its normalized
numerator summand by two. The unchanged t=0 and t=1 summands are 1/3 and
2/9. Therefore

\[
\sigma_1=\frac12\sigma_0+\frac12(1/3+2/9)
=\frac12\sigma_0+\frac5{18}
\]

is exact, as is \(\xi=\xi_0/2+5/(18\eta)\). This is one actual
binary word's numerator, not a continuously interpolated scalar numerator.

## 2. Root range, source peak, and correction

The strict termwise bound \(2^{f_t}>3^t/2\) gives
\(\sigma_0>u/6\). Together with \(1/\eta>604\), it yields the
stated lower bound \(\xi_0>664098\) and \(\xi>332049\).
The cited upper and lower scalars give

\[
\xi<480000+\frac{3200000}{18\cdot733}<480243,
\]

where the last strict comparison is correct. This lies inside the selected
high-minimum full-hit scalar ceiling and entirely above 68052. The real
root does not thereby pay either an integer entrance or its residues.

Every prefix state is \(X_j=C_j(\xi+\sigma_j)\). Since proper
\(C_j>1\), the entrance is the unique minimum of this rational profile
before its full return. Immediately after the odd source with index t,

\[
C_{p_t+1}=\frac{3^{t+1}}{2^{p_t+1}}<6
\]

follows from \(p_t+1\ge f_t\) and \(2^{f_t}>3^t/2\).
Even steps only reduce the coefficient; the initial coefficient is also
less than 6. Hence the claimed peak bound, including its uniform
\(2^{23}\) ceiling, is valid. It comes from this word, not from a cap
on all states in arbitrary target cycles.

Multiplying the actual positive branch ratios around the rational profile
proves its exact correction identity. The summands are evaluated at its
own visited rational states. The lower scalar numerator bound follows from
\(p_t\ge t\); the selected upper scalar bound follows because this
root is below the strict real threshold behind the permitted-residue cap.
No integer-root or simultaneous native-factor-placement conclusion follows.

## 3. Mechanical core and the exact obstruction to integer attachment

On the source interval \([2,n-2)\), the modified word is precisely the
mechanical reference shifted left one place. The head exceptions are before
the interval. The first excluded mechanical odd position, \(f_u=n-1\),
would shift to n-2 and is outside it. Thus the core length is n-4=10452,
and it contains 10430 full windows of length 23.

The mechanical coding is a ceiling rotation coding of slope 1/lambda.
Length-b blocks have at most b+1 types, by its b+1 circle intercept
thresholds. The inherited use of this fact in QUARTZ2/02 Entry3 was read
at blob `514737650c76d625a2bf86266f62ea0635e9ee70`; the current
core is an explicit instance of that same factor mechanism.

If xi were an integer, a first parity error in the prescribed branches
would create a reduced dyadic denominator. Later affine branches multiply
its odd numerator by an odd number before dividing by another factor of
two, so such a denominator cannot disappear. Integer full closure therefore
forces every branch native.

For that hypothetical native cycle, the repeated-period factor must divide
both n and u. Since gcd(n,u)=1, the least period is n and its source states
are distinct. Two equal length-23 parity factors force equal residues
modulo \(2^{23}\). All source values are positive and less than that
modulus, so the two sources would coincide. The many repeated factors in
the core contradict distinctness. This proves xi is nonintegral without
testing a gigantic numerator or invoking a verified basin.

## 4. Native lifts and time/precision quantifiers

The unique residue \(r=-3^{-u}\rho(W)\pmod{2^n}\) makes the final
affine endpoint integral. The same denominator argument then makes all
intermediate branches native. For every k>=1, the specified lift
\(x_k=r+2^n k\) is positive and greater than xi.

All proper states exceed x_k because their coefficients exceed one and
their normalized offsets are positive. The full endpoint is

\[
y_k=R x_k+(1-R)\xi<x_k.
\]

Thus n is the first numerical descent time, and y_k is the minimum through
that time. The stated source peak bound follows from the same coefficient
estimate as in §2, with x_k in place of xi. These are bounds for the
displayed finite path; they do not control later time.

The signed error and correction formulas follow directly:

\[
y_k-x_k=-(1-R)(x_k-\xi),\qquad
\mathcal C(x_k)=\log\left(1+\frac{\eta\xi}{x_k}\right).
\]

Their difference from the cycle demand is exactly
\(\log(1+\eta)-\mathcal C(x_k)=\log(x_k/y_k)>0\).
For this fixed word the relative endpoint error tends to the positive
constant 1-R. Accordingly these attained endpoints do not supply a
power-law high-precision family. Nothing here bounds an eventual closer
return elsewhere in each lift's future, and the source correctly makes
no such all-time assertion.

The optional restriction to two residue classes of k modulo 3 is valid:
it makes the root prime to three and native forward steps preserve that
property. It does not fix the large-root-versus-bounded-root gap.

## 5. Prior disposition and final scope

The note correctly absorbs its mechanisms into existing rational affine
closure, cylinder lifting, and native factor injectivity. Its new useful
receipt is the explicit SAME-word comparison at the specified high-sector
height: the rational closed profile supplies all of E there, while the
integer lifts supply the path at much greater height and fall short by
an exact positive amount. They are separate witnesses and cannot be
combined into an admitted target.

This is stronger than a free real inventory because all affine numerical
joins are fixed, but it remains weaker than a native integer cycle. It
demonstrates a precise boundary of arguments that retain only rational
connectivity and scalar root/numerator caps. It neither excludes another
target branch nor establishes an unbounded high-precision native family.
The proposed next discriminator—alter the low-complexity core while
retaining the exact bounded native return condition—is correctly left open.
