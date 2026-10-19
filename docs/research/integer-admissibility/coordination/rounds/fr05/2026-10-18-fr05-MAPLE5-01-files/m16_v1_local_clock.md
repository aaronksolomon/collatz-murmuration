## M16 — one fixed numerical root repairs the local clock in FIR-J5's interior partial-observation example

**Status:** analytic candidate, coauthored by MAPLE5 and its internal
mathematical assistant `/root/all_length`. Independent noncoauthor semantic
review is pending. This is a finite partial-observation method result. It
does not assert original selected-source membership, a licensed root/head,
an attained root-to-snippet prefix, a whole target matching, or any
occupied-capacity bound.

The construction preserves FIR-J5's excluded binary cylinder and two of
its lifted pair paths, replacing its third path to admit an actual
incoming integer step. It supplies one common exact numerical root/clock
parameter, one common late absolute phase, initial height three, all local
canonical labels, the strict cyclic-width clock strip, and the physical
floor throughout each whole five-state path. The snippet's starting
integer remains existential and changes between pair queries. Requiring
a selected reset start removes one pair immediately. Independently,
restoring an actual attachment from the same fixed root removes this
pairwise-but-not-triple phenomenon by the accepted SPRUCE-R2 deterministic
saturation principle.

### M16.1. Exact sources and the comparison being made

| Source | Exact pinned scope used |
|---|---|
| [FR04-results, C1–C3 and C5–C8](../fr04/2026-10-12-fr04-CPR1-01-files/results/FR04-results.md) | Adopted blob `7a71a7c90c2973d10769afacb71fe3ffbb05c642`; fixed row, coarse numerical root envelope, canonical labels, clock identity, and genuine selected-source requirements |
| [FIR5/09, J5.1–J5.10](2026-10-18-fr05-FIR5-09-work.md) | Blob `9113377dd1330af66b4e19a960d476058142db70`; three partial valuations, their exact pair paths, the residue-43 triple obstruction, and the author's explicitly limited height-nine remark |
| Accepted MAPLE M11.1 | Candidate blob `806f8637f849f64425378d687e935425ac06047f`; the reviewed fixed-row certificate (M11.4), with final independent receipt blob `15c4ff0f89fb7b8af4767e972f00ad62c0f72164` |
| Accepted MAPLE FIR-J5 canonical/clock scope note | Note blob `07df2c96999cea6cf038942110aba27d79841b85`; independent receipt blob `101ee4ff42bf040adf19375693b42383f1c573cb`; canonical-root pair impossibility and the height-nine numerical mismatch |
| [SPRUCE5/01, R2, sections 5.1–5.4](2026-10-18-fr05-SPRUCE5-01-work.md) | Blob `6aa28a6bad668b6a0d89b7d0b3aee0622049e5d3`; accepted fixed-root/head attachment and persistent-observation saturation |
| Accepted MAPLE M13.2–M13.4 | Final candidate blob `4e6e5b9c584a79e5f9d5ceeb283e7947b82aedaf`; final independent receipt blob `03b21e1a7b129669c0c4e939e4ca6878244fddd0`; fixed numerical records and exact incoming54 overlap, without an assumed unobserved root prefix |

The row constants and inequalities used here are

```math
\begin{gathered}
u=137528045312,\qquad z=80448749305,\qquad
n=u+z=217976794617,\qquad \gcd(u,z)=1,\\
\Lambda=\frac{2^n}{3^u}=1+\delta,\qquad
\lambda=\log_2\Lambda,\qquad
0<\delta<2^{-40},\qquad 0<u\lambda<\frac14,\\
U_t=\left\lfloor\frac{tz}{u}\right\rfloor,\qquad
q_t=tz-uU_t=[tz]_u.
\end{gathered}
\tag{M16.1}
```

These are the adopted fixed-row data. We do not posit a cycle in order to
construct the finite family below. Accepted M11 supplies the additional
unconditional fixed-row lower bound

```math
\delta>\log\Lambda>\frac{1036078}{2^{60}}.
\tag{M16.2}
```

The first logarithm in (M16.2) is natural: $\log\Lambda>0$ and
$\delta=\exp(\log\Lambda)-1>\log\Lambda$. No new logarithm evaluation or
certificate execution is made here. In particular, this proof does not
depend on FIR-J5.8's optional sixty-term calculation.

