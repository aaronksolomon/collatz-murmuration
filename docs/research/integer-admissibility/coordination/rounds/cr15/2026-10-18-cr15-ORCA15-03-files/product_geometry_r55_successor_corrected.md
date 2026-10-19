# NFI1 — an ordinary integer in the necessary first-variation interval

Author: internal support `/root/product_geometry` to ORCA15.
Date: 2026-10-19 UTC.
Status: complete analytic candidate; **independent review required**. All BFS theorem and review files remain frozen. No numerical research run, search, formal execution, external job or publication is involved.

## 1. Outcome and exact difference from the frozen BFS carrier

NFI1 constructs an ordinary integer member with

```math
0<H(x)\le\frac{8b(x)^2}{\kappa q_{\min}^2},\qquad
b(x)=\max_j|x_j-q_j|,
\tag{NFI1.1}
```

on the same original native/PIN/moment/history/root convention as BFS3, also retaining R53 and the stated extra product digits. The upper bound uses the **realized maximum displacement of this very member**. The construction does not obtain it merely by enlarging a bound around a previously exhibited endpoint.

The source-error scale is genuinely larger than the frozen BFS3 scale: $b(x)=\Theta(\sqrt{\kappa N_{\mathrm{hist}}})$, with explicit constants below. NFI1 does **not** prove attainment in BFS3's old fixed $B_f=2^{16}fS_fN_{\mathrm{hist}}$ box. Section 7 isolates the missing bounded arithmetic spacing statement for that old box.

On the additional reference-profile sector $M/8\le q_j\le8M$, the same construction can simultaneously pay the **displayed adopted AOP-R55.2 lower bound**:

```math
\frac{V(x)}{3888M^3}<H(x)
\le\frac{8b(x)^2}{\kappa q_{\min}^2},\qquad
V(x)=\sum_j(x_j-q_j)^2.
\tag{NFI1.2}
```

No additional enlargement is needed for that branch. Neither conclusion is the full R55 condition. The exact remainder equality $H=\mathcal C$, tighter weighted curvature tests, ordinary product one, global distinctness and agreement of separately attached histories remain unpaid. No product sign is claimed in NFI1, and no real or integer intermediate-value inference is used.

## 2. Sources, unchanged interfaces and assumptions

The unchanged BFS sources are:

- `support03/product_geometry_pass03.md`, SHA-256 `dc153c45f76a4acd17316e7f523618f4639d72c73cdcde7f216aacf245fbd621`; its §§2–7 have the pinned arithmetic-agent independent acceptance.
- `support03/product_geometry_bfs_future.md`, SHA-256 `6def6719aded6e70d96fdf0be0ed5c5a67a7879d7a429a9c1802972949e9f704`.
- `support03/product_geometry_bfs_root.md`, SHA-256 `afe473ae2a7b24060412c30ae5bb3e88d6c9f498cda4d31cdc5548c009d4544b`; BFS2/BFS3 have the independent continuation-agent delta receipt, SHA-256 `4117aab6ac36421d2c095d066b651025800ad0666d376a3272d9d2e1d15c632b`.

Retain one original canonically rooted binary word, its rational periodic profile, mechanical root and original caps. Assume

```math
e_j\in\{1,2\},\quad 0<\eta=n-u\log_2 3\le1,\quad
K,F\ge1,\quad m\ge0,\quad T\ge1,
```

```math
J=\{-F,\ldots,K\}\pmod u,\quad f=K+F+1,\quad
K+F<u,\quad u\ge6(f+1).
```

For this successor only, abbreviate the already defined history quantities as

```math
Q=3^K2^{2(F-1)},\quad h=3^m,\quad N=Qh,\quad
A=\max\{4^K,(3/2)^F\},\quad
S=\left\lceil4(9/4)^f\right\rceil,
\quad\kappa=\frac1{3(2^\eta-1)}.
```

The symbol $Q$ in this note is the common native history scale, never $q_{\min}$ or a new global conserved quantity. Impose the sufficient threshold

