# CR08 dispatch refinement R2 — the global ternary vacancy baseline

This mathematical/tactical addendum supersedes the earlier assignment's
suggestion that RR-R59's low-complement branch should lead the asymptotic
attack. All canonical imports below remain valid at their stated scopes.
The mission and model/resource allocation are unchanged. No paid call used
the earlier inputs. This addendum is independently reviewed before dispatch.

## Local corollary from the supplied canonical imports

Assume the RR-R56 domain: one containment-minimal zero, $2\le b<n$,
$G=2^{b-2}$, $Q=2^nG$, and $Q\le E_L<2Q$. Define
```math
m_*=\lfloor E_L/D\rfloor,\qquad q_*=\lfloor Q/D\rfloor,\qquad
R=m_*-q_*,\qquad h_*=\lceil q_*/2\rceil.
```
Let $U,V$ count all bounded nonempty-child survivors of the two signs and
$F=m_*-U-V$ their typed complement, exactly as in RR-R56. Then
```math
U,V\le\left\lceil\frac{2R}{3}\right\rceil,\qquad
F\ge m_*-2\left\lceil\frac{2R}{3}\right\rceil,
\qquad m_*\ge16\Longrightarrow F\ge h_*.
```

**Proof.** RR-R31 puts every upward source in $[1,R]$ and every downward
source in $[q_*+1,m_*]$, each an integer interval of length $R$.
Their respective actual return states are $x_0+4(m+G)$ and
$x_0+4(m-G)$. These states are prime to three: an orbit started odd has
undergone an odd Collatz step by the positive return time, after which
division by two preserves nondivisibility by three. For each sign, one
residue class of $m$ modulo three is therefore forbidden. An interval of
$R$ integers contains at least $\lfloor R/3\rfloor$ members of that
class. This gives both sign caps and the complement inequality.

Since $E_L<2Q$, $q_*\ge\lfloor m_*/2\rfloor$, so write
$R=3a+r$ with $a\ge0$, $r\in\{0,1,2\}$, and
$q_*=R-1+t$ with integral $t\ge0$. The lower bound on $F$ becomes
$2a-1+t$. It is at least $\lceil q_*/2\rceil$ exactly when
$a+t\ge r+1$. If this inequality fails, then
```math
m_*=2R-1+t=6a+2r-1+t\le8r-1\le15.
```
Thus $m_*\ge16$ suffices. This finite threshold belongs to this rounded
bound, not a numerical cutoff on the row length $u$.

**Status and novelty.** This is an elementary consequence of the existing
ordered-sign and ternary-unit machinery, not a new independent congruence
budget or a row-exclusion theorem. It strengthens the generic sign caps
$U,V\le R$ for this purpose. RR-R57 forces $m_*\to\infty$ along
unbounded zero families, and the supplied mass-window corollary supplies
some suitable depth. Consequently the branch $F<h_*$ of RR-R59 cannot
persist asymptotically. Its conditional theorem remains true. Large
opposite-sign populations at lower density can still coexist with
$F\ge h_*$; neither those populations nor all overlap geometry are excluded.

## Sharpened opening remits

- **CNS8, constructive:** seek a new same-parent arithmetic coupling beyond
  this automatic vacancy baseline. Determine what useful combination of
  prefix failure, terminal mismatch and landing geometry is forced, or find
  a cleaner neutral/direct arithmetic mechanism. A large $F$ alone adds no
  new obstruction. Retain RR-R60 and the individual edge-signature bounds
  when actual populations are supplied, but do not assume RR-R59 now forces
  its heavy branch. A restricted theorem needs its population/coverage debt.
- **ADV8, adversarial:** attack attempts to charge the automatic ternary
  vacancies twice or relabel them as first-period failures. Can one genuine
  common-parent mechanism absorb the entire sharpened bound without extra
  cost? Identify the first omitted integer coupling and a precise typed
  discriminator. Prove useful positive structure if that is the better route.
- **ARI8, orthogonal arithmetic:** retain the earlier protected direct
  arithmetic remit, with this stronger prior control. An approach avoiding
  trial-failure bookkeeping is especially useful if it gives a cleaner exact
  condition for one ordered integer orbit.

All three roles may pivot toward a stronger in-scope route. The desired output
remains a complete candidate proof, a sharply scoped counterfamily/method
limit, or an exact reduction with the genuinely new remaining obligation.
Do not merely reprove this addendum or tune its finite threshold.

---

# CR08 opening: adversarial integer-realization and failure attack

Worker identity: ADV8, a fresh disconnected execution lineage. First return
will be relayed by coordinator LOP8; no earlier agent identity is inherited.
Starting function: adversary / falsify / quantitative power / opportunity.

The shared target is whole-row exclusion on the domain below. Find the
weakest real transfer in the leading neutral-filter/direct-arithmetic route
and resolve it as sharply as possible. You may prove a constructive theorem
or replace the route when the adverse analysis exposes a stronger opening.

Your distinct opening is the large failed-trial branch and the reuse escape.
RR-R57 gives many bounded trial starts, not survivors. RR-R56's complement
includes several different failure types; RR-R55 separates them, but its
bound need not fire. Determine whether the actual integer parent forces a
new incidence/capacity statement, or whether a quantified common-parent
mechanism absorbs the proposed demand. Test root normalization, legality,
source/return distinction, empty children, double counting and retained
full-D arithmetic before interpreting counts as a contradiction.

A counterexample built from arbitrary residues or independent filters only
refutes that relaxation. Label precisely what it retains and what it omits.
Try to push the counterfamily to the first genuine integer obstruction and
export that obstruction as an exact target. A method limit needs a specified
method class; unsuccessful proof search is not impossibility. Also attack
whether heavy opposite-sign cross-intersection can be paid for by one common
cell without new arithmetic cost. Choose your strongest discriminator rather
than trying to discharge every suggested question.

Independent peers initially work constructively on overlap/full-D and on
orthogonal direct arithmetic. They have no live access to your work. Return
precise refutations or candidate lemmas with proofs and a useful next handoff.
Compare every claimed gain with the supplied strongest priors; preserve the
finite-row and depth-specific mass-window coverage debts. The context gives
an eventual window at some depth, which need not be the terminal-width depth.

The following context is independently reviewed against the pinned canonical
sources before dispatch. Source labels are provenance, not available tools.

---

# CR08 shared mathematical context

Prepared for the bounded first three-agent push; mathematical source baseline:
`8b04fecf2bed281b9e354959fa9eb52bbe4325f3` (2026-09-29).
Assembly status: draft for independent semantic review before delivery.
This is a task-specific disconnected input, not a new canonical theorem file.
Exact canonical result/equation labels identify the imports below. Their source
proof status is distinct from assembly review and from any new research claim.

## Mission, scope and live obstruction

The strongest target is universal row exclusion on the following precise domain:
for every integral pair $0<z<u$, $\gcd(u,z)=1$, $n=u+z$,
$D=2^n-3^u>1$, prove that no legal bridge in $\mathcal Z_{u,z}$ has
positive odd integer states of least period $u$. Equivalently in the notation
below, rule out every hypothetical zero in that domain. No extension to
noncoprime rows or other sign domains is implicit. A whole-row theorem must
quantify over every eligible bridge, height, root, support and gap histogram in
each declared row. A restricted bridge class or asymptotic statement must name
its uncovered complement.

For contradiction one can select a containment-minimal hypothetical zero:
$\{K\in\mathcal Z_{u,z}:K\le L\}=\{L\}$, since the legal ideal set in
a fixed row is finite. A proper legal neutral deletion is a strict nonempty
child $0<K<L$ whose removed upper-filter mass belongs to $D\mathbb Z$.
The mass dictionary below makes that child another zero, contradicting
minimality. A signed cancellation, rotated zero, or arbitrary equal-residue
subset is not necessarily such a legal contained child.

CR07's accepted core leaves a specific obstruction. RR-R57 forces a polynomial
inventory of bounded trial multipliers along any unbounded zero family.
RR-R56/R59, in their stated mass window, then force either a large complement
of nonempty-child survivors or two large opposite-sign survivor families with
very shallow extremal edited columns. RR-R60 supplies exact overlap and neutral
translation arithmetic. It supplies neither an endpoint cycle nor a deletion.
The open issue is whether one ordered integer parent can absorb the resulting
failure, overlap, landing and repair requirements. A new same-parent arithmetic
restriction, exact reusable obstruction, strong class theorem, or sharp method
limit is valuable; a reformulation of neutral-child existence alone is not.

Two main escapes must remain typed and quantified. First, the large complement
$F$ in RR-R56/R59 is NOT a first-period-failure population: it includes initial
or later prefix illegality, terminal mismatch, and the possible empty child.
RR-R55's different $F_P$ is a first-period count in one specified cylinder.
Second, all heavy opposite-sign conclusions require $Q\le E_L<2Q$ at a
valid integer depth $2\le b<n$. The local corollary after RR-R57 supplies
such a depth for every sufficiently large hypothetical zero; its value depends
on the parent. It does not give the window at a preselected depth, nor does it
supply populations or a firing inequality. Finite-row exceptions and all
nonfiring/population-poor branches require their own coverage. Neither that
corollary nor RR-R57 supplies a numerical finite-row cutoff.

Strongest-prior controls: RR-R29.9 already gives the universal asymptotic
linear weighted-deficit floor $\mathcal C>\eta u$ for each fixed
$0<\eta<\eta_\circ$. Generic $\sqrt u$ or other $o(u)$ deficit floors
are therefore dominated. CBR-R31 adds a $1/24$ liminf floor on
excess-separated families, leaving excess tending to zero at its stated
quantifiers. CBR-R33 is a distinct support/root restriction; support and weighted
deficit are not interchangeable. Simple repeated factors at low height are
already handled by CBR-R29. Any new payoff must identify what remains beyond
these imports.

Do not add congruence costs as independent events: RR-R1 gives one cyclic
obstruction of order $D$. State spacing, order, bounded occupancy, legal
containment, or an actual new full-$D$ incompatibility must furnish additional
gain. Many cross intersections may reuse one cell; query cost does not by itself
consume orbit capacity. Bounds on different hypothetical witnesses cannot be
added. Rational or nonzero-phase examples may certify a precisely scoped
relaxation limit, but are not integer-zero counterexamples. No numerical data
or claimed threshold not stated below is imported.

## Common objects and conventions

$[a]_q$ is the least nonnegative residue modulo positive integer $q$.
$\nu_p=v_p$ denotes the usual prime valuation, applied to the absolute value
for a nonzero signed integer. $\lambda_3=\log_2 3$ and
$\varepsilon=\varepsilon_{n,u}=n-u\lambda_3>0$; unbased logs are natural.
All big-O and asymptotic statements below retain their stated zero-family and
fixed-parameter quantifiers. The integer root is denoted $x=x_0$.
The same temporal states are denoted $x_t=X_t^{\mathrm{odd}}(L)$.
Physical states are $X_j^{\mathrm{ph}}(w(L))=T^j(x_0)$ for $0\le j<n$,
with $T(q)=q/2$ for even integers and $T(q)=(3q+1)/2$ for odd integers.
Least period makes the $u$ odd states distinct; all are positive and prime to
three, and $x_*:=\min_t x_t\ge5$ on this nontrivial domain.

The following are the exact RR common-context definitions.

```math
n=u+z,\qquad 0<z<u,\qquad \gcd(u,z)=1,\qquad D=2^n-3^u>1,
\qquad U_t=\lfloor tz/u\rfloor,\qquad a_t=U_{t+1}-U_t.
\tag{RR-C.1}
```

Temporal coordinates are cyclic modulo $u$, with displayed terminal values
$L_u=L_0$ and $j_u=n$. Define

```math
\begin{aligned}
\mathcal L_{u,z}&=\{L\in\mathbb Z_{\ge0}^{u+1}:L_0=L_u=0,
\ L_{t+1}\le L_t+a_t\},\\
g_t(L)&=a_t+L_t-L_{t+1},\qquad
j_t(L)=t+U_t-L_t,\\
w(L)&=\prod_{t=0}^{u-1}(1\,0^{g_t(L)}),\qquad
\rho(w(L))=\sum_{t=0}^{u-1}2^{j_t(L)}3^{u-1-t},\\
\mathcal Z_{u,z}&=\{L\in\mathcal L_{u,z}:D\mid\rho(w(L))\}.
\end{aligned}
\tag{RR-C.2}
```

$I(L)$ is the legal Frobenius gap ideal. Its explicit column coordinates are

```math
I(L)=\left\{uz-(U_t-h+1)u-(u-t)z:
1\le t<u,\ 1\le h\le L_t\right\}.
\tag{RR-C.3}
```

The ideal order is the semigroup predecessor order on gaps of
$\langle u,z\rangle$. In particular $I(K)\subseteq I(L)\iff K\le L$.
All rooting here is the unique coprime **maximum-walk** rooting. Minimum
orbit state is not part of the common hypotheses.

Use the canonical operator, and a locally defined integer functional:

