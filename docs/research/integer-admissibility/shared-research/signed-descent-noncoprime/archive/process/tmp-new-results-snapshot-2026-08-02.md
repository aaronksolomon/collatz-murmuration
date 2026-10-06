# Temporary Snapshot — New Noncoprime Results

Date: 2026-08-02

Status: temporary review snapshot; noncanonical

Source: [`signed-descent-noncoprime-results.md`](./signed-descent-noncoprime-results.md)

The theorem sections below are copied verbatim from the source result file.
Use the source file, not this snapshot, for later edits or citation.

## Verbatim Result Sections

### SDN-R3b. Pure-Seam Full-Cofactor Exclusion

**Status: Proved for every nonempty subset of the distinguished sheet-seam
antichain on every positive SDN-R1 row. No pure-seam subset is full-$D$
neutral. Mixed seam--interior cancellation is not classified.**

For $1\le\ell<d$, let

```math
x_\ell
:=
\Phi_d^{\mathrm{sh}}
\left(
\ell z_0,(d-\ell)u_0
\right)
=
\ell\tau_{\mathrm{sh}}.
```

Its positive weight is

```math
\boxed{
\operatorname{wt}_{\mathrm{seam}}(\ell)
:=
\operatorname{wt}_{+}^{\mathrm{sh}}(x_\ell)
=
\mathsf U^\ell\mathsf V^{d-\ell},}
\tag{SDN-R3b.1}
```

where $\mathsf U:=2^{n_0}$ and $\mathsf V:=3^{u_0}$. Consecutive weights
satisfy

```math
\operatorname{wt}_{\mathrm{seam}}(\ell+1)
-
\operatorname{wt}_{\mathrm{seam}}(\ell)
=
D_{\mathrm{red}}
\mathsf U^\ell\mathsf V^{d-\ell-1},
\tag{SDN-R3b.2}
```

so every seam weight is congruent to $\mathsf V^d$ modulo
$D_{\mathrm{red}}$. If a seam-only subset $E$ is neutral modulo the full
$D$, then

```math
\boxed{
D_{\mathrm{red}}\mid|E|.}
\tag{SDN-R3b.3}
```

In particular,

```math
\boxed{
D_{\mathrm{red}}>d-1
\Longrightarrow
\text{no nonempty seam-only subset is full-$D$ neutral}.}
\tag{SDN-R3b.4}
```

In fact the reduced-cardinality gate is not needed for pure-seam exclusion.
For a nonempty $E\subseteq\{1,\ldots,d-1\}$, put

```math
P_E
:=
\sum_{\ell\in E}
\mathsf U^\ell\mathsf V^{d-1-\ell}.
```

Then

```math
W_{+}^{\mathrm{sh}}(E)=\mathsf V P_E,
\qquad
0<P_E<
D_{\mathrm{cof}}
=
\sum_{j=0}^{d-1}\mathsf U^j\mathsf V^{d-1-j}.
```

Since $\gcd(\mathsf V,D_{\mathrm{cof}})=1$, the proper positive subsum
$P_E$ cannot be divisible by $D_{\mathrm{cof}}$. Therefore

```math
\boxed{
E\ne\varnothing
\Longrightarrow
D_{\mathrm{cof}}\nmid W_{+}^{\mathrm{sh}}(E)
\Longrightarrow
D\nmid W_{+}^{\mathrm{sh}}(E).}
\tag{SDN-R3b.5}
```

**Proof.** Substitute the seam coordinates into (SDN-R3a.2) to obtain
(SDN-R3b.1); subtraction gives (SDN-R3b.2). Because
$\gcd(D_{\mathrm{red}},\mathsf V)=1$, reduction of a subset sum modulo
$D_{\mathrm{red}}$ gives (SDN-R3b.3). A nonempty subset has
$1\le|E|\le d-1$, proving (SDN-R3b.4). The terms defining $P_E$ form a
nonempty proper subset of the positive terms defining $D_{\mathrm{cof}}$.
Moreover
$D_{\mathrm{cof}}\equiv\mathsf U^{d-1}\pmod{\mathsf V}$, so its gcd with
$\mathsf V$ is one. This proves (SDN-R3b.5). $\square$

### SDN-R3c. Internal-Seam Rung Budget

**Status: Proved for every nonzero full-zero profile on the positive
SDN-R1 domain. It localizes the seam footprint but does not classify a
mixed neutral filter.**

For a legal profile $L$, define its nonzero internal-seam support by

```math
\mathcal S_{\mathrm{sh}}(L)
:=
\left\{
1\le\ell<d:
L_{\ell u_0}>0
\right\}.
\tag{SDN-R3c.1}
```

If $L$ lies on rung $j=\operatorname{lev}_{4D}(L)$, then

```math
\boxed{
\sum_{\ell\in\mathcal S_{\mathrm{sh}}(L)}
\mathsf U^\ell\mathsf V^{d-\ell}
\le
W_{+}^{\mathrm{sh}}(I(L))
\le
24(j+1)D.}
\tag{SDN-R3c.2}
```

Since $\mathsf U>\mathsf V$ on a positive row,

```math
\boxed{
\left|\mathcal S_{\mathrm{sh}}(L)\right|
\mathsf U\mathsf V^{d-1}
\le
24(j+1)D.}
\tag{SDN-R3c.3}
```

Consequently,

```math
24(j+1)D<\mathsf U\mathsf V^{d-1}
\Longrightarrow
\mathcal S_{\mathrm{sh}}(L)=\varnothing.
\tag{SDN-R3c.4}
```

Writing $\varepsilon_{n,u}=n-u\log_2 3$, a ground-rung profile with a
nonzero seam must in particular satisfy

```math
\boxed{
\varepsilon_{n,u}>
\log_2\!\left(\frac{25}{24}\right).}
\tag{SDN-R3c.5}
```

**Proof.** If $L_{\ell u_0}>0$, its ideal contains the bottom seam cell
$x_\ell$ of SDN-R3b, whose positive weight is
$\mathsf U^\ell\mathsf V^{d-\ell}$. The seam cells are distinct, so their
weight sum is bounded by the full ideal mass. SDN-R3a.8 and
$W_{\mathrm{ground}}\le24D$ give the second inequality in
(SDN-R3c.2). Monotonicity of
$\mathsf U^\ell\mathsf V^{d-\ell}$ proves
(SDN-R3c.3)--(SDN-R3c.4).

For $j=0$, a nonzero seam gives
$\mathsf U\mathsf V^{d-1}\le24D$. Put
$r:=\mathsf U/\mathsf V>1$. Since
$D=\mathsf V^d(r^d-1)$ and
$r^d=2^{\varepsilon_{n,u}}$, one obtains
$r^d-1\ge r/24>1/24$, proving (SDN-R3c.5). $\square$

RT-R4 may now be applied without losing the source: at a prime power
$p^e\mid D_0$, the inner $Y$-boundary is complete; at a prime power
$p^e\mid D$ with $p\nmid D_0$, the outer $S$-boundary is complete. Their
signed components are not independent positive cones.

### SDN-R7c. Cleared-Sheet Oscillation And Uniform Noncoprime Rung Floor

**Status: Proved for every positive SDN-R1 row. The cleared-loss identities
hold for every legal profile. The loss floor requires cofactor divisibility
and exclusion of one-sheet repetition; every least-period full-zero profile
satisfies both requirements.**

For $0\le s<d$, define the internal seam heights and their maximum by

```math
h_s:=L_{su_0},
\qquad
H_{\mathrm{sh}}:=\max_{0\le s<d}h_s.
\tag{SDN-R7c.1}
```

For $0\le r<u_0$, put

```math
b_r:=r+\left\lfloor\frac{rz_0}{u_0}\right\rfloor,
\qquad
\omega_r^{(0)}:=2^{b_r}3^{u_0-1-r}.
\tag{SDN-R7c.2}
```

The cleared sheet-loss vector is

```math
A_s^{[H_{\mathrm{sh}}]}
:=
\sum_{r=0}^{u_0-1}
\left(
2^{H_{\mathrm{sh}}+b_r}
-
2^{H_{\mathrm{sh}}+b_r-L_{su_0+r}}
\right)
3^{u_0-1-r}.
\tag{SDN-R7c.3}
```