```math
\boxed{\kappa>2T+2^{36}AfS^2N.}
\tag{NFI1.3}
```

This strengthens BFS3's stated basin allowance from $T$ to $2T$, while using its same large structural price. Define

```math
R=\left\lceil\sqrt{\frac{\kappa h}{Q}}\right\rceil,
\qquad B=16QR.
\tag{NFI1.4}
```

For the general branch set $\beta=0$. For the additional reference-box branch assume

```math
M/8\le q_j\le8M\quad\hbox{for every }j
\tag{NFI1.5}
```

and set

```math
\beta=\frac{uB^2}{3888M^3}.
\tag{NFI1.6}
```

All scalars whose floors or ceilings are used have exact definitions. In particular $\kappa=3^{u-1}/(2^n-3^u)$ and every derivative weight is rational. No numerical approximation or arithmetic search is required.

## 3. Size facts paid by the one threshold

The elementary bounds $4^K\ge4K$, $(3/2)^F\ge F$, and $A\ge4$ imply $f\le2A$. Also

```math
A\le4^{f-1},\qquad S^2\ge16(81/16)^f>16\cdot4^f>64A.
```

Consequently NFI1.3 implies both

```math
\kappa>2^{24}f^2S^2N,
\qquad \kappa>(192A)^2N.
\tag{NFI1.7}
```

It follows that

```math
R\ge4096fSh,\qquad
\sqrt{\frac{\kappa h}{Q}}\le R
\le2\sqrt{\frac{\kappa h}{Q}},\qquad
B\le32\sqrt{\kappa N}.
\tag{NFI1.8}
```

The square root exceeds one, so the elementary ceiling upper bound applies. In particular $R\ge16f$ and $R\ge4$.

The actual physical allowance is

```math
3AB\le96A\sqrt{\kappa N}<\kappa/2,
\qquad T+3AB<\kappa,
\tag{NFI1.9}
```

using both inequalities in NFI1.3/NFI1.7. Since $q_{\min}>\kappa$ and $A\ge4$, all source errors below $B$ lie well inside $q_{\min}/2$, as required for the convex remainder bound.

On the reference-box branch, the reference reciprocal bound gives

```math
\frac{u}{8M}\le\sum_j\frac1{q_j}\le\frac2\kappa,
\qquad \frac{\kappa u}{M}\le16.
```

Because $q_{\min}\le q_0\le M$ and $B^2\le1024\kappa N$,

```math
0\le\beta
\le\frac{1024\cdot16}{3888}\frac{N}{M^2}
<\frac{5N}{q_{\min}^2}.
\tag{NFI1.10}
```

This also holds in the general branch, where $\beta=0$.

## 4. Integer construction inside the enlarged, genuinely occupied box

### 4.1 Unchanged group totals, wider integer rounding

Keep BFS3's specific lower native representatives $a_j$, their fractions $\theta_j=(q_j-a_j)/(2^{e_j+1}Q)$, and the same two compatible integer exponent-group parameter totals. Freeze $k_j=0$ on $J$ and use $x_j=a_j+2^{e_j+1}Qk_j$ on its complement $I$.

BFS3's explicit real feasible point for the two group totals has nonroot parameters in $[-1/2,f+3/2]$ and first variation of absolute value at most $32fQ/(3q_{\min}^2)$. Use that same feasible point, but intersect the two group-total equations and its first-variation equation with the **larger** mutable box $[-R,R]^{u-f}$.

At an extreme point at most three coordinates are interior. Round the at most three fractional coordinates while preserving their integer group sum exactly, as in BFS1/BFS3. This is legitimate for every integer $R$: the endpoints remain integers, all fractional coordinates lie in one exponent group, and the rounding changes each state by less than $8Q$.

The resulting ordinary integer vector $b_0$ has

