# Resonant Extension Theory Return — Repaired Transcript

Received: 2026-07-18  
Status: received theory; mathematically lossless transcription repair; unaudited  
Raw historical object:
[`../archive/resonant-extension-theory-return-2026-07-18.txt`](../archive/resonant-extension-theory-return-2026-07-18.txt)

This copy repairs damaged math delimiters, equation alignment, matrices,
heading levels, and obvious copied-rendering artifacts. It preserves the
mathematical claims, qualifications, proposed architectures, priorities, and
falsification tests of the received return. Repair is not endorsement or proof.

## Main conclusion

The exact results point to a single underlying object: **a rank-one integral extension class attached to the cyclic word**. The bridge/Green, Knight, and address/carry systems are three realizations of that class:

```math
\begin{array}{ccl}
\text{Archimedean realization} &:& \text{inverse/Green response and positive size},\\
\text{resonant arithmetic realization} &:& \text{Knight polynomial on }2^n=3^u,\\
\text{(2)-adic realization} &:& \text{parity-cylinder section and its carry/Bockstein}.
\end{array}
```
This is stronger than saying that the three coordinate systems are analogous. Two of the changes of coordinates can be written exactly, and the third is the real resolvent of the same cyclic operator. The packet’s statement that no low-complexity coordinate currently controls all three orders is therefore best understood as a missing **normal-form or inverse theorem for representatives of one obstruction class**, rather than evidence for three independent obstructions. 

---

## 1. The cyclic operator and the master obstruction class

For a fixed rooted word $w$, define the cyclic integer operator

```math
(A_wv)_j=2v_{j+1}-3^{w_j}v_j,
\qquad j\in\mathbb Z/n\mathbb Z.
```
Multiplying the profile recurrence by (2), and likewise multiplying the carry recurrence by (2), gives the exact diagram

```math
\boxed{
A_wX=w,\qquad
A_wR=w+2^n\kappa,\qquad
A_w\upsilon=-\kappa,\qquad
X=R+2^n\upsilon.
}
\tag{1}
```
Here $w$ on the right is the integer vector $(w_j)$. The first equation is the rational fixed profile, the second is the canonical parity-cylinder section, and the third is exactly the audited lift recurrence.   

The Smith form in the packet says

```math
\operatorname{coker}A_w\cong\mathbb Z/D\mathbb Z,
\qquad D=2^n-3^u.
```
Consequently there is exactly one obstruction class

```math
\mathfrak o(w):=[w]\in\operatorname{coker}A_w.
```
Because $A_w$ is invertible over $\mathbb Q$, its unique rational solution is $X$. Thus

```math
\mathfrak o(w)=0
\quad\Longleftrightarrow\quad
X\in\mathbb Z^n
\quad\Longleftrightarrow\quad
D\mid\rho_j,
```
which is the integer-cycle criterion. 

The address equation in (1) immediately yields, in the cokernel,

```math
\boxed{\mathfrak o(w)=-2^n[\kappa].}
\tag{2}
```
Since $D$ is odd, $2^n$ is a unit modulo $D$. Therefore

```math
[w]=0\quad\Longleftrightarrow\quad[\kappa]=0.
```
This explains conceptually why WU-R7 is a syzygy rather than an independent admissibility condition: the word polynomial and the signed-carry polynomial are two representatives of the same cyclic obstruction. WU-R7 should be regarded as the Knight-coordinate image of (2), with the specific polynomial gauges made explicit.

### The carry is a genuine Bockstein

There is a particularly clean interpretation of $\kappa$. Since $\det A_w=D$ is odd, $A_w$ is invertible modulo $2^n$. The vector $R$ is the unique solution of

```math
A_wr\equiv w\pmod{2^n}.
```
Choosing the canonical representatives $0\le R_j<2^n$ gives

```math
\kappa=\frac{A_wR-w}{2^n}.
```
Changing the integer lift $R\mapsto R+2^nz$ changes $\kappa$ by $A_wz$, so the class $[\kappa]\in\operatorname{coker}A_w$ is independent of the lift. It is precisely the connecting or Bockstein class of the mod-$2^n$ solution.

That distinction matters:

* $[\kappa]$ is the invariant arithmetic obstruction.
* The small-alphabet representative $\kappa_j\in\{0,1\}$ or $\{-2,-1,0,1\}$ contains extra dynamical information because it comes from the canonical representatives $R_j$.
* WU-R10–WU-R14 exploit the geometry of this canonical representative, not merely its cokernel class.

---

## 2. Integral admissibility as splitting a triangular monodromy extension