```math
\begin{aligned}
(\mathsf A_{\mathbf g(L)}^{\mathrm{odd}}\mathbf f)_t
&=2^{g_t(L)+1}f_{t+1}-3f_t,\\
\operatorname{Lin}_L(\mathbf f)
&=\sum_{t=0}^{u-1}2^{j_t(L)}3^{u-1-t}f_t,\\
X_t^{\mathrm{odd}}(L)&:=X_{j_t(L)}(w(L)),\qquad
\mathsf A_{\mathbf g(L)}^{\mathrm{odd}}X^{\mathrm{odd}}(L)=\mathbf1.
\end{aligned}
\tag{RR-C.4}
```

$X^{\mathrm{odd}}(L)$ is a positive rational fixed profile for every legal
$L$; it is a positive odd integer cycle when $L\in\mathcal Z_{u,z}$.
The symbol $\mathbf f$ denotes only a local input vector.

The ideal predecessor order is explicit: for gaps $a,b$ of the numerical
semigroup $\langle u,z\rangle$, $a\preceq b$ means
$b-a=pu+qz$ for some nonnegative integers $p,q$.
An upper filter removed from $I(L)$ is the complement of a legal subideal;
its cells in column $t$ are $K_t<h\le L_t$. Unions of upper filters
remain upper filters, corresponding to coordinatewise minima of child bridges.
The following exact RR-C.6 defines cell weights, total mass and exposure.

For the mass and support conclusions below, use the imported positive-cell
normalization and the following family-local quantities:

```math
\begin{gathered}
\omega_t=2^{t+U_t}3^{u-1-t},\qquad
\Lambda_{n,u}=2^n/3^u,\qquad m_{\mathrm{mech}}=\rho(w(0))/D,\\
s_+([zt]_u+(h-1)u)=\omega_t2^{-h}/4
\quad(1\le t<u,\ 1\le h\le L_t),\qquad S_+(F)=\sum_{g\in F}s_+(g),\\
E(\varnothing)=0,\qquad E(I)=S_+(I)-\min_{g\in\operatorname{Min}_\Gamma I}s_+(g)
\quad(I\ne\varnothing),\qquad
\sigma(L)=\#\{t:L_t>0\}.
\tag{RR-C.6}
\end{gathered}
```

Here $\operatorname{Min}_\Gamma I$ denotes the minimal elements in the
semigroup predecessor order. The exposure threshold is $E(I)\ge D$.
The mass dictionary gives
$\rho(w(K))-\rho(w(L))=4S_+(I(L)\setminus I(K))$ whenever $K\le L$.

Imported proved mechanical coprimality (SDP-R18j):
$\gcd(D,\rho(w(0)))=1$. Since $D>1$, the mechanical bridge $0$ is not
a zero; any zero $L$ is nonempty. The exact mass dictionary is
```math
\rho(w(0))-\rho(w(L))=4S_+(I(L)),\qquad
\rho(w(K))-\rho(w(L))=4S_+(I(L)\setminus I(K)).
```
Consequently, for a zero parent and a legal $K\le L$,
$K$ is a zero iff $D$ divides its removed mass (since $D$ is odd).
The entirety of $I(L)$ cannot have mass divisible by $D$. A nonempty
proper upper filter of mass divisible by $D$ therefore leaves a strict
nonempty zero child. This is the RR-R2/R3 neutral-deletion interface.
In RR-R60, $\operatorname{wt}(c)=s_+(c)$.
Here and below $S_L=S_+(I(L))$, $E_L=E(I(L))$,
$m_*=m_{\max}(L)=\lfloor E_L/D\rfloor$.

Selected CBR definitions and common state bounds (CBR-Z.1–Z.3, Z.7;
CBR-R28 same-source envelope and root comparison):
```math
\begin{gathered}
\Lambda=2^n/3^u,\quad\delta=1-\Lambda^{-1},\quad m_t=\lfloor nt/u\rfloor=t+U_t,\\
M=\max_tL_t,\quad s=\#\{t:g_t>0\},\quad\sum_tg_t=z,\\
\mathcal C=\frac{\sum_t\omega_t(1-2^{-L_t})}{3^u}
=\frac{4S_L}{3^u}=(\Lambda-1)(m_{\mathrm{mech}}-x),\\
Y=\min\{m_{\mathrm{mech}},\Lambda x\},\quad
\omega_t>3^{u-1}/2,\quad
0<x_t<2^{L_t+1}Y,\quad x_* > x/\Lambda,\\
M>0\Longrightarrow
\mathcal C>\frac{M-1+2^{-M}}6,\qquad M<6\mathcal C+1.
\end{gathered}
```
The sum defines $\mathcal C$ for any legal bridge; equality involving an
integer root uses admissibility. $\mathcal C$ is weighted deficit, not
ordinary area $\sum L_t$. The root $x$ is the canonical maximum-walk root,
not the minimum state. The common strict ceiling
$B=2^{M+1}Y$ is licensed whenever a following result requires $x_t<B$.

The envelope's proof, retained because root/height control is a central link:
write $v_t=2^{-L_t}x_t$ and $y_t=2^{m_t}v_t/3^t$.
Then $y_{t+1}=y_t+2^{m_t-L_t}/3^{t+1}>y_t$,
$y_0=x$, $y_u=\Lambda x$. This gives $v_t<2\Lambda x$ and
$v_t\ge(3^t/2^{m_t})x>x/\Lambda$ (with the final inequality also
valid at $t=0$). For the mechanical part, the positive cyclic Green inverse
sends $2^{-L_t}\le1$ to at most the mechanical response. In the cycle
rerooted at $t$, $m_{t+j}-m_t\in\{m_j,m_j+1\}$, and the $j=0$
exponent is zero; comparison of positive numerator terms gives
$v_t<2m_{\mathrm{mech}}$. Finally any ascent to $M$ first visits every
height $1,\dots,M$, and the weight floor gives the displayed deficit bound.

Imported proved CC-R11 row separation, valid for $n\log2-u\log3>0$:
```math
D>\frac{2^n}{1000n^{13.3}}.
```
Imported proved AOP-R8.1–R8.3, for the same distinct positive odd cycle:
```math
x_{(q)}\ge x_*+3q-1\quad(0\le q<u),\qquad
2^{9\varepsilon}<1+\frac{3u}{x_*-5/2},\qquad
x_*<\frac52+\frac{3u}{2^{9\varepsilon}-1}.
```
Here $x_{(q)}$ lists odd states in increasing order. In particular
$\Lambda^9<1+6u/5$ since $x_*\ge5$.

## Exact cyclic and trial interfaces

## RR-R1. Odd-Transfer Functional And Cyclic Obstruction

**Status: Proved; explicit specialization of the canonical cyclic transfer.**

```math
\begin{gathered}
\det\mathsf A_{\mathbf g(L)}^{\mathrm{odd}}=(-1)^{u-1}D,
\qquad
\operatorname{SNF}(\mathsf A_{\mathbf g(L)}^{\mathrm{odd}})
=\operatorname{diag}(1,\ldots,1,D),\\
\operatorname{Lin}_L(\mathsf A_{\mathbf g(L)}^{\mathrm{odd}}\mathbf f)=Df_0,\\
0\longrightarrow\mathbb Z^u
\xrightarrow{\mathsf A_{\mathbf g(L)}^{\mathrm{odd}}}\mathbb Z^u
\xrightarrow{[\operatorname{Lin}_L]_D}\mathbb Z/D\mathbb Z
\longrightarrow0.
\end{gathered}
\tag{RR-R1.1}
```

For $0\le\ell<u$, set
$\operatorname{ArcLen}_{t,\ell}(L)=\sum_{i=0}^{\ell-1}(g_{t+i}(L)+1)$,
with empty sum zero. For every $\mathbf f\in\mathbb R^u$,

```math
\left((\mathsf A_{\mathbf g(L)}^{\mathrm{odd}})^{-1}\mathbf f\right)_t
=\frac1D\sum_{\ell=0}^{u-1}
2^{\operatorname{ArcLen}_{t,\ell}(L)}3^{u-1-\ell}f_{t+\ell}.
\tag{RR-R1.2}
```

## RR-R18. Unanchored Forced Response And Parity-Refined Closing

**Bound Result.** **Status: Proved conditional on the stated finite
survival and, where used, additional parity agreement.**

Let $L\in\mathcal Z_{u,z}$, $x_t=X_t^{\mathrm{odd}}(L)$, and
$m\in\mathbb Z_{>0}$. Attempt the finite recurrence

```math
f_0=4m,\qquad
k_t=\nu_2(x_t+f_t),\qquad
f_{t+1}=\frac{3f_t+2^{k_t}-1}{2^{g_t(L)+1}}
\quad(0\le t<u).
\tag{RR-R18.1}
```

Local survival means $k_t\le L_t$ and $f_{t+1}\in\mathbb Z$ at
every indicated step. No terminal-valuation requirement is included.
For a locally surviving trajectory, define

```math
\begin{gathered}
K_t=L_t-k_t\ (0\le t<u),\qquad K_u=0,\qquad
F=I(L)\setminus I(K),\qquad M=S_+(F).\\
f_t\in\mathbb Z_{>0}\ (0\le t\le u),\qquad
K\in\mathcal L_{u,z},\qquad 0\le K\le L,\\
M-mD=2^{n-2}(f_u-f_0)\in2^{n-2}\mathbb Z,\\
\nu_2(x_0+f_u)=0
\iff f_u\in2\mathbb Z
\Longrightarrow M-mD\in2^{n-1}\mathbb Z.
\tag{RR-R18.2}
\end{gathered}
```

The imposed geometric endpoint $K_u=0$ is distinct from the computed
valuation $\nu_2(x_0+f_u)$ until they are proved compatible.

For an ordinary accelerated odd trajectory, define the local operator

```math
y_0=x_0+4m,\qquad v_t=\nu_2(3y_t+1),\qquad
y_{t+1}=\frac{3y_t+1}{2^{v_t}},\qquad
\operatorname{AccLen}_t(y_0)=\sum_{i<t}v_i.
\tag{RR-R18.3}
```

Then local survival is equivalent to

```math
\begin{gathered}
j_t(L)\le\operatorname{AccLen}_t(y_0)\le t+U_t
\quad(0\le t<u),\qquad \operatorname{AccLen}_u(y_0)\ge n.\\
\text{On survival:}\qquad
k_t=\operatorname{AccLen}_t(y_0)-j_t(L)\quad(0\le t<u),\\
f_t=2^{\operatorname{AccLen}_t(y_0)-j_t(L)}y_t-x_t
\quad(0\le t\le u),\\
\nu_2(x_0+f_u)=\operatorname{AccLen}_u(y_0)-n.
\tag{RR-R18.4}
\end{gathered}
```

Let $T(q)=q/2$ for even integers and $T(q)=(3q+1)/2$ for odd
integers. The first $n$ physical parity bits of $y_0$ are $w(K)$,
and $T^n(y_0)=x_0+f_u$. For $b\in\mathbb Z_{\ge0}$,

```math
\begin{gathered}
\text{$T^n(y_0)$ and $y_0$ have the same first $b$ parity bits}
\\
\iff T^n(y_0)\equiv y_0\pmod{2^b}
\Longrightarrow M-mD\in2^{n-2+b}\mathbb Z.
\tag{RR-R18.5}
\end{gathered}
```

The $b=0$ premise is empty; $b=1$ is exactly the terminal anchor.
If this premise holds and independent real bounds satisfy

```math
M\in[c_-,c_+],\qquad
[c_-,c_+]\cap\bigl(mD+2^{n-2+b}\mathbb Z\bigr)=\{mD\},
```

then

```math
f_u=f_0,\qquad M=mD>0,\qquad
0<K<L,\qquad K\in\mathcal Z_{u,z}.
\tag{RR-R18.6}
```

In particular $M,mD\in[c_-,c_+]$ and
$c_+-c_-<2^{n-2+b}$ suffice.

## RR-R20. Exact Dyadic Survivor Spectrum

**Status: Proved, conditional on a supplied full-zero parent.** Let
$L\in\mathcal Z_{u,z}$, $x_0=X_0^{\mathrm{odd}}(L)$, and define

```math
\begin{gathered}
m_{\max}(L):=\left\lfloor\frac{E(I(L))}{D}\right\rfloor,\qquad
\operatorname{RemMass}_L(K):=S_+(I(L)\setminus I(K))\quad(K\le L),\\
\operatorname{LiftRes}_{L,b}(K)
:=\left[D^{-1}\operatorname{RemMass}_L(K)\right]_{2^{n-2+b}}
\quad(b\in\mathbb Z_{\ge1},\ K\in\mathcal L_{u,z},\ K\le L).
\end{gathered}
\tag{RR-R20.1}
```