Every exponent in (SDN-R7c.3) is nonnegative, and every
$A_s^{[H_{\mathrm{sh}}]}$ is a nonnegative integer. With

```math
\Theta(\boldsymbol A)
:=
\sum_{s=0}^{d-1}
\mathsf U^s\mathsf V^{d-1-s}A_s,
```

one has the exact arbitrary-seam factorization

```math
\boxed{
2^{H_{\mathrm{sh}}}
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L;n,u)
=
\Theta\!\left(\boldsymbol A^{[H_{\mathrm{sh}}]}\right).}
\tag{SDN-R7c.4}
```

The cleared vector is constant exactly on the one-sheet repeated domain:

```math
\boxed{
A_0^{[H_{\mathrm{sh}}]}
=\cdots=
A_{d-1}^{[H_{\mathrm{sh}}]}
\iff
L_{su_0+r}=L_r
\quad
(0\le s<d,\ 0\le r<u_0).}
\tag{SDN-R7c.5}
```

In that case $H_{\mathrm{sh}}=0$ and SDN-R7 reduces the word as a proper
power. If instead

```math
D_{\mathrm{cof}}\mid
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L;n,u)
```

and the profile is not one-sheet repeated, RT-R9 gives

```math
\boxed{
\operatorname{osc}
\left(\boldsymbol A^{[H_{\mathrm{sh}}]}\right)
\ge
\mathsf U+\mathsf V.}
\tag{SDN-R7c.6}
```

This integral oscillation, together with the forced predecessor geometry at
a maximal seam, gives the uniform loss floor

```math
\boxed{
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L;n,u)
>
\frac{55}{96}\mathsf V^d
=
\frac{55}{96}3^u.}
\tag{SDN-R7c.7}
```

Consequently, every least-period noncoprime full-zero profile on rung
$j=\operatorname{lev}_{4D}(L)$ satisfies

```math
\boxed{
(j+1)\left(2^{\varepsilon_{n,u}}-1\right)
>
\frac{55}{384}.}
\tag{SDN-R7c.8}
```

Equivalently,

```math
\boxed{
\varepsilon_{n,u}
>
\log_2\!\left(
1+\frac{55}{384(j+1)}
\right).}
\tag{SDN-R7c.9}
```

In particular, a least-period noncoprime ground-rung profile requires

```math
\boxed{
\varepsilon_{n,u}
>
\log_2\!\left(\frac{439}{384}\right)
=
0.1931146288\ldots.}
\tag{SDN-R7c.10}
```

If the profile came from a hypothetical nontrivial positive cycle and every
odd cycle state exceeds $2^{71}$, the standard cycle product identity also
gives

```math
\boxed{
u
>
\frac{
\log_2(439/384)
}{
\log_2(1+1/(3\cdot2^{71}))
}
>
9.48\times10^{20}.}
\tag{SDN-R7c.11}
```

The two-sheet branch has a sharper uniform constant. If $d=2$, every
nonrepeated cofactor-admissible profile satisfies

```math
\boxed{
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L;n,u)
>
\frac34\mathsf V^2.}
\tag{SDN-R7c.12}
```

Thus a least-period two-sheet profile on rung $j$ obeys

```math
\boxed{
(j+1)(2^{\varepsilon_{n,u}}-1)>\frac3{16},}
\tag{SDN-R7c.13}
```

and its ground rung requires

```math
\boxed{
\varepsilon_{n,u}>\log_2\!\left(\frac{19}{16}\right).}
\tag{SDN-R7c.14}
```

Equation (SDN-R7c.11) retains the same verified-basin import as
SDP-R18h.8. The other SDN-R7c statements use no external literature.

**Proof.** Within sheet $s$, legality and periodicity of the mechanical
increments give

```math
L_{su_0+r}
\le
h_s+\left\lfloor\frac{rz_0}{u_0}\right\rfloor.
```

Since $H_{\mathrm{sh}}\ge h_s$, every second exponent in
(SDN-R7c.3) is at least $r$. This proves integrality and nonnegativity.
For $t=su_0+r$, the full mechanical weight factors as

```math
2^{t+\lfloor tz/u\rfloor}3^{u-1-t}
=
\mathsf U^s\mathsf V^{d-1-s}\omega_r^{(0)}.
```

Splitting the rooted loss into sheets and clearing by
$2^{H_{\mathrm{sh}}}$ proves (SDN-R7c.4).

For (SDN-R7c.5), define the complementary numerator

```math
C_s
:=
2^{H_{\mathrm{sh}}}
\rho_{\mathrm{mech}}(n_0,u_0)
-
A_s^{[H_{\mathrm{sh}}]}
=
\sum_{r=0}^{u_0-1}
2^{H_{\mathrm{sh}}+b_r-L_{su_0+r}}
3^{u_0-1-r}.
```

The displayed dyadic exponents are strictly increasing because their
successive differences are $1+g_{su_0+r}\ge1$. Equality of the $A_s$ is
equality of the $C_s$. Fixed-numerator $2$-adic decoding therefore recovers
the same exponent list, hence the same height slice, on every sheet. The
converse is immediate. Since $h_0=L_0=0$, identical slices have zero seams
and give one-sheet repetition.

If $D_{\mathrm{cof}}$ divides the full loss, (SDN-R7c.4) makes the integral
vector $\boldsymbol A^{[H_{\mathrm{sh}}]}$ cofactor-admissible in RT-R6.
For a nonconstant vector, the integral sheet-potential normal form and
RT-R9.5 prove (SDN-R7c.6).

It remains to prove the uniform constant. Write
$H:=H_{\mathrm{sh}}$ and
$\boldsymbol A:=\boldsymbol A^{[H]}$. Since all $A_s\ge0$,
(SDN-R7c.6) gives some $m$ with $A_m\ge\mathsf U+\mathsf V$.
Every coefficient in $\Theta$ is at least $\mathsf V^{d-1}$.
Thus, for $H=0$ and $H=1$, respectively,

```math
\Delta_{\mathrm{mech}}^{\mathrm{root}}
\ge
\mathsf V^{d-1}(\mathsf U+\mathsf V)
>
2\mathsf V^d,
```

```math
\Delta_{\mathrm{mech}}^{\mathrm{root}}
\ge
\frac12\mathsf V^{d-1}(\mathsf U+\mathsf V)
>
\mathsf V^d.
```

Suppose $H=2$, and choose $1\le s<d$ with $h_s=2$.
The seam term in (SDN-R7c.3) gives $A_s\ge\mathsf V$, while
$a_{su_0-1}=1$ and legality give
$L_{su_0-1}\ge1$, hence $A_{s-1}\ge\mathsf U/2$.
Put $r:=\mathsf U/\mathsf V>1$. If the index $m$ above is $s$, $s-1$, or
different from both, respectively, positivity gives

```math
\frac{\Theta(\boldsymbol A)}{\mathsf V^d}
\ge
\begin{cases}
r^s(r+3/2)>5/2,\
r^{s-1}(2r+1)>3,\
(r+1)+1+r/2>7/2.
\end{cases}
```

Since $\Delta=\Theta(\boldsymbol A)/4$, every height-two seam profile has
$\Delta>5\mathsf V^d/8$.

Finally suppose $H\ge3$, and choose a maximal seam $t=su_0$.
Put $P:=\mathsf U^s\mathsf V^{d-s}$. Positivity of
$D_{\mathrm{red}}$ and $z_0<u_0$ imply $2z_0>u_0$, so the full mechanical
weights at $t,t-1,t-2$ are exactly

```math
\frac P3,
\qquad
\frac P4,
\qquad
\frac{3P}{16}.
```

Legality forces the corresponding heights to be at least
$H,H-1,H-2$. Their contribution to the rooted loss is at least

```math
P\left[
\frac13(1-2^{-H})
+
\frac14(1-2^{-(H-1)})
+
\frac3{16}(1-2^{-(H-2)})
\right].
```

The bracket increases with integer $H\ge3$ and equals $55/96$ at $H=3$.
Because $1\le s<d$ and $\mathsf U>\mathsf V$, one has
$P>\mathsf V^d$. This completes (SDN-R7c.7).

For the two-sheet sharpening, the only internal seam is $h_1=H$, and

