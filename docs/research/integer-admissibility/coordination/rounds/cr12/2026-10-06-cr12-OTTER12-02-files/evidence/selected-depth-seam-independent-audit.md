# OTTER12/02 — independent selected-depth seam audit

Private independent analytic receipt by identity_check for the existing OTTER12 lineage. No scan, numerical experiment, remote edit, or additional identity. This audits the parent's selected-depth/canonical-seam synthesis and the two explicit depth branches.

## 1. Source pins and strongest-prior comparison

At main fb2cff1ec6569d6e4ba1f522b4e0596c839efab5, the narrow source gate read:

| Source | Blob | Relevant scope |
|---|---|---|
| FALCON12/11 ZHC1–3 | 60d1359292370332e6a65877c033d9e0accc3f7f | Nearcritical seam-high large-a branch forces deep-low height-zero mass and a finite capacity condition |
| FALCON12/12 ZHC4–5 | b3a2c8e7110e06d4178883f460770fbcc8d0b398 | a>=9, epsilon<1, seam-high implies root/minimum mismatch; CFO limits its possible period |
| KITE12/12 HSO15 | 58ca7042e9bb30894a8d85e769865ef5a9d65c40 | Nearcritical low states below root have ordinary height zero; conditional seam-low/seam-high packet dichotomy |
| KITE12/13 HSO19 | 9c3a3bb2013a64c1193a260791239c2b45227303 | Conditional seam-low absorption payment and retained seam-high alternatives |

The files are under docs/research/integer-admissibility/coordination/rounds/cr12/2026-10-06-cr12-IDENTITY-NN-work.md.

The independently audited OTTER depth source is /workspace/scratch/1d32c8145f54/otter12-02-depth-selected-low.md, checked unchanged at SHA256 c6e6e0eb1ee8c4218bb2cd1911b7194ecde03ebbe7ad8cd2764bdd99633b09c7. Its full depth/successor-floor audit is otter12-02-successor-floor-independent-audit.md.

The local height consequence used below is already implicit in the FALCON/KITE observation about height growth along one-runs. The source-local added implication comes from combining it with OTTER's positive strong-low packet at a prescribed incoming depth.

Neither checked FALCON source forces the canonical seam low for all periods. FALCON12/12 makes seam-low compulsory only inside the CFO root/minimum-coincidence range. KITE HSO15/19 keeps the seam-high alternative. Thus those exact sources do not absorb the period-free selected-depth conclusion proved here. This is a scoped comparison, not an exhaustive novelty assertion.

## 2. Domain and selected family

Retain one actual least-period positive odd integer cycle, minimum m>=257, positive determinant, and
~~~math
n=u+z,\qquad s=z/u\in(1/2,3/5),\qquad
\Lambda=2^n/3^u>1,\qquad \epsilon=\log_2\Lambda.
~~~
Every positive exponent gap is at least a; in particular this holds for the exact gap gcd a.

Use any licensed canonical maximum-walk root X0 and its ordinary nonnegative heights
~~~math
M_t=\lfloor tn/u\rfloor,\qquad B_t=M_t-L_t,\qquad
e_t=B_{t+1}-B_t,\qquad L_0=L_u=0.
~~~
No numerical-minimum property of the chosen root is assumed.

Put
~~~math
R=(2^{n/u}-3)^{-1},\qquad L_R=(4R-1)/5,
~~~
and retain the previously audited actual selected set
~~~math
I_{k,-}=\{t:d_t^{(3)}=1,\ e_{t-k}=\cdots=e_t=1,\ X_t\le L_R\}.
~~~
The outgoing one-edge and third-shell bit belong to the mass theorem; the seam argument needs only the k incoming one-edges.

## 3. Incoming depth forces ordinary height

Since 1<n/u<2,
~~~math
e_0=1-L_1\ge1,\qquad
e_{u-1}=2+L_{u-1}\ge2.
~~~
Thus L1=0 and the final edge entering the canonical root is non-one.

