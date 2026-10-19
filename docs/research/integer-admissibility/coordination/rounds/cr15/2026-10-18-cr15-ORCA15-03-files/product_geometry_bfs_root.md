# BFS3 — one compensated, two-sided, root-admitted product straddle

Author: internal support `product_geometry` to ORCA15.
Date: 2026-10-18 (America/Los_Angeles).
Status: complete analytic candidate; **independent semantic review required**. No numerical research run, formal check, external job, identity claim or remote publication is involved.

Exact dependencies:

- BFS1: `support03/product_geometry_pass03.md`, SHA-256 `dc153c45f76a4acd17316e7f523618f4639d72c73cdcde7f216aacf245fbd621`.
- BFS2: `support03/product_geometry_bfs_future.md`, SHA-256 `6def6719aded6e70d96fdf0be0ed5c5a67a7879d7a429a9c1802972949e9f704`.
- UF3: `support03/actual-continuation-uf3.md`, SHA-256 `e04a37e8ceec13e42e90d017993dfe6d356e9f5b02da245715e090664a41deb0`, independently accepted before this conjunction.
- UF3-R: `support03/uf3-root-occurrences.md`, SHA-256 `cc45a3317449d8a8bd4f6a915807b1ae471062b41d186f76ac7251e7a5b21fa8`, independently accepted before this conjunction.

## 1. Exact outcome and domain

BFS3 pays UF3-R's every-occurrence root bound **on the same two ordinary integer assignments** that pay the BFS compensated product straddle, finite extra product precision, and actual two-sided center histories. Its alphabet remains binary. It is not an exact-product construction: the two displayed products are strictly greater and strictly smaller than one.

Retain one original canonically rooted cyclic binary word, its rational periodic profile $q_j$, original height labels $L_j$, mechanical root $M$, and physical caps $U_j=2^{L_j+1}M$. Fix integers $K,F\ge1$, $m\ge0$, and $T\ge1$, with

```math
e_j\in\{1,2\},\qquad
0<\eta=n-u\log_2 3\le1,\qquad K+F<u.
```

Set

```math
J=\{-F,-F+1,\ldots,K\}\pmod u,
\qquad f=|J|=K+F+1,
\qquad I=J^c,
```

and assume the sufficient count condition

```math
\boxed{u\ge6(f+1).} \tag{BFS3.1}
```

The set $J$ and its complement are each one original cyclic interval. The count condition implies $f<u$ and $u\ge12$.

Use the local quantities

```math
\kappa=\frac1{3(2^\eta-1)},\quad
Q_{\mathrm{hist}}=3^K2^{2(F-1)},\quad
A_{\mathrm{hist}}=\max\{4^K,(3/2)^F\},\quad
N_{\mathrm{hist}}=Q_{\mathrm{hist}}3^m,
```

```math
S_f=\left\lceil4(9/4)^f\right\rceil,\qquad
B_f=2^{16}fS_fN_{\mathrm{hist}}.
```

Assume

```math
\boxed{\kappa>T+2^{36}A_{\mathrm{hist}}fS_f^2N_{\mathrm{hist}}.}
\tag{BFS3.2}
```

Then there are two ordinary integer vectors $x^-,x^+$ with all of the following properties on each vector:

1. Every source belongs to the **specific original reference class**
   $x_j\equiv q_j\pmod{2^{e_j+1}Q_{\mathrm{hist}}}$, so it has the exact original outgoing valuation and prescribed incoming depth $K$.
2. At every center there is one attached actual history of $K$ past steps and $F$ future steps. Every state is above $T$ and below its own original physical phase cap. All sources, terminals and future states are odd three-units; only the oldest past state retains the separately stated extra-digit qualification.
3. Every center in $J$ is frozen at its greatest lower integer representative $a_j<q_j$. In particular $x_0=a_0<q_0\le M$.
4. **Every occurrence carrying phase label zero in every declared history** is strictly below $q_0\le M$.
5. The exact first moment is zero, $|\sum_j(x_j-q_j)|\le6Q_{\mathrm{hist}}$, and

```math
\frac{\min(P_+,P_-)}{\max(P_+,P_-)}\ge\frac{39}{41}.
\tag{BFS3.3}
```

   Hence every valid common-box AOP-R53 compensation inequality is satisfied.
6. The same global product obeys

```math
\Pi(x^\pm)\equiv1\pmod{3^{K+m}},\qquad
\Pi(x^-)>1>\Pi(x^+).
\tag{BFS3.4}
```