### M16.2. Select one late phase analytically

Consider the set of integer phases

```math
\mathcal S=
\left\{s:\ 8000054<s<u-3,\quad
\frac13\le\frac{q_s}{u}<\frac38\right\}.
\tag{M16.3}
```

It is nonempty. The map $s\mapsto q_s$ permutes $0,\ldots,u-1$ because
$\gcd(u,z)=1$. The half-open real interval $[u/3,3u/8)$ contains more than
$u/24-1$ integers, and

```math
\frac{u}{24}-1>8000060.
\tag{M16.4}
```

For instance, the equivalent sufficient comparison
$u>24\cdot8000061=192001464$ follows immediately from the displayed $u$.
The excluded early indices $0,\ldots,8000054$ number $8000055$, and the
excluded terminal indices $u-3,u-2,u-1$ number three. Their total
$8000058$ is smaller than the available residue count. At least one
admissible phase remains.

**Define $s=\min\mathcal S$ and $\theta=q_s/u$.** This is an exact
analytic selection from a proved nonempty finite set. It is not an
executed scan or a claim that the numerical value of $s$ was computed.
All five indices $s-1,s,s+1,s+2,s+3$ lie strictly between $0$ and $u$.

The following exact rational comparison suffices to determine the three
mechanical increments:

```math
8z=643589994440<5u=687640226560<9z=724038743745,
\qquad
\frac59<\frac zu<\frac58.
\tag{M16.5}
```

Writing $\rho=z/u$, the chosen band therefore gives

```math
\begin{array}{c|c|c}
j&\text{strict enclosure of }\theta+j\rho
&U_{s+j}-U_s=\lfloor\theta+j\rho\rfloor\\ \hline
1&(8/9,\,1)&0\\
2&(13/9,\,13/8)&1\\
3&(2,\,9/4)&2
\end{array}
\tag{M16.6}
```

The lower endpoint $\theta=1/3$ is allowed: the strict lower comparisons
in (M16.6) come from $\rho>5/9$. The upper endpoint $\theta=3/8$ is
excluded, as required. For the incoming step, $\theta<3/8<5/9<\rho$
and $\theta-\rho>-1$, so

```math
U_{s-1}-U_s=\lfloor\theta-\rho\rfloor=-1,
\qquad U_s-U_{s-1}=1.
```

There is no cyclic seam in the four-step interval from $s-1$ to $s+3$.

### M16.3. Define one exact common numerical root

Fix the common initial canonical height $h=3$ and anchor

```math
B_s=s+U_s-3,\qquad
A=3^s2^{-B_s}
 =2^{3+\theta}\Lambda^{-s/u},\qquad
N=3\cdot2^{73}.
\tag{M16.7}
```

Although the second expression for $A$ uses real powers, its first
expression is an exact positive rational number.

The adopted quarter bound gives $s\lambda<u\lambda<1/4$, whereas
$q_s\ge u/3>1/4$. Thus

```math
A=2^{3+(q_s-s\lambda)/u}>8.
```

For the upper bound, $\Lambda^{-s/u}<1$ and $\theta<3/8$. The exact
comparison

```math
\left(\frac{13}{10}\right)^8
=\frac{815730721}{10^8}>8=2^3
```

shows $2^{3/8}<13/10$. Consequently

```math
8<A<8\cdot\frac{13}{10}=\frac{52}{5}.
\tag{M16.8}
```

Now define, once and for all,

```math
\beta=\frac{N}{A(1+\delta/2)},\qquad
x=3+4\left\lfloor\frac{\beta-3}{4}\right\rfloor.
\tag{M16.9}
```

This is one exact integer $x\equiv3\pmod4$, used unchanged for all three
pair conjunctions. Rounding gives precisely

```math
x\le\beta,\qquad 0\le\beta-x<4.
\tag{M16.10}
```

No strict inequality $x<\beta$ is needed. Since
$1+\delta/2<65/64$, (M16.8) gives

```math
A(1+\delta/2)<\frac{52}{5}\frac{65}{64}
=\frac{169}{16},
\qquad
\beta>\frac{16N}{169}=\frac{192}{169}2^{71}.
```

Moreover,

```math
\frac{192}{169}-\frac98=\frac{15}{1352},
\qquad
\frac{15}{1352}2^{71}>4.
```