Represent the two branches by upper-triangular matrices

```math
B_0=
\begin{pmatrix}
1&0\\
0&2
\end{pmatrix},
\qquad
B_1=
\begin{pmatrix}
3&1\\
0&2
\end{pmatrix}.
```
Then the word product is

```math
M_w=B_{w_{n-1}}\cdots B_{w_0}
=
\begin{pmatrix}
3^u&\rho(w)\\
0&2^n
\end{pmatrix}.
```
Conjugating by the integral unipotent matrix

```math
N_x=
\begin{pmatrix}
1&x\\
0&1
\end{pmatrix}
```
gives

```math
N_x^{-1}M_wN_x
=
\begin{pmatrix}
3^u&\rho(w)-Dx\\
0&2^n
\end{pmatrix}.
```
Therefore

```math
\boxed{
D\mid\rho(w)
\quad\Longleftrightarrow\quad
M_w\text{ is integrally split by a unipotent conjugacy}.
}
\tag{3}
```
The rational fixed point $X=\rho/D$ is the real splitting. Integer admissibility asks whether that splitting exists over $\mathbb Z$.

This extension language is not merely decorative. It explains:

1. why the obstruction group has order $D$;
2. why rotation changes coordinates but not vanishing;
3. why the translation numerator is an extension class;
4. why the carry is a change-of-section cocycle;
5. why a syzygy module is a natural home for WU-R7.

The local operator $A_w$ is a cyclic resolution of the same triangular monodromy extension.

---

## 3. The correct adelic target is away from $2$ and $3$

A bare $\{2,3,\infty\}$-solenoid is slightly misaligned with the actual obstruction. Since $D$ is coprime to $6$, every candidate

```math
X=\frac{\rho}{D}
```
is already a $2$-adic and a $3$-adic integer. Thus $2$-adic and $3$-adic integrality alone cannot distinguish an integer from a noninteger candidate.

The more precise global target is

```math
\mathbb T^{(6)}
:=
\mathbb Q/\mathbb Z[1/6],
```
the prime-to-$6$ torsion group. Put

```math
\xi_w:=\frac{\rho(w)}{D}+\mathbb Z[1/6].
```
Because the additive term $w_j/2$ belongs to $\mathbb Z[1/6]$, it disappears in this quotient:

```math
\xi_{j+1}=3^{w_j}2^{-1}\xi_j.
```
After one circuit,

```math
\xi_0=3^u2^{-n}\xi_0,
\qquad\text{hence}\qquad
D\xi_0=0.
```
Since the reduced denominator of $X$ divides $D$ and is coprime to $6$,

```math
\boxed{
X\in\mathbb Z
\quad\Longleftrightarrow\quad
\xi_w=0\text{ in }\mathbb Q/\mathbb Z[1/6].
}
\tag{4}
```
Thus:

* the Knight class is a coordinate on the $D$-torsion fiber of this group;
* the address is a $2$-adic section of the rational point;
* the Green/profile data are its real representative;
* integer admissibility is zero-target hitting in the prime-to-$6$ torsion group.

This also explains structurally why finite parity-cylinder realizability is a non-mechanism: every finite word has a $2$-adic section, while the obstruction lives away from $2$ and $3$. 

---

## 4. Bridge order and Knight order are the same lifted cut-and-project coordinate

Let $j_t$ be the physical position of the $t$-th one. Then

```math
j_t=t+P(t).
```
Using the bridge reconstruction,

```math
P(t)=\left\lfloor\frac{tz}{u}\right\rfloor-L_t,
```
so

```math
\boxed{
j_t=\left\lfloor\frac{tn}{u}\right\rfloor-L_t.
}
\tag{5}
```
Now define the determinant height of the lattice point $(t,j_t)$:

```math
h_t:=nt-uj_t.
```
Substituting (5),

```math
\boxed{
h_t
=
zt-uP(t)
=
r_t+uL_t,
\qquad r_t=tz\bmod u.
}
\tag{6}
```
This gives an exact cut-and-project interpretation:

* $r_t$ is the internal coordinate modulo $u$;
* $L_t=\lfloor h_t/u\rfloor$ is the lift or winding number;
* $h_t$ is the single lifted coordinate from which both bridge and Knight data are recovered;
* the mechanical word is the fundamental-strip lift $0\le h_t<u$.

Thus $H_r=L_t$ is not an unrelated rearrangement. It is the graph of the winding number after the internal coordinates $r_t$ are put in increasing order. The bridge reconstruction and Knight order are two projections of the same lifted Christoffel path.  

