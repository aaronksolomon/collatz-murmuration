# QZALT2 — An explicit power-of-two target with exact all-time closest return

**Remit/status:** Internal QUARTZ2 collaboration in the 2026-11-01 variable-start closest-native-return wave. Author proof for independent review, not independent acceptance. QUARTZ2/01–02 and their evidence are unchanged. No numerical search, code execution, import, compilation, or external publication was used.

**Claim:** There is an explicit unbounded family of positive integer starts for which the entire future orbit is known, the relative all-time closest-return error tends to zero, and nevertheless the exact all-time exponent tends to zero. The earliest closest-return time is logarithmic in the bit height, while the first numerical descent is time one. This is an all-time control, not the requested adversarial family with exponent bounded away from zero.

## 1. Definitions and parameters

Use the shortcut map

\[
T(x)=\begin{cases}x/2,&x\text{ even},\\(3x+1)/2,&x\text{ odd}.
\end{cases}
\]

For a positive integer start X, let

\[
E_*(X)=\min_{k\ge1}|T^k(X)-X|,
\quad
E_L(X)=\min_{1\le k\le L}|T^k(X)-X|.
\]

When the error is positive, put

\[
Q_*(X)=\frac{\log_2(X/E_*(X))}{\log_2X}.
\]

Write \(\lambda=\log_2 3\). Choose infinitely many upper continued-fraction convergents \(q/a>\lambda\), with denominators \(a\to\infty\). The elementary convergent estimate gives

\[
0<\epsilon:=q-a\lambda<1/a.
\tag{P.1}
\]

Only pairs with \(a\ge3\) will be used. Set

\[
b=q-a,\qquad K=3^{a-1},\qquad Y=2^K,
\]

\[
Z=\frac{2^K+1}{3^a},\qquad
X=2^b(2^aZ-1),\qquad R=\frac{2^q}{3^a}=2^\epsilon.
\tag{P.2}
\]

The upper-convergent sequence is a symbolic choice of parameters, not an executed list or search. Irrationality of \(\lambda\) follows from the distinct prime factors of powers of two and three, and the usual alternating convergents supply infinitely many upper approximations satisfying (P.1).

## 2. Divisibility and exact native orbit

For every integer \(a\ge1\),

\[
v_3(2^{3^{a-1}}+1)=a.
\tag{P.3}
\]

An elementary induction proves this without an unverified modular assertion. The base is \(2+1=3\). If
\(2^{3^{a-1}}=-1+3^a u\) with \(3\nmid u\), cubing gives

\[
2^{3^a}+1
=3^{a+1}u-3^{2a+1}u^2+3^{3a}u^3.
\]

After division by \(3^{a+1}\), the bracket is congruent to \(u\pmod3\), since \(a\ge1\). Its valuation is exactly \(a+1\). This proves (P.3), so Z is a positive odd integer.

Because \(1<\lambda<5/3\) and (P.1) holds, \(q>a\), hence \(b\ge1\). Also \(q<2a\) for \(a\ge3\), so \(b\le a-1\).

The complete orbit through its first arrival at 1 is

\[
T^j(X)=2^{b-j}(2^aZ-1),\qquad 0\le j\le b,
\tag{P.4}
\]

\[
T^{b+s}(X)=3^s2^{a-s}Z-1,\qquad 0\le s\le a,
\tag{P.5}
\]

\[
T^{q+t}(X)=2^{K-t},\qquad 0\le t\le K.
\tag{P.6}
\]

These are actual integer source parities. In (P.4), exactly the first b sources are even because \(2^aZ-1\) is odd. In (P.5), every source with \(s<a\) is odd because \(a-s\ge1\), and the indicated odd rule sends it to the next displayed value. At \(s=a\), the endpoint is

\[
3^aZ-1=2^K=Y.
\]

The next K steps are the ordinary halvings in (P.6). State 1 first occurs at time \(q+K\), and thereafter the orbit is \(1,2,1,2,\ldots\). Thus the native word before Y is exactly \(0^b1^a\), of length \(q=a+b\). No assumption about the convergence of any other start is used. A three-unit restriction is not needed for this variable-positive-start construction.

## 3. Positive error and the interval \(Y<X<2Y\)

The exact integer difference is

\[
d:=X-Y=(2^q-3^a)Z+1-2^b
\tag{P.7}
\]

\[
=\frac{(2^q-3^a)(2^K+1)}{3^a}+1-2^b
=(R-1)Y+R-2^b.
\]

Since \(2^q-3^a\) is a positive integer,

\[
d>Y/3^a-2^b.
\tag{P.8}
\]

For \(a\ge3\), the elementary induction \(3^{a-1}\ge3a\), together with \(\lambda<5/3\) and \(b\le a-1\), gives

\[
K-a\lambda-b
>3a-\frac53a-(a-1)>1.
\]