```math
|H(b_0)|\le\frac{20fQ}{q_{\min}^2},\qquad
|b_{0,j}-q_j|\le8Q(R+1),\qquad
\left|\sum_j(b_{0,j}-q_j)\right|\le6Q.
\tag{NFI1.11}
```

At least $u-f-3$ mutable parameters remain at endpoints $\pm R$. Their displacement magnitudes are at least $4Q(R-1)$.

### 4.2 Same ordinary product-digit lift

BFS3's same-current, opposite-predecessor pair still lies in $I$. Apply its centered integer lift modulo $h=3^m$. This preserves the two group totals, all frozen coordinates and native histories. It gives an ordinary vector $\widehat b$ such that

```math
\Pi(\widehat b)\equiv1\pmod{3^{K+m}},\qquad
|H(\widehat b)|\le\frac{24fN}{q_{\min}^2},
```

```math
|\widehat b_j-q_j|\le8Q(R+1)+4N.
\tag{NFI1.12}
```

The bound $4N$ is the maximum native step $8Q$ times the centered parameter magnitude $(h-1)/2$. No local-field point is declared an ordinary bounded point without this explicit representative and its paid size.

### 4.3 Discrete first-variation rounding, with no product-sign assertion

Use BFS3's second mutable pair, with the same current exponent, reference values $q_{\rm lo}<q_{\rm hi}$, and common native period $d\in\{4Q,8Q\}$. Its proved derivative difference satisfies

```math
\gamma=\omega(q_{\rm lo})-\omega(q_{\rm hi})
>\frac1{256S q_{\min}^2},\qquad
\omega(v)=\frac1{v(3v+1)}.
\tag{NFI1.13}
```

Set $c=dh\gamma>0$ and choose the **ordinary integer**

```math
t=1-\left\lceil\frac{H(\widehat b)-\beta}{c}\right\rceil.
\tag{NFI1.14}
```

Increase the low-reference coordinate by $dht$ and decrease the high-reference coordinate by the same amount. The final vector $x$ remains ordinary integer and satisfies

```math
\boxed{\beta<H(x)\le\beta+c,\qquad
c\le\frac{8N}{3q_{\min}^2}.}
\tag{NFI1.15}
```

Indeed $a+1-\lceil a\rceil\in(0,1]$ for every real $a$, including integer $a$. The final step is linear in $H$ itself; it makes no claim about an intermediate product value.

The correction size is bounded by

```math
dh|t|\le\frac{|H(\widehat b)-\beta|}{\gamma}+dh
\le256S(24f+5)N+8N
<8192fSN,
\tag{NFI1.16}
```

using $f\ge3$ and NFI1.10–13. The sum of the baseline and both corrections is therefore

```math
|x_j-q_j|\le8QR+8204fSN<11QR<B.
\tag{NFI1.17}
```

The final correction preserves the root window, both exponent-group totals, all native/future classes and product modulo $3^{K+m}$, because it is an opposite pair of full native steps multiplied by $h$. The two correction pairs may overlap; the error estimates already allow that.

## 5. Same-vector gates and the realized-error interval

At most four coordinates were touched after the extreme-point rounding. Hence at least

```math
u-f-7\ge5f-1\ge14
```

mutable endpoint coordinates are unchanged in $x$. Each has displacement magnitude at least

```math
4Q(R-1)\ge3QR.
```

Consequently the **realized** maximum source error obeys

```math
3QR\le b(x)<11QR,
\qquad
3\sqrt{\kappa N}\le b(x)<22\sqrt{\kappa N}.
\tag{NFI1.18}
```

This lower bound also guarantees total absolute displacement above $240Q$. Since the signed displacement sum remains at most $6Q$, both signs occur and

```math
\frac{\min(P_+,P_-)}{\max(P_+,P_-)}
\ge\frac{240-6}{240+6}=\frac{39}{41}.
```

The unchanged BFS common-box argument then pays both AOP-R53 mass-compensation inequalities on this member.