```math
\Delta=\mathsf V\delta_0+\mathsf U\delta_1,
\qquad
B_i:=2^H\delta_i\in\mathbb Z_{\ge0},
\qquad
|B_1-B_0|\ge\mathsf U+\mathsf V.
```

The cases $H=0$ and $H=1$ already give loss greater than
$2\mathsf V^2$ and $\mathsf V^2$, respectively. For $H=2,3,4$, the forced
local entries and the resulting exact lower bounds are

| $H$ | Forced cleared entries | Minimum after the two oscillation orientations |
|---:|---|---:|
| $2$ | $B_1\ge\mathsf V$, $B_0\ge\mathsf U/2$ | $\Delta>3\mathsf V^2/4$ |
| $3$ | $B_1\ge7\mathsf V/3$, $B_0\ge9\mathsf U/4$ | $\Delta>13\mathsf V^2/16$ |
| $4$ | $B_1\ge5\mathsf V$, $B_0\ge55\mathsf U/8$ | $\Delta>3\mathsf V^2/4$ |

These bounds follow by substituting first
$B_1\ge B_0+\mathsf U+\mathsf V$ and then
$B_0\ge B_1+\mathsf U+\mathsf V$ into
$2^H\Delta=\mathsf V B_0+\mathsf U B_1$; in each orientation the strict
endpoint uses $\mathsf U/\mathsf V>1$. For $H\ge5$, the seam and its first
three predecessors have, at $H=5$, total loss at least

```math
\frac{635}{768}\mathsf U\mathsf V
>
\frac34\mathsf V^2,
```

and every contribution increases with $H$. This proves (SDN-R7c.12).

Full zero implies the required cofactor divisibility by IA-R3.29, while
least period excludes the repeated case by SDN-R7. On rung $j$,
SDN-R3a.8 and $W_{\mathrm{ground}}\le24D$ give

```math
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L;n,u)
\le4(j+1)D.
```

Use
$D=\mathsf V^d(2^{\varepsilon_{n,u}}-1)$ to obtain
(SDN-R7c.8)--(SDN-R7c.10) and, when $d=2$,
(SDN-R7c.13)--(SDN-R7c.14). The cycle product bound with the verified-basin
floor gives (SDN-R7c.11). $\square$

### SDN-R7d. Seam-Height Prefix-Carry Identity

**Status: Proved for every positive integer-admissible full-zero profile on
the SDN-R1 domain. It identifies the exact binary carry depth at every
internal sheet seam but does not by itself exclude a new decoding.**

Let $x=x_0(L)$ be the rooted integral periodic point, and write the one-bit
positions of the decoded rooted word as

```math
j_t
=
t+\left\lfloor\frac{tz}{u}\right\rfloor-L_t
\qquad(0\le t<u).
```

For $1\le s<d$, put $h_s=L_{su_0}$ and

```math
N_s:=j_{su_0}=sn_0-h_s.
\tag{SDN-R7d.1}
```

The prefix of length $N_s$ contains exactly $su_0$ one-bits. Let
$\rho_{<s}$ be its affine translation numerator and let $X_s$ be the odd
orbit state reached after that prefix. Then

```math
\boxed{
\rho_{<s}-(\mathsf U^s-\mathsf V^s)x
=
2^{sn_0-h_s}
\left(X_s-2^{h_s}x\right).}
\tag{SDN-R7d.2}
```

Consequently, a positive seam has the exact carry valuation

```math
\boxed{
h_s>0
\Longrightarrow
\nu_2\!\left(
\rho_{<s}-(\mathsf U^s-\mathsf V^s)x
\right)
=sn_0-h_s.}
\tag{SDN-R7d.3}
```

At a zero seam,

```math
\boxed{
h_s=0
\Longrightarrow
\rho_{<s}-(\mathsf U^s-\mathsf V^s)x
=2^{sn_0}(X_s-x).}
\tag{SDN-R7d.4}
```

If $X_s=x$, the orbit has returned after the proper prefix and the word has
proper period. Otherwise the right side of (SDN-R7d.4) is divisible by at
least $2^{sn_0+1}$ because $X_s$ and $x$ are odd.

**Proof.** The formula for $j_t$ is the exponent form of
SDP-R18g.1 and remains valid on the sheet row. At $t=su_0$, the floor is
$sz_0$, proving (SDN-R7d.1). Affine composition through the prefix gives

```math
2^{N_s}X_s
=
\mathsf V^s x+\rho_{<s}.
```

Subtract $(\mathsf U^s-\mathsf V^s)x$ and use
$\mathsf U^s=2^{sn_0}$ to obtain (SDN-R7d.2). If $h_s>0$, the bracket
$X_s-2^{h_s}x$ is odd, which proves the exact valuation. If $h_s=0$, both
states are odd and (SDN-R7d.4) follows. A return to the same state under a
deterministic map after $0<N_s<n$ gives a proper period. $\square$

### SDN-R7e. Exact Rung Cofactor Content And Ground First-Sheet Lock

**Status: Proved for every decoded rung on a positive noncoprime SDN-R1
row. The strict first-sheet conclusion additionally assumes that the decoded
ground word has least period.**

Assume the full arithmetic candidate class is nonempty. By SDN-R7a, the
reduced arithmetic class is then nonempty as well. Define the reduced and
full normalized ground masses by

```math
G_0^{\mathrm{red}}
:=
\frac{W_{\mathrm{ground}}(n_0,u_0)}{24},
\qquad
G_0^{\mathrm{full}}
:=
\frac{W_{\mathrm{ground}}(n,u)}{24}.
\tag{SDN-R7e.1}
```

The live coprime ground-residue theorem SDP-R18j and the reduced-ray scaling
of SDN-R7a give

```math
\boxed{
1\le G_0^{\mathrm{red}}<D_{\mathrm{red}},
\qquad
\gcd(G_0^{\mathrm{red}},D_{\mathrm{red}})=1,
\qquad
G_0^{\mathrm{full}}
=D_{\mathrm{cof}}G_0^{\mathrm{red}}.}
\tag{SDN-R7e.2}
```

Writing $\alpha:=z_0/u_0$, nonemptiness of the positive arithmetic candidate
class itself forces the strict reduced-row window

```math
\boxed{
\alpha
<
\log_2\!\left(\frac{10}{3}\right)-1
<
\frac34.}
\tag{SDN-R7e.2a}
```

For a decoded full rung $j$, write $I_j$ for its sheet ideal and put

```math
G_j^{\mathrm{red}}
:=
G_0^{\mathrm{red}}+jD_{\mathrm{red}},
\qquad
S_{+}^{\mathrm{sh}}(I_j)
:=
\frac{W_{+}^{\mathrm{sh}}(I_j)}{24}.
```

Every rung has exact cofactor content:

```math
\boxed{
S_{+}^{\mathrm{sh}}(I_j)
=
D_{\mathrm{cof}}G_j^{\mathrm{red}},
\qquad
\gcd\!\left(S_{+}^{\mathrm{sh}}(I_j),D\right)
=D_{\mathrm{cof}}.}
\tag{SDN-R7e.3}
```

If $p_j:=\min\{t:L_{j,t}>0\}$ is the first occupied phase of that rung,
then the reduced ground residue also pins the full first contact:

```math
\boxed{
\left\lfloor\frac{p_jn_0}{u_0}\right\rfloor
=
\nu_2\!\left(G_j^{\mathrm{red}}\right)+3,
\qquad
a_{p_j-1}=1.}
\tag{SDN-R7e.4}
```

Now assume the ground rung decodes, and write $p_0$ for its first occupied
phase. Then

```math
\boxed{p_0\le u_0.}
\tag{SDN-R7e.5}
```

If $p_0=u_0$, the decoded word has a proper period. Consequently every
least-period ground decoding satisfies the strict first-sheet lock

```math
\boxed{p_0<u_0.}
\tag{SDN-R7e.6}
```

In particular,

```math
\boxed{
\nu_2\!\left(G_0^{\mathrm{red}}\right)
\le n_0-5.}
\tag{SDN-R7e.7}
```

Thus a least-period noncoprime ground survivor is an interior-first new
decoding. Its first phase is the unique Beatty phase prescribed by the
primitive reduced ground residue, even though the reduced target itself does
not decode.