### The holonomy calculation

Let $s_j$ be the number of ones before physical phase $j$, and define the cumulative multiplicative cocycle

```math
\beta_j=\frac{3^{s_j}}{2^j}.
```
At the $t$-th odd phase, $s_{j_t}=t$, so

```math
\beta_{j_t}=\frac{3^t}{2^{j_t}}.
```
The numerator is therefore

```math
F(L)
=
3^{u-1}\sum_{t=0}^{u-1}\beta_{j_t}^{-1}.
\tag{7}
```
In the coprime row, the Knight unit satisfies

```math
\gamma^u\equiv2,\qquad \gamma^n\equiv3\pmod D.
```
Consequently,

```math
\beta_{j_t}
\equiv
\gamma^{nt-uj_t}
=
\gamma^{h_t}
=
\gamma^{r_t+uL_t}
\pmod D.
```
Equation (7) becomes, up to the invertible factor $3^{u-1}$,

```math
F(L)\equiv
3^{u-1}\sum_t\gamma^{-(r_t+uL_t)}
=
3^{u-1}\mathcal P_L(\gamma)
\pmod D.
```
This derives the Knight polynomial directly from the lifted path.

At the real place, the mechanical odd position is

```math
j_t^{A}=\left\lfloor\frac{tn}{u}\right\rfloor,
```
so $j_t=j_t^A-L_t$ and hence

```math
\beta_{j_t}=2^{L_t}\beta^A_{j_t}.
```
Therefore the same holonomy sum gives the factor $2^{-L_t}$ in

```math
F(L)=\sum_t\omega_t2^{-L_t}.
```
The Green/weighted-mass transform and the Knight polynomial are thus, respectively, a real Laplace transform and a resonant character transform of the same lifted occupation data. The exact Green superposition in the packet is the real, off-resonance inverse of this local system.  

A natural common object is therefore the lifted internal-space measure

```math
\mu_L=\sum_{t=0}^{u-1}\delta_{h_t}
```
or, retaining the base residue,

```math
\widetilde\mu_L=\sum_{t=0}^{u-1}\delta_{(r_t,L_t)}.
```
The packet’s bridge and Knight quantities are transforms of this measure. The address/carry data decorate the corresponding physical path edges.

---

## 5. Universal toric geometry and the exact Knight ideal

Introduce formal variables $U,V$ and universal branch matrices

```math
B_0(U,V)=
\begin{pmatrix}
1&0\\
0&U
\end{pmatrix},
\qquad
B_1(U,V)=
\begin{pmatrix}
V&1\\
0&U
\end{pmatrix}.
```
Their word product has the form

```math
M_w(U,V)
=
\begin{pmatrix}
V^u&\Theta_w(U,V)\\
0&U^n
\end{pmatrix},
```
where

```math
\Theta_w(U,V)
=
\sum_{t=0}^{u-1}U^{j_t}V^{u-1-t}.
\tag{8}
```
At $(U,V)=(2,3)$, this is the rooted numerator $F(L)$.

The resonant divisor is

```math
U^n=V^u.
\tag{9}
```
On this divisor, the two diagonal characters coincide, so the upper-right entry becomes an extension class rather than something removable by an arbitrary splitting.

### Coprime normalization

When $\gcd(n,u)=1$, normalize the resonant curve by

```math
U=Y^u,\qquad V=Y^n.
```
Using $h_t=nt-uj_t$,

```math
\Theta_w(Y^u,Y^n)
=
Y^{n(u-1)}
\sum_tY^{-h_t}
=
Y^{n(u-1)}\mathcal P_L(Y).
\tag{10}
```
Now consider the zero-dimensional toric intersection algebra

```math
\mathscr K_{n,u}
=
\mathbb Z[Y,Y^{-1}]
\big/
\bigl(Y^u-2,Y^n-3\bigr).
\tag{11}
```
If $q_{\mathrm K}u-k_{\mathrm K}n=1$, then in this quotient

```math
Y=2^{q_{\mathrm K}}3^{-k_{\mathrm K}}.
```
Moreover,

```math
0=(Y^u)^n-(Y^n)^u=2^n-3^u=D.
```
Since $2$ and $3$ are units modulo $D$,

```math
\boxed{
\mathscr K_{n,u}\cong\mathbb Z/D\mathbb Z,
\qquad Y\longmapsto\gamma.
}
\tag{12}
```
The R47 criterion can therefore be sharpened conceptually to the exact ideal-membership statement