The reference bounds and NFI1.9 pay all assigned sources, actual outgoing terminals and declared $K$-past/$F$-future histories inside their original physical caps and above $T$. The same frozen interval $J$ pays **every declared phase-zero occurrence below $q_0\le M$**. The root is its original strict lower representative, so full joining is impossible; the exact moment rules out exactly one false join. At every false assigned seam, both sides retain the declared additional $F-1$ future exponents.

The same inherited first-loss bound for the deliberately nonclosing assigned root remains $F\le j_{\rm firstwrong}\le u-K-1$. Sources, terminals and future states are three-units. The oldest past state retains the same explicit extra-digit qualification as BFS3. No global distinctness or overlap agreement is claimed.

Finally, NFI1.18 and $Q^2R^2\ge\kappa N$ imply

```math
\frac{8b(x)^2}{\kappa q_{\min}^2}
\ge\frac{72N}{q_{\min}^2}.
```

On the general branch $0<H\le(8/3)N/q_{\min}^2$. On the reference-box branch,

```math
0<H(x)\le\beta+c<\frac{8N}{q_{\min}^2}.
```

Thus both branches prove NFI1.1 using the member's **actual** largest displacement. The uniform Taylor upper bound is valid because $b(x)<B<q_{\min}/2$.

For the reference-box branch, $B<\kappa/24\le M/24$ follows from NFI1.9, $A\ge4$, and $\kappa<q_{\min}\le M$. Hence $x_j,q_j\in[M/16,9M]$ and $M\ge16$. Moreover $V(x)\le uB^2$. Therefore

```math
\frac{V(x)}{3888M^3}\le\beta<H(x),
```

which is exactly the adopted AOP-R55.2 numerical lower screen on this same assignment. Together with the already proved upper, this establishes NFI1.2. Exact product still requires the particular remainder $\mathcal C(x)$ to equal $H(x)$; neither inequality asserts that equality or pays every sharper curvature inequality.

## 6. Word supply and strongest-prior comparison

The statement is pointwise for every original binary word satisfying its actual assumptions. The old upper-convergent growth choice for $K=F=m=\ell$ remains sufficient eventually after replacing its basin condition $u>6T$ by $u>12T$. Indeed the previously proved inequality

```math
(2\ell+1)\left(\frac{59049}{16}\right)^\ell
\le\frac{u}{3\cdot2^{43}}
```

makes $2^{36}AfS^2N<u/12$; then $2T<u/6$ gives NFI1.3 from $\kappa>u/3$. Proper depth and $u\ge12\ell+12$ remain explicit. This is growth across changing finite words and carriers, not an infinite local limit in a fixed physical box.

The additional reference-box predicate is source-typed. It is available on the R7 family in **OTTER15B/01 Entry 6**, exact Git blob `d7e0ae38be793ef1b55f3c6096dabc7ad3d0dde6`: $1/u\le\eta<6/u$, R2-good canonical height-two binary words, $u^2/36<M<u^2$, and $M/8\le q_j\le8M$. Its detuning and reference bounds are not imported into the unrestricted binary branch. On this typed R7 sector, $\kappa>u/18$ follows from $2^\eta-1\le\eta$ for $0<\eta\le1$, so fixed or sufficiently slow growing NFI1 depths satisfy the new threshold eventually.

R7 already owns the third signing coordinate, small first variation with large displacement variance, and positive product curvature. OTTER15B's new R7 theorem combines those resources with controlled actual loss and gives $\Theta(u)$ support for repairing its specific positive-product vector over arbitrary positive reals. Those mechanisms are **strongest prior**, not new consequences of NFI1.

NFI1's distinct claim is the explicit **ordinary integer first-variation rounding into the positive necessary band**, uniformly on its stated word domain, while paying every-center future/past histories, the frozen occurrence-root window, R53 and extra product digits. On the additional box branch it also pays the displayed AOP-R55.2 lower inequality on that same vector. Its wider parameter box and all physical costs are paid explicitly. It does not import R7's distinctness, true-block count, controlled wrong-exponent choice, positive product sign, or linear repair lower bound into this member.