**Proof.** SDP-R18j applies to the reduced coprime row once SDN-R7a has
supplied nonemptiness of its arithmetic candidate class. It proves the first
two assertions in (SDN-R7e.2), while SDN-R7a.3 proves the last. Dividing the
full rung identity in SDN-R3a.8 by $24$ gives

```math
S_{+}^{\mathrm{sh}}(I_j)
=
D_{\mathrm{cof}}
\left(G_0^{\mathrm{red}}+jD_{\mathrm{red}}\right).
```

Since
$\gcd(G_0^{\mathrm{red}}+jD_{\mathrm{red}},D_{\mathrm{red}})=1$
and $D=D_{\mathrm{cof}}D_{\mathrm{red}}$, this proves (SDN-R7e.3).

Choose any member $x$ of the positive reduced arithmetic candidate class.
Its defining congruence and floor condition give

```math
3\le x<m_{\mathrm{mech}}(n_0,u_0),
```

while IA-R7.1 gives

```math
m_{\mathrm{mech}}(n_0,u_0)
\le
\frac1{2^{n_0/u_0}-3}.
```

Thus $1/(2^{n_0/u_0}-3)>3$, so the denominator is strictly less than
$1/3$ and $2^{1+\alpha}<10/3$. This proves the first inequality in
(SDN-R7e.2a).
The second is equivalent, after taking fourth powers, to
$10{,}000<10{,}368$.

The normalized weight of a sheet cell $(t,h)$ is

```math
\frac{\operatorname{wt}_{+}^{\mathrm{sh}}(t,h)}{24}
=
2^{t+\lfloor tz/u\rfloor-h-2}3^{u-t-1}.
```

At the first occupied phase, legality gives $L_{j,p_j}=1$ and
$a_{p_j-1}=1$. Strict increase of the decoded one positions makes this cell
the unique term of least dyadic order in the normalized ideal mass. Hence

```math
\nu_2\!\left(S_{+}^{\mathrm{sh}}(I_j)\right)
=
\left\lfloor\frac{p_jn}{u}\right\rfloor-3.
```

The cofactor is odd and $n/u=n_0/u_0$, so (SDN-R7e.3) proves
(SDN-R7e.4).

It remains to lock the ground contact to the first sheet. Put

```math
M_0:=\rho_{\mathrm{mech}}(n_0,u_0),
\qquad
x:=X_\star(n,u)=X_\star(n_0,u_0).
```

The reduced ground identity is

```math
M_0-D_{\mathrm{red}}x=4G_0^{\mathrm{red}}.
\tag{SDN-R7e.8}
```

Suppose first that $p_0>u_0$. The entire first reduced sheet and its terminal
seam have height zero. If $X_1$ is the odd state at that seam, SDN-R7d gives

```math
\mathsf U(X_1-x)=4G_0^{\mathrm{red}}.
```

The difference of the two odd states is a positive even integer, while
$0<4G_0^{\mathrm{red}}/\mathsf U<4$. Therefore
$X_1-x=2$ and $G_0^{\mathrm{red}}=\mathsf U/2$. Equation (SDN-R7e.4) would
then require

```math
\left\lfloor\frac{p_0n_0}{u_0}\right\rfloor=n_0+2.
```

Writing $p_0=u_0+r$, one has
$3/2<n_0/u_0<2$. For $r=1$ the additional floor is one, while for
$r\ge2$ it is at least three. It can never equal two. This proves
(SDN-R7e.5).

Now suppose $p_0=u_0$. Then the first sheet is mechanical,
$h_1=L_{u_0}=1$, and (SDN-R7e.4) gives
$\nu_2(G_0^{\mathrm{red}})=n_0-3$. The prefix identity becomes

```math
X_1=2x+q,
\qquad
q:=\frac{8G_0^{\mathrm{red}}}{\mathsf U}
\in\{1,3,5,7\}.
\tag{SDN-R7e.9}
```

Indeed, $q$ is a positive odd integer and
$G_0^{\mathrm{red}}<D_{\mathrm{red}}<\mathsf U$ makes it smaller than
eight. Moreover,

```math
G_0^{\mathrm{red}}=\frac{q\mathsf U}{8}<\mathsf U-\mathsf V
\Longrightarrow
\frac{\mathsf U}{\mathsf V}>\frac8{8-q}.
\tag{SDN-R7e.10}
```

Positive $D_{\mathrm{red}}$ gives
$z_0/u_0>\log_2 3-1>1/2$, so $a_0=0$, $a_1=1$, and the first three one
positions are $0,1,3$. Thus $x\equiv11\pmod {16}$. Since
$a_{u_0}=a_0=0$,

```math
\nu_2(3X_1+1)
=
g_{u_0}+1
=
2-L_{u_0+1}
\in\{1,2\}.
```

The four values in (SDN-R7e.9) give the following exact local alternatives:

| $q$ | $X_1\pmod {32}$ | $\nu_2(3X_1+1)$ | $L_{u_0+1}$ | necessary $\mathsf U/\mathsf V$ |
|---:|---:|---:|---:|---:|
| $1$ | $23$ | $1$ | $1$ | $>8/7$ |
| $3$ | $25$ | $2$ | $0$ | $>8/5$ |
| $5$ | $27$ | $1$ | $1$ | $>8/3$ |
| $7$ | $29$ | $3$ | impossible | $>8$ |

It remains to eliminate the first three alternatives at the asserted scope.
Let $y_0=x,y_1,\ldots,y_{u_0-1}$ be the actual odd states through the first
mechanical sheet. Only for $0\le r\le u_0-2$ use

```math
2^{a_r+1}y_{r+1}=3y_r+1;
\tag{SDN-R7e.11}
```

the terminal relation is instead

```math
3y_{u_0-1}+1=2X_1.
\tag{SDN-R7e.12}
```

For $q=1$, start the next sheet at $X_1=2y_0+1$. If $u_0\ge4$, the first
three transitions give the state/height pairs

```math
(2y_1+1,1),
\qquad
(4y_2+1,2),
\qquad
(y_3,0).
```

The orbit then shadows the first-sheet states, and the early terminal
relation (SDN-R7e.12) returns it to $(X_1,1)$ after exactly $n_0$ binary
steps and $u_0$ odd transitions. When $u_0=3$, the third transition returns
directly from $(4y_2+1,2)$ to $(X_1,1)$ with exact valuation three, giving
the same return. If $d=2$, this height-one return lands at the normalized
endpoint $2u_0=u$, contradicting $L_u=L_0=0$. If $d\ge3$, it is an internal
return, so $X_1$ lies on a reduced-row periodic orbit. The full periodic
point $x$ reaches $X_1$, hence lies on that shorter orbit as well; the
declared full word has proper period.

For $q=3$, there are two possible shadow states:

```math
(y_r+2,0)
\xrightarrow{\ a_r=1\ }
(2y_{r+1}+3,1),
\qquad
(2y_r+3,1)
\xrightarrow{\ a_r=0\ }
(y_{r+1}+2,0).
```

The opposite increment in either state has excessive dyadic valuation.
Starting from $(2y_0+3,1)$ therefore forces $a_r=0$ at even $r$ and
$a_r=1$ at odd $r$, only for $0\le r\le u_0-2$; append the universal
terminal value $a_{u_0-1}=1$ separately. If $u_0$ is even, this gives
$z_0=u_0/2$, contrary to positivity. If $u_0$ is odd, it gives
$z_0=(u_0+1)/2$. Positive $D_{\mathrm{red}}$ then leaves only
$u_0\in\{3,5\}$: indeed,
$\log_2 3>19/12$ (equivalently $3^{12}>2^{19}$) forces $u_0<6$.
Both rows have
$\mathsf U/\mathsf V<8/5$, contrary to (SDN-R7e.10).

Finally take $q=5$. By (SDN-R7e.2a), $\alpha<3/4$. The necessary ratio
$\mathsf U/\mathsf V>8/3$ implies
$u_0\ge10$: for $u_0\le8$,

```math
\frac{\mathsf U}{\mathsf V}
<
\left(\frac{2^{7/4}}3\right)^{u_0}
\le
\frac{2^{14}}{3^8}
<
\frac83,
```

