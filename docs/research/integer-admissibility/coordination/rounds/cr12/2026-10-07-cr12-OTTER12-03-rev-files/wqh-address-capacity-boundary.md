# OTTER12/03 evidence — corrected incoming-mechanical-address capacity and its large-alphabet boundary

**Status:** new analytic follow-on to independent CR12-A1 WQH audit, source-local and **pending a separate noncoauthor check before canonical promotion**. No computational scan, code execution, external job or altered original contribution. Not a genuine-cycle survivor or a proof that selected positive quotient heights do not exist.

**Sources:** FALCON12/16 WQH blob aa01203f3fcfae699308ad2582006ef35beab973; BISON12/04 fifth-shell definitions blob 6b24488f4e6442c7ecbb8ffa26700f05a856135a; PUMA12/13 quotient legality blob e46d1bc0019a62c19a0acad396d83533833b99b3; OTTER12/02 exact \(2^{65}-3^{41}\) inequality from the previously audited spike control. Use the same actual cycle/packet and \(K=2^{71}\) as in the parent 03-rev.

## 1. The first incoming one-edge is an exact restriction at \(H_t=0\)

Let
\[
u=\gamma q,\qquad k=\gamma\kappa,\qquad
\gamma=\gcd(u,k),\quad \gcd(q,\kappa)=1,\quad0<\kappa<q,
\]
and
\[
b_t=(e_t-1)/a=c_t^{(q)}+H_t-H_{t+1}\ge0,\quad
H_t\ge0,\quad
r_t=\lfloor a\{tk/u\}\rfloor.
\]

Every phase \(t\) of FALCON's actual low fifth-shell packet satisfies \(e_{t-1}=1\), hence \(b_{t-1}=0\). If it also has quotient height \(H_t=0\), quotient legality gives

\[
0=H_t=H_{t-1}+c_{t-1}^{(q)}.
\]

Both terms are nonnegative, so
\[
\boxed{H_t=0,\quad e_{t-1}=1
\ \Longrightarrow\ H_{t-1}=0,\quad c_{t-1}^{(q)}=0.}
\tag{AC1}
\]

Thus the zero-height portion of the packet does not occupy arbitrary residue phases, even when the bare \(r_t\) histogram saturates at all \(u\) phases.

## 2. Exact two-coordinate histogram

For any actual phase \(t\) define \(j\in\{0,\ldots,q-1\}\) by
\[
\{tk/u\}=j/q.
\]

Coprimality ensures each \(j\) occurs exactly \(\gamma\) times. Since \(k/u=\kappa/q\), the mechanical incoming increment is
\[
c_{t-1}^{(q)}=
\lfloor tk/u\rfloor-\lfloor (t-1)k/u\rfloor.
\]

For any real \(x\) and \(p\in(0,1)\),
\(\lfloor x\rfloor-\lfloor x-p\rfloor=1\) exactly if \(\{x\}<p\).
Hence
\[
\boxed{c_{t-1}^{(q)}=0\iff j\ge\kappa.}
\tag{AC2}
\]

At phase zero this uses the periodic lift \(c_{-1}=c_{u-1}=1\), consistently excluded from the incoming-zero set.

For \(h\ge0\), define
\[
Z_{\rm in}(h)
=\#\{t:c_{t-1}^{(q)}=0,\quad
r_t\le\min(h,a-1)\}.
\]

The condition \(r_t\le h_0=\min(h,a-1)\) is
\(j<(h_0+1)q/a\). There are therefore exactly
\[
\boxed{
Z_{\rm in}(h)=
\gamma\max\left\{0,\
\left\lceil\frac{(\min(h,a-1)+1)q}{a}\right\rceil-\kappa
\right\},\quad h\ge0.
}
\tag{AC3}
\]
Set \(Z_{\rm in}(h)=0\) for \(h<0\).

At the first full-residue threshold \(h=a-1\), this equals
\[
\boxed{
Z_{\rm in}(h)=\gamma(q-\kappa)=u-k
\qquad(h\ge a-1).
}
\tag{AC4}
\]

Let \(P\) be the original actual fifth-shell finite-low exact-(1,1) packet, \(N_-:=|P|\ge N_*\) on \(\mu_5>0\), and \(L_t\le h_*\) at all selected phases. By AC1 and \(L_t=r_t+aH_t\), its \(H=0\) part is included in the set counted by \(Z_{\rm in}(h_*)\). Thus the corrected incidence bound is valid:

\[
\boxed{
\#\{t\in P:H_t>0\}
\ge I_*^{\rm in}
:=\max\{0,N_*-Z_{\rm in}(h_*)\}.
}
\tag{AC5}
\]

This bound is more informative than FALCON's original \(I_*\), since
\(Z_{\rm in}(h)\le Z(h)\). It does **not** claim \(I_*^{\rm in}>0\).

## 3. Stronger conditional row-scale form

Suppose \(N_*\le u-k\). Put \(M_*=\lceil N_*/\gamma\rceil\).
From AC3, the smallest \(h\in\{0,\ldots,a-1\}\) with
\(Z_{\rm in}(h)\ge N_*\) is
\[
\boxed{
h_{\rm req}^{\rm in}
=\left\lfloor\frac{a(\kappa+M_*-1)}q\right\rfloor,
}
\tag{AC6}
\]
since the ceiling must reach \(\kappa+M_*\).
It is at least WQH2's original \(h_{\rm req}\).