The inverse exists because $D$ is odd. Let $T$ be the ordinary Collatz
branch map $T(q)=q/2$ for even positive integers and $T(q)=(3q+1)/2$
for odd positive integers. Define $\operatorname{Surv}_b(L)$ as the set
of integers $1\le m\le m_{\max}(L)$ such that the recurrence
`RR-R18.1` locally survives all $u$ steps and
$T^n(x_0+4m)\equiv x_0+4m\pmod{2^b}$. Since $b\ge1$, this includes
the terminal anchor. The set is empty when $m_{\max}(L)=0$.

Then

```math
\boxed{
\operatorname{Surv}_b(L)
=\coprod_{\substack{K\in\mathcal L_{u,z}\\K\le L}}
\left([1,m_{\max}(L)]_{\mathbb Z}
\cap\bigl(\operatorname{LiftRes}_{L,b}(K)+2^{n-2+b}\mathbb Z\bigr)\right).}
\tag{RR-R20.2}
```

The union is disjoint, with the stronger injectivity statement

```math
\operatorname{LiftRes}_{L,b}(K)
\equiv\operatorname{LiftRes}_{L,b}(K')\pmod{2^{n-2}}
\iff K=K'.
\tag{RR-R20.3}
```

The lift and bounded-range consequences are

```math
\begin{gathered}
\operatorname{LiftRes}_{L,b+1}(K)
\in\left\{\operatorname{LiftRes}_{L,b}(K),
\operatorname{LiftRes}_{L,b}(K)+2^{n-2+b}\right\},\\
m_{\max}(L)<2^{n-1}\Longrightarrow
\operatorname{Surv}_b(L)
=\left\{\operatorname{LiftRes}_{L,b}(K):K\le L\text{ legal},\
1\le\operatorname{LiftRes}_{L,b}(K)\le m_{\max}(L)\right\}.
\end{gathered}
\tag{RR-R20.4}
```

In that bounded range each child has at most one anchored multiplier. If
this multiplier fails the next terminal parity condition, no change of
multiplier retaining that child can repair the failure within the range.
Under the same range bound, no bounded anchored survivor has child $K=L$.

**Discussion.** This is an exact presentation of legal attainment, not a
residue-occupancy or equidistribution theorem. It uses the same finite
response and parity coding as `RR-R18`; it introduces no independent
full-$D$ congruence. Failure of a lift for one child does not exclude a
different child or the parent.

## RR-R21. Logarithmic Matched Continuation Forces Closing

**Bound Result.** **Status: Proved conditional closing; the large-row
multiplier bound additionally imports `CC-R11`.**

For every legal profile in the common context,

```math
\omega_t<\frac{2^n}{3},\qquad
\rho(w(0))<\frac{u2^n}{3},\qquad
S_+(I(L))<\frac u3\,2^{n-2}.
\tag{RR-R21.1}
```

For $L\in\mathcal Z_{u,z}$ retain the notation of `RR-R20` and define

```math
\begin{gathered}
\operatorname{CloseBits}(u)
:=\max\left\{1,\left\lceil\log_2(u/3)\right\rceil\right\},\\
\operatorname{NeuMult}(L)
:=\left\{\frac{\operatorname{RemMass}_L(K)}D:
0<K<L,\ K\in\mathcal Z_{u,z}\right\}.
\end{gathered}
\tag{RR-R21.2}
```

For every integer $b\ge\operatorname{CloseBits}(u)$,

```math
\boxed{\operatorname{Surv}_b(L)=\operatorname{NeuMult}(L).}
\tag{RR-R21.3}
```

In particular, for a bounded anchored survivor with child $K$, an integral
continuation of `RR-R18.1` satisfying the actual valuation identities and
$k_{u+t}=k_t$ for $0\le t\le s$ closes whenever

```math
j_s(K)+1\ge\operatorname{CloseBits}(u).
\tag{RR-R21.4}
```

The uniform choice $s=\operatorname{CloseBits}(u)-1<u$ suffices. No
separate mass-bracket hypothesis is required at this agreement length.
For any bounded anchored survivor, before assuming closing, put
$y_0=x_0+4m$ and $y_u=T^n(y_0)$. Then

```math
x_0<y_0<m_{\mathrm{mech}},\qquad
x_0<y_u<m_{\mathrm{mech}}.
\tag{RR-R21.5}
```

**Bound Result.** **Large-row range.** On the common positive row domain,
using `CC-R11`,

```math
u\ge1024\Longrightarrow
D>u,\qquad
m_{\max}(L)<\frac{2^{n-2}}3<2^{n-1}
\quad(L\in\mathcal L_{u,z}).
\tag{RR-R21.6}
```

Here the same formula defines $m_{\max}$ for every legal profile, with
$E(\varnothing)=0$.
No cycle-scale basin/support theorem is required for (RR-R21.6); such an
import may separately license its explicit lower bound on $u$ for cycles.

The exact equivalence $\operatorname{Surv}_{\operatorname{CloseBits}(u)}(L)
=\operatorname{NeuMult}(L)$ supplies neither initial occupancy nor persistence.
A containment-minimal zero has no survivor at that final depth.

## RR-R23. Descendant-Prefix Corridor And Bounded Trial Occupancy

**Status: Proved.** The following operators are local to `RR-R23`–`RR-R25`.
For $L\in\mathcal L_{u,z}$ and $0\le b\le n$, put

```math
\begin{gathered}
x_L=X_0^{\mathrm{odd}}(L)=\rho(w(L))/D,\qquad
m_{\max}(L)=\left\lfloor E(I(L))/D\right\rfloor,\\
\operatorname{DescPref}_L(b)
:=\{w(K)[0:b]:K\in\mathcal L_{u,z},\ 0\le K\le L\},\qquad
\operatorname{PrefCnt}_L(b):=|\operatorname{DescPref}_L(b)|,\\
\operatorname{EarlyBot}_L(b)
:=\#\{t:1\le t<u,\ a_{t-1}=1,\ L_t>0,\ t+U_t\le b\}.
\end{gathered}
\tag{RR-R23.1}
```

For $y\in\mathbb Z_{(2),>0}$, where
$\mathbb Z_{(2)}=\{a/d:a,d\in\mathbb Z,\ d\text{ odd}\}$,
let $\operatorname{Par}_b(y)$ be its first $b$ bits under the parity-selected
maps $T_0(y)=y/2$, $T_1(y)=(3y+1)/2$. Reduction modulo a power of two
inverts the odd denominator. For a finite binary word $P$, let
$\operatorname{ent}(P)\in[0,2^{|P|})_{\mathbb Z}$ be its unique entrance
residue; equivalently,
$\operatorname{ent}(P)=[-3^{-|P|_1}\rho(P)]_{2^{|P|}}$, using the finite-word
numerator $\rho(P)=\sum_{i:P_i=1}2^i3^{\sum_{j>i}P_j}$.

The exact descendant-prefix language is

```math
\operatorname{DescPref}_L(b)
=\left\{P\in\{0,1\}^b:
\left\lceil\frac{Nu}{n}\right\rceil
\le |P[0:N]|_1\le |w(L)[0:N]|_1\quad(0\le N\le b)\right\}.
\tag{RR-R23.2}
```

Its counts obey the local recurrence, with all out-of-range states zero,

```math
\begin{gathered}
c_{0,0}=1,\qquad c_{0,q}=0\ (q\ne0),\\
c_{h,q}=\mathbf1_{\{\lceil hu/n\rceil\le q\le|w(L)[0:h]|_1\}}
             (c_{h-1,q}+c_{h-1,q-1})\quad(1\le h\le n),\\
\operatorname{PrefCnt}_L(b)=\sum_qc_{b,q}.
\end{gathered}
\tag{RR-R23.3}
```

**Bound Result.** For $2\le b\le n$ and
$P\in\operatorname{DescPref}_L(b)$, define

```math
\operatorname{MultRes}_{L,b}(P)
:=\left[(\operatorname{ent}(P)-x_L)/4\right]_{2^{b-2}}.
\tag{RR-R23.4}
```

The quotient belongs to $\mathbb Z_{(2)}$; it is an ordinary integer when
$L\in\mathcal Z_{u,z}$. Distinct prefixes have distinct displayed residues,
and

```math
\begin{gathered}
\{m\in[1,m_{\max}(L)]_{\mathbb Z}:
\operatorname{Par}_b(x_L+4m)=P\}\\
=[1,m_{\max}(L)]_{\mathbb Z}\cap
\bigl(\operatorname{MultRes}_{L,b}(P)+2^{b-2}\mathbb Z\bigr),\\
\operatorname{PrefCnt}_L(b)
\left\lfloor\frac{m_{\max}(L)}{2^{b-2}}\right\rfloor
\le
\#\{m\in[1,m_{\max}(L)]_{\mathbb Z}:
\operatorname{Par}_b(x_L+4m)\in\operatorname{DescPref}_L(b)\}\\
\le\operatorname{PrefCnt}_L(b)
\left\lceil\frac{m_{\max}(L)}{2^{b-2}}\right\rceil,\\
2^{b-2}\le m_{\max}(L)
\Longrightarrow
\forall P\in\operatorname{DescPref}_L(b)\ \exists m\in[1,m_{\max}(L)]_{\mathbb Z}:
\operatorname{Par}_b(x_L+4m)=P.
\end{gathered}
\tag{RR-R23.5}
```

**Bound Result.** **Early-bottom population.**

```math
\operatorname{PrefCnt}_L(b)\ge2^{\operatorname{EarlyBot}_L(b)}
\qquad(2\le b\le n).
\tag{RR-R23.6}
```

**Discussion.** The parity-cylinder floor/ceiling law is the interval
arithmetic of `DX-R5`; `DX-R6` already counts the global canonical-prefix
language. Here the upper barrier retains the specified parent. The
population includes the empty child and unchanged parent; it asserts no
terminal survival or neutral child. A global bottom-support floor does
not locate bottom cells in this canonical head.

The first failing prefix depth, as in RR-R28.2, is
```math
\operatorname{FirstBad}_L(a):=
\min\{N\in\{0,\ldots,n\}:\operatorname{Par}_N(x_0+4a)
\notin\operatorname{DescPref}_L(N)\},\qquad\min\varnothing:=+\infty.
```
The nonnegative rise count used in the next asymptotic import is
$\operatorname{rise}(L)=\sum_t(L_{t+1}-L_t)_+$;
$\operatorname{FirstShift}(L)=\min\{j_t(L):L_t>0\}$ and
$\operatorname{RootLoss}(L)=m_{\mathrm{mech}}-\rho(w(L))/D$.
The entropy function (DX-R18.1) is defined by
```math
\operatorname{EditEnt}(p)=
\begin{cases}
-2p\log_2p-(1-2p)\log_2(1-2p),&0\le p\le1/3,\\
\log_2 3,&p\ge1/3,
\end{cases}\qquad 0\log_2 0:=0.
```

### RR-R29.8–R29.9: strongest generic deficit prior

**Bound Result. Uniform asymptotic exclusions.** Define

```math
\operatorname{EditEnt}(p_\circ)=\frac{10}{143},\qquad
0<p_\circ<\frac13,\qquad
\eta_\circ:=\frac{p_\circ}{9+12p_\circ}\in(0,1/39).
\tag{RR-R29.8}
```

The entropy equation has a unique solution. Import the CC-R11 estimate,
under $n\log2-u\log3>0$,
$D>2^n/(1000n^{13.3})$, as quoted in `RR-R21` and used in `DX-R18.7`.
For every fixed $0<\eta<\eta_\circ$, there exists
$\operatorname{RowCutoff}(\eta)$ such that every common row with
$u\ge\operatorname{RowCutoff}(\eta)$ satisfies

```math
\begin{gathered}
L\in\mathcal Z_{u,z}
\Longrightarrow
(\Lambda_{n,u}-1)\operatorname{RootLoss}(L)>\eta u,\\
L\in\mathcal Z_{u,z},\quad E(I(L))\ge D,\quad
m_{\max}(L)<2^{\operatorname{FirstShift}(L)-2}
\Longrightarrow
(\Lambda_{n,u}-1)2^{\operatorname{FirstShift}(L)}>\eta u.
\tag{RR-R29.9}
\end{gathered}
```

No exposure or ER hypothesis is required for the first implication.


## Same-parent cylinder inventory and typed alternatives

## RR-R26. Disjoint Trial Inventory And Conditional Cylinder Escape

**Bound Result.** **Status: Proved conditional on the supplied survivor
population and the stated incidence and source-span hypotheses.**

Let $L\in\mathcal Z_{u,z}$, $E(I(L))\ge D$, and retain
$\operatorname{Surv}_b(L)$ and $m_{\max}(L)$ from RR-R20.
For $2\le b<n$ and $P\in\{0,1\}^b$, define

```math
\begin{gathered}
x_0:=X_0^{\mathrm{odd}}(L),\qquad
\operatorname{ent}(P):=[-3^{-|P|_1}\rho(P)]_{2^b},\\
\mathscr C_P:=\{x\in\mathbb Z:x_0<x<m_{\mathrm{mech}},
\ x\equiv\operatorname{ent}(P)\pmod{2^b}\},\\
\mathscr O_P:=\mathscr C_P\cap
\{X_j^{\mathrm{ph}}(w(L)):0\le j<n\},\qquad
C_P:=|\mathscr C_P|,\quad N_P:=|\mathscr O_P|,\\
\varnothing\ne\mathscr M\subseteq
\{m\in\operatorname{Surv}_b(L):
x_0+4m\equiv\operatorname{ent}(P)\pmod{2^b}\}.
\end{gathered}
\tag{RR-R26.1}
```

