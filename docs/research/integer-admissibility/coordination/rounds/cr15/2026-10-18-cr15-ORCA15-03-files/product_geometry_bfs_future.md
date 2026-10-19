# BFS2 — paid future cylinders on the compensated product-straddling pair

Author: internal support `product_geometry` to ORCA15.
Date: 2026-10-18 (America/Los_Angeles).
Status: complete analytic delta proof; **independent semantic review required**.
No reserved identity, remote publication, numerical research run, formal check, installation or external job is involved.

Exact dependencies:

- BFS1 source `/workspace/scratch/ab29802e6911/support03/product_geometry_pass03.md`, 26,576 bytes, SHA-256 `dc153c45f76a4acd17316e7f523618f4639d72c73cdcde7f216aacf245fbd621`, especially §§2–7. Its proof remains unchanged.
- Independently accepted UF3 source `/workspace/scratch/ab29802e6911/support03/actual-continuation-uf3.md`, 26,352 bytes, SHA-256 `e04a37e8ceec13e42e90d017993dfe6d356e9f5b02da245715e090664a41deb0`, especially §§1.3–1.4 and §4. Its independent acceptance does not automatically review the present conjunction.

## 1. Statement and scope

Retain BFS1's same original canonically rooted binary word, rational profile, mechanical root and original phase caps. Fix integers $K\ge1$, $F\ge1$, $m\ge0$ and $T\ge1$, with

```math
e_j\in\{1,2\},\qquad
u\ge12,\qquad K+F<u,\qquad
0<\eta=n-u\log_2 3\le1.
```

Set

```math
Q_{\mathrm{hist}}=3^K2^{2(F-1)},\qquad
A_{\mathrm{hist}}=\max\{4^K,(3/2)^F\},\qquad
N_{\mathrm{hist}}=Q_{\mathrm{hist}}3^m,
```

and assume

```math
\boxed{\kappa>T+2^{36}A_{\mathrm{hist}}N_{\mathrm{hist}}.}
\tag{BFS2.1}
```

Then the BFS1 construction can be performed on the specific finer reference classes

```math
x_j\equiv q_j\pmod{2^{e_j+1}Q_{\mathrm{hist}}}
=\pmod{3^K2^{2(F-1)+e_j+1}}.
\tag{BFS2.2}
```

It produces two ordinary integer assignments $x^-$ and $x^+$ with the following **joint** properties:

- Original native outgoing valuations, exact first moment, and the same fixed assigned root $a_0<q_0\le M$.
- At each center, one genuine attached history of $K$ prescribed past steps and $F$ prescribed future steps. Every state of that finite history is above $T$ and below its own original physical phase cap.
- Both AOP-R53 compensation inequalities, with the stronger ratio bound $\min(P_+,P_-)/\max(P_+,P_-)\ge39/41$.
- The same global product congruence $\Pi(x^\pm)\equiv1\pmod{3^{K+m}}$, together with the exact ordinary signs $\Pi(x^-)>1>\Pi(x^+)$.
- Uniform source error $|x_j^\pm-q_j|\le2^{16}N_{\mathrm{hist}}$, and at least two false original indexed joins in each assignment.

Neither vector has product exactly one. Distinctness and agreement between the histories of different centers remain unproved. The assigned numerical root cap is paid; a separate occurrence carrying phase zero is only guaranteed its physical cap $U_0=2M$. This does not incorporate UF3-R's frozen root window. The oldest past state has the same extra-digit qualification as UF3/BFS1: applying the construction with $K+1$ and paying that new modulus, amplification and the guard $(K+1)+F<u$ makes every state of the demanded depth-$K$ past a three-unit.

## 2. Exact adaptation of the BFS1 construction

The proof changes the common lattice scale from the odd number $\zeta=3^K$ to the possibly even number $Q_{\mathrm{hist}}$. The ternary PIN depth itself remains $K$.

### 2.1 The moment and group-total rounding survive the even scale

Let $a_j$ be the greatest member of the exact class BFS2.2 strictly below $q_j$, and freeze $x_0=a_0$. Because the reference denominator $D$ is coprime to $2Q_{\mathrm{hist}}$, the native terminal of $a_j$ differs from $q_{j+1}$ by a multiple of $2Q_{\mathrm{hist}}$ in the corresponding localized ring. The assigned next source has the same property. Their difference is an ordinary integer and hence is divisible by $2Q_{\mathrm{hist}}$. Thus $\mathcal M(a)\in2Q_{\mathrm{hist}}\mathbb Z$, exactly as proved in UF3 §1.3.

BFS1 §4 therefore applies verbatim with the new scale: choose an exponent-one group total nearest the reference total, and set the exponent-two total by $S_2=2S_1+2p+r$. The congruence compatibility is modulo $8Q_{\mathrm{hist}}$. The three-constraint box and rounding produce an integer vector with

```math
|H(b)|\le\frac{20Q_{\mathrm{hist}}}{q_{\min}^2},\qquad
|b_j-q_j|\le136Q_{\mathrm{hist}},\qquad
\left|\sum_j(b_j-q_j)\right|\le6Q_{\mathrm{hist}}.
```

At least $u-4$ untouched box endpoints have displacement magnitude at least $60Q_{\mathrm{hist}}$. No parity step in this rounding requires the common scale to be odd.

### 2.2 Product digits retain a unit derivative

Use the same nonroot equal-current-exponent pair with opposite predecessor parity as in BFS1 §5. Its opposite steps are now $2^{e_*+1}Q_{\mathrm{hist}}t$. They preserve both exponent-group totals and the whole finer class BFS2.2.