7. Every source error is at most $B_f$. Each vector has at least two false original joins. At every such seam both actual continuations have at least $F-1$ additional correct prescribed exponents, with the stated physical bounds.

The two vectors still need not agree on overlapping histories, be globally distinct, or follow one actual cyclic trajectory. The known full-endpoint failure of their assigned root is retained. For a three-unit oldest state, pay precision $K+1$, the enlarged root window and all changed constants, and retain $(K+1)+F<u$.

## 2. Balanced rounding with the entire root window frozen

Write $q_{\min}=\min_jq_j$, $p=\#\{e_j=1\}$ and $r=\#\{e_j=2\}$. From the same elementary estimates as BFS1 and BFS3.1,

```math
p>u/3-1\ge2f+1,\qquad
r-p>u/6\ge f+1.
\tag{BFS3.5}
```

In particular, each exponent group has mutable coordinates.

Set $d_j=2^{e_j+1}Q_{\mathrm{hist}}$ and choose $a_j$ as its greatest lower representative relative to $q_j$. Let $\theta_j=(q_j-a_j)/d_j\in(0,1]$. Freeze all parameters $k_j=0$ for $j\in J$ and write mutable states as $a_j+d_jk_j$.

Choose the same two group totals as in BFS1/BFS2: $S_1^*$ is nearest to the rational exponent-one total in its progression of step $4Q_{\mathrm{hist}}$, and $S_2^*=2S_1^*+2p+r$. Even-scale moment compatibility follows from UF3/BFS2 and gives integer parameter group totals $R_1,R_2$. As before, their differences from the full sums of the $\theta_j$ are a common number $\rho_*\in[-1/2,1/2]$.

Start with $k_j=\theta_j$ on $I$, and choose one mutable adjuster in each exponent group. Add

```math
\rho_*+\sum_{j\in J\cap G_i}\theta_j
```

to the group-$i$ adjuster. The point now has the two required group sums, while all frozen states remain $a_j$. Its mutable parameters lie in $[-1/2,f+3/2]$, hence inside $[-16f,16f]$.

The frozen displacement has total magnitude at most $8fQ_{\mathrm{hist}}$. The two adjusted mutable coordinates have total displacement magnitude at most $8(f+1)Q_{\mathrm{hist}}$. To see this bound, the sum of the two nonnegative frozen fractions is at most $f$, and adding the same $\rho_*$ to both makes the sum of their absolute values at most $f+1$. A loose total bound of $32fQ_{\mathrm{hist}}$ is therefore valid for $f\ge1$.

Let $H_*$ be this point's first variation $H=\sum_j\omega(q_j)(x_j-q_j)$. It satisfies $|H_*|\le32fQ_{\mathrm{hist}}/(3q_{\min}^2)$. Intersect the mutable box $[-16f,16f]^{u-f}$ with the two group-total equations and $H=H_*$. Choose an extreme point and round its at most three fractional coordinates exactly as in BFS1. Both integer group totals survive; the first-variation change is at most $8Q_{\mathrm{hist}}/q_{\min}^2$.

The resulting integer baseline $b$ obeys

```math
|H(b)|\le\frac{20fQ_{\mathrm{hist}}}{q_{\min}^2},\qquad
|b_j-q_j|\le136fQ_{\mathrm{hist}},\qquad
\left|\sum_j(b_j-q_j)\right|\le6Q_{\mathrm{hist}}.
\tag{BFS3.6}
```

At least $u-f-3$ mutable coordinates remain at box endpoints and have displacement magnitude at least $60fQ_{\mathrm{hist}}$. This argument keeps the frozen values throughout; no later scalar repair is allowed to change them.

## 3. A same-current transverse pair outside the frozen interval

Let $t$ be the number of cyclic $12$ transitions, also the number of $21$ transitions. If some current-exponent-two phase with predecessor one lies in $I$, it can be paired with a mutable current-exponent-two phase having predecessor two: the latter class has total size $r-t\ge r-p>f$, so it cannot lie entirely in $J$.

Otherwise every $12$ transition center lies in $J$, so $t\le f$. Some $21$ transition center must lie in $I$. If all such centers were also frozen, there would be no exponent change inside the contiguous mutable interval, so that interval would have one constant exponent. The other exponent population would then have size at most $f$, contrary to BFS3.5. The mutable $21$ center can be paired with a mutable $11$ center, because the latter class has size $p-t\ge p-f>f$.