```math
\boxed{
D\mid F(L)
\quad\Longleftrightarrow\quad
\mathcal P_L(Y)
\in
\bigl(Y^u-2,Y^n-3\bigr)
\subset\mathbb Z[Y,Y^{-1}].
}
\tag{13}
```
This is stronger as a research formulation than the one-resultant gate. The resultant is only a norm or determinant consequence of exact membership in a two-binomial ideal.

### Noncoprime rows

If $d=\gcd(n,u)>1$, write $n=dn_0$, $u=du_0$. The resonance equation becomes

```math
\left(\frac{U^{n_0}}{V^{u_0}}\right)^d=1.
```
Over cyclotomic extensions it splits into components

```math
U^{n_0}=\zeta V^{u_0},
\qquad \zeta^d=1.
```
At $U=2,V=3$,

```math
D
=
\mathsf U^d-\mathsf V^d,
\qquad
\mathsf U=2^{n_0},\quad
\mathsf V=3^{u_0}.
```
The cofactor $S_d$ and the homogeneous cyclotomic factors in R48–R53 are precisely the evaluated nontrivial components of this resonance divisor. The defect polynomial $f(Y)$ is the componentwise Fourier coordinate of the block deviations. Thus coprime Knight order and noncoprime repeated-block arithmetic belong to one toric normalization picture, rather than two different theories. 

---

## 6. Green response as the resolvent; Knight arithmetic as its residue

There is also an operator-theoretic way to express the same relation.

Define the universal cyclic operator

```math
(\mathscr A_w(U,V)v)_j
=
Uv_{j+1}-V^{w_j}v_j.
```
Its determinant is, up to sign,

```math
\det\mathscr A_w(U,V)=U^n-V^u.
```
Away from resonance, its inverse is

```math
\mathscr A_w(U,V)^{-1}
=
\frac{\operatorname{adj}\mathscr A_w(U,V)}
{U^n-V^u}.
```
At the real point $(U,V)=(2,3)$, this is the profile/Green resolvent. On the resonant divisor $U^n=V^u$, the operator acquires a one-dimensional kernel and cokernel. Solvability is then the Fredholm orthogonality condition against the left nullvector; after toric normalization that period is $\mathcal P_L(Y)$.

So:

```math
\boxed{
\text{Green inverse}
=
\text{off-resonance resolvent},
\qquad
\text{Knight polynomial}
=
\text{residue/period on resonance}.
}
```
The pair

```math
\bigl(\mathscr A_w,\operatorname{adj}\mathscr A_w\bigr)
```
is a matrix factorization of $U^n-V^u$. This is a natural place to formulate the WU-R7 syzygy and any future module of bridge/carry relations.

Near-criticality has a precise interpretation here. The normalized monodromy

```math
\lambda=\frac{3^u}{2^n}=2^{-\epsilon}
```
is close to (1), so the real resolvent has a large nearly singular mode, while modulo $D$ the system is exactly resonant. The present program is studying the same rank-one mode in two specializations, but mostly with different notation.

---

## 7. What WU-R10–WU-R14 are saying in this framework

WU-R10–WU-R14 are best interpreted as rigidity results for the canonical Bockstein representative.

### WU-R10: birth of a nonzero integral lift

On the integral branch $\upsilon_j=k_j\in\mathbb Z_{\ge0}$. The transition

```math
k_j=0,\qquad k_{j+1}>0
```
can occur only through the distinguished odd overflow

```math
(w_j,\kappa_j,k_{j+1})=(1,-2,1),
```
and only when the residue lies in the top third of the $2^n$-cylinder. Thus support of the integral null-homotopy cannot start arbitrarily; it is born through a geometrically localized Bockstein event. 

### WU-R11: a Bockstein birth has Archimedean energy

A positive lift after $B$ forces a bridge rise of height $H_B$, and that rise produces a definite weighted loss. In the local-system picture, the canonical $2$-adic section can leave the real fundamental sheet only by creating a large excursion in the lifted cut-and-project coordinate.

### WU-R12: a high real section trivializes the terminal Bockstein

If the real profile remains sufficiently close to the mechanical extremizer, the terminal carry and lift vanish. This is a real-to-$2$-adic gluing theorem, but its required relative-floor input is not supplied by the fixed basin in terminal rows. 

### WU-R13: the first bridge defect is the first Hensel vertex

The first defect $p$ has cylinder depth

```math
e=\left\lfloor\frac{pn}{u}\right\rfloor-1.
```
When $e\ge B$, the actual integral splitting and the mechanical $2$-adic section agree through depth $B$. This is not merely a congruence accident; it is the first-stage Bockstein vanishing of the difference between the two sections.