Here $\rho(P)=\sum_{j:P_j=1}2^j3^{\sum_{k>j}P_k}$, with indices
restricted to $0,\ldots,b-1$. For the unique trial child $K_m$ supplied
by RR-R18, put

```math
\begin{gathered}
y_m:=x_0+4m,\qquad y_m^+:=T^n(y_m),\qquad
M_m:=\operatorname{RemMass}_L(K_m),\\
\operatorname{Starts}(\mathscr M):=\{y_m:m\in\mathscr M\},\qquad
\operatorname{MassSpan}_L(\mathscr M)
:=\max_{m\in\mathscr M}M_m-\min_{m\in\mathscr M}M_m.
\end{gathered}
\tag{RR-R26.2}
```

Then

```math
\begin{gathered}
y_m,y_m^+\in\mathscr C_P,\qquad
y_m^+=\Lambda_{n,u}^{-1}y_m+
(1-\Lambda_{n,u}^{-1})x_0+2^{2-n}M_m,\\
\operatorname{Starts}(\mathscr M)\cap
\{X_j^{\mathrm{ph}}(w(L)):0\le j<n\}=\varnothing,\qquad
N_P+|\mathscr M|\le C_P.
\end{gathered}
\tag{RR-R26.3}
```

**Bound Result.** **Order-reversal threshold.** For $m,m'\in\mathscr M$,

```math
y_m<y_{m'},\quad y_m^+>y_{m'}^+
\Longrightarrow
M_m-M_{m'}\ge2^{n-2+b}(1+\Lambda_{n,u}^{-1}).
\tag{RR-R26.4}
```

Consequently,

```math
\begin{gathered}
\operatorname{MassSpan}_L(\mathscr M)
<2^{n-2+b}(1+\Lambda_{n,u}^{-1})\\
\Longrightarrow
\exists m\in\mathscr M:\quad
\left[
\begin{array}{l}
y_m^+\in\mathscr O_P,\quad\text{or}\\
y_m^+\in\mathscr C_P\setminus
(\mathscr O_P\cup\operatorname{Starts}(\mathscr M)),\quad\text{or}\\
y_m^+=y_m,\quad M_m=mD,\quad
0<K_m<L,\quad K_m\in\mathcal Z_{u,z}.
\end{array}
\right]
\end{gathered}
\tag{RR-R26.5}
```

The first two alternatives are respectively a parent landing and an
endpoint occupying a slot outside both recorded populations.

**Bound Result.** **Minimal-parent inventory.** Under the same strict
source-span bound,

```math
\begin{gathered}
\operatorname{MassSpan}_L(\mathscr M)
<2^{n-2+b}(1+\Lambda_{n,u}^{-1}),\\
\{J\in\mathcal Z_{u,z}:J\le L\}=\{L\},\qquad
\{y_m^+:m\in\mathscr M\}\cap\mathscr O_P=\varnothing\\
\Longrightarrow N_P+|\mathscr M|\le C_P-1.
\end{gathered}
\tag{RR-R26.6}
```

Without the minimality premise, the saturated version is

```math
\begin{gathered}
N_P+|\mathscr M|=C_P,\qquad
\{y_m^+:m\in\mathscr M\}\cap\mathscr O_P=\varnothing,\qquad
\operatorname{MassSpan}_L(\mathscr M)
<2^{n-2+b}(1+\Lambda_{n,u}^{-1})\\
\Longrightarrow
\exists m\in\mathscr M:\quad
y_m^+=y_m,\quad M_m=mD,\quad
0<K_m<L,\quad K_m\in\mathcal Z_{u,z}.
\end{gathered}
\tag{RR-R26.7}
```

**Bound Result.** **Row-only sufficient threshold.**

```math
\begin{gathered}
\operatorname{MassSpan}_L(\mathscr M)
\le S_+(I(L))<\frac u3\,2^{n-2},\\
2^b(1+\Lambda_{n,u}^{-1})\ge u/3
\Longrightarrow
\operatorname{MassSpan}_L(\mathscr M)
<2^{n-2+b}(1+\Lambda_{n,u}^{-1}).
\end{gathered}
\tag{RR-R26.8}
```

**Discussion.** No supplied import guarantees $\mathscr M\ne\varnothing$,
saturation, or absence of parent landings. Start disjointness does not
exclude endpoints from the parent orbit. Relative to RR-R21's individual
closing threshold, the row-only condition can gain at most one bit, since
$1<1+\Lambda_{n,u}^{-1}<2$; it retains its additional incidence premises.

For a possible landing state
$X_j^{\mathrm{ph}}(w(L))=x_0+4r$ in the root interval,
$r\in\mathbb Z_{>0}$, the exact mass and matching conditions are
$M_m=2^nr-3^um$ and $r\equiv m\pmod{2^{b-2}}$.
Conversely, a legal $K\le L$ attaining this mass gives
$3^u(x_0+4m)+\rho(w(K))=2^nX_j^{\mathrm{ph}}(w(L))$;
reducing this identity modulo $2^n$ gives the complete-word entrance
congruence for $w(K)$. Together with legal containment and the odd endpoint,
this gives the corresponding anchored trial by RR-R18. Its prescribed
$b$-matching is exactly the displayed congruence. For the chosen cylinder,
retain the parent's length-$b$ factor $P$ at $j$.
This is a conditional landing interface, not an exclusion of its legal
mass target.

## Local Context For RR-R30–RR-R32

Retain the canonical RR common context and the operators of RR-R20, RR-R23, RR-R24, RR-R26 and RR-R28. For these three results only, write

```math
\begin{gathered}
L\in\mathcal Z_{u,z},\qquad E(I(L))\ge D,\qquad
x_0=X_0^{\mathrm{odd}}(L),\qquad
S_L=S_+(I(L)),\quad E_L=E(I(L)),\\
2\le b<n,\quad P\in\operatorname{DescPref}_L(b),\qquad
\operatorname{Gap}_b=2^{b-2},\quad
\operatorname{MassStep}_b=2^{n-2+b}=2^n\operatorname{Gap}_b.
\end{gathered}
\tag{RR-LC.1}
```

The new operators are local cylinder spacing and mass-defect spacing; neither is a cofactor. Retain $\mathscr C_P,\mathscr O_P,C_P,N_P$ from RR-R26 and set

```math
\begin{aligned}
\mathscr A_P&=\{m\in[1,m_{\max}(L)]_{\mathbb Z}:
  \operatorname{Par}_b(x_0+4m)=P\},& A_P&=|\mathscr A_P|,\\
\mathscr A_{P,d}&=\{m\in\mathscr A_P:
  \operatorname{Par}_d(x_0+4m)\in\operatorname{DescPref}_L(d)\},&
  A_{P,d}&=|\mathscr A_{P,d}|\quad(b\le d\le n-1),\\
\mathscr F_P&=\{m\in\mathscr A_P:b<\operatorname{FirstBad}_L(m)<n\},&F_P&=|\mathscr F_P|,\\
\mathscr H_P&=\{m\in\mathscr A_P:x_0+4m\in\mathscr O_P\},&H_P&=|\mathscr H_P|.
\end{aligned}
\tag{RR-LC.2}
```

For a supplied population

```math
\mathscr M\subseteq\mathscr A_P\cap\operatorname{Surv}_b(L),\qquad
M_m=\operatorname{RemMass}_L(K_m),\qquad
\operatorname{NextMult}_L(m)=\frac{T^n(x_0+4m)-x_0}{4},
\tag{RR-LC.3}
```

the population may be empty in RR-R30. RR-R31 and RR-R32 require it nonempty. Minimality and the nonempty-child condition are imposed only where stated. In this local context, RR-R23 gives that $\mathscr A_P$ is an interval of consecutive points in one residue class modulo $\operatorname{Gap}_b$.

## RR-R30. Parent Overlap, Late-Prefix Capacity And Exact Vacancy

**Bound Result. Status: Proved.** For $b\le d\le n-1$,

```math
\begin{gathered}
A_{P,d}=\sum_{\substack{V\in\operatorname{DescPref}_L(d)\\V[0:b]=P}}
\#\bigl([1,m_{\max}(L)]_{\mathbb Z}\cap
(\operatorname{MultRes}_{L,d}(V)+2^{d-2}\mathbb Z)\bigr),\\
\mathscr F_P=\mathscr A_P\setminus\mathscr A_{P,n-1},\qquad
F_P=A_P-A_{P,n-1},\qquad
\mathscr H_P\subseteq\mathscr F_P,\\
A_P+N_P-H_P\le C_P,\qquad
\boxed{N_P+A_{P,n-1}\le C_P.}
\end{gathered}
\tag{RR-R30.1}
```

Define

```math
\operatorname{OuterVac}_P=
\#\bigl(\mathscr C_P\setminus
(\mathscr O_P\cup\{x_0+4m:m\in\mathscr A_P\})\bigr).
```

Then every supplied population in (RR-LC.3) obeys

```math
\begin{gathered}
\boxed{C_P-N_P-|\mathscr M|
=A_P-|\mathscr M|-H_P+\operatorname{OuterVac}_P,}\\
A_P-|\mathscr M|-H_P\ge0,\qquad\operatorname{OuterVac}_P\ge0,\\
N_P+|\mathscr M|=C_P\Longrightarrow
\left\{\begin{aligned}
\mathscr A_P\setminus\mathscr M&=\mathscr H_P=\mathscr F_P,\\
\mathscr A_{P,n-1}&=\mathscr M,\qquad\operatorname{OuterVac}_P=0.
\end{aligned}\right.
\end{gathered}
\tag{RR-R30.2}
```

**Bound Result. Depth-sensitive capacity.** Put
```math
N^{\mathrm{bad}}_{P,d}
=\#\{X\in\mathscr O_P:\operatorname{Par}_d(X)\notin\operatorname{DescPref}_L(d)\}.
```
Then
```math
\begin{gathered}
N^{\mathrm{bad}}_{P,d}+A_{P,d}\le C_P,\\
N^{\mathrm{bad}}_{P,d}\ge
\#\{j:n-d\le j<n,\ X_j^{\mathrm{ph}}(w(L))\in\mathscr O_P\}.
\end{gathered}
\tag{RR-R30.3}
```

**Discussion.** No survivor occupancy, saturation, or capacity violation is asserted. The exact joint counting is a corollary of RR-R23/R26 and RR-R28's ballot argument; it is not a new parity-coding principle.

## RR-R31. Adjacent Successors And The Unique External Double Fiber

**Bound Result. Status: Proved conditional on the stated population and mass regime.** Add

```math
\{J\in\mathcal Z_{u,z}:J\le L\}=\{L\},\quad
\varnothing\ne\mathscr M\subseteq\mathscr A_P\cap\operatorname{Surv}_b(L),\quad
K_m\ne0\ (m\in\mathscr M),\quad
E_L<2\operatorname{MassStep}_b.
\tag{RR-R31.1}
```

Then

```math
\begin{gathered}
\operatorname{NextMult}_L(m)=\frac{3^um+M_m}{2^n}\in\mathscr A_P,\\
\operatorname{NextMult}_L(m)\in\{m-\operatorname{Gap}_b,m+\operatorname{Gap}_b\},\\
\operatorname{NextMult}_L(m)=m+\operatorname{Gap}_b
\Longrightarrow M_m=Dm+\operatorname{MassStep}_b,\quad Dm\le E_L-\operatorname{MassStep}_b,\\
\operatorname{NextMult}_L(m)=m-\operatorname{Gap}_b
\Longrightarrow M_m=Dm-\operatorname{MassStep}_b,\quad Dm\ge\operatorname{MassStep}_b.
\end{gathered}
\tag{RR-R31.2}
```

Every upward source is strictly less than every downward source. Every endpoint fiber has at most two elements. A double fiber at $\widehat m$ has precisely

```math
\begin{gathered}
\widehat m-\operatorname{Gap}_b,\ \widehat m+\operatorname{Gap}_b\in\mathscr M,\\
M_{\widehat m-\operatorname{Gap}_b}=D\widehat m+3^u\operatorname{Gap}_b,\qquad
M_{\widehat m+\operatorname{Gap}_b}=D\widehat m-3^u\operatorname{Gap}_b,\\
\operatorname{MassSpan}_L(\mathscr M)\ge2\cdot3^u\operatorname{Gap}_b.
\end{gathered}
\tag{RR-R31.3}
```

Among endpoints in $\mathscr A_P\setminus\mathscr M$, at most one fiber is double. In particular,

```math
\operatorname{MassSpan}_L(\mathscr M)<2\cdot3^u\operatorname{Gap}_b
\Longrightarrow\operatorname{NextMult}_L|_{\mathscr M}\text{ is injective}.
\tag{RR-R31.4}
```