while for $u_0=9$ the interval leaves only $z_0=6$, and
$\gcd(9,6)=3$.

For a shadow state $Z=2^hy_r+c$, put

```math
E:=h+a_r+1,
\qquad
R:=3c+1-2^h.
```

Equation (SDN-R7e.11) gives
$3Z+1=2^Ey_{r+1}+R$. This is an exact finite carry rule: if
$\nu_2(R)<E$, the next height is $E-\nu_2(R)$; if
$\nu_2(R)>E$, the next height is zero. Equality is impossible: after
division by $2^E$, the odd base state and odd residual cancel to even order,
so the actual valuation exceeds the maximal exponent $E$ allowed by a
nonnegative next shadow height.

Starting from $A:=(h,c)=(1,5)$, every initial mechanical pair $01$ returns
to $A$:

```math
(1,5)\xrightarrow{\ 0\ }(1,7)
\xrightarrow{\ 1\ }(1,5).
```

An even phase with increment one must exist. If $u_0$ is odd, the universal
terminal increment $a_{u_0-1}=1$ is at an even phase. If $u_0$ is even and
every even increment were zero, $\alpha>1/2$ and absence of consecutive
zeros would force the pure alternating word, giving $z_0=u_0/2$ contrary
to $D_{\mathrm{red}}>0$.

Let $2m$ be the first such even phase. Since
$\alpha>\log_2 3-1>4/7$, one has $m\le3$; otherwise the last preceding
even zero would give $\alpha<m/(2m-1)\le4/7$. Minimality gives the exact
three alternatives

```math
m=1:\ \frac23\le\alpha<\frac34,
\qquad
m=2:\ \frac35\le\alpha<\frac23,
\qquad
m=3:\ \frac47<\alpha<\frac35.
```

Each interval gives $a_{2m+1}=0$, and $\alpha>1/2$ then gives
$a_{2m+2}=1$. The already proved $u_0\ge10$ ensures
$2m+2\le8\le u_0-2$, so all three transitions lie in the valid range of
(SDN-R7e.11). The carry rule gives

```math
(1,5)\xrightarrow{\ 1\ }(2,7)
\xrightarrow{\ 0\ }(2,9)
\xrightarrow{\ 1\ }(1,3).
```

Thereafter $(1,3)$ on input zero has $(E,\nu_2(R))=(2,3)$ and goes to
$(0,2)$, whereas input one has the forbidden equality $(3,3)$. From
$(0,2)$, input one has $(E,\nu_2(R))=(2,1)$ and returns to $(1,3)$,
whereas input zero has the forbidden equality $(1,1)$. Thus the increment
tail alternates through $r=u_0-2$, while
$a_{u_0-1}=1$ is again appended separately. Counting increments gives

```math
z_0=
\begin{cases}
u_0/2+1,&u_0\text{ even},\\
(u_0+1)/2,&u_0\text{ odd}.
\end{cases}
```

In the even case, $\log_2 3>19/12$ makes positivity force $u_0\le10$, and
$u_0\ge10$ leaves the noncoprime reduced pair $(u_0,z_0)=(10,6)$. In the
odd case, the same bound makes positivity force $u_0\le5$, contradicting
$u_0\ge10$. Both are impossible.
This eliminates $q=5$.
Thus $p_0=u_0$ forces only the proper-period $q=1$ alternative, proving
(SDN-R7e.6). Finally, $p_0\le u_0-1$ gives

```math
\left\lfloor\frac{p_0n_0}{u_0}\right\rfloor
\le n_0-2;
```

combine this with (SDN-R7e.4) to obtain (SDN-R7e.7). $\square$

### SDN-R7f. Sheet-Atom Reformulation And Comparable-Rung Carry Corridor

**Status: Proved for positive noncoprime SDN-R1 rows. The carry statements
apply to every comparable pair of decoded sheet rungs; they constrain, but
do not construct, a lower decoded rung. The final polynomial row window
imports CC-R11.**

Call a nonzero full-zero sheet ideal a **sheet zero atom** when it has no
proper nonzero full-zero sheet subideal. By SDN-R7e, every decoded rung has
normalized mass

```math
S_{+}^{\mathrm{sh}}(I_j)
=
G_0^{\mathrm{full}}+jD,
\qquad
0<G_0^{\mathrm{full}}<D.
\tag{SDN-R7f.1}
```

Here and below, existence of a decoded rung makes the arithmetic candidate
class nonempty, as required by SDN-R7e.

Consequently the following are equivalent:

1. every decoded rung $j\ge1$ contains a decoded lower rung;
2. every sheet zero atom lies on rung zero; and
3. every sheet zero atom $A$ satisfies

   ```math
   \boxed{S_{+}^{\mathrm{sh}}(A)<D.}
   \tag{SDN-R7f.2}
   ```

Every decoded ground ideal is itself a sheet zero atom. Thus higher-rung
comparability is exactly an atomic mass bound on the full sheet ideal
lattice.

Now suppose $0\le i<j$ are decoded rungs with

```math
I_i\subsetneq I_j,
\qquad
r:=j-i.
```

Write $M$ and $L$ for the child and parent profiles and put

```math
e_t(L):=t+\left\lfloor\frac{tz}{u}\right\rfloor-L_t,
\qquad
p:=\min\{t:L_t>M_t\},
\qquad
q:=\max\{t:L_t>M_t\}.
\tag{SDN-R7f.3}
```

The first and last differing phases obey the exact carry corridor

```math
\boxed{
\nu_2(r)=e_p(L)-2,
\qquad
\nu_3(r)\ge u-q-1.}
\tag{SDN-R7f.4}
```

The ternary inequality is an equality whenever $L_q-M_q$ is odd, and in
all cases

```math
\boxed{2^{e_p(L)-2}3^{u-q-1}\mid r.}
\tag{SDN-R7f.5}
```

In particular,

```math
\boxed{
r\text{ odd}
\Longrightarrow
p=2,\quad M_2=0,\quad L_2=1,
\qquad
3\nmid r
\Longrightarrow
q=u-1.}
\tag{SDN-R7f.6}
```

Thus a skip coprime to six joins both temporal ends. Put
$\operatorname{odd}(r):=r/2^{\nu_2(r)}$. Its first contact also gives the
quantitative skip barrier

```math
\boxed{
\operatorname{odd}(r)D\ge3^{u-p-1}.}
\tag{SDN-R7f.7}
```

With $\lambda:=D/3^u=2^{\varepsilon_{n,u}}-1$, this implies

```math
\boxed{
\operatorname{odd}(r)\lambda
\ge
3^{-\nu_2(r)-3},
\qquad
r
\ge
\left(\frac1{27\lambda}\right)^{\log_3 2}.}
\tag{SDN-R7f.8}
```

In particular, adjacent comparability requires $\lambda\ge1/27$.

There is also an exact two-sided cofactor carry lock. If $p_j$ and $q_j$ are
the first and last occupied phases of the parent, put

```math
r_j
:=
\nu_2\!\left(S_{+}^{\mathrm{sh}}(I_j)\right)
=
\nu_2\!\left(G_j^{\mathrm{red}}\right)
=
e_{p_j}(L)-2,
\qquad
\tau_j:=u-q_j-1.
\tag{SDN-R7f.9}
```

Then

```math
\boxed{
\nu_3\!\left(G_j^{\mathrm{red}}\right)\ge\tau_j,
\qquad
2^{r_j}3^{\tau_j}\mid r.}
\tag{SDN-R7f.10}
```

The ternary inequality is an equality when $L_{q_j}$ is odd. Hence

```math
\boxed{
j<2^{r_j}3^{\tau_j}
\Longrightarrow
I_j\text{ contains no decoded lower rung}.}
\tag{SDN-R7f.11}
```

Such a rung is carry-locked and must be excluded directly rather than by
descent.

For an adjacent comparable drop, $r=1$ forces both lock orders to vanish.
Together with (SDN-R7f.6), this gives the exact endpoint condition

```math
\boxed{
I_{j-1}\subsetneq I_j
\Longrightarrow
r_j=\tau_j=0,
\quad
p_j=2,
\quad
q_j=u-1,
\quad
L_2=1.}
\tag{SDN-R7f.11a}
```

Finally define