The independent continuation review's R55 diagnosis remains unchanged for the original BFS endpoints. NFI1 is a successor with different actual displacements, not a correction to or reinterpretation of those endpoints. It cannot be described as surviving the full R55 potential condition, AOP-R60 exact native product, or global actual-history attachment.

## 7. What fails in the original fixed BFS3 box

Let $B_f=2^{16}fSN$ be the frozen BFS3 error bound and

```math
W_f=\frac{8B_f^2}{\kappa q_{\min}^2}.
```

For the original chosen same-current minimum-scale pair, its first-variation step is $c=dh\gamma$. BFS3 supplies

```math
c>\frac{N}{64S q_{\min}^2},
\qquad
\frac{W_f}{c}<\frac{2^{41}f^2S^3N}{\kappa}.
\tag{NFI1.19}
```

With $K,F,m$ fixed, the right side tends to zero along the inherited sufficiently close growing words. Thus this one pair's **guaranteed** gap is eventually larger than the requested fixed-box band. Rounding $H$ on that pair into $(0,c]$ cannot guarantee that the resulting point lies in $(0,W_f]$. This is a failure of that sufficiency argument, not an exclusion of the pair's actual offset or of the full box.

Choosing a much finer pair is not, by itself, enough. For a seed with variation $H_0$ and a same-current pair of weight difference $\gamma'>0$, full native step $d'h$, the direct integer rounding requires both

```math
d'h\gamma'\le W_f
```

and enough same-assignment displacement allowance for

```math
\frac{|H_0|}{\gamma'}+d'h.
\tag{NFI1.20}
```

Making $\gamma'$ smaller improves the mesh while worsening the guaranteed travel cost. The present $|H_0|=O(fN/q_{\min}^2)$ bound and the fixed $B_f$ allowance do not prove both requirements simultaneously. A favorable actual seed, controlled multi-pair rounding, or a stronger arithmetic approximation theorem might do so, but none has been established here.

The arithmetic issue is also inhomogeneous. On a fixed constructed group-total fiber, freeze the root window and each coordinate's residue modulo its native period times $h$. This is a sufficient subfiber for retaining the paid product digits. Choose a mutable reference phase in each exponent group. Its unrestricted first-variation image is an affine rational lattice

```math
H_0+g\mathbb Z,
\quad
g=\gcd_{\mathbb Q}
\left\{2^{e+1}Qh\bigl(\omega(q_i)-\omega(q_{\mathrm{ref},e})\bigr)\right\},
\tag{NFI1.21}
```

with the evident constant-image interpretation when all displayed differences vanish. Membership in $(0,W_f]$ requires the corresponding affine residue to meet that interval. Even when it does, realizing the value with coefficients lying in the physical fixed box is a separate requirement. A small rational gcd or a homogeneous short linear form supplies neither the needed affine offset nor bounded integer coefficients. This formula concerns this particular sufficient group-total/product-residue subfiber; a failure there is not a rejection of the larger moment/product carrier.

The extreme-point balancing argument controls the rounded $H$ error but gives no such bounded affine spacing theorem. Close reference pairs, many dimensions, real feasibility and arbitrarily many ternary digits therefore do not presently prove an ordinary member of the original $B_f$ interval. The fixed-box question remains open; NFI1's genuine larger-displacement alternative must stay explicitly separate.

## 8. Review and the earlier reduced-height alternative

NFI1 is submitted for noncoauthor semantic review. Its inherited BFS/UF3 premises retain their pinned independent receipts; review of this successor must focus on the wider parameter box, integer ceiling, realized-error upper screen, physical price and reference-box lower-screen branch.

BFS1 §8's coarse reduced outside-height argument was authored by this agent and is **author-only pending a separate noncoauthor receipt**. The earlier independent BFS1 ACCEPT covered §§2–7, not §8. A separate review has been requested from the arithmetic support agent. No author audit is relabeled independent, and no existing receipt is enlarged by implication.