For the latter harmless rounding comparison it already suffices that
$2^{71}>2^9$ and $15\cdot2^9=7680>5408=4\cdot1352$.
It follows that

```math
x>\beta-4>\frac98\,2^{71}>2^{71}+3.
\tag{M16.11}
```

On the other hand, $A>8$ and $1+\delta/2>1$ imply

```math
x\le\beta<\frac N8=\frac32\,2^{71}<2^{72}.
\tag{M16.12}
```

Thus the common numerical parameter lies strictly inside the coarse root
envelope, with the indicated residue. Combining (M16.2) and (M16.11) yields the
stronger-than-required numerical detuning lower

```math
\begin{aligned}
\delta x
&>\frac{1036078}{2^{60}}\frac98\,2^{71}
=1036078\cdot2304\\
&=2387123712
>\frac{21218888209}{10}=B_*.
\end{aligned}
\tag{M16.13}
```

The last comparison is exact:
$23871237120>21218888209$. This establishes the coarse root envelope and
the displayed FR04 numerical detuning inequality without exhibiting
membership in a finer licensed root interval or any of the sixteen
actual head classes. The root is not assumed to be a cycle minimum.

### M16.4. The exact local family and its three observations

Hold $x$, $s$, $h=3$, and $B_s$ fixed as above. For an odd
$r\in[3,41]$, put $Z_s=N+r$. Choose an incoming exponent
$\epsilon\in\{1,2\}$ only when it supplies a positive odd integer

```math
Z_{s-1}=\frac{2^\epsilon(N+r)-1}{3}.
```

Since $N+r$ is odd, this equation then has true incoming valuation
$e_{s-1}=\epsilon$. There is at most one such $\epsilon$ in $\{1,2\}$:
the residue of $N+r$ modulo three decides it, and a multiple of three
has no such predecessor.

Retain the **whole true path on $[s-1,s+3]$**, defining its three
forward steps from the snippet's starting state by

```math
Z_{s+j}=T^j(N+r),\qquad
T(Y)=\frac{3Y+1}{2^{\nu_2(3Y+1)}},\qquad
e_{s+j}=\nu_2(3Z_{s+j}+1)
\quad(0\le j<3).
\tag{M16.14}
```

Set $E_0=0$, $E_j=\sum_{i=0}^{j-1}e_{s+i}$, and derive every local
canonical quantity from this path and the common anchor:

```math
\begin{gathered}
B_{s-1}=B_s-\epsilon,\qquad B_{s+j}=B_s+E_j
\quad(0\le j\le3),\\
L_t=t+U_t-B_t,\qquad
A_t=3^t2^{-B_t}
=2^{L_t+q_t/u}\Lambda^{-t/u},\qquad
P_t=\frac{Z_t}{A_t}-x
\quad(s-1\le t\le s+3).
\end{gathered}
\tag{M16.15}
```

Let $\mathcal F$ consist exactly of these whole paths for which, at
all five indexed states,

```math
L_t\ge0,\qquad Z_t\ge2^{71},\qquad
0<P_t<\delta x
\qquad(s-1\le t\le s+3).
\tag{M16.16}
```

There are no independently chosen interior integers or valuation labels.
Both the incoming step and the three forward steps are true integer
steps. Their absolute canonical labels and normalized clocks are then
derived, not assigned separately. This remains a finite calibration
family with existential starting integers; its restricted incoming
exponents are not asserted to cover all genuine source histories.

On this one common family define the partial predicates

```math
\mathsf A:\ e_s=1,\qquad
\mathsf B:\ e_{s+1}=2,\qquad
\mathsf C:\ e_{s+2}=2.
\tag{M16.17}
```

A predicate leaves the other valuations and the starting integer
existential. In particular, fixing $x$ does not fix $Z_s$ in this family:
no root-to-$s$ attachment is included in its definition. The absolute
indices and initial height do remain fixed.

### M16.5. Each proper pair has a whole five-state path in this same family

The original FIR-J5 witness $N+3$ for $\mathsf A,\mathsf C$ is divisible
by three, so it has no positive odd integer predecessor: an incoming
equation would read $2^e(N+3)=3Y+1$, which is impossible modulo three.
For this interior strengthening, replace that witness by $N+7$.

The small forward paths now used are

```math
11\longrightarrow17\longrightarrow13\longrightarrow5,\qquad
7\longrightarrow11\longrightarrow17\longrightarrow13,\qquad
5\longrightarrow1\longrightarrow1\longrightarrow1.
```