Thus there are always two mutable phases with the same current exponent and opposite predecessor parity. Their equal-and-opposite native steps preserve both group totals and all frozen coordinates. The normalized product derivative is a unit modulo three, including the extra common dyadic factor as in BFS2.

Choose the centered lift modulo $3^m$ on this pair. The new vector $\widehat b$ has the same frozen values and exact totals, and satisfies

```math
\Pi(\widehat b)\equiv1\pmod{3^{K+m}},\qquad
|\widehat b_j-q_j|\le140fN_{\mathrm{hist}},\qquad
|H(\widehat b)|\le\frac{24fN_{\mathrm{hist}}}{q_{\min}^2}.
\tag{BFS3.7}
```

Contiguity of the frozen window matters to this same-current pair lemma. It is not asserted for an arbitrary frozen set merely from its cardinality. The separate arithmetic-route bounded-order lemma is broader in that respect but does not automatically preserve the two group totals used here.

## 4. A smoothing pair at the mutable minimum and its paid scale

Put $q_I=\min_{j\in I}q_j$. There are two mutable phases with the same current exponent and reference values satisfying

```math
q_I\le q_{\mathrm{lo}}<q_{\mathrm{hi}}<2q_I,
\qquad q_{\mathrm{hi}}-q_{\mathrm{lo}}\ge q_I/8.
\tag{BFS3.8}
```

For the proof, let $a\in I$ attain $q_I$. If at least two preceding positions lie in the mutable interval, minimality within that interval forces their exponents to be $22$, just as in BFS1. They give the same explicit pair $(16q_I-7)/9,(4q_I-1)/3$.

If fewer than two preceding positions are mutable, $a$ is one of the first two positions of $I$. Since $|I|\ge5f+6\ge11$, at least three following positions are mutable. The minimum's current exponent is one. If the next is one, use those two phases. If the next is two, the following current exponent must be one, since another two would produce $(27q_I+23)/32<q_I$ at the next still-mutable position. This gives the same second option as BFS1. All pair phases remain in $I$.

The mutable minimum has the bound

```math
q_I\le2(3/2)^f q_{\min}. \tag{BFS3.9}
```

If a global minimum is mutable this is immediate. Otherwise proceed forward from a global minimum until first entering $I$, in at most $f$ steps. The bound $z\mapsto(3z+1)/2$ dominates every binary step and gives a value at most $(3/2)^f(q_{\min}+1)-1<2(3/2)^f q_{\min}$. This argument uses the original reference and does not reroot it.

BFS1's derivative estimate at the pair yields

```math
\omega(q_{\mathrm{lo}})-\omega(q_{\mathrm{hi}})
>\frac1{256q_I^2}
\ge\frac1{256S_fq_{\min}^2}.
\tag{BFS3.10}
```

Here BFS3.9 gives $q_I^2\le4(9/4)^f q_{\min}^2\le S_fq_{\min}^2$. This is the exact exponential price for reaching a useful product gradient outside the frozen interval.

## 5. Final corrections, all root occurrences, and compensation

Let the pair in §4 have current exponent $e_{\mathrm{s}}$, native period $d_{\mathrm{s}}=2^{e_{\mathrm{s}}+1}Q_{\mathrm{hist}}$, and put

```math
A_f=4096 fS_f d_{\mathrm{s}}3^m,
\qquad v_f=A_f(\mathbf e_{\mathrm{lo}}-\mathbf e_{\mathrm{hi}}),
\qquad x^+=\widehat b+v_f,\quad x^-=\widehat b-v_f.
```

These integer steps preserve both group totals, every frozen value, the entire finer native class, and product modulo $3^{K+m}$. Their magnitude is at most $32768fS_fN_{\mathrm{hist}}$, so

```math
|x_j^\pm-q_j|\le140fN_{\mathrm{hist}}
+32768fS_fN_{\mathrm{hist}}<B_f.
```

BFS3.10 and $d_{\mathrm{s}}\ge4Q_{\mathrm{hist}}$ give first-variation changes greater than $64fN_{\mathrm{hist}}/q_{\min}^2$. Therefore

```math
H(x^+)\ge\frac{40fN_{\mathrm{hist}}}{q_{\min}^2},\qquad
H(x^-)\le-\frac{40fN_{\mathrm{hist}}}{q_{\min}^2}.
```

The same curvature bound used by BFS1 is