### WU-R14: agreement of the local sections forces continuation

Once the length-$B$ prefix is mechanically pinned, parity-cylinder uniqueness forces the remainder to be the actual itinerary of the mechanical endpoint:

```math
W_*=U_{\mathrm{AB}}\operatorname{Itin}_{n-B}(H(U_{\mathrm{AB}})).
```
This is a local-to-global unique-continuation theorem for the extension splitting. 

The surviving problems are therefore exactly the places where the canonical Bockstein representative is not yet controlled: no scalable input for WU-R12, no bound on address continuation, no asymptotic control of the forced completion, and no classification of the early-depth branch. 

---

## New proof architecture I: the partial closure cocycle

The full torus-closure identity has a useful local version that appears capable of simplifying both WU-R14 and the early-depth branch.

For a finite word $U$ of length $m$, weight $k$, and a positive integer $x$ following $U$, define

```math
\boxed{
\mathscr E(U;x)
=
\log_2
\frac{2^mT_U(x)}{3^kx}
=
\log_2\left(1+\frac{\rho(U)}{3^kx}\right).
}
\tag{14}
```
It is positive whenever $U$ contains a one. It is also exactly additive:

```math
\mathscr E(UV;x)
=
\mathscr E(U;x)+\mathscr E(V;T_U(x)).
\tag{15}
```
For a full integer cycle,

```math
\mathscr E(w;x)=\epsilon.
\tag{16}
```
This is the partial-product version of the packet’s torus-closure equation. 

Equivalently, along every cyclic arc,

```math
0\le \mathscr E(U;x)\le\epsilon.
\tag{17}
```
This gives the exact multiplicative corridor

```math
\frac{3^k}{2^m}x
\le T_U(x)
\le
2^\epsilon\frac{3^k}{2^m}x.
\tag{18}
```
Thus a hypothetical cycle follows its homogeneous multiplicative cocycle to within the tiny factor $2^\epsilon$ at every phase, not merely after one full period.

## Late-depth branch

Under WU-R13, let $U$ be the length-$B$ mechanical prefix and put

```math
x=R(U),\qquad y=H(U),\qquad k=|U|_1.
```
A necessary condition for any completion with total weight $u$ is

```math
\boxed{
\mathscr E(U;R(U))
=
\log_2\frac{2^BH(U)}{3^kR(U)}
<\epsilon.
}
\tag{19}
```
Equivalently,

```math
\boxed{
\rho(U)
<
3^kR(U)(2^\epsilon-1).
}
\tag{20}
```
Or, in endpoint form,

```math
\frac{H(U)}{R(U)}
<
\frac{2^{n-B}}{3^{u-k}}.
\tag{21}
```
If (19) fails, the WU-R14 branch is excluded without constructing or analyzing the forced suffix. The prefix has already consumed the entire available closure budget.

This scalar may explain the observed “too few one-bits” phenomenon more conceptually. If a suffix of length $N=n-B$ and weight $v=u-k$ were to return $y$ to $x$, positivity of its translation term would require

```math
v\log_2 3
<
N+\log_2(x/y).
```
The difference between the right side and the required $v\log_2 3$ is exactly

```math
\epsilon-\mathscr E(U;x).
```
So the forced-completion odd-count issue is an endpoint closure-budget issue.

### Concrete theorem target

For the late-depth branch, the most direct target is

```math
\mathscr E\!\left(
U_{\mathrm{AB}}^{(B)};
R(U_{\mathrm{AB}}^{(B)})
\right)
\ge\epsilon
\tag{22}
```
for all sufficiently large cycle-facing upper approximants.

This involves only the deterministic mechanical cylinder pair $(R(U),H(U))$ and the row parameter $\epsilon$. It avoids an (n-B)-step Collatz continuation.

## Early-depth branch

Suppose the first-defect cylinder depth is $e<B$. The R17 cylinder and parity-cylinder uniqueness imply that the actual cycle word and mechanical word share the first $e$ physical parity bits. Let that common prefix be $U_e$, with residue $R_e$, numerator $\rho_e$, and weight $k_e$.

Write

```math
x=R_e+2^es,\qquad s\ge0.
```
Then the closure budget gives

```math
R_e+2^es

>

\frac{\rho_e}{3^{k_e}(2^\epsilon-1)}.
```
Hence

```math
\boxed{
s>
2^{-e}
\left(
\frac{\rho_e}{3^{k_e}(2^\epsilon-1)}
-R_e
\right).
}
\tag{23}
```
On the other hand $x\le m_A$, so