**Bound Result. Landing capacity.** Put

```math
\mathscr M_{\mathrm{hit}}=\{m\in\mathscr M:T^n(x_0+4m)\in\mathscr O_P\},\qquad
\mathscr T_{\mathrm{hit}}=\{\operatorname{NextMult}_L(m):m\in\mathscr M_{\mathrm{hit}}\}.
```

There is $\epsilon_{\mathrm{hit}}\in\{0,1\}$ such that

```math
\begin{gathered}
\mathscr T_{\mathrm{hit}}\subseteq\mathscr H_P\subseteq\mathscr F_P,\qquad
|\mathscr T_{\mathrm{hit}}|=|\mathscr M_{\mathrm{hit}}|-\epsilon_{\mathrm{hit}}\le H_P\le F_P,\\
A_{P,n-1}+|\mathscr M_{\mathrm{hit}}|-\epsilon_{\mathrm{hit}}\le A_P,\\
\operatorname{MassSpan}_L(\mathscr M)<2\cdot3^u\operatorname{Gap}_b
\Longrightarrow\epsilon_{\mathrm{hit}}=0.
\end{gathered}
\tag{RR-R31.5}
```

**Bound Result. Row-only collision exclusion.** Under the same population hypotheses,

```math
u\Lambda_{n,u}\le3\cdot2^{b+1}
\Longrightarrow
\operatorname{MassSpan}_L(\mathscr M)<2\cdot3^u\operatorname{Gap}_b
<(2^n+3^u)\operatorname{Gap}_b.
\tag{RR-R31.6}
```

The displayed row condition also implies $E_L<2\operatorname{MassStep}_b$, so it can replace that condition in (RR-R31.1). For the local choice $B=\operatorname{CloseBits}(u)\ge3$, $b=B-1$,

```math
\begin{gathered}
S_L<2\operatorname{MassStep}_b,\\
\Lambda_{n,u}-1\le1/u,\quad u<3\cdot2^B
\Longrightarrow\text{the conclusion of (RR-R31.6).}
\end{gathered}
\tag{RR-R31.7}
```

The sufficient implication in the second line does not cover $u=3\cdot2^B$.

**Bound Result. Separate empty-child exception.** For any bounded $m\in\mathscr A_P\cap\operatorname{Surv}_b(L)$ with $K_m=0$, assume $S_L<2\operatorname{MassStep}_b$, and put $\delta_L=S_L-E_L>0$. Then

```math
\begin{gathered}
S_L=Dm+\operatorname{MassStep}_b,\quad
\operatorname{NextMult}_L(m)=m+\operatorname{Gap}_b,\\
\text{at most one such empty-child source exists},\\
\operatorname{NextMult}_L(m)\le m_{\max}(L)
\iff\delta_L\le3^u\operatorname{Gap}_b.
\end{gathered}
\tag{RR-R31.8}
```

If the endpoint is outside the bounded range, it is the immediately following cylinder point. This statement does not require minimality. It does not license dropping the empty-child source while retaining saturation.

The prior cylinder statements require their supplied nonempty survivor
populations where stated; none supplies occupancy. The $K_m=0$ exception is
separate and must not be erased when testing saturation. The old next-bit
observation-model lower bounds are intentionally not imported: they do not
establish any bound on reuse of actual parent states or cells.

## RR-R55. Typed Terminal-Mismatch Capacity And Prefix Failure

**Bound Result. Status: Proved conditional on the stated parent and range.**
Retain RR-R26's exposed parent and cylinder notation, with $L$ containment
minimal among zeros, $2\le b<n$, and $P\in\operatorname{DescPref}_L(b)$.
Put $E_L=E(I(L))$, $S_L=S_+(I(L))$, $\Delta=2^{b-2}$,
$W=m_{\mathrm{mech}}-x_0$, and require
```math
E_L<2\operatorname{MassStep}_b,\qquad m_{\max}(L)<2^{n-2}.
\tag{RR-R55.1}
```
Use RR-R30's first-period failure set $\mathscr F_P$ and define
```math
\mathscr G_P=\mathscr A_{P,n-1},\quad
\mathscr S_P=\mathscr A_P\cap\operatorname{Surv}_b(L),\quad
\mathscr Q_P=\mathscr G_P\setminus\mathscr S_P,\qquad
\mathscr A_P=\mathscr F_P\sqcup\mathscr Q_P\sqcup\mathscr S_P.
\tag{RR-R55.2}
```
For $1\le k<u$, define the local suffix bound
```math
A_k=\sum_{i=u-k}^{u-1}a_i,\qquad
T_k=\sum_{h=0}^{L_{u-k}}\binom{k+A_k+h-1}{k-1},\qquad
\mu_b=1+\left\lfloor\frac{E_L}{3^u\Delta}\right\rfloor.
\tag{RR-R55.3}
```
For $m\in\mathscr Q_P$, let $K_m$ be its complete legal child,
$M_m=\operatorname{RemMass}_L(K_m)$, and
```math
r(m)=v_2(M_m-mD)-(n-2)\in\{0,\ldots,b-1\},\quad
\mathscr Q_{P,r}=\{m\in\mathscr Q_P:r(m)=r\}.
\tag{RR-R55.4}
```
There are $\epsilon_r\in\{0,1\}$ with $\sum_r\epsilon_r\le1$ such that
```math
|\mathscr Q_{P,r}|\le
\mu_b T_k\left\lceil\frac{W}{2^{r+1}3^k}\right\rceil+\epsilon_r.
\tag{RR-R55.5}
```
If also $W<2^b3^k$, then
```math
|\mathscr Q_P|<\mu_b T_k(2^b+b)+1,\qquad
|\mathscr S_P|\le2T_k+1,
\tag{RR-R55.6}
```
```math
F_P\ge\left\lfloor\frac{m_{\max}(L)}\Delta\right\rfloor
-T_k\bigl[2+\mu_b(2^b+b)\bigr]-2.
\tag{RR-R55.7}
```
At $b=\operatorname{CloseBits}(u)-1\ge2$, RR-R31.7 supplies the mass
condition. The multiplier-range and suffix-width conditions remain explicit.

**Proof.** RR-R18/R30 identify complete legal children and give
```math
y_m^+:=T^n(x_0+4m)
=x_0+\frac{4(3^um+M_m)}{2^n},\qquad
M_m-mD=2^{n-2}(y_m^+-(x_0+4m)).
\tag{RR-R55.8}
```
Since $mD\le E_L<S_L$, $0\le M_m\le S_L$, and
$m_{\mathrm{mech}}=x_0+4S_L/D$, one has $x_0<y_m^+<m_{\mathrm{mech}}$.
The range hypothesis makes each complete length-$n$ parity word occur for
at most one bounded multiplier: its multiplier class has spacing $2^{n-2}$.
Thus at most one candidate has $K_m=0$, while none has $K_m=L$ (whose
class is zero and has no positive representative in the range).
For other candidates $0<K_m<L$ and $M_m\le E_L$.
Minimality excludes $M_m=mD$; for the empty child it is excluded by
$M_m=S_L>E_L$. Terminal mismatch therefore gives exactly (RR-R55.4).

All starts in $\mathscr A_P$ agree modulo $2^b$. Exact displacement
valuation $r<b$ places their endpoints in the one sibling residue class
modulo $2^{r+1}$. A complete child has final $k$ exponents of total
$k+A_k+(K_m)_{u-k}$, with $0\le(K_m)_{u-k}\le L_{u-k}$.
Positive-composition counting gives at most $T_k$ suffix words.
For each such word the iterated odd-step identity fixes the final endpoint
modulo $3^k$. This identity is valid even when the final endpoint is even;
no odd-endpoint spacing is assumed for the shell $r=0$.
CRT and the open interval of width $W$ bound the number of distinct endpoints
by $T_k\lceil W/(2^{r+1}3^k)\rceil$.

Equal endpoints of two sources imply
$M_m-M_{m'}=-3^u(m-m')$ by (RR-R55.8).
Sources in this cylinder differ by multiples of $\Delta$.
The nonempty-child masses lie in $[0,E_L]$, so each endpoint has at most
$\mu_b$ such sources. Adding the sole possible empty-child candidate
proves (RR-R55.5). Summing the ceiling bounds uses
```math
\sum_{r=0}^{b-1}\left\lceil\frac W{2^{r+1}3^k}\right\rceil
<2^b+b\quad\text{when }W<2^b3^k.
\tag{RR-R55.9}
```
For nonempty survivors, RR-R31 bounds endpoint fibers by two.
They return to the source cylinder, so their distinct endpoints number at
most $T_k\lceil W/(2^b3^k)\rceil=T_k$. The possible empty child adds
at most one. This proves (RR-R55.6). Finally RR-R23.5 gives
$|\mathscr A_P|\ge\lfloor m_{\max}(L)/\Delta\rfloor$; subtract the
two typed populations in (RR-R55.2) to obtain (RR-R55.7).

**Scope.** The right side can be nonpositive. No useful prefix-failure
population is asserted unless it is positive, and no exposed-parent or
suffix-width premise is supplied by minimality. The range bound protects
the empty-child count for all complete candidates, not merely survivors.

## RR-R56. Opposite-Sign Filters And A Typed Transition Alternative

**Status: Proved conditional on the stated minimal parent and mass regime.**
Let $L$ be a containment-minimal zero, $2\le b<n$,
$Q=\operatorname{MassStep}_b$, and $G=\operatorname{Gap}_b=2^{b-2}$.
Suppose $E_L<2Q$. For every nonempty-child survivor $m$, RR-R31 gives
```math
\operatorname{NextMult}_L(m)=m+\epsilon_mG,\qquad
M_m=Dm+\epsilon_mQ,\qquad \epsilon_m\in\{-1,+1\}.
\tag{RR-R56.1}
```
Its removed upper filter is $F_m=I(L)\setminus I(K_m)$. Then
```math
\epsilon_{m_+}=1,\quad\epsilon_{m_-}=-1
\Longrightarrow F_{m_+}\cap F_{m_-}\ne\varnothing.
\tag{RR-R56.2}
```

**Bound Result.** If additionally $Q\le E_L$, put
```math
m_*=\lfloor E_L/D\rfloor,\quad q_* =\lfloor Q/D\rfloor,\quad
R=m_*-q_*,\quad h_* =\lceil q_*/2\rceil.
\tag{RR-R56.3}
```
Let $U,V$ count all bounded nonempty-child survivors of the two signs,
$M=U+V$, and $F=m_*-M$ count their complement among all bounded
multipliers. Then
```math
U\le R,\quad V\le R,\qquad
M\le R\Longrightarrow F\ge q_*,\qquad
M>R\Longrightarrow U,V\ge M-R,
\tag{RR-R56.4}
```
```math
F\ge h_*\quad\text{or}\quad U,V\ge h_*,\qquad
h_*\ge\left\lfloor\frac{m_*}{4}\right\rfloor.
\tag{RR-R56.5}
```

**Proof.** Apply RR-R31 to each singleton source in its own prefix cylinder
to obtain (RR-R56.1). If two opposite-sign filters were disjoint, their
union would be an upper filter of mass $D(m_++m_-)>0$. It cannot be all
of $I(L)$: that would imply $D\mid S_L$ and then
$D\mid\rho(w(0))=\rho(w(L))+4S_L$, contrary to the imported mechanical
coprimality. A nonempty proper upper filter of mass divisible by $D$
leaves a proper nonempty legal zero child by RR-R2/R3. This contradicts
minimality and proves (RR-R56.2).

The RR-R31 source ranges give upward sources at most
$\lfloor(E_L-Q)/D\rfloor\le R$ and downward sources between
$\lceil Q/D\rceil$ and $m_*$. Since odd $D>1$ cannot divide the
power of two $Q$, the latter interval has exactly $R$ integer points.
This proves the first two sign caps and (RR-R56.4).
If $M>R$, the identity $F+(M-R)=q_*$ proves (RR-R56.5)'s alternative;
if $M\le R$, use $F\ge q_*$. Finally $E_L<2Q$ gives
$q_*\ge\lfloor m_*/2\rfloor$, hence the quarter-inventory bound.

**Scope.** $F$ is a non-survivor complement, not RR-R30's prefix-failure
count. It includes terminal mismatch and possible empty-child survivors,
as well as failures of initial or later prefix legality. RR-R55 provides
a separately conditioned way to bound first-period failure in one cylinder.
No exposure, survivor existence, hot-phase capacity contradiction or neutral
child existence follows from this alternative alone.

## RR-R57. Polynomial Exposure And Logarithmic Terminal Width