```math
0\le\mathcal C(x^\pm)
\le\frac{8B_f^2}{\kappa q_{\min}^2}
<\frac{fN_{\mathrm{hist}}}{2A_{\mathrm{hist}}q_{\min}^2}
\le\frac{fN_{\mathrm{hist}}}{8q_{\min}^2}.
```

This proves both exact product signs in BFS3.4.

At most four mutable coordinates are touched after the balanced rounding. At least $u-f-7$ box endpoints therefore remain unchanged. BFS3.1 gives $u-f-7\ge5f-1\ge4$, so

```math
P_++P_-\ge60fQ_{\mathrm{hist}}(u-f-7)
\ge240Q_{\mathrm{hist}},\qquad
|P_+-P_-|\le6Q_{\mathrm{hist}}.
```

This proves BFS3.3, and BFS1's global-minimum successor argument gives the required common-box coefficient below $2/3$.

All declared histories retain their original phase caps and basin because BFS3.2 is stronger than $\kappa>T+3A_{\mathrm{hist}}B_f$. The dyadic and ternary class arguments in BFS2 supply the actual ordinary two-sided histories. For the stronger numerical root condition, a declared occurrence at phase zero has center $j$ with $j+s=0\pmod u$ for some $-K\le s\le F$. Exactly those centers lie in $J$. They are all frozen below their references; positive affine propagation in either direction makes the occurrence strictly smaller than $q_0\le M$. Its positivity was already paid by the physical bound. This proves the every-occurrence claim on the same vectors.

All assigned joins cannot close because $x_0=a_0<q_0$. Exactly one false join would contradict the exact moment. The actual delayed-continuation and same-root first-wrong-valuation statements of BFS2/UF3 remain valid; the assigned root and finer reference class are unchanged, and BFS3.2 is stronger than their threshold. In particular

```math
F\le j_{\mathrm{first\ wrong}}\le u-K-1
```

for that one actual root orbit, with all correct-prefix states and the source at its first wrong step still physically admitted. This is an endpoint-derived statement for the deliberately nonclosing root, not a theorem selecting or excluding every genuine root.

## 6. All three depths can still grow

For $0<\eta<1/u$, the same sufficient condition is $u>6T$ together with

```math
A_{\mathrm{hist}}fS_f^2Q_{\mathrm{hist}}3^m
\le\frac{u}{3\cdot2^{38}},
```

and the displayed count/proper-history guards. Then the threshold term is at most $u/12$ while $T<u/6<\kappa$.

For an explicit scale take $K=F=m=\ell$, so $f=2\ell+1$. Since $S_f\le5(9/4)^f$,

```math
A_{\mathrm{hist}}fS_f^2Q_{\mathrm{hist}}3^m
<32f\left(\frac{59049}{16}\right)^\ell.
```

Thus, with $G=59049/16$, it is sufficient that

```math
(2\ell+1)G^\ell\le\frac{u}{3\cdot2^{43}},
\qquad u\ge12\ell+12.
```

For example, once positive and within the count guards,

```math
\ell(u)=\left\lfloor
\log_G\left(\frac{u}{3\cdot2^{43}(\log u)^2}\right)
\right\rfloor
```

is sufficient for all sufficiently large $u$. Indeed $G>e^4$, so $2\ell+1\le\log u$ eventually, and the extra $(\log u)^2$ denominator pays that factor. Hence $\ell=\log u/\log G-O(\log\log u)$ tends to infinity on the inherited upper-convergent binary supply. This is a conservative sufficient rate, with no claim of optimality or a finite first admissible source row.

## 7. Review and frontier disposition

The new delicate points relative to BFS2 are the two mutable-pair lemmas outside a contiguous frozen interval and the factor $S_f^2$ in the physical/curvature price. The group-total rounding remains rank three even though many centers are frozen. Frozen values are never changed by either product correction.

BFS3 is a same-assignment conjunction; it does not combine properties of different witnesses by naming them together. It specializes the prior all-bounded-alphabet constructions to a binary sector and pays the stronger threshold. It still does not retain IAHS-R6's selected-family global distinctness and long true internal blocks, or construct a globally consistent cyclic history.

Exact ordinary product remains the first arithmetic equality not attained. Both displayed vectors have strict nonzero log-product signs. No infinite ternary limit at a fixed finite physical interval is supplied. The actual target need not share the deliberately frozen nonzero root displacement, and the inherited first-loss statement is not a generic exclusion.