```math
P(n,u):=1+\frac{250}{3}un^{13.3}.
\tag{SDN-R7f.12}
```

Every decoded rung satisfies $j<P(n,u)$. Hence every comparable filter is
confined to logarithmic temporal windows:

```math
\boxed{
p\le2+\log_2 P(n,u),
\qquad
q\ge u-1-\log_3 P(n,u).}
\tag{SDN-R7f.13}
```

**Proof.** Equation (SDN-R7f.1) is (SDN-R7e.3) rewritten using
$D=D_{\mathrm{cof}}D_{\mathrm{red}}$. Every nonzero full-zero ideal
contains a sheet zero atom because its ideal lattice is finite. By
SDN-R3a, a proper full-zero subideal is exactly deletion of a nonempty
neutral upper filter, and its rung is lower by the normalized filter mass
divided by $D$. Thus every higher rung contains a lower rung exactly when no
atom lies above ground. Equation (SDN-R7f.1) makes ground equivalent to
normalized mass below $D$, proving the three-way equivalence. The same mass
bound prevents a ground ideal from containing a nonempty neutral filter, so
every decoded ground ideal is atomic.

For a comparable pair, the normalized sheet-filter mass is

```math
S_{+}^{\mathrm{sh}}(I_j\setminus I_i)=rD.
```

At the first differing phase $p$, the top added cell has normalized weight

```math
2^{e_p(L)-2}3^{u-p-1}.
```

It is the unique added term of least dyadic order: lower cells in its column
have larger dyadic exponents, while the parent one positions $e_t(L)$ are
strictly increasing. Since $D$ is odd, its valuation is $\nu_2(r)$.

At the last differing phase $q$, put $R_q:=L_q-M_q$. The terms of least
ternary order sum to

```math
2^{e_q(L)-2}\left(2^{R_q}-1\right)3^{u-q-1},
```

and every earlier column has one more factor of three. This proves
(SDN-R7f.4); when $R_q$ is odd, $3\nmid2^{R_q}-1$, proving the equality
clause. Since $3\nmid D$, coprimality of two and three gives
(SDN-R7f.5).

If $r$ is odd, then $e_p(L)=2$. Since $e_p(L)\ge p$, and the rooted first
two phases satisfy
$L_0=M_0=L_1=M_1=0$, while legality and $z/u>1/2$ give
$\lfloor2z/u\rfloor=1$; hence $p=2$, $L_2=1$, and $M_2=0$. If $3\nmid r$,
(SDN-R7f.4) gives $q=u-1$. This proves (SDN-R7f.6).

The first-contact term is at most the whole positive filter mass, so

```math
rD
\ge
2^{e_p(L)-2}3^{u-p-1}
=
2^{\nu_2(r)}3^{u-p-1},
```

which proves (SDN-R7f.7). Since $e_p(L)\ge p$, one has
$p\le2+\nu_2(r)$. Dividing by $3^u$ gives the first inequality in
(SDN-R7f.8). The second follows by combining
$r\ge2^{\nu_2(r)}$ with
$r\ge(27\lambda)^{-1}(2/3)^{\nu_2(r)}$ at their intersection; when
$27\lambda>1$, it follows already from $r\ge1$.

Finally, SDN-R7e makes the first occupied parent cell the unique term of
least dyadic order in the whole normalized parent mass, with order $r_j$.
Every sheet filter inside the parent therefore has mass divisible by
$2^{r_j}$. Its mass is $rD$, while both $D$ and $D_{\mathrm{cof}}$ are odd,
so the displayed dyadic order equals that of $G_j^{\mathrm{red}}$ and
$2^{r_j}\mid r$.

Every parent cell also has ternary exponent at least $\tau_j$. The complete
last-column coefficient in the parent mass is
$2^{e_{q_j}(L)-2}(2^{L_{q_j}}-1)$, so
$\nu_3(S_{+}^{\mathrm{sh}}(I_j))\ge\tau_j$, with equality when
$L_{q_j}$ is odd. Since

```math
D_{\mathrm{cof}}\equiv\mathsf U^{d-1}\not\equiv0\pmod3,
\qquad
D\not\equiv0\pmod3,
```

this proves the ternary assertion for $G_j^{\mathrm{red}}$, and every
filter mass $rD$ gives $3^{\tau_j}\mid r$. Combining the coprime dyadic and
ternary divisors proves (SDN-R7f.10). No integer $1\le r\le j$ has the
required product divisibility when $j<2^{r_j}3^{\tau_j}$, proving
(SDN-R7f.11). If $r=1$, both orders vanish. Equation (SDN-R7f.6) fixes the
first and last differing phases, while $r_j=\tau_j=0$ fixes the first and
last occupied parent phases, proving (SDN-R7f.11a).

The row-uniform IA-R7.1 envelope combined with CC-R11 gives

```math
m_{\mathrm{mech}}(n,u)
<
\frac{1000}{3}un^{13.3}.
```

The decoded quotient is positive and decreases by four per rung, so

```math
4j<X_\star(n,u)<m_{\mathrm{mech}}(n,u),
```

and therefore $j<P(n,u)$. For a comparable drop $r\le j$, apply this bound
to the two valuations in (SDN-R7f.4) to obtain (SDN-R7f.13). $\square$

### SDN-R7g. Bottom-Gap Cofactor Gate And No-Wrap Higher-Rung Closure

**Status: Proved for positive noncoprime SDN-R1 rows. Every decoded
full-zero sheet ideal has at least two global bottom gaps, and the displayed
no-wrap condition excludes every rung $j\ge2$.**

For a nonempty sheet ideal $I=I(L)$, define its global bottom-gap count by

```math
b_{\min}^{\mathrm{sh}}(I)
:=
\left|\operatorname{Min}_{\mathrm{sh}}(I)\right|.
```

The exact temporal formula is

```math
\boxed{
b_{\min}^{\mathrm{sh}}(I)
=
\left|
\left\{
t:
L_t>0,
\quad
L_{t-1}=0\ \text{or}\ a_{t-1}=1
\right\}
\right|.}
\tag{SDN-R7g.1}
```

If this count is one, then for some phase $p$ one has exactly

```math
\boxed{
L=e_p
\quad\text{or}\quad
L=e_p+e_{p+1}.}
\tag{SDN-R7g.2}
```

The singleton requires $a_{p-1}=1$; the adjacent pair additionally has
$a_p=0$. Both profiles have height one.

Neither profile can be full zero on a noncoprime row. Consequently every
decoded noncoprime sheet rung satisfies

```math
\boxed{b_{\min}^{\mathrm{sh}}(I_j)\ge2.}
\tag{SDN-R7g.3}
```

The boundary case is also rigid. If
$b_{\min}^{\mathrm{sh}}(I_j)=2$, then the temporal support has exactly two
connected components:

```math
\boxed{
b_{\min}^{\mathrm{sh}}(I_j)=2
\Longrightarrow
\#\pi_0\{t:L_{j,t}>0\}=2.}
\tag{SDN-R7g.3a}
```

Each component is a height-one singleton or a height-one adjacent pair
across a zero mechanical increment. Consequently there are nonnegative
integers $A_i,B_i$ and coefficients $c_i\in\{1,5\}$ such that

```math
\boxed{
S_{+}^{\mathrm{sh}}(I_j)
=
c_1 2^{A_1}3^{B_1}
+
c_2 2^{A_2}3^{B_2},
\qquad
D_{\mathrm{cof}}\mid
c_1 2^{A_1}3^{B_1}
+
c_2 2^{A_2}3^{B_2}.}
\tag{SDN-R7g.3b}
```

Normalize the sheet-cell weight as in SDN-R7e and put

```math
\kappa_{\min}^{\mathrm{sh}}(I)
:=
\min_{x\in I}
\frac{\operatorname{wt}_{+}^{\mathrm{sh}}(x)}{24}.
```

Assume the exact no-wrap condition

```math
S_{+}^{\mathrm{sh}}(I_j)
-
\kappa_{\min}^{\mathrm{sh}}(I_j)
<D.
\tag{SDN-R7g.4}
```

Then

```math
\boxed{j\in\{0,1\}.}
\tag{SDN-R7g.5}
```