If the actual low-packet cutoff \(\ell_*=\log_2(\Lambda L_*/K)\)
were at most \(h_{\rm req}^{\rm in}\), every selected phase would have
\(L_t<\ell_*\le h_{\rm req}^{\rm in}<a\), hence \(H_t=0\);
AC1–AC3 would leave fewer than \(N_*\) eligible incoming-zero phases.
Contradiction. Thus
\[
\boxed{
\ell_*>h_{\rm req}^{\rm in},\qquad
\mathcal R>
(5K\,2^{h_{\rm req}^{\rm in}}/\Lambda+1)/4.
}
\tag{AC7}
\]

If instead \(N_*>u-k\), all selected phases cannot have \(H=0\):
AC4 and AC5 make this clear. In this case the necessary scale condition is
\[
\boxed{
\ell_*>a,\qquad
\mathcal R>(5K\,2^a/\Lambda+1)/4.
}
\tag{AC8}
\]

These are exact *conditional necessary inequalities*, not claims that the parameter premises actually occur on an admitted row.

## 4. Exact fifth-shell census defeats the revised activation when \(a\ge8\)

BISON/IBEX define the fifth-shell integer height
\(J_t=\lfloor5\log_2X_t\rfloor\) with actual bit \(d_t^{(5)}\in\{0,1\}\) satisfying

\[
J_{t+1}-J_t=2+d_t^{(5)}-5(e_t-1).
\]

Cyclic summation yields the **exact** bit-one census
\[
\boxed{
\#\{t:d_t^{(5)}=1\}=5z-2u.
}
\tag{AC9}
\]
Therefore the actual selected packet, which additionally requires exact (1,1) and finite-low conditions, obeys
\[
N_*\le N_-\le5z-2u.
\tag{AC10}
\]

We next use only the retained global state floor \(X_t\ge K=2^{71}\) and closure. With \(w(x)=\log(1+1/(3x))\),
\[
u\,w(\mathcal R)=\sum_t w(X_t)\le u\,w(K).
\]
Since \(w\) decreases, \(\mathcal R\ge K\).
The slope \(s=z/u\) therefore obeys
\[
2^{1+s}=3+1/\mathcal R\le3+2^{-71}.
\tag{AC11}
\]

There is a purely exact rational-power comparison. The previously audited integer difference is
\[
2^{65}-3^{41}=420491770248316829>2^{58}.
\]
For \(y=2^{65/41}\in(3,4)\), factorization gives
\[
y-3=\frac{2^{65}-3^{41}}{\sum_{j=0}^{40}y^{40-j}3^j}
>\frac{2^{58}}{41\,2^{80}}
>\frac1{2^{28}}
>\frac1{2^{71}}.
\]
Combining with AC11:
\[
2^{1+s}<2^{65/41},
\qquad\text{hence}\qquad
\boxed{s<24/41.}
\tag{AC12}
\]

For \(a\ge8\), \(k=z/a\), and AC12 gives
\[
\boxed{
5z-2u<u-z/8\le u-z/a=u-k.
}
\tag{AC13}
\]

Thus \(N_*\le N_-\le5z-2u<u-k\) whenever \(a\ge8\).

If \(0\le h_*<a\), the original pointwise cutoff already forces every packet phase to have \(H=0\), so AC5 cannot activate. If \(h_*\ge a-1\), AC4 and AC13 give
\(Z_{\rm in}(h_*)=u-k>N_*\), so AC5 again cannot activate.
For \(h_*<0\), the positive-\(\mu_5\) packet premise is inconsistent.

Therefore
\[
\boxed{
a\ge8,\quad\mu_5>0,\quad
\text{one genuine target with the retained basin}
\ \Longrightarrow\ I_*^{\rm in}=0.
}
\tag{AC14}
\]

**Meaning:** merely adding the first incoming mechanical-zero condition to WQH's histogram is not sufficient to rescue selected positive-quotient-height activation on the large-alphabet branch. The fifth-shell total bit-one count has enough space in that enlarged zero-height address carrier. This is a *no-go for this counting bound*, not a proof of an actual all-zero-height packet or a counterexample to Collatz exclusion.

For \(a\le7\), AC14 does not apply. Even there, a positive difference between *total* fifth-shell bit count and the incoming-zero carrier does not imply the actual finite-low exact-(1,1) packet crosses that capacity. A proof must retain fifth-shell / time / actual-state correlation.

## 5. Disposition and next mathematical requirement

AC1–AC8 are direct exact consequences of quotient legality and the current packet. AC9–AC14 additionally use the imported actual fifth-shell bit law, global closure and independently audited exact integer comparison. They do not use a numerical search or extrapolation.

This note supplements the accepted WQH activation critique; it does not replace WQH2, HSO28, ORCA-QH or the primitive FIFO algebra. Before canonical promotion, seek a **distinct noncoauthor audit** of the new AC1–AC14 corollary, especially cyclic indexing, the exact ceiling in AC3/AC6 and the fifth-shell census input.

The needed forward advance is a genuinely narrower same-packet address language, a weighted selected-entry allocation, or target-residue incidence. A repeat of the whole-residue or one-incoming-zero histogram cannot discharge the current large-a obstruction.