The normalized product function is still divided by $3^K$. Its linear coefficient modulo three is multiplied by $Q_{\mathrm{hist}}/3^K=2^{2(F-1)}$, a three-unit. The simple ternary lift therefore remains valid. Choose the centered representative modulo $3^m$, whose magnitude is at most $(3^m-1)/2$. The corrected vector has

```math
\Pi(\widehat b)\equiv1\pmod{3^{K+m}},\qquad
|\widehat b_j-q_j|\le140N_{\mathrm{hist}},\qquad
|H(\widehat b)|\le\frac{24N_{\mathrm{hist}}}{q_{\min}^2}.
```

The native parameter is an ordinary integer; its later physical admission follows from BFS2.1, not from its ternary residue.

### 2.3 Preserve digits while forcing both product signs

The minimum-scale smoothing pair of BFS1 §6 depends only on the original rational binary word, so it is unchanged. Use its opposite steps with magnitude
$4096\cdot2^{e_{\mathrm{s}}+1}Q_{\mathrm{hist}}3^m$. This preserves the finer reference classes, both group totals, and product modulo $3^{K+m}$.

The final source error is below $B=2^{16}N_{\mathrm{hist}}$, and the first variations have opposite signs with magnitude at least $40N_{\mathrm{hist}}/q_{\min}^2$. BFS1's reference reciprocal-sum bound and curvature estimate remain unchanged:

```math
0\le\mathcal C(x)\le\frac{8B^2}{\kappa q_{\min}^2}
<\frac{N_{\mathrm{hist}}}{2A_{\mathrm{hist}}q_{\min}^2}
\le\frac{N_{\mathrm{hist}}}{8q_{\min}^2}.
```

The last inequality uses $K\ge1$, hence $A_{\mathrm{hist}}\ge4$. Therefore the exact product signs persist. At least $u-8$ large box endpoints are untouched by the two pair corrections. Their mass and the conserved group totals give exactly the same $39/41$ compensation ratio.

This is one construction with one finer lattice. It does not splice independently chosen BFS1 and UF3 witnesses.

## 3. Actual histories and physical admission

For a forward prefix of $s\le F$ steps beginning at phase $j$, its exponent sum is at most $e_j+2(F-1)$. Class BFS2.2 consequently supplies one dyadic digit beyond the full prefix sum. Every prescribed affine future value is an ordinary odd integer, so each outgoing exponent is actual. For a past of length at most $K$, the ternary class supplies the integral inverse itinerary. The two histories attach at the same center.

The exact errors are

```math
z_s^{(j)}-q_{j+s}=\frac{3^s}{2^{N_{j,s}}}(x_j-q_j),
\qquad
z_{-s}^{(j)}-q_{j-s}=\frac{2^{N_{j-s,s}}}{3^s}(x_j-q_j).
```

Their magnitudes are at most $A_{\mathrm{hist}}B$. BFS2.1 is stronger than $\kappa>T+3A_{\mathrm{hist}}B$, so every displayed source, future, past and terminal remains strictly between the original basin threshold and its original phase cap. Forward states are three-units, while the oldest past state retains its stated exception.

At any false assigned join, the actual terminal from the preceding center and the assigned next source both follow at least $F-1$ further prescribed actual valuations, with the stated physical admission. They are different starting integers and are not being identified as one global orbit. Thus the delayed continuation phenomenon of UF3 now occurs on the same compensated, product-congruent, product-straddling pair.

### 3.1 Same-root proper first wrong valuation

The assigned root is exactly UF3's greatest lower representative in the same finer reference class. BFS2.1 is stronger than UF3's binary threshold because $2^{36}>3\beta_2$, where $\beta_2=191328$, and $3^m\ge1$. UF3 §4 therefore applies unchanged to that one actual root orbit:

```math
F\le j_{\mathrm{first\ wrong}}\le u-K-1.
```

All correct-prefix states and the source of the first wrong outgoing step remain above $T$ and below their original phase caps. This is the same endpoint-derived fact for the deliberately nonclosing root; the other source values do not affect its deterministic continuation. It is not a target-required uniform loss theorem for genuine roots.

## 4. An explicit three-depth growing supply

On $0<\eta<1/u$, use $\kappa>u/3$. It is sufficient that $u>6T$ and

```math
A_{\mathrm{hist}}Q_{\mathrm{hist}}3^m
\le\frac{u}{3\cdot2^{38}},
\qquad K+F<u.
```

For $K=F=m=\ell$, the left side equals $144^\ell/4$. Thus one may take

```math
\ell(u)=\left\lfloor\log_{144}\left(\frac{u}{3\cdot2^{36}}\right)\right\rfloor
```

once $\ell\ge1$ and $2\ell<u$. Every incoming depth, actual future depth and extra product depth then grows; total product precision is $2\ell$. The inherited upper-convergent binary supply ensures nonemptiness of the stated relaxation, without asserting survival of every source word under all other target exclusions.

## 5. Disposition and next implication

BFS2 combines the previously separate BF product-compensation and UF3 actual-future interfaces on one integer construction by paying one common modulus and one amplification bound. It specializes the word alphabet to binary, retains the larger quantitative threshold, and does not inherit the UF3-R occurrence-level root guarantee or the IAHS distinctness/long-true-block conjunction.

Exact ordinary product, globally consistent overlaps and true cyclic closure remain open. The two endpoints explicitly fail product equality. Their growing finite ternary precision is not an infinite-limit integer point at a fixed word. The next useful step remains an exact product/divisor/square admission on this same physical carrier, or a target-required obstruction on its variable outside histories.