Thus no decoded no-wrap noncoprime rung exists at level $j\ge2$, without
using the coprime support floor of SDP-R18l. At the remaining level one, if
$b:=b_{\min}^{\mathrm{sh}}(I_1)$, then

```math
\boxed{
(b-1)G_0^{\mathrm{red}}<D_{\mathrm{red}}.}
\tag{SDN-R7g.6}
```

Every bottom cell $m\in\operatorname{Min}_{\mathrm{sh}}(I_1)$ also obeys

```math
\boxed{
D_{\mathrm{cof}}G_0^{\mathrm{red}}
<
\frac{\operatorname{wt}_{+}^{\mathrm{sh}}(m)}{24}
<
D_{\mathrm{cof}}
\left(D_{\mathrm{red}}-(b-2)G_0^{\mathrm{red}}\right)
\le D.}
\tag{SDN-R7g.7}
```

**Proof.** Equation (SDN-R7g.1) is SDN-R2.5 with the child profile zero.
Positive $D$ gives $z/u>\log_2 3-1>1/2$, so the mechanical increment word
has no consecutive zeros. If a supported phase is not counted in
(SDN-R7g.1), its predecessor is supported and the intervening increment is
zero. The preceding increment is therefore one, so that predecessor is a
bottom phase. With only one bottom phase, support can consequently extend
from its first phase across at most one zero increment. Legality fixes both
occupied heights to one and proves (SDN-R7g.2).

For the singleton, its normalized mass is a monomial $2^A3^B$. For the
adjacent pair, $a_p=0$ makes the two normalized cell weights have ratio
$2/3$, so, after extracting the smaller ternary power, their sum is

```math
5\cdot2^A3^B.
```

Here all displayed exponents are nonnegative. The geometric cofactor is odd,
and reduction of its geometric sum modulo three gives
$D_{\mathrm{cof}}\equiv\mathsf U^{d-1}\not\equiv0\pmod3$. It is therefore
coprime to six and satisfies

```math
D_{\mathrm{cof}}\ge\mathsf U+\mathsf V\ge7.
```

It therefore divides neither possible normalized mass. But SDN-R7e.3 says
$D_{\mathrm{cof}}$ divides the normalized mass of every decoded rung.
Indeed, coprimality with $2^A3^B$ would force
$D_{\mathrm{cof}}=1$ in the singleton case and
$D_{\mathrm{cof}}\mid5$ in the adjacent-pair case, both contrary to
$D_{\mathrm{cof}}\ge7$. This proves (SDN-R7g.3).

Suppose next that $b_{\min}^{\mathrm{sh}}(I)=2$ and the temporal support is
connected. After the first occupied phase, exactly one supported phase is
preceded by a mechanical increment one. Since consecutive zeros do not
occur, the complete internal increment word and all legal height vectors are
the following finite list. Put

```math
K:=
2^{p+\lfloor pz/u\rfloor-3}3^{u-p-1},
```

the normalized bottom weight in the first supported phase. The last column
records the odd coefficient after stripping powers of two and three from the
component mass.

| Internal word | Legal height vector | Normalized component mass | Stripped coefficient |
|---|---|---:|---:|
| $1$ | $(1,1)$ | $7K/3$ | $7$ |
| $1$ | $(1,2)$ | $3K$ | $1$ |
| $10$ | $(1,1,1)$ | $29K/9$ | $29$ |
| $10$ | $(1,2,1)$ | $35K/9$ | $35$ |
| $10$ | $(1,2,2)$ | $13K/3$ | $13$ |
| $01$ | $(1,1,1)$ | $23K/9$ | $23$ |
| $01$ | $(1,1,2)$ | $3K$ | $1$ |
| $010$ | $(1,1,1,1)$ | $85K/27$ | $85$ |
| $010$ | $(1,1,2,1)$ | $97K/27$ | $97$ |
| $010$ | $(1,1,2,2)$ | $35K/9$ | $35$ |

Indeed, successive bottom-cell weights change by the factor
$2^{1+a_t}/3$, and a height-two column contributes $3/2$ times its bottom
weight. These two rules give every table entry directly. If the internal
word has $\ell$ transitions, its component ends by phase $p+\ell\le u-1$,
so $K/3^\ell$ remains an integral $2,3$-monomial.

There is no positive reduced row with $u_0\le2$. At $u_0=3$, positivity and
coprimality force $(u_0,z_0)=(3,2)$. For $d=2$ this gives
$D_{\mathrm{cof}}=\mathsf U+\mathsf V=59$, which divides none of the table
coefficients; for $d\ge3$ it is already at least $2617$. On every other row,
$u_0\ge4$ gives $\mathsf V\ge81$, $\mathsf U\ge128$, and
$D_{\mathrm{cof}}\ge209$. Because the cofactor is coprime to six, its
divisibility would force it to divide the stripped coefficient. Every
coefficient is at most $97$, a contradiction. Thus the support is not
connected.

If the support is disconnected, the first phase of each component is a
bottom phase. Exactly two bottom phases therefore means exactly two
components and no internal increment one in either component. Absence of
consecutive zeros restricts each component to a singleton or one adjacent
zero-increment pair, and legality fixes height one. This proves
(SDN-R7g.3a)--(SDN-R7g.3b).

Now write

```math
S:=S_{+}^{\mathrm{sh}}(I_j)
=
G_0^{\mathrm{full}}+jD,
\qquad
b:=b_{\min}^{\mathrm{sh}}(I_j).
```

Under (SDN-R7g.4), every bottom-cell weight is strictly greater than
$S-D$. The bottom cells are distinct and their weights sum to at most $S$,
so

```math
b(S-D)<S.
```

Since $G_0^{\mathrm{full}}>0$, this implies
$j<b/(b-1)$. Equation (SDN-R7g.3) makes the right side at most two, proving
(SDN-R7g.5).

At $j=1$, the same strict inequality gives

```math
(b-1)G_0^{\mathrm{full}}<D.
```

Use
$G_0^{\mathrm{full}}=D_{\mathrm{cof}}G_0^{\mathrm{red}}$ and
$D=D_{\mathrm{cof}}D_{\mathrm{red}}$ to obtain (SDN-R7g.6). Finally,
(SDN-R7g.4) makes every bottom-cell normalized weight greater than
$G_0^{\mathrm{full}}$. Subtracting the other $b-1$ bottom weights from
$S=G_0^{\mathrm{full}}+D$ gives the strict upper bound in (SDN-R7g.7); the
last weak bound uses $b\ge2$. $\square$

### SDN-R7h. Two-Sheet Ground Three-Bottom Floor

**Status: Proved for decoded two-sheet profiles with two bottom gaps whose
first occupied phase lies in the first reduced sheet. The ground corollary
additionally assumes least period.**

Assume $d=2$ and let a decoded sheet profile have

```math
b_{\min}^{\mathrm{sh}}(I)=2,
\qquad
p:=\min\{t:L_t>0\}<u_0.
```

Then the profile has proper sheet period. Consequently every least-period
two-sheet ground decoding satisfies

```math
\boxed{b_{\min}^{\mathrm{sh}}(I_0)\ge3.}
\tag{SDN-R7h.1}
```

**Proof.** Put

```math
J_t
:=
t+\left\lfloor\frac{tz_0}{u_0}\right\rfloor
=
\left\lfloor\frac{tn_0}{u_0}\right\rfloor,
\qquad
c_0:=1,
\qquad
c_1:=5.
```

By SDN-R7g.3a--SDN-R7g.3b, the support consists of two disconnected
height-one components beginning at phases $p<q$. Encode a singleton by
$\delta=0$ and a zero-increment adjacent domino by $\delta=1$. The
normalized mass of one component is

```math
T(t,\delta)
=
c_\delta
2^{J_t-3}
3^{2u_0-t-1-\delta}.
\tag{SDN-R7h.2}
```

Factoring the common powers from $T(p,\delta_p)+T(q,\delta_q)$ shows that
full cofactor divisibility is equivalent to

```math
\boxed{
\mathsf U+\mathsf V
\mid
c_{\delta_p}3^B
+
c_{\delta_q}2^A,}
\qquad
A:=J_q-J_p,
\qquad
B:=q-p+\delta_q-\delta_p.
\tag{SDN-R7h.3}
```