```math
s\le\frac{m_A-R_e}{2^e}.
\tag{24}
```
Equations (23)–(24) turn the early branch into an explicit **lift corridor** inside a parity-cylinder progression. This is much sharper than saying merely that $e<B$. It gives a quantitative minimum high-bit lift that the WU-R10 carry transducer must realize.

This appears to be the cleanest exact bridge between:

* the R17 address cylinder;
* the WU-R10 lift dynamics;
* the Archimedean row gap $\epsilon$;
* the mixed-radix cylinder pair.

---

## New proof architecture II: exact toric ideal membership, not one-resultant size

For coprime rows, admissibility is the exact Laurent-ideal condition (13):

```math
\mathcal P_L
\in I_{n,u},
\qquad
I_{n,u}=(Y^u-2,Y^n-3).
```
Thus one can seek an inverse theorem for legal Laurent sections of the toric complete intersection:

```math
\mathcal P_L(Y)
=
A(Y)(Y^u-2)+B(Y)(Y^n-3).
\tag{25}
```
The question becomes:

What must a legal exponent graph

```math
\{r+uH_r:0\le r<u\}
```

look like if its positive Laurent polynomial has a syzygy of the form (25)?

This is a more faithful arithmetic question than bounding a single resultant.

## Circuit and Graver-basis viewpoint

The currently excluded configurations look like low-complexity circuits of this relation:

* $L=0$;
* a singleton bridge;
* a single Knight interval;
* identical block defects on a proper subset of repeated blocks.

This suggests studying the Graver or circuit structure of the binomial ideal **after restricting to legal exponent graphs**. The important qualifier is legality. The unrestricted ideal has many syzygies; the question is whether a legal positive section can be a primitive syzygy.

A useful inverse theorem would say that every legal section in $I_{n,u}$ either:

1. contains a conformal circuit of one of the already excluded types; or
2. possesses a specific dilation/cyclotomic factorization; or
3. forces a quantitatively large carry or Hensel skeleton.

This would be an actual replacement for the unsupported idea of induction on physical support.

WU-R7 may be particularly useful here. It should provide a distinguished syzygy representation in which the auxiliary coefficients are controlled by the small carry alphabet. The task would not be to prove that the carry polynomial is sparse in general—WU-E1 rules out such a hope—but to classify the syzygy coefficients that can occur when the Bockstein has a nonnegative integral null-homotopy. 

## Complementary resultants and arithmetic intersection

For a polynomial representative $Q$, exact admissibility implies both

```math
D\mid
R_2(Q):=\operatorname{Res}(Q,Y^u-2)
```
and

```math
D\mid
R_3(Q):=\operatorname{Res}(Q,Y^n-3),
```
provided the resultants are nonzero.

Moreover, when $\gcd(n,u)=1$,

```math
\left|
\operatorname{Res}(Y^u-2,Y^n-3)
\right|
=
D.
\tag{26}
```
Thus $D$ is exactly the arithmetic intersection number of the two binomial divisors. Admissibility says that the divisor $Q=0$ passes through that arithmetic intersection.

A sufficient exclusion target is therefore

```math
\boxed{
\gcd\bigl(R_2(Q),R_3(Q)\bigr)<D.
}
\tag{27}
```
This is potentially much stronger than either separate size bound. The Mahler dilation non-mechanism only shows that $R_2(Q)$ cannot always be bounded tightly through a uniform Mahler estimate. It says nothing comparable about the common arithmetic divisor of $R_2(Q)$ and $R_3(Q)$. 

A plausible inverse theorem would take the form:

```math
\gcd(R_2(Q),R_3(Q))\ge D
```
forces either a genuine binomial/cyclotomic factor of $Q$, or a dilation $Q_0(Y^s)$ with $s$ simultaneously compatible with $u$ and $n$. Coprimality of $u,n$ should make such simultaneous dilation much more rigid than the one-resultant Mahler analysis sees.

Subresultants or the Fitting ideals of the three-polynomial module

```math
(Q,Y^u-2,Y^n-3)
```
may be more informative than the scalar resultant. They retain partial Smith-form information rather than collapsing everything to one determinant.

---

## New proof architecture III: the Hensel skeleton of the bridge defect

Let

```math
m_t=\left\lfloor\frac{tn}{u}\right\rfloor,
\qquad
j_t=m_t-L_t.
```
The exact loss can be rewritten as