**Status: Proved.** **Bound Result.** For a common zero $L$, use
$x_0=X_0^{\mathrm{odd}}(L)$, $\Lambda=2^n/3^u$, $S_L=S_+(I(L))$,
$E_L=E(I(L))$, $m_*=\lfloor E_L/D\rfloor$, and
$\mathcal C=4S_L/3^u=(\Lambda-1)(m_{\mathrm{mech}}-x_0)$.
Let $\eta_\circ$ be RR-R29.8's positive entropy threshold. Then
```math
E_L>3^u\left(\frac{\mathcal C}{4}-\frac{\Lambda}{24}\right),
\qquad m_*<\frac{250}{3}u n^{13.3}=O(u^{14.3}).
\tag{RR-R57.1}
```
For every fixed $0<\eta<\eta_\circ$, all sufficiently large common zero
rows obey, with $A_u=(1+6u/5)^{1/9}$,
```math
m_*\ge\left\lfloor\frac{\eta u}{4A_u}-\frac1{24}\right\rfloor,
\qquad m_*=\Omega_\eta(u^{8/9}),\qquad E_L\ge D.
\tag{RR-R57.2}
```
Along any unbounded family of such zeros,
```math
\liminf\frac{m_*}{u^{8/9}}
\ge\frac{\eta_\circ}{4(6/5)^{1/9}}.
\tag{RR-R57.3}
```
For the finite terminal-width interface, put $B=\operatorname{CloseBits}(u)$,
$b=B-1$ and $k_{\mathrm{slot}}=\lceil\log_3(2000n^{13.3})\rceil$. Then
```math
B\ge3,\quad k_{\mathrm{slot}}<u
\Longrightarrow
1\le k_{\mathrm{slot}}=O(\log u),\qquad
m_{\mathrm{mech}}-x_0<2^b3^{k_{\mathrm{slot}}}.
\tag{RR-R57.4}
```
Thus this supplies RR-R55's suffix-width condition. For $u\ge1024$,
RR-R21.6 also supplies its multiplier-range condition; minimality and all
other population hypotheses remain required. RR-R31.7 supplies its mass
condition at this $b$.

**Proof.** Every minimal ideal cell has height one and weight $\omega_t/8$.
By RR-R21.1 it is less than $2^n/24$. Subtract the lightest such cell from
$S_L=3^u\mathcal C/4$ to obtain the exposure bound. The imported CC-R11
bound $D>2^n/(1000n^{13.3})$ and RR-R21.1 give
$E_L/D<S_L/D<(250/3)un^{13.3}$.