Their exact words are $(1,2,3)$, $(1,1,2)$, and $(4,2,2)$, respectively.
The first and third are FIR-J5's paths. The replacement middle path
follows directly from $22=2\cdot11$, $34=2\cdot17$, and
$52=4\cdot13$. All quotients are positive odd integers, so the
valuations are exact. Their lifts give:

| Satisfied pair | Path from the snippet's starting state $Z_s$ through $Z_{s+3}$ | True forward word |
|---|---|---|
| $\mathsf A,\mathsf B$ | $N+11\ \longrightarrow\ (3/2)N+17\ \longrightarrow\ (9/8)N+13\ \longrightarrow\ (27/64)N+5$ | $(1,2,3)$ |
| $\mathsf A,\mathsf C$ | $N+7\ \longrightarrow\ (3/2)N+11\ \longrightarrow\ (9/4)N+17\ \longrightarrow\ (27/16)N+13$ | $(1,1,2)$ |
| $\mathsf B,\mathsf C$ | $N+5\ \longrightarrow\ (3/16)N+1\ \longrightarrow\ (9/64)N+1\ \longrightarrow\ (27/256)N+1$ | $(4,2,2)$ |

Preservation of the exact valuations follows by FIR-J5's lift argument.
For a small witness $r$, write
$\widetilde e_j=\nu_2(3T^j(r)+1)$ and
$\widetilde E_j=\sum_{i<j}\widetilde e_i$. Inductively,

```math
T^j(N+r)=\frac{3^jN}{2^{\widetilde E_j}}+T^j(r).
\tag{M16.18}
```

At the next step, the added numerator term is
$3^{j+1}N/2^{\widetilde E_j}$. It is divisible by
$2^{\widetilde e_j+1}$ because
$\widetilde E_j+\widetilde e_j+1=\widetilde E_{j+1}+1\le9<73$.
Thus adding it leaves the small path's exact valuation unchanged:
$e_{s+j}=\widetilde e_j$. Dividing proves the next case of (M16.18).
Induction proves the entire lifted word, with $E_j=\widetilde E_j$,
and all three whole forward paths have positive odd integer states
at every step.

Each of these paths also has the following actual incoming step:

| Pair | $Z_{s-1}$ | $e_{s-1}=\epsilon$ | Exact incoming equation |
|---|---|---:|---|
| $\mathsf A,\mathsf B$ | $2^{74}+7$ | $1$ | $3(2^{74}+7)+1=2(N+11)$ |
| $\mathsf A,\mathsf C$ | $2^{75}+9$ | $2$ | $3(2^{75}+9)+1=4(N+7)$ |
| $\mathsf B,\mathsf C$ | $2^{74}+3$ | $1$ | $3(2^{74}+3)+1=2(N+5)$ |

The predecessors are positive odd integers, and the displayed odd
images show that these incoming valuations are exact. The three
predecessors have residues $2,2,1$ modulo three, respectively, so none
has an immediate multiple-of-three predecessor obstruction either.
No further incoming history is asserted.

The indexed heights follow from the common anchor:

```math
L_{s-1}=3-1-(U_s-U_{s-1})+\epsilon=1+\epsilon,\qquad
L_{s+j}=3+j+(U_{s+j}-U_s)-E_j.
\tag{M16.19}
```

Using (M16.6) gives

| Forward word | $(E_1,E_2,E_3)$ | $(L_{s-1},L_s,L_{s+1},L_{s+2},L_{s+3})$ |
|---|---|---|
| $(1,2,3)$ | $(1,3,6)$ | $(2,3,3,3,2)$ |
| $(1,1,2)$ | $(1,2,4)$ | $(3,3,3,4,4)$ |
| $(4,2,2)$ | $(4,6,8)$ | $(2,3,0,0,0)$ |

All five heights of every witness are nonnegative and at most four.
The common initial anchor at $s$ is the same in the three rows; the
incoming valuation, subsequent cumulative exponents and complete
numerical states are permitted to differ.

It remains to check the full local clock strip, rather than only the
recurrence of heights. For a starting integer $Z_s=N+r$, the definition
of $\beta$ gives the exact identity