An incoming k-edge block of ones cannot cross that seam. A phase in such a block therefore has canonical representative k<=t<u. Summing its exponents gives
~~~math
k=M_t-M_{t-k}+L_{t-k}-L_t.
~~~
Using M_j=j+floor(js),
~~~math
L_t-L_{t-k}
=\lfloor ts\rfloor-\lfloor(t-k)s\rfloor
\ge\lfloor ks\rfloor.
~~~
Since L_(t-k)>=0,
~~~math
\boxed{L_t\ge J_k:=\lfloor ks\rfloor.}
\tag{SD1}
~~~

This argument also shows why the seam and wrap indices do not create an exceptional selected phase.

## 4. Height-to-root comparison, including epsilon at the endpoint

Let
~~~math
A_t=3^t2^{-B_t}.
~~~
Forward affine iteration from the actual root gives, for t>0,
~~~math
X_t=A_t\left(X_0+\frac13\sum_{j=0}^{t-1}A_j^{-1}\right)>A_tX_0.
~~~
With $\theta_t=\{tn/u\}$, the exact homogeneous scale is
~~~math
\log_2 A_t=L_t+\theta_t-(t/u)\epsilon.
~~~
Therefore
~~~math
\log_2(X_t/X_0)
>L_t+\theta_t-(t/u)\epsilon.
\tag{SD2}
~~~

If $\epsilon\le J_k$, positivity of epsilon ensures J_k>=1, and t<u gives
~~~math
L_t+\theta_t-(t/u)\epsilon
\ge J_k-(t/u)\epsilon
\ge J_k(1-t/u)>0.
~~~
Consequently
~~~math
\boxed{\epsilon\le\lfloor ks\rfloor
\quad\Longrightarrow\quad
X_t>X_0
\quad\hbox{for every phase with k incoming one-edges}.}
\tag{SD3}
~~~

Equality epsilon=J_k is included. The positive affine term and t/u<1 prevent loss of strictness. No CFO period bound is used.

## 5. General selected-depth seam consequence

Whenever the previously audited depth theorem supplies positive harmonic mass to I_(k,-), that set is nonempty. Choose any member. By definition X_t<=L_R, while SD3 gives X_t>X0. Hence
~~~math
\boxed{
I_{k,-}\ne\varnothing,\quad
\epsilon\le\lfloor ks\rfloor
\quad\Longrightarrow\quad
X_0<L_R.
}
\tag{SD4}
~~~

The conclusion is strict and holds for every period in the stated actual-cycle domain. The canonical root remains arbitrary among licensed maximum-walk cuts; it need not equal the numerical minimum.

## 6. Existing depth-two branch: a>=9 and epsilon<=1

The independently accepted depth theorem gives, for a>=9 and m>=257,
~~~math
\sum_{t\in I_{2,-}}\frac1{X_t}
>\frac1{40}\sum_t\frac1{X_t}>0.
~~~
Since s lies in (1/2,3/5), floor(2s)=1. Thus
~~~math
\boxed{a\ge9,\quad\epsilon\le1
\quad\Longrightarrow\quad
X_0<\frac{4R-1}{5}.}
\tag{SD5}
~~~

In particular the FALCON11/12 nearcritical seam-high a>=9 alternative is absent for all periods. This improves the checked CFO-limited seam-low consequence without using the CFO coincidence theorem. It also excludes equality X0=L_R in this branch.

## 7. Depth-four positivity by exact rational bounds

For general depth k, the accepted successor-floor coefficient is
~~~math
\widehat\delta_{a,k}(m)
=\frac{m}{m+1}A_k
-\frac{3-2A_k}{2^{a+1}-2}
-\frac{1755}{844a},
\qquad
A_k=\frac{38}{65}(2/3)^k.
~~~
Its positivity yields harmonic mass greater than $\widehat\delta$ times the total harmonic mass in I_(k,-).

At k=4,
~~~math
A_4=\frac{608}{5265}.
~~~
For m>=257 and a>=20, the first term is bounded below by
~~~math
\frac{257}{258}\frac{608}{5265}
=\frac{156256}{1358370}
>\frac{23}{200}.
~~~
The exact cross-product difference is
~~~math
156256\cdot200-1358370\cdot23=8690>0.
~~~
The final term satisfies
~~~math
\frac{1755}{844a}\le\frac{351}{3376}<\frac{13}{125},
~~~
because $3376\cdot13-351\cdot125=13>0$. The middle term obeys
~~~math
0<
\frac{3-2A_4}{2^{a+1}-2}
<
\frac3{2^{21}-2}
<
\frac1{600000},
~~~
since $1800000<2097150$.