Every odd state of a nontrivial positive cycle is prime to three, and its
minimum is at least five. The proved
[AOP-R8.2](../../../../direct-exclusion/actual-orbit-packing/results/actual-orbit-packing-results.md#aop-r8-three-free-odd-state-packing-and-even-run-parity)
gives $\Lambda^9<1+6u/5$, hence $\Lambda<A_u$.
RR-R29.9 gives $\mathcal C>\eta u$ eventually. Once
$\eta u/4-A_u/24>0$, division of the exposure bound by
$D=(\Lambda-1)3^u$ and $\Lambda-1<A_u$ gives
$E_L/D>\eta u/(4A_u)-1/24$. Take floors to prove (RR-R57.2).
Apply this for each fixed $\eta<\eta_\circ$, then take the supremum over
$\eta$ to prove (RR-R57.3); no moving-$\eta$ cutoff is used.

Finally $m_{\mathrm{mech}}-x_0=4S_L/D<(1000/3)un^{13.3}$.
At the stated depth $2^b\ge u/6$, so the width divided by $2^b$ is
strictly below $2000n^{13.3}\le3^{k_{\mathrm{slot}}}$. This proves
(RR-R57.4); $u<n<2u$ gives the logarithmic order and eventual $k<u$.

**Scope.** This removes no-exposure as an unbounded-family alternative,
without a numerical finite-row cutoff. A large bounded trial inventory is
not a large survivor population, and logarithmic suffix depth does not make
RR-R55's failure bound positive.

### CR08 local corollary: asymptotic availability of a mass-window depth

**Status: derived local consequence of the supplied proved imports; independent
LOP8 derivation of ARV8's observation; included for final assembly review.**
Fix $0<\eta<\eta_\circ$. Every sufficiently large common zero satisfies
```math
\frac{E_L}{2^n}>
\frac{\mathcal C}{4\Lambda}-\frac1{24}>
\frac{\eta u}{4(1+6u/5)^{1/9}}-\frac1{24}\longrightarrow\infty,
\qquad
\frac{E_L}{2^n}<\frac{u}{12}.
```
The first inequality is RR-R57.1 divided by $2^n=\Lambda3^u$; the
second uses RR-R29.9 and AOP-R8.2. The upper bound is RR-R21.1 and
$E_L<S_L$. Hence, for all sufficiently large zeros, set
```math
b=2+\left\lfloor\log_2(E_L/2^n)\right\rfloor,
\qquad G=2^{b-2},\qquad Q=2^nG.
```
Then $b\ge2$, $Q\le E_L<2Q$, and $b<n$: the upper bound gives
$b<2+\log_2(u/12)<n$ eventually. Thus RR-R56/R59's mass-window
hypotheses can be met asymptotically, and RR-R21.6 also supplies their
large-row multiplier-range premise. These statements assert nothing about
a numerical cutoff or any particular finite row. This $b$ need not equal
$\operatorname{CloseBits}(u)-1$; every depth-specific hypothesis, including
RR-R55's suffix-width condition, must be checked at the actual chosen depth.
No survivor population or contradiction follows from this choice.

## RR-R58. Ordered Vacancies And Internal-Marker Landing Capacity

**Status: Proved conditional on the specified populations.**
Use the local context (RR-LC.1)–(RR-LC.3), and impose RR-R31.1 on a
nonempty supplied population $\mathscr M$. Put $A=A_P$, $J=A-|\mathscr M|$.

**Bound Result.**
```math
J\ge J_{\mathrm{ord}}(A):=\max\left\{0,\left\lfloor\frac{A-2}{3}\right\rfloor\right\}.
\tag{RR-R58.1}
```
Under the additional span hypothesis,
```math
\operatorname{MassSpan}_L(\mathscr M)<2\cdot3^u\operatorname{Gap}_b
\Longrightarrow J\ge\left\lceil\frac A3\right\rceil.
\tag{RR-R58.2}
```
For the parent-overlap inventory $\mathscr H_P$ of RR-LC.2, let
$H=|\mathscr H_P|$, choose $0\le d<b$ with $P_d=1$, and put
$r_d=|P[0:d]|_1$, $Q_{P,d}=3^{r_d}2^{b-d}$.
Write $Y=\min\{m_{\mathrm{mech}},\Lambda x_0\}$ and
$\phi_h=1-2^{-(h+1)}$ for an integer $h\ge0$. Then
```math
H< C_{P,d,h}+\frac{6\mathcal C}{\phi_h},\qquad
C_{P,d,h}:=\left\lceil\frac{2^{h+1}Y}{Q_{P,d}}\right\rceil.
\tag{RR-R58.3}
```
Every legal prefix starts $11$, so $d=1$, $r_d=1$ is always available.
For $J_0=J_{\mathrm{ord}}(A)$, or $J_0=\lceil A/3\rceil$ under (RR-R58.2),
```math
V:=A-|\mathscr M|-H\ge0,\qquad
V>J_0-C_{P,d,h}-\frac{6\mathcal C}{\phi_h}.
\tag{RR-R58.4}
```
Here $V$ counts omitted candidate slots outside the parent-overlap set.
It is not generally a first-period-failure count.

**Scope and consolidation.** The older four-source-run consequence
$J\ge\max\{0,\lceil(A-4)/5\rceil\}$ is always no stronger than
(RR-R58.1). For $A=3q+r\ge3$, $r\in\{0,1,2\}$, direct substitution
gives $A-4\le5J_{\mathrm{ord}}(A)$; $A=0,1,2$ is immediate.
The run structure remains useful, but needs no separate numerical export.
For the full nonempty-child population, the complement still includes
terminal mismatches and the possible empty child. RR-R55, not an
unqualified “early-failure” reading of (RR-R58.4), supplies the typed split.
No saturation, positive firing bound or parent landing is asserted.

## RR-R59. Survivor Edge Signatures And Heavy Opposite-Sign Families

**Status: Proved conditional on the stated minimal parent and mass regime.**
Let $L$ be a containment-minimal common zero, $u\ge1024$, $2\le b<n$,
$G=2^{b-2}$, $Q=2^nG$, and $E_L<2Q$. Put $m_*=\lfloor E_L/D\rfloor$.
For a bounded nonempty-child survivor $m$, let $K_m$ be its child,
$r_m$ and $\ell_m$ its first and last edited temporal columns,
$M_m=\operatorname{RemMass}_L(K_m)$, and $m'=\operatorname{NextMult}_L(m)$.
Then
```math
\begin{gathered}
1\le m,m'\le m_*,\qquad m'=m+\epsilon_mG,\quad\epsilon_m\in\{-1,1\},\\
M_m=2^nm'-3^um,\qquad
\nu_2(m)=j_{r_m}(L)-2,\qquad 3^{u-1-\ell_m}\mid m',\\
L_{\ell_m}-K_{m,\ell_m}\text{ odd}
\Longrightarrow \nu_3(m')=u-1-\ell_m.
\end{gathered}
\tag{RR-R59.1}
```
**Bound Result.** Every such source has
```math
j_{r_m}(L)\le2+\lfloor\log_2m_*\rfloor,\qquad
u-1-\ell_m\le\lfloor\log_3m_*\rfloor.
\tag{RR-R59.2}
```
For fixed sign $\epsilon$ and edge pair $(r,\ell)$, its sources lie in
one CRT class and have cardinality $N_{\epsilon;r,\ell}$ bounded by
```math
\begin{gathered}
m\equiv2^{j_r(L)-2}\pmod{2^{j_r(L)-1}},\qquad
m\equiv-\epsilon G\pmod{3^{u-1-\ell}},\\
\mathfrak G_{r,\ell}=2^{j_r(L)-1}3^{u-1-\ell},\qquad
N_{\epsilon;r,\ell}\le1+\left\lfloor\frac{m_*-1}{\mathfrak G_{r,\ell}}\right\rfloor.
\end{gathered}
\tag{RR-R59.3}
```
Along unbounded common zero families, RR-R57 gives
$m_*=O(u^{14.3})$, so every survivor has
$r_m=O(\log u)$ and $u-1-\ell_m=O(\log u)$.
These bounds concern extremal edited columns, not connected edit support.

For the stronger population consequence assume additionally $Q\le E_L$,
and use $h_*=\lceil\lfloor Q/D\rfloor/2\rceil$ and the complement count
$F$ of RR-R56. Define
```math
K_*=(1+\lfloor\log_2m_*\rfloor)(1+\lfloor\log_3m_*\rfloor).
\tag{RR-R59.4}
```
If $F<h_*$, each sign has a fixed edge pair $(r_\epsilon,\ell_\epsilon)$
with at least $h_*/K_*$ distinct sources. If also $h_*>K_*$, then
```math
N_{\epsilon;r_\epsilon,\ell_\epsilon}\ge\frac{h_*}{K_*},\qquad
\mathfrak G_{r_\epsilon,\ell_\epsilon}
\le\frac{K_*(m_*-1)}{h_*-K_*}\quad(\epsilon=\pm1).
\tag{RR-R59.5}
```
Along every unbounded family in this mass window, eventually either
$F\ge h_*=\Omega(u^{8/9})$, or both signs have such families with
```math
N_{\epsilon;r_\epsilon,\ell_\epsilon}
=\Omega\left(\frac{u^{8/9}}{(\log u)^2}\right),\qquad
\mathfrak G_{r_\epsilon,\ell_\epsilon}=O((\log u)^2),\qquad
j_{r_\epsilon}(L),\ u-1-\ell_\epsilon=O(\log\log u).
\tag{RR-R59.6}
```
Every filter in the plus family intersects every filter in the minus family.
More generally, for any two opposite-sign subfamilies of cardinalities $U,V$,
let $A_t,B_t$ count their respective filters editing column $t$. Then
```math
UV\le\sum_{t=0}^{u-1}A_tB_t,\qquad
\max_t A_tB_t\ge UV/u.
\tag{RR-R59.7}
```

**Scope.** $F$ remains the nonempty-survivor complement, not a first-period
failure count. The two heavy signatures need not coincide. A single reused
cell can witness many cross intersections; neither (RR-R59.7) nor the edge
capacity supplies an independent deficit charge or a contradiction.

## RR-R60. Neutral-Deletion Algebra For Survivor Families

**Status: Proved conditional on the supplied survivors or endpoint cycle.**
Retain a common zero parent $L$, its bounded multiplier interval, and the
survivor/return definitions of RR-R20/R26.

### Endpoint-cycle overlap obstruction

Suppose a finite directed cycle of positive bounded survivor sources satisfies
$\operatorname{NextMult}_L(m_s)=m_{s+1}$, with indices modulo $d$.
Let $K_s$ be the attained children, $F_s=I(L)\setminus I(K_s)$,
$\mathcal U=\bigcup_sF_s$, and define the overlap mass
```math
\Omega=\sum_sS_+(F_s)-S_+(\mathcal U)
=\sum_{c\in\mathcal U}(\operatorname{mult}(c)-1)\operatorname{wt}(c)\ge0.
\tag{RR-R60.1}
```
Then
```math
S_+(\mathcal U)=D\sum_sm_s-\Omega,\qquad
D\mid\Omega\Longrightarrow
J:=\min_sK_s\in\mathcal Z_{u,z},\quad0<J<L.
\tag{RR-R60.2}
```
Hence a containment-minimal zero permits no such cycle with
$D\mid\Omega$. In particular its cycle filters cannot be pairwise disjoint.
For $d=2$, their intersection is nonempty and its mass is not divisible by
$D$. If every cell of $\mathcal U$ occurs in exactly $q$ filters and
$\gcd(q,D)=1$, the cycle likewise forces a proper neutral child.

**Proof.** Sum $S_+(F_s)=2^nm_{s+1}-3^um_s$ around the cycle to get
$\sum_sS_+(F_s)=D\sum_sm_s>0$. The union is an upper filter, so its
complement is the legal ideal of $J=\min_sK_s$. If $D\mid\Omega$, its
positive mass is divisible by $D$. The union cannot equal $I(L)$, since
$D\mid S_+(I(L))$ would contradict
$\gcd(D,\rho(w(0)))=1$ and $\rho(w(0))=\rho(w(L))+4S_+(I(L))$.
Thus $0<J<L$, and RR-R2/R3 gives its zero property. For two filters the
overlap mass is their intersection mass. A regular $q$-fold cover gives
$qS_+(\mathcal U)=D\sum_sm_s$; invert $q$ modulo $D$ and use the same
proper-child argument. No small-exposure hypothesis was used.

### Affordable phase-neutral translations

Let $b\ge2$, $m\in\operatorname{Surv}_b(L)$ have attained child $K$,
and let $J<K$ be legal with
$S_+(I(K)\setminus I(J))=qD$ for an integer $q>0$.
If $m+q\le m_{\max}(L)$, then
```math
m+q\in\operatorname{Surv}_b(L),\qquad K_{m+q}=J,\qquad
\operatorname{NextMult}_L(m+q)=\operatorname{NextMult}_L(m)+q.
\tag{RR-R60.3}
```
If $t$ is the first column changed between $K$ and $J$, put $s=j_t(K)$.
Then
```math
\nu_2(q)=s-2,\qquad
m+q\equiv m\pmod{2^{b-2}}\iff s\ge b.
\tag{RR-R60.4}
```
For a strict same-phase chain $K_0>K_1>\cdots>K_r$, let its successive
removed masses be $q_iD>0$, $Q_j=\sum_{i=1}^jq_i$, $Q_0=0$.
If $m+Q_r\le m_{\max}(L)$ and $K_0=K_m$, then, with
$r_0=\operatorname{NextMult}_L(m)$,
```math
Q_j\not\equiv-x_0-r_0\pmod3\quad(0\le j\le r),\qquad
3\nmid q_i\ (1\le i\le r)
\Longrightarrow q_{i+1}\equiv-q_i\pmod3\quad(1\le i<r).
\tag{RR-R60.5}
```

**Proof.** Removed mass from the original parent increases by $qD$,
so $\operatorname{RemMass}_L(J)-(m+q)D=
\operatorname{RemMass}_L(K)-mD$. The exact RR-R20 lift congruence is
unchanged; its disjoint spectrum supplies the attained child. In the
RR-R26 return formula the numerator increases by
$3^uq+qD=2^nq$, proving (RR-R60.3). For (RR-R60.4), the mass identity is
$4qD=\sum_{t:K_t>J_t}2^{j_t(K)}3^{u-1-t}(2^{K_t-J_t}-1)$.
This identity remains valid for $J=0$, unlike RR-R14's stated nonempty-child
scope. The strictly increasing $j_t(K)$ give a unique term of smallest
binary valuation $s$; its remaining factor is odd. Since $D$ is odd,
$\nu_2(q)=s-2$, proving (RR-R60.4).
Iterate (RR-R60.3) along the chain. Every resulting actual return is an
accelerated odd successor and so is prime to three. Its value is
$x_0+4(r_0+Q_j)$, proving the omitted residue in (RR-R60.5).
If every step is a ternary unit, the partial sums alternate between the
other two residues, hence consecutive step residues are opposite.

**Scope.** These are exact same-parent implications. They neither supply
an endpoint cycle nor guarantee an affordable neutral deletion of an attained
child. A minimal zero forces a nonzero overlap residue when a cycle exists;
it does not forbid all overlapping cycles. Translations retain the
original parent and rooting. They do not recanonicalize children.


## Direct arithmetic: same-orbit repair, order and support

## CBR-R25 — Physical-gap identities and CRT repair capacity

**Status: Proved.** Put $\nu_t=v_3(x_t+1)$,
$m(g)=v_3(2^g-1)$ for $g\ge1$. At positive gaps define
$\kappa_t^{\rm rep}=1+\nu_t-\min\{\nu_{t+1},m(g_t)\}$.
Then
```math
\kappa_t^{\rm rep}\ge0,\quad
\sum_{g_t>0}\kappa_t^{\rm rep}
=u+\sum_{g_t>0}(\nu_{t+1}-m(g_t))_+\ge u.
\tag{CBR-R25.1}
```
At positive repair,
```math
\nu_{t+1}=m(g_t),\quad \nu_t=m(g_t)+\kappa_t^{\rm rep}-1,\quad
3^{m(g_t)+\kappa_t^{\rm rep}}\parallel(2^{g_t}x_{t+1}+1).
\tag{CBR-R25.2}
```
These local cancellation depths are not the canonical physical carry vector.

**Bound Result.** For any common strict state ceiling $x_t<B$, put
$A=(B+1)/2$, $n_g=\#\{t:g_t=g\}$ and
```math
K_g=\max\{0,\lceil\log_3(2^gB+1)\rceil-m(g)-1\},
\quad
\mathfrak C_g(B,n_g)=
\mathbf1_{\{m(g)=0,\ K_g\ge1\}}n_g+
\sum_{\substack{1\le b\le K_g\\m(g)+b-1\ge1}}
\min\left\{n_g,\left\lceil\frac{A}{2^{g+1}3^{m(g)+b-1}}\right\rceil\right\}.
\tag{CBR-R25.3}
```
Every zero satisfies
```math
u\le\sum_{g\ge1}\mathfrak C_g(B,n_g),\quad
\sum n_g=s,\quad \sum gn_g=z,\quad M\le\min\{z,u-s\}.
\tag{CBR-R25.4}
```

**Proof.** The recurrence gives
$2^{g_t}x_{t+1}+1=3(x_t+1)/2$ and
$3(x_t+1)=2(2^{g_t}(x_{t+1}+1)-(2^{g_t}-1))$.
The valuation-of-a-difference inequality proves nonnegative depth;
strict excess requires equal valuations, giving (CBR-R25.2).
At zero gaps $\nu_{t+1}=\nu_t+1$.
Sum $\nu_t-\nu_{t+1}$ cyclically, separating zero and positive gaps,
to obtain (CBR-R25.1).

For fixed $g$ and $r\ge1$, write $x_t+1=2\cdot3^r b$.
Exact $v_2(3x_t+1)=g+1$ is equivalent to
$b\equiv3^{-(r+1)}(1+2^g)\pmod{2^{g+1}}$.
Distinct states give distinct positive $b<A/3^r$, so
```math
\#\{t:g_t=g,\nu_t\ge r\}
\le\min\{n_g,\lceil A/(2^{g+1}3^r)\rceil\}.
\tag{CBR-R25.5}
```
Repair depth at least $b$ requires $\nu_t\ge m(g)+b-1$.
Its maximum is at most $K_g$ by
$3^{m(g)+\kappa_t^{\rm rep}}<2^gB+1$.
The only uncovered tail, $m(g)=0,b=1$, gives the free term $n_g$.
Summing tails proves the capacity inequality.
Finally $(L_{t+1}-L_t)_+=(a_t-g_t)_+$ equals one exactly when
$a_t=1,g_t=0$. Total positive variation is at most both $z$ and $u-s$,
and rising from zero to $M$ requires at least $M$ such units.

**Quiet-support deficit bound.** For every legal bridge in the row domain,
put $q=2^{-z/u}<2/3$. Then
```math
\mathcal C>\frac16\left(u-\frac{2s}{1-q}\right).
\tag{CBR-R25.6}
```
On a zero-gap run starting at $t$, heights obey
$L_{t+j}\ge\lfloor jz/u\rfloor$. On a run of length $\ell$,
$\sum_{j=0}^{\ell-1}2^{-\lfloor jz/u\rfloor}
<(1+q)/(1-q)$.
Use the weight floor on the disjoint run phases. Their total length is
$u-s$ and their number is at most $s$, giving (CBR-R25.6).
A zero lower summand causes no strictness problem: the geometric-series
estimate is strict. This is OTTR-Q1/Q2, checked directly; the quantity is
normalized deficit, despite “coarea” in the historical titles.

**Method boundary.** If all positive gaps are odd, $m(g_t)=0$ and
the recurrence modulo three forces $\nu_{t+1}=0$ on positive gaps.
Thus (CBR-R25.1)'s repair sum equals $u$ automatically.
This is a corollary of the grammar, not another independent obstruction.

**Calibration only.** WOLF-T47's mechanical histogram $n_1=z$ can pass
the capacity relaxation in a broad window. Mechanical exclusion is prior
knowledge; the example supplies neither a new exclusion nor a surviving
integer family. Admission does not imply joint attainment of the bounds.

The following direct tests all constrain the same hypothetical zero. A
capacity violation for one supplied gap histogram, ceiling or root window does
not reject other strata in its row. A whole-row conclusion needs every possible
root/histogram to fail an applicable condition. A positive surcharge increases
both capacity and required demand; it is not an extra free resource.

CBR-R29's finite factor-uniqueness prior, on the common least-period integer
zero, is particularly useful against repeated patterns. Let
$p_{\mathbf g}(k)$ count distinct cyclic length-$k$ factors of the physical
gap word $\mathbf g=(g_t)_t$. For every $1\le k<u$,
```math
3^k\ge2^M m_{\mathrm{mech}}\Longrightarrow p_{\mathbf g}(k)=u.
\tag{CBR-R29.1}
```
Equal incoming words fix the endpoint in one class modulo $3^k$; distinct odd
endpoints differ by at least $2\cdot3^k$, contradicting the common interval
$0<x_t<2^{M+1}m_{\mathrm{mech}}$ at the threshold. From the explicitly
imported CC-R11 bound and RR-R21.1,
$m_{\mathrm{mech}}<(1000/3)u n^{13.3}$, so $M=O(\log u)$ permits
an $O(\log u)$ uniqueness radius eventually. This last formulation is an
immediate selected-source consequence, not a new research claim.
CBR-R30 already excludes its specified balanced reset-rich critical-comb
family asymptotically; no broader reset-rich exclusion is imported here.

## CBR-R31 — Fixed-chord capacity and row-excess localization

**Bound Result. Status: Proved.** Retain the common deterministic-zero
context. For an integer $1\le q<u$, define the following local quantities:
```math
r=\lfloor qz/u\rfloor,\quad p=qz-ru\in\{1,\ldots,u-1\},\quad
K_{q,r}=\binom{q+r}{q-1}-\binom{q+r-2}{q-1},\quad
\Gamma_{q,r}=\frac{3\cdot2^{q+r}}{4K_{q,r}}.
\tag{CBR-R31.1}
```
A binomial coefficient is zero if its upper argument is negative or its
lower argument is outside the usual range. Then $K_{q,r}>0$ and
```math
p-24\mathcal C
<\frac{4K_{q,r}}{3\cdot2^{q+r}}\Lambda x+4K_{q,r}.
\tag{CBR-R31.2}
```
With $\varepsilon=\varepsilon_{n,u}=n-u\lambda_3>0$, this implies
```math
\Gamma_{q,r}\left(\frac pu-24\frac{\mathcal C}{u}
-\frac{4K_{q,r}}u\right)
<\frac52\frac{2^{2\varepsilon}}u
+\frac{3\,2^{2\varepsilon}}{2^{9\varepsilon}-1}.
\tag{CBR-R31.3}
```
For any sequence of such zeros with $u\to\infty$,
```math
\left(\exists E>0:\ \varepsilon_{n,u}\ge E\ \text{eventually}\right)
\Longrightarrow\liminf\frac{\mathcal C}{u}\ge\frac1{24},
\tag{CBR-R31.4}
```
```math
\limsup\frac{\mathcal C}{u}<\frac1{24}
\Longrightarrow\varepsilon_{n,u}\to0.
\tag{CBR-R31.5}
```
In (CBR-R31.5), eventually $n=\lceil u\lambda_3\rceil$.
In particular, (CBR-R31.4) applies to any sequence of nonclosest positive
rows $n>\lceil u\lambda_3\rceil$. No numerical cutoff is asserted.

**Scope and prior relationship.** RR-R29.9 supplies a positive universal
linear floor, including rows with excess tending to zero. This result adds
the stronger $1/24$ floor on excess-separated families and the precise
fixed-margin localization consequence. It proves neither a universal
$1/24$ floor nor a literal whole-sequence disjunction between that floor
and excess tending to zero. The latter can fail as an inference for
oscillating sequences. No growing-$q$ estimate is used or asserted.

## CBR-R32 — Ordered repair tails and surcharge feasibility

**Status: Proved.** Retain CBR-R25's $\nu_t=v_3(x_t+1)$,
$m(g)=v_3(2^g-1)$ and nonnegative repair depths. List the $s>0$
positive-gap phases in cyclic order as $t_i$, with $t_s=t_0+u$.
Define the **positive lifted** distances and local quantities
```math
d_i=t_{i+1}-t_i\in\{1,\ldots,u\},\quad \sum_i d_i=u,\quad
g_i=g_{t_i},\quad m_i=m(g_i),\quad
\kappa_i=\kappa_{t_i}^{\mathrm{rep}},\quad
h_i=(\nu_{t_i+1}-m_i)_+,\quad H=\sum_i h_i.
\tag{CBR-R32.1}
```
The $\kappa_i$ here abbreviate repair depths, not physical carries.
If $\kappa_{i+1}>0$, then
```math
\kappa_{i+1}
=d_i+\min\{\nu_{t_i+1},m_i\}+h_i-m_{i+1}
\le d_i+m_i-m_{i+1}+h_i.
\tag{CBR-R32.2}
```
If also $\kappa_i>0$, equality sharpens to
$\kappa_{i+1}=d_i+m_i-m_{i+1}$ and $h_i=0$.
Thus consecutive positive-repair blocks obey
```math
\sum_{i=a+1}^{b}\kappa_i
=\sum_{i=a}^{b-1}d_i+m_a-m_b.
\tag{CBR-R32.3}
```
If all positive-gap sites repair, $H=0$. If all positive gaps are odd,
every such site repairs and $\kappa_{i+1}=d_i$.

**Bound Result.** Put
```math
R_k=\#\{i:\kappa_i\ge k\},\quad
E_{\mathrm{even}}=\sum_{2\mid g}n_g,\quad
M_3=\sum_g n_gm(g),\quad n_g=\#\{i:g_i=g\}.
\tag{CBR-R32.4}
```
Here $R_k$ is a local tail count, unrelated to the source-shift polynomial
$R_p$ in the common context. For every integer $k\ge1$,
```math
R_k\le E_{\mathrm{even}}+\left\lfloor\frac{u+M_3}{k}\right\rfloor,
\qquad
R_k\le\left\lfloor\frac{u+M_3+H}{k}\right\rfloor,
\qquad
\sum_{k\ge1}R_k=u+H.
\tag{CBR-R32.5}
```

Fix the same common strict state ceiling $x_t<B$ as in CBR-R25 and
retain $K_g$ and $A=(B+1)/2$ from that result. Define finite tail caps
```math
q_{g,k}=\begin{cases}
n_g,&k=1,\ m(g)=0,\ K_g\ge1,\\
\min\{n_g,\lceil A/(2^{g+1}3^{m(g)+k-1})\rceil\},
 &1\le k\le K_g,\ m(g)+k-1\ge1,\\
0,&\text{otherwise},
\end{cases}
\qquad Q_k=\sum_g q_{g,k}.
\tag{CBR-R32.6}
```
For $J_g=\max\{0,\lceil\log_3(B+1)\rceil-m(g)-1\}$, put
```math
p_{g,k}=\begin{cases}
\min\{n_g,\lceil B/(2^{g+2}3^{m(g)+k-1})\rceil\},
 &2\mid g,\ 1\le k\le J_g,\\
0,&\text{otherwise},
\end{cases}
\quad P_k=\sum_g p_{g,k},\quad
W_k=\sum_g\min\{n_g,q_{g,k}+p_{g,k}\}.
\tag{CBR-R32.7}
```
All sums over $g$ mean positive gaps with $n_g>0$. Define
```math
C_{\mathrm{CRT}}=\sum_{k\ge1}Q_k,\quad
C_{\mathrm{sur}}=\sum_{k\ge1}P_k,\quad
C_{\mathrm{dual}}=\sum_{k\ge1}W_k,\quad
H_{\max}=\min\left\{C_{\mathrm{CRT}}-u,C_{\mathrm{sur}},
\left\lfloor\frac{C_{\mathrm{dual}}-u}{2}\right\rfloor\right\}.
\tag{CBR-R32.8}
```
The actual surcharge satisfies $0\le H\le H_{\max}$. If $H_{\max}<0$,
the supplied histogram/state ceiling is impossible. Otherwise a necessary
condition is
```math
\max_{h\in\{0,\ldots,H_{\max}\}}
\left[
\sum_{k\ge1}\min\left\{
Q_k,E_{\mathrm{even}}+\left\lfloor\frac{u+M_3}{k}\right\rfloor,
\left\lfloor\frac{u+M_3+h}{k}\right\rfloor
\right\}-h\right]\ge u.
\tag{CBR-R32.9}
```
The bound $B$, histogram and row must describe the same hypothetical zero.

**Proof of order and repair tails.** Between consecutive positive gaps,
$\nu_{t_{i+1}}=\nu_{t_i+1}+d_i-1$. At a repairing site $i+1$,
CBR-R25.2 makes this $m_{i+1}+\kappa_{i+1}-1$.
Using $\nu_{t_i+1}=\min\{\nu_{t_i+1},m_i\}+h_i$ proves
(CBR-R32.2); if $i$ repairs, CBR-R25.2 makes
$\nu_{t_i+1}=m_i$ and $h_i=0$. Telescoping gives (CBR-R32.3).
If $\kappa_i=0$, its definition implies
$m_i\ge1+\nu_{t_i}\ge1$, so $g_i$ is even. For odd $g_i$, $m_i=0$
and $\kappa_i=1+\nu_{t_i}>0$, proving the specializations.

Let $V_m^+=\sum_i(m_i-m_{i+1})_+\le M_3$.
Among the $R_k$ deep repairs, at most $E_{\mathrm{even}}$ have a
nonrepairing predecessor. Sum the exact transport law on the remaining
predecessor edges, using each $d_i$ and positive variation at most once.
This gives $k(R_k-E_{\mathrm{even}})_+\le u+M_3$.
Alternatively sum (CBR-R32.2) over all predecessors of deep repairs;
the selected surcharges sum to at most $H$, giving
$kR_k\le u+M_3+H$. CBR-R25.1 and layer cake give the last equality
in (CBR-R32.5). CBR-R25.3–R25.5 give $R_k\le Q_k$.

**Proof of the surcharge inventory.** CBR-R25.2 implies
$h_i>0\Rightarrow\kappa_i=0$. In that case
$\nu_{t_i}=m_i-1$ and $\nu_{t_i+1}=m_i+h_i$, so $m_i\ge1$
and $g_i$ is even. If $g_i=g$ and $h_i\ge k$, write
$x_{t_i+1}+1=2\cdot3^{m(g)+k}c_i$ with $c_i$ a positive integer.
The odd-step relation gives
```math
x_{t_i}=2^{g+2}3^{m(g)+k-1}c_i-\frac{2^{g+1}+1}{3}.
\tag{CBR-R32.10}
```
The last fraction is integral because $g$ is even. Distinct predecessor
states lie in one progression of spacing $2^{g+2}3^{m(g)+k-1}$ in
$(0,B)$, so their count is at most $p_{g,k}$ before the cutoff.
The cutoff is valid because $3^{m(g)+k}<B+1$ is necessary.

For each $(g,k)$ the repair and surcharge tail sets are disjoint, and
their individual caps are $q_{g,k}$ and $p_{g,k}$.
Their combined size is at most $\min\{n_g,q_{g,k}+p_{g,k}\}$.
Summing over $g,k$ gives
```math
u+H\le C_{\mathrm{CRT}},\qquad
H\le C_{\mathrm{sur}},\qquad
u+2H\le C_{\mathrm{dual}}.
\tag{CBR-R32.11}
```
These imply (CBR-R32.8). Intersect the three bounds on each *same*
tail count $R_k$, sum, and use $\sum R_k=u+H$ to prove
(CBR-R32.9). No resource demands from separate witnesses are added.

**Scope and prior relationship.** This retains the marginal CBR-R25
capacity and adds necessary ordered-tail and disjoint-surcharge constraints.
Failure of (CBR-R32.9) excludes the supplied histogram/state window;
passing it does not construct an orbit. No actual firing histogram or
uniform class/row exclusion is asserted here. Positive surcharge increases
both permitted local depth and the exact demand; it is not a free budget.
For $s=1$, the lifted distance is $u$, not the least residue zero.

For CBR-R33's row-only radius $k_0=k_*(u,0)$, the exact canonical
CBR-R29.2 definition is
```math
\begin{gathered}
G(u)=C_G\max\{\log(cu)+3.1,1000\},\quad
c=1+2/\log3,\quad C_G=7200(3.409+1.705)\log3,\\
k_*(u,M)=\left\lceil
\frac{G(u)+(M+1)\log2+\log(u/3)}{\log3}\right\rceil.
\end{gathered}
```
The imported bound $\delta\ge e^{-G(u)}/2$ gives
$m_{\mathrm{mech}}<(2u/3)e^{G(u)}$ and hence
$3^{k_*(u,M)}>2^M m_{\mathrm{mech}}$. This supplies all constants used by
CBR-R33; no repayment-polynomial definition is needed for that result.

## CBR-R33 — Clean-window support capacity

**Status: Proved.** **Bound Result.** Retain the common deterministic-zero
context and CBR-R28's same-source envelope. Set
```math
N_+=\#\{t:L_t>0\},\qquad Y=\min\{m_{\mathrm{mech}},\Lambda x\},\qquad
\mathcal Z_k=\{t:L_{t-j}=0\ (0\le j\le k)\}\quad(1\le k<u).
\tag{CBR-R33.1}
```
Then
```math
\bigl(u-(k+1)N_+\bigr)_+
\le |\mathcal Z_k|
\le(k+1)\left\lceil\frac{Y}{3^k}\right\rceil,
\qquad
Y\ge3^k\left(\frac{u}{k+1}-N_+-1\right).
\tag{CBR-R33.2}
```
In particular, for $k_Y=\max\{1,\lceil\log_3Y\rceil\}$,
```math
k_Y<u\Longrightarrow u\le(k_Y+1)(N_++1).
\tag{CBR-R33.3}
```
A row-only choice is $k_0=k_*(u,0)$ from CBR-R29.2:
```math
k_0<u\Longrightarrow N_+\ge\frac{u}{k_0+1}-1,
\qquad u\to\infty\Longrightarrow N_+=\Omega(u/\log u).
\tag{CBR-R33.4}
```
No height bound or numerical asymptotic cutoff is imposed.

**Scope and prior relationship.** This retains a finite support/root
constraint. Its positive-height count is distinct from RR-R29.9's stronger
generic *weighted-deficit* floor. It does not force a linear support count
or exclude all integer zeros. It subsumes the ORCA6 T5 component-capacity
inequality: with that source's $k=\max\{1,\lceil\log_3(2Y)\rceil\}$ and
$\ell=2\lceil\log_6(2^M Y)\rceil$, one has $k_Y\le k$ and $k_Y\le\ell$.
Indeed $3^\ell\ge6^{\ell/2}\ge2^M Y\ge Y$; in this zero context $Y>1$.
Thus T5's premise $\ell<u$ permits (CBR-R33.3), which is stronger than
$u\le(k+1)N_++(k+2)\ell+1$ on the same witness.

## Source selection and return boundary

Every new research claim remains candidate until independently reviewed. Return
its exact hypotheses, proof or counterfamily, strongest applicable prior,
integer-specific step, strictness and quantifiers, resistant complement and
next useful discriminator. No result above gives arbitrary-row exclusion.
Analytic reasoning only: this packet provides no repository browsing, tools or
numerical execution. The separate task supplies the individual remit.

Selected canonical baseline: RR common context and mechanical coprimality;
RR-R1 statement; RR-R2/R3 neutral-mass interface; finite-survival RR-R18;
RR-R20/R21/R23 statements; RR-R26 and RR-R30/R31 cylinder statements;
RR-R28.2 first-failure definition; RR-R29.8–R29.9 and DX-R18.1 entropy;
RR-R55–R60 (R58/R59 statements with scope; other core proofs retained);
CBR physical context and CBR-R28 same-source envelope; CBR-R25;
CBR-R29.1/R29.2; CBR-R31 statements, CBR-R32 and CBR-R33 statements;
AOP-R8.1–R8.3 and CC-R11. Canonical source sections are cited by exact result
and equation IDs above; paths/links in excerpts identify provenance, not missing
prerequisites. Scope synthesis and selected-source glue are not new canonical
claims. The CR08 mass-window corollary is separately labeled with its proof.