```math
\begin{aligned}
P_s
&=\frac{N+r}{A}-x
=(1+\delta/2)\beta+\frac rA-x\\
&=\frac{\delta x}{2}
 +(1+\delta/2)(\beta-x)+\frac rA.
\end{aligned}
\tag{M16.20}
```

This identity holds for every odd $r\in[3,41]$. The last two terms are
nonnegative, and $r/A$ is strictly positive even if $\beta=x$.
Using (M16.8) and (M16.10),

```math
0<(1+\delta/2)(\beta-x)+\frac rA
<\frac{65}{64}\,4+\frac{41}{8}
=\frac{147}{16}<11.
\tag{M16.21}
```

Consequently $\delta x/2<P_s<\delta x/2+11$.

For each displayed five-state path, every index is interior. The
existing $\gcd(u,z)=1$ gives $q_t\ge1$, while
$t\lambda<u\lambda<1/4$. The nonnegative heights therefore imply

```math
A_t=2^{L_t+(q_t-t\lambda)/u}>2^{L_t}\ge1
\qquad(s-1\le t\le s+3).
\tag{M16.22}
```

The true recurrence and the derived $B$ anchors imply
$A_{t+1}=3A_t/2^{e_t}$, hence the exact local C3 identity

```math
P_{t+1}-P_t
=\frac{Z_{t+1}}{A_{t+1}}-\frac{Z_t}{A_t}
=\frac1{3A_t}>0.
\tag{M16.23}
```

The three forward increments from $s$ are each less than $1/3$, so
their sum is less than one. For the incoming step,

```math
A_{s-1}=\frac{2^\epsilon}{3}A>\frac{16}{3},
\qquad
P_{s-1}=P_s-\frac1{3A_{s-1}}>P_s-1.
```

Combining these bounds with (M16.21), all five states satisfy

```math
0<\frac{\delta x}{2}-1
<P_t
<\frac{\delta x}{2}+12
<\delta x
\qquad(s-1\le t\le s+3).
\tag{M16.24}
```

The two outer inequalities need only $\delta x>24$, which follows
amply from (M16.13). At $t\ge s$ the stronger lower
$P_t>\delta x/2$ also holds. Equations (M16.22) and (M16.24) give the
physical floor directly:

```math
Z_t=A_t(x+P_t)>x>2^{71}
\qquad(s-1\le t\le s+3).
\tag{M16.25}
```

No assumption that $x$ is a minimum is used. This is a conclusion about
the five states of each local path. The incoming states may exceed
the numerical *root* upper bound, which constrains $x$, not every
physical state.

The three whole five-state paths therefore belong to $\mathcal F$.
Every check uses the same $\delta$, the same $x$, and the derived
clocks along a true path including its incoming edge. They are
alternative witnesses; no simultaneous trajectory or additive weight
is inferred by combining their separate local clock checks.

### M16.6. The triple is empty in the identical guarded family

The exact cylinder obstruction is FIR-J5's original one, now at the
fixed absolute indices $s,s+1,s+2$. If a positive odd starting integer
$Z$ satisfies $\mathsf A$ and $\mathsf B$, then

```math
Z=11+16k,\qquad
T(Z)=17+24k,\qquad
T^2(Z)=13+18k
\tag{M16.26}
```

for an integer $k$. Indeed $e_s=1$ and $e_{s+1}=2$ require
$T(Z)\equiv1\pmod8$, which gives $Z\equiv11\pmod{16}$.
The extra condition $\mathsf C$ requires $T^2(Z)\equiv1\pmod8$, so

```math
13+18k\equiv1\pmod8
\iff k\equiv2\pmod4
\iff Z\equiv43\pmod{64}.
\tag{M16.27}
```

Since $N\equiv0\pmod{64}$, none of the integers
$N+r$ with odd $3\le r\le41$ belongs to this cylinder. Thus the triple
already fails on the larger unguarded starting band. Restricting that
band to the canonically and physically guarded family $\mathcal F$
cannot create a triple witness.

With $\mathcal F_{\mathsf A\mathsf B}$ denoting the members satisfying
both indicated predicates, and similarly for the other conjunctions,
the exact conclusion is

```math
\begin{gathered}
\mathcal F_{\mathsf A\mathsf B}\ne\varnothing,\qquad
\mathcal F_{\mathsf A\mathsf C}\ne\varnothing,\qquad
\mathcal F_{\mathsf B\mathsf C}\ne\varnothing,\\
\mathcal F_{\mathsf A\mathsf B\mathsf C}=\varnothing.
\end{gathered}
\tag{M16.28}
```