Consequently \(Y/3^a>2^{b+1}\), and (P.8) yields the explicit positive lower bound

\[
\boxed{d>\frac{Y}{2\,3^a}>0.}
\tag{P.9}
\]

On the other hand, \(1<R<2\) by (P.1), while \(2^b\ge2\). Thus

\[
X=RY+R-2^b<RY<2Y.
\tag{P.10}
\]

Equations (P.9)–(P.10) prove \(Y<X<2Y\) for every selected pair with \(a\ge3\); no unspecified eventual sign is being used.

## 4. Exact all-time closest return and its earliest occurrence

During the first b halvings, every future value is at most \(X/2<Y\). During the subsequent odd block, the states increase strictly and end at Y; every earlier state in that block is below Y. Thereafter the power-of-two tail and the \(1,2\) cycle have values at most Y. Since \(K\ge9\), the later cycle never revisits Y.

Therefore the maximum future state over \(k\ge1\) is Y, first and uniquely attained at time q. Every future state is strictly below X. It follows that

\[
\boxed{E_*(X)=X-Y=d>0,}
\qquad
\boxed{\operatorname*{arg\,min}_{k\ge1}|T^k(X)-X|=\{q\}.}
\tag{P.11}
\]

The all-time peak state, including time zero, is exactly X. The first numerical descent is time one, since \(b\ge1\) makes \(T(X)=X/2<X\). Thus the earliest closest return at q is not the first numerical descent or a first coefficient crossing.

The finite-horizon errors are explicit as well:

\[
E_L(X)=\begin{cases}
X/2,&1\le L\le b,\\
X-\max\{X/2,\ 3^s2^{a-s}Z-1\},&L=b+s,\ 1\le s<a,\\
d,&L\ge q.
\end{cases}
\tag{P.12}
\]

This family therefore supplies the full-horizon assertion directly, rather than inferring an upper bound on \(Q_*\) from one selected endpoint.

## 5. Height, time, relative error and exponent

From \(X<RY\),

\[
0<\frac{d}{X}=1-\frac{Y}{X}
<1-\frac1R
=1-2^{-\epsilon}
<\epsilon\ln 2<1/a.
\tag{P.13}
\]

Thus the exact all-time relative error tends to zero. However, (P.9) and \(X<2Y\) also give

\[
\boxed{\frac{1}{4\,3^a}<\frac{E_*(X)}X<\frac1a.}
\tag{P.14}
\]

Define the real bit height \(H=\log_2X\). Then

\[
K<H<K+\epsilon<K+1/a,
\tag{P.15}
\]

so \(H\sim K=3^{a-1}\) and X is unbounded. Moreover,

\[
q=\lambda a+\epsilon\sim\lambda a\sim\log_2H,
\qquad q-\log_2H\longrightarrow\lambda.
\tag{P.16}
\]

The first arrival at 1 occurs at time \(q+K\sim H\), while the earliest closest return occurs much earlier, at \(q\sim\log_2H\).

The lower error bound in (P.14) proves

\[
0<Q_*(X)
<\frac{2+a\lambda}{K}
\longrightarrow0.
\tag{P.17}
\]

No irrationality-measure or lower linear-form theorem is needed for this conclusion. For every fixed \(c>0\), the actual all-time error on this family eventually satisfies \(E_*(X)>X^{1-c}\), even though \(E_*(X)/X\to0\). There are no exact returns on the constructed family; exact cycles for other starts are unaffected.

## 6. Strongest-prior comparison and disposition

The directly inspected predecessor is frozen **QUARTZ2/02 Entry 2, Q3-C.1–3**, in `2026-10-31-sr02-QUARTZ2-02-work.md`, with its preserved `compensation-source.md` and independent `compensation-review.md`. Q3-C constructs complete native first-descent segments with bounded relative peak and a selected endpoint error comparable to the coefficient detuning. Along appropriate varying counts that relative error tends to zero. Its proof does not determine the subsequent full orbit or identify the minimum error over every later time.

The present family uses the standard affine formulas for a unary even/odd word and an elementary divisibility construction. These are inherited mechanisms, not new invariants. Its specific addition is that the power-of-two target closes the entire future explicitly, proves that Y is the largest future state, identifies \(E_*\) and its unique minimizing time, and supplies both sides needed to prove the actual \(Q_*\to0\). Its first numerical descent is immediate, so it does not inherit Q3-C's delayed-descent property.

**Disposition:** a proved candidate all-time scale control for the new variable-start mission, subject to independent review. It is neither an adversarial family with \(Q_*\ge c>0\), nor evidence for uniform decay over all starts, nor a restriction on possible nontrivial exact cycles. The remaining constructive question is whether a genuinely different long-word/additive-cancellation mechanism can produce power-scale closeness on one native orbit.