The omitted common factor is a $2,3$ monomial and
$D_{\mathrm{cof}}=\mathsf U+\mathsf V$ is coprime to six. Also $p\ge2$,
$J_p\ge3$, and $J_{u_0-1}=n_0-2$.

Suppose first that $q<u_0$. Then

```math
A\le n_0-5,
\qquad
B\le u_0-2.
```

The positive right side of (SDN-R7h.3) is therefore at most

```math
\frac5{9}\mathsf V+
\frac5{32}\mathsf U
<
\mathsf U+\mathsf V,
```

so it cannot be divisible by $\mathsf U+\mathsf V$.

It remains to write $q=u_0+r$, where $0\le r<u_0$. If $r>p$, put

```math
A':=J_r-J_p,
\qquad
B':=r-p+\delta_q-\delta_p.
```

Then $A=n_0+A'$ and $B=u_0+B'$. Reduction modulo
$\mathsf U+\mathsf V$ turns (SDN-R7h.3) into

```math
c_{\delta_p}3^{B'}
-
c_{\delta_q}2^{A'}
\equiv0
\pmod{\mathsf U+\mathsf V}.
\tag{SDN-R7h.4}
```

Here

```math
1\le A'\le n_0-5,
\qquad
0\le B'\le u_0-2,
```

so the two positive terms in (SDN-R7h.4) are respectively smaller than
$\mathsf V$ and $\mathsf U$. Their difference has absolute value below
$\mathsf U+\mathsf V$ and is nonzero by unique prime factorization with
$c_{\delta}\in\{1,5\}$. This is impossible.

If $r<p$, put

```math
A':=J_p-J_r,
\qquad
B':=p-r+\delta_p-\delta_q.
```

Now $A=n_0-A'$ and $B=u_0-B'$. Multiplication by the unit
$2^{A'}3^{B'}$ reduces (SDN-R7h.3) to

```math
c_{\delta_p}2^{A'}
-
c_{\delta_q}3^{B'}
\equiv0
\pmod{\mathsf U+\mathsf V}.
\tag{SDN-R7h.5}
```

If $\delta_p=0$, then $A'\le n_0-2$. If $\delta_p=1$, the domino condition
$a_p=0$ and $a_{u_0-1}=1$ give $p\le u_0-2$ and
$J_{p+1}=J_p+1\le n_0-2$, sharpening this to
$A'\le n_0-3$. Hence
$c_{\delta_p}2^{A'}<\mathsf U$. Disconnectedness gives

```math
q-p\ge2+\delta_p,
\qquad
B'\le u_0-2-\delta_q,
```

and therefore $c_{\delta_q}3^{B'}<\mathsf V$. Again the difference is
nonzero and has absolute value below the modulus, a contradiction.

Finally let $r=p$. If $\delta_p=\delta_q$, the two components are exact
$u_0$-shifts, so $L_{t+u_0}=L_t$ and the profile has proper sheet period. If
$(\delta_p,\delta_q)=(0,1)$, the right side of (SDN-R7h.3) is congruent to
$-2\mathsf V$ modulo $\mathsf U+\mathsf V$. If
$(\delta_p,\delta_q)=(1,0)$, multiplying it by three gives residue
$2\mathsf V$. Both residues are nonzero because
$0<2\mathsf V<\mathsf U+\mathsf V$. Thus unequal component types cannot
decode, and equal types give proper period.

Every least-period two-sheet ground decoding has $p_0<u_0$ by SDN-R7e and
has at least two bottom gaps by SDN-R7g. The two-bottom case has just been
shown to have proper period, proving (SDN-R7h.1). $\square$

### SDN-R7i. Two-Bottom Last-Sheet Localization

**Status: Proved for every decoded noncoprime profile with two bottom gaps
whose first occupied phase lies in the first reduced sheet. The ground
separation corollary additionally assumes least period and $d\ge3$.**

Assume

```math
b_{\min}^{\mathrm{sh}}(I)=2,
\qquad
p:=\min\{t:L_t>0\}<u_0,
```

and let $q$ be the first phase of the second support component. Then that
component begins strictly inside the last reduced sheet:

```math
\boxed{
q=(d-1)u_0+r,
\qquad
1\le r<u_0.}
\tag{SDN-R7i.1}
```

Consequently all internal seam heights vanish. If a least-period ground
decoding has $d\ge3$ and exactly two bottom gaps, then its reduced blocks are
nonconstant and SDN-R7b gives the stronger separation

```math
\boxed{
\varepsilon_{n,u}>\log_2 3.}
\tag{SDN-R7i.2}
```

**Proof.** Retain the component code
$\delta\in\{0,1\}$ and $c_0=1,c_1=5$ from SDN-R7h, but allow every
$d\ge2$. With

```math
J_t:=t+\left\lfloor\frac{tz_0}{u_0}\right\rfloor,
```

the two component masses are

```math
T_d(t,\delta)
=
c_\delta2^{J_t-3}3^{du_0-t-1-\delta}.
```

Write $q=su_0+r$, where $0\le r<u_0$. Since
$J_{su_0+r}=sn_0+J_r$, factoring the common $2,3$ monomial reduces cofactor
divisibility to

```math
D_{\mathrm{cof}}\mid
c_{\delta_p}3^B+c_{\delta_q}2^A,
\qquad
A:=J_q-J_p,
\qquad
B:=q-p+\delta_q-\delta_p.
\tag{SDN-R7i.3}
```

As before, $p\ge2$, $J_p\ge3$, and $J_r\le n_0-2$. If $s\le d-2$, then

```math
A\le(s+1)n_0-5,
\qquad
B\le(s+1)u_0-2.
```

Therefore the positive right side of (SDN-R7i.3) is at most

```math
\frac5{32}\mathsf U^{s+1}
+
\frac5{9}\mathsf V^{s+1}
<
\mathsf U^{d-1}+\mathsf V^{d-1}
\le
D_{\mathrm{cof}},
```

contradicting divisibility. Hence $s=d-1$.

It remains to exclude $r=0$. In that case the right side of
(SDN-R7i.3) is

```math
c_{\delta_p}
\frac{\mathsf V^{d-1}}{3^{p-\delta_q+\delta_p}}
+
c_{\delta_q}
\frac{\mathsf U^{d-1}}{2^{J_p}}.
```

If $\delta_p=0$, the first coefficient is at most $1/3$; if
$\delta_p=1$, it is at most $5/9$. The second coefficient is at most $5/8$
because $J_p\ge3$. The sum is again strictly smaller than
$\mathsf U^{d-1}+\mathsf V^{d-1}\le D_{\mathrm{cof}}$, a contradiction.
This proves (SDN-R7i.1).

For a least-period ground decoding, SDN-R7e gives $p_0<u_0$. Equation
(SDN-R7i.1) leaves the first and last support components strictly inside
their sheets and every middle sheet empty, so all internal seams have height
zero. When $d\ge3$, the first, empty middle, and last reduced blocks are
nonconstant. SDN-R7b on its exact endpoint-zero ground domain then gives
(SDN-R7i.2). $\square$

## Brief Related Data Notes

These observations are finite calibration only and are not inputs to the
proofs above.

- The new exact arbitrary-seam panel audited 74,657 height-capped legal
  profiles on seven declared positive noncoprime rows. It found 67,480
  profiles with a nonzero internal seam, 116 cofactor-admissible profiles,
  one cofactor-admissible nonrepeated profile, and zero failed exact checks.
  The durable report is
  [`seam_loss_panel_20260802_summary.md`](../../../../working_data/signed_descent_noncoprime/seam_loss_panel_20260802_summary.md).
- The unique nonrepeated cofactor hit in that panel occurs on $(n,u)=(18,10)$
  with $H=3$, cleared vector $(1152,1907)$, rooted loss $157{,}040$, and
  oscillation $755=\mathsf U+\mathsf V$. It passes the general
  $96\Delta>55\mathsf V^d$ bound and the sharper two-sheet
  $4\Delta>3\mathsf V^2$ bound.
- The earlier sheet-core panel audited 72,674 profiles, finding 2,665
  reduced-core zeros but no full-$D$ zero. Its reviewed scope and artifacts
  are recorded in
  [`signed-descent-noncoprime-emp-results.md`](./signed-descent-noncoprime-emp-results.md).