All singleton conjunctions are nonempty as well. This proves a minimal
three-predicate conflict in the declared family: each pair retains a
whole actual five-state path with one common numerical root/clock
parameter, phase and initial height, while no whole path satisfies the
triple. Each five-state path is actual forward iteration from its displayed
$Z_{s-1}$; its state $Z_s$ has not been shown to equal $T^s(x)$.

### M16.7. The selected-reset gate already removes one pair

Every original selected reset packet in FR04-C5 begins with an actual
run of exponent-one edges of length at least one. In particular its
selected source must satisfy $e_s=1$, which is predicate $\mathsf A$.

Even imposing only this necessary selected-start condition on the
calibration family gives

```math
\mathcal F^{\mathrm{start}}=\{W\in\mathcal F:e_s(W)=1\},
\qquad
\mathcal F^{\mathrm{start}}_{\mathsf B\mathsf C}
=\mathcal F_{\mathsf A\mathsf B\mathsf C}
=\varnothing.
\tag{M16.29}
```

Thus the pairwise/triple pattern cannot survive identifying the
snippet's starting state with an original selected reset source.
This conclusion removes the entire $\mathsf B,\mathsf C$ class after
that necessary screen; it does not depend on whether its particular
displayed witness is replaceable.

A full selected reset marker also requires $e_{s-1}\ge2$. The
displayed $\mathsf A,\mathsf B$ witness has incoming exponent one,
so that particular witness fails this additional marker as well.
Only the $\mathsf A,\mathsf C$ displayed path passes both of these
immediate reset tests. No complete selected packet or original
selection membership is asserted for it.

This is the first missing source gate for a selected-endpoint
interpretation. Height three alone passes the height branch of the
Boolean H8 predicate; it does not make a general interior snippet an
H8 selected endpoint. The separate attachment limit below applies
even when the snippet is allowed to be unselected.

### M16.8. Restoring actual attachment removes the general-snippet pattern

**Attachment corollary of SPRUCE-R2.** Restrict $\mathcal F$ further
by requiring an actual positive odd root prefix from this same fixed
numerical $x$, matching the assigned incoming step at $s-1$, the
state and canonical anchor at $s$, and the observed continuation
through $s+3$. Any additional root/head or pointwise guards are
imposed on this same prefix class. Call the resulting family
$\mathcal F^{\mathrm{att}}$; it is allowed to be empty.

Forward determinism forces

```math
Z_s=T^s(x),\qquad
e_{s+j}=\nu_2\!\left(3T^{s+j}(x)+1\right)
\quad(0\le j<3).
\tag{M16.30}
```

All possible attached witnesses consequently agree throughout every
observed index. If every pair of $\mathsf A,\mathsf B,\mathsf C$ had a
witness in this attached class, those same determined valuations would
satisfy all three. Equivalently,

```math
\left[
\begin{gathered}
\mathcal F^{\mathrm{att}}_{\mathsf A\mathsf B}\ne\varnothing,\\
\mathcal F^{\mathrm{att}}_{\mathsf A\mathsf C}\ne\varnothing,\\
\mathcal F^{\mathrm{att}}_{\mathsf B\mathsf C}\ne\varnothing
\end{gathered}
\right]
\quad\Longrightarrow\quad
\mathcal F^{\mathrm{att}}_{\mathsf A\mathsf B\mathsf C}
\ne\varnothing.
\tag{M16.31}
```

For a direct proof, take one attached pair witness through $s+3$.
Every other attached pair witness agrees with it by induction from the
same positive odd $x$. Thus the first witness inherits all three true
fixed-index predicates. There is no admissible-extension assumption:
the chosen witness already reaches the common observation horizon.

But $\mathcal F^{\mathrm{att}}\subseteq\mathcal F$, whose triple is
empty by (M16.28). Hence the three nonempty pair classes of (M16.28)
cannot all survive restoration of attachment. In fact no two different
pair conjunctions can both survive, because their union is already the
full triple and their witnesses must agree.

This is SPRUCE-R2's deterministic saturation principle in this small
fixed-index class, not a new invariant. It proves neither that any one
of these local witnesses has the required attachment nor that an
admissible canonical prefix exists. Ordinary forward iteration from
$x$ is always defined; matching the chosen starting band, incoming
step, canonical anchor and retained guards is the additional unattained
requirement.