```math
\begin{aligned}
\Delta(L)
&=
\sum_{t:L_t>0}
\left(2^{m_t}-2^{m_t-L_t}\right)3^{u-1-t}\\
&=
\boxed{
\sum_{t:L_t>0}
2^{j_t}(2^{L_t}-1)3^{u-1-t}.
}
\tag{28}
\end{aligned}
```
Every coefficient following $2^{j_t}$ is odd, and the $j_t$ are strictly increasing because they are physical one-positions.

R16 is therefore the first vertex of an exact $2$-adic filtration:

* the first bridge defect supplies the unique least $2$-adic exponent;
* that exponent is the first pinned address depth;
* its transverse Knight coordinate is
  ```math
  h_t=nt-uj_t.
  ```
So the same defect event has three coordinates:

```math
\boxed{
\text{bridge height }L_t,\qquad
\text{address depth }j_t,\qquad
\text{Knight height }h_t=nt-uj_t.
}
\tag{29}
```
This suggests replacing raw support, token rank, or plateau count with a **Hensel skeleton**: the sequence of depths at which the odd-coefficient expansion (28), after binary carry normalization, changes the mechanical address.

The first skeleton point is exactly R16–R17. Higher points would record successive Bocksteins of the mechanical-to-actual section difference.

A useful theorem would be a dichotomy:

```math
\begin{array}{ll}
\text{long Hensel silence}
&\Longrightarrow
\text{mechanical address agreement and forced continuation},\\[2mm]
\text{many Hensel breaks}
&\Longrightarrow
\text{large Green/closure cost or a low-height toric circuit}.
\end{array}
\tag{30}
```
This is the sort of invariant that could genuinely touch all three orders. It is not the number of bridge tokens or carries. It is the carry-normalized $2$-adic filtration of the same lattice-path deformation whose transverse coordinate is used by Knight arithmetic.

The principal technical danger is long carry propagation: many defect inputs can combine before producing a new address bit. That phenomenon should be treated as part of the object, not discarded as nuisance cancellation. WU-R7 is likely the correct algebraic relation between the orbit carry and this loss-normalization carry.

---

## New proof architecture IV: Christoffel renormalization of the entire extension

The terminal rows are upper rational approximants to $\log_2 3$, while the mechanical words are Christoffel/Sturmian words.  This makes continued-fraction renormalization more promising than a phase-by-phase argument, particularly for WU-R14.

For words $A,B$, the universal numerator satisfies the exact concatenation law

```math
\boxed{
\Theta_{AB}
=
V^{u_B}\Theta_A
+
U^{n_A}\Theta_B.
}
\tag{31}
```
The triangular monodromy matrices multiply, and the cylinder pairs compose by the exact mixed-radix lift formulas R24. 

Consequently the combined object

```math
\mathfrak M(W)
=
\left(
M_W(U,V),
R(W),
H(W),
\mathscr E(W;\cdot)
\right)
```
has exact concatenation rules.

For the standard Christoffel recursion associated with the continued fraction of $\log_2 3-1$, this produces a renormalization cocycle in the upper-triangular affine group. A long mechanical prefix has an Ostrowski decomposition into only logarithmically many standard blocks, so one could attempt to control:

* the endpoint ratio $H(U)/R(U)$;
* the closure budget $\mathscr E(U;R(U))$;
* the binary and ternary lift coefficients;
* the mechanical address continuation $\tau_B-B$;

through a finite-dimensional cone or projective contraction at the continued-fraction scale.

This seems especially suited to the late-depth branch, where WU-R13 has already removed the arbitrary word and replaced it by a deterministic mechanical prefix. It may also explain why repeated-block cofactors and Christoffel concatenation produce closely related geometric sums.

A concrete target would be a renormalized inequality of the form

```math
\mathscr E(U_k;R(U_k))
\ge
c_k\epsilon_k,
\qquad c_k\to c>1,
\tag{32}
```
or a cone statement forcing the mechanical cylinder address outside the closure-budget corridor (20). This is more plausible than a direct uniform estimate on $\tau_B$, because it tracks the complete cylinder pair rather than only its zero-bit continuation.

---

## 8. A revised architecture

The present serial architecture

```math
\mathrm{AB}
\longrightarrow
\mathrm{carry}
\longrightarrow
\mathrm{valuation}
\longrightarrow
\mathrm{target}
```
can be replaced by a specialization diagram:

```math
\boxed{
\begin{array}{c}
\text{decorated lattice path / universal extension section }
\Theta_w\\[1mm]
\downarrow\quad\downarrow\quad\downarrow\\[-1mm]
\begin{array}{ccc}
\infty
&
2\text{-adic}
&
(6)'\text{-torsion}\\[1mm]
\text{Green, loss, closure}
&
\text{address, lift, Bockstein}
&
\text{Knight/toric obstruction}
\end{array}
\end{array}
}
\tag{33}
```
More explicitly:

```math
\begin{array}{ccl}
\text{Bridge/Green}
&=&
\text{real response of the extension off resonance},\\
\text{Knight}
&=&
\text{period of the extension on the resonant toric fiber},\\
\text{Address/carry}
&=&
\text{canonical (2^n)-section and its Bockstein},\\
\text{Mixed radix}
&=&
\text{transition functions between binary and ternary sections},\\
\text{Integer cycle}
&=&
\text{positive integral splitting of the extension}.
\end{array}
```
The crucial missing theorem is then not another map between arbitrary bridge, carry, and Knight statistics. It is an inverse theorem of one of the following forms:

```math
\begin{aligned}
\text{vanishing toric section}
&\Longrightarrow
\text{forbidden legal syzygy/circuit},\\
\text{deep mechanical (2)-adic agreement}
&\Longrightarrow
\text{closure-budget violation},\\
\text{early address divergence}
&\Longrightarrow
\text{large mandatory lift or Green cost}.
\end{aligned}
```
---

## 9. Recommended priority

### First: formalize the master module

The operator/cokernel/Bockstein/toric-normalization statements are mostly direct deductions from packet formulas. Writing them as one theorem would eliminate repeated translations between R47, WU-R7, and the carry recurrence.

In particular, the packet should explicitly record

```math
[w]=-2^n[\kappa]\in\operatorname{coker}A_w
```
and

```math
\mathscr K_{n,u}
\cong
\mathbb Z[D^{-1}?]/D
\cong
\mathbb Z/D
```

The question mark in the middle expression is retained from the received
return; its intended ring is an audit item.

in the coprime row, with $\mathcal P_L$ as the normalized universal extension section.

### Second: attack $e\ge B$ through closure budget and Christoffel renormalization

The scalar condition

```math
\mathscr E(U_{\mathrm{AB}};R(U_{\mathrm{AB}}))<\epsilon
```
is the most direct exact test exposed by WU-R13–WU-R14. It may turn the finite “too few ones” observation into a deterministic prefix theorem.

### Third: replace one-resultant Mahler bounds by exact toric ideal or complementary-resultant analysis

For $k\ge2$, the right target is not another uniform bound on $M(Q)$. It is a bound on the common arithmetic intersection of $Q$ with both binomial fibers, or a structural theorem for sparse syzygies in $I_{n,u}$.

### Fourth: develop the Hensel skeleton for $e<B$

The first-loss result already identifies the first bridge/address/Knight event. The natural continuation is a filtered Bockstein theory, not induction on support.

---

## 10. Precise falsification tests

No computation is needed to define these tests.

1. **Closure-budget test.** For every declared WU-R14 forced completion, evaluate
   ```math
   \mathscr E(U_{\mathrm{AB}};R(U_{\mathrm{AB}}))-\epsilon.
   ```
   A late-depth example whose completion has the wrong odd count but for which this quantity is negative would show that prefix closure budget alone does not explain the WU-E3 exclusion.

2. **Toric-circuit test.** For small coprime rows, compute the Graver basis of
   ```math
   (Y^u-2,Y^n-3)
   ```
   over the exponent range occupied by legal caps. A primitive legal two-or-more-interval element not generated conformally by the known excluded circuits would falsify the simplest circuit-reduction conjecture.

3. **Complementary-resultant test.** Search legal low-rank $Q$ for which
   ```math
   \gcd(R_2(Q),R_3(Q))\ge D
   ```
   despite $Q(\gamma)\not\equiv0\pmod D$. Such an example would show that the scalar gcd alone loses too much prime-by-prime root-matching information and that subresultants or full ideal membership are necessary.

4. **Hensel-skeleton test.** Construct the exact binary carry normalization of (28). A family with arbitrarily many Hensel breaks but vanishingly small weighted Green/closure cost would falsify a simple dense-skeleton-versus-loss dichotomy.

---

The main structural claim is therefore quite definite:

```math
\boxed{
\text{ABC, Knight, and address/carry arithmetic are local realizations of one
rank-one resonant extension class.}
}
```
The best immediate leverage does not seem to come from enlarging the abstraction further. It comes from using this structure to formulate two sharper inverse problems: the **closure-budget rigidity of the mechanical cylinder pair**, and the **legal sparse-syzygy problem in the toric ideal $(Y^u-2,Y^n-3)$**.