Combining,
~~~math
\widehat\delta_{a,4}(m)
>
\frac{23}{200}-\frac{13}{125}-\frac1{600000}
=\frac{6599}{600000}
>\frac1{100}.
\tag{SD6}
~~~
This is an exact analytic certificate, not a scan over parameters.

Therefore
~~~math
\sum_{t\in I_{4,-}}\frac1{X_t}
>\frac1{100}\sum_t\frac1{X_t}.
\tag{SD7}
~~~
If logarithmic weight is retained, the established pointwise conversion gives
~~~math
W(I_{4,-})>\frac{771}{77200}W>\frac1{101}W.
~~~
No separate closure budget is added by using the two equivalent weights.

## 8. Depth-four seam branch: a>=20 and epsilon<=2

For s in (1/2,3/5), floor(4s)=2. Applying SD4 to SD7 yields
~~~math
\boxed{a\ge20,\quad\epsilon\le2
\quad\Longrightarrow\quad
X_0<\frac{4R-1}{5}.}
\tag{SD8}
~~~

No assertion that a=20 is optimal is made. The purpose of the exact arithmetic above is to certify this one useful branch.

## 9. Uniform root bound without an epsilon cutoff

For any certified nonempty selected set I_(k,-), retain
$J_k=\lfloor ks\rfloor$. At its chosen phase, k<=t<=u-1.
Equation SD2 and X_t<=L_R imply
~~~math
X_0
<X_t\,2^{(t/u)\epsilon-J_k}
\le L_R\,2^{\epsilon(1-1/u)-J_k}.
~~~
Thus the unconditional quantitative corollary is
~~~math
\boxed{X_0<F_k:=
L_R\,2^{\epsilon(1-1/u)-J_k}.}
\tag{SD9}
~~~
This does not require epsilon<=J_k. When that inequality holds,
SD9 in particular implies the strict seam-low conclusion.

Because the actual minimum obeys m<=X0, SD9 gives
~~~math
L_R>m\,2^{J_k-\epsilon(1-1/u)}
~~~
and therefore
~~~math
\boxed{
R>\frac{5m\,2^{J_k-\epsilon(1-1/u)}+1}{4}.
}
\tag{SD10}
~~~
The strict sign remains valid when the canonical root happens to be
the numerical minimum, since m<=X0<F_k.

For the shifted-content corollary, additionally let a denote the exact
exponent-gap gcd, and put $Q=2^a-1$ and
$G=\gcd_t((X_t+1)/2)$. Use the already established SL facts
$G\mid Q$ and $A:=Q/G\mid D$. Since $2G\le X_0+1<F_k+1$,
~~~math
\boxed{
G<\frac{F_k+1}{2},\qquad
A=\frac QG>\frac{2Q}{F_k+1},\qquad A\mid D.
}
\tag{SD11}
~~~
These inequalities do not assume that the root is the minimum. The
exact-gcd or separately established G|Q premise is needed here; a
mere numerical lower bound on positive gaps does not supply it.

The new useful information is the canonical-root bound SD9. The
existing depth genealogy also supplies
$4\,3^kG\mid X_t+1$, hence $G\le(L_R+1)/(4\,3^k)$,
and the prior physical ancestry bound
$R+1\ge(5/4)(3/2)^k(m+1)$. Those same-packet bounds remain
available and may be stronger than the root-only corollaries. SD10–11
are not added as independent closure resources, and the MAC absorption
of the specified divisor A is not undone.

## 10. Scope and disposition

SD1–SD11 are accepted. The depth-two result uses an already audited same-cycle selected packet; the depth-four result is an exact specialization of its already audited general coefficient. Both preserve the actual cycle, the chosen canonical root, and the same strong-low threshold.

This excludes the stated seam-high branches, not all cycles or all alphabet gcds. It supplies no new independent determinant-divisibility gate; later MAC absorption of earlier specified-divisor claims remains respected. It does not transfer the result to an unrelated fixed-FR selected population.

The source-local gain is the period-free seam-low consequence obtained from a positive low packet with enough retained incoming depth. No numerical-minimum rooting, CFO period horizon, or independently chosen low-state witness is used.