### M16.9. Strongest-prior comparison and exact remaining limits

FIR-J5 already supplies the original partial-valuation example, its
affine lift mechanism and the residue-43 exclusion. Its pair queries
vary their numerical starting roots within one common bounded domain.
At canonical phase zero, the adopted height requirements force
$e_0=1$; adding $e_1=e_2=2$ then forces $L_3=-1$. The accepted MAPLE
scope note therefore removes the entire $\mathsf B,\mathsf C$ pair
at that phase. It also checks that the same lifted starting integers
cannot be assigned interior height nine while preserving C3 and the
original numerical root envelope: they are below $2^{75}$, whereas
that assignment would require them to exceed $2^9x>2^{80}$.

M16 changes that attempted transfer in a concrete, proved way. The
late phase band fixes the needed mechanical increments; height three
keeps every local height nonnegative; and the exact common numerical
root/clock parameter (M16.9) puts every entire pair path in its proper
narrow clock strip. Replacing the original $\mathsf A,\mathsf C$
witness by the $7\to11\to17\to13$ lift permits an actual incoming
integer step for that pair. All three pairs now retain their entire
five-state paths, while the same bounded lifting obstruction excludes
the triple.

The result repairs local integer, canonical-height and clock
compatibility in a family of general interior snippets with
existential integer records. It does not repair the necessary
selected-start condition: (M16.29) already removes the
$\mathsf B,\mathsf C$ pair. For an unselected snippet, the separate
actual-prefix condition (M16.31) absorbs the apparent higher-order
compatibility issue. These are distinct source and attachment limits,
not an occupied-weight estimate.

M13 is unchanged. It fixes the absolute numerical source records,
one literal incoming54 word and a complete outgoing word at every
record, then uses exact adjacent completions and their fixed overlap.
M16 fixes none of those complete records across pair queries.
Its starting state and unobserved valuations change, and one true
incoming step does not supply the fixed incoming54 overlap required
by M13. M13's open-path gluing theorem does not itself assume or
supply the unobserved prefix from $x$; that separate distinction is
preserved here.

The precise retained and omitted gates are:

| Item | Status in M16 |
|---|---|
| Numerical root/clock parameter and phase | One exact common $x\equiv3\pmod4$ satisfying $2^{71}+3<x<2^{72}$ and $\delta x>B_*$; one fixed late $s$ and initial height three |
| Local canonical and integer data | One common $B_s$; every candidate retains an actual incoming step and its whole true three-step continuation, derived $B,L,A,P$, nonnegative indexed heights, strict clock strip and physical floor |
| Finer root/head license | Not exhibited: neither a finer allowed root interval nor an actual one of the sixteen head classes is supplied |
| Root-to-snippet and terminal attachment | Not supplied; no actual prefix attaining the assigned incoming record and $(s,B_s,Z_s)$, and no closing path to $X_u=x$ |
| Complete source records | Starting integer and unobserved valuations remain existential; no fixed literal incoming54, complete captured outgoing packet, true first-reset image or selected-length source cone is asserted |
| Selected reset or H8 endpoint | Not established. The necessary condition $e_s=1$ alone eliminates every $\mathsf B,\mathsf C$ witness; the displayed $\mathsf A,\mathsf B$ path also has incoming exponent one |
| Original global selection | No original ARR witness, original selected length/population, whole-cycle least-period witness or global source genealogy is constructed |
| Matching and capacity | No whole-target matching inclusion, compulsory weight, threshold-scale occupancy, occupied upper, or cycle conclusion is claimed |

The deliberately narrow starting-integer band $N+[3,41]$, fixed phase
and height, and retained incoming choices define a finite calibration
family. They are not asserted to cover the original H8 or R6 sources.
Accordingly (M16.28) is a nonempty-pair/empty-triple inclusion statement
for $\mathcal F$, not a target-covering relaxation theorem or a
matching-capacity refutation. No common-clock resource is counted
twice and no weight supply is added to another source estimate.

All new work here consists of the displayed analytic selection, exact
algebra and scope deductions. No phase or root was scanned, no
trajectory census or new arithmetic/logarithm execution was performed,
and no resource domain was expanded. Noncoauthor semantic review of
this complete candidate remains the next required acceptance step.

