# State Packet 14 — Theory Delta 03

Date: 2026-09-11. Status: prepared theory-only additive supplement.
Read with [Packet 14](ia-state-packet-14.md) and
[Delta 02](ia-state-delta-14-02.md), both unchanged. This imports the general relative-response, common-terminal, negative-renewal
and bridge-phase theory developed after Delta 02. The fixed-carry bounds
are summarized separately. It neither replaces Delta 02 nor repeats the
earlier special-family estimates now covered by stronger statements.
Source mapping is in [provenance](ia-state-delta-14-03-provenance.md).

## 1. Legal Domain, Phase And Minimality

Retain Packet 14's gap poset $P_{u,z}$, positive cell mass $S_+$ and ideal
correspondence $L\leftrightarrow I(L)$, with

```math
n=u+z,\quad 0<z<u,\quad \gcd(u,z)=1,\quad D=2^n-3^u>1,
\quad a_t=\lfloor(t+1)z/u\rfloor-\lfloor tz/u\rfloor,
```

```math
\begin{gathered}
\mathcal L_{u,z}=\{L\in\mathbb Z_{\ge0}^{u+1}:L_0=L_u=0,
\ L_{t+1}\le L_t+a_t\},\\
g_t(L)=a_t+L_t-L_{t+1},\qquad j_t(L)=\lfloor tn/u\rfloor-L_t,\\
w(L)=\prod_{t=0}^{u-1}10^{g_t(L)},\qquad
\rho(w(L))=\sum_{t=0}^{u-1}2^{j_t(L)}3^{u-1-t}.
\end{gathered}
\tag{SP14D3.1}
```

All rooting is canonical maximum-walk rooting, not an assumed minimum
orbit-state root. The raw phase and Packet 14's normalized endpoint are
distinct coordinates:

```math
\begin{gathered}
\operatorname{EndRes}_D(L)=[\rho(w(L))]_D,\qquad
E_D(I)=1+\kappa_DS_+(I)\pmod D,\quad \kappa_D\text{ a unit},\\
\operatorname{EndRes}_D(L)=0\iff E_D(I(L))=0,\\
\operatorname{EndRes}_D(L)=\operatorname{EndRes}_D(K)
\iff E_D(I(L))=E_D(I(K)),\\
\rho(w(K))-\rho(w(L))=4S_+(I(L)\setminus I(K))
\quad(K\le L).
\end{gathered}
\tag{SP14D3.2}
```

For $a\in\mathbb Z/D\mathbb Z$, define the delta-local sets

```math
\begin{aligned}
\operatorname{PhaseFib}_a&=\{L\in\mathcal L_{u,z}:
\operatorname{EndRes}_D(L)=a\},\\
\operatorname{MinPhase}_a&=\{L\in\operatorname{PhaseFib}_a:
\nexists K\in\operatorname{PhaseFib}_a,\ K\le L,\ K\ne L\}.
\end{aligned}
\tag{SP14D3.3}
```

These are inclusion-minimal elements, not necessarily unique or minimum
cardinality. Elementary finite-poset consequences of Delta 02 §2 are

```math
\begin{gathered}
\operatorname{PhaseFib}_a\ne\varnothing
\iff\operatorname{MinPhase}_a\ne\varnothing,\\
\forall L\in\operatorname{PhaseFib}_a\ \exists K\in\operatorname{MinPhase}_a:
K\le L,\\
\operatorname{PhaseFib}_0=\varnothing
\iff\operatorname{MinPhase}_0=\varnothing.
\end{gathered}
\tag{SP14D3.4}
```

Finite descent proves these statements; no further structural restriction
on $\operatorname{MinPhase}_a$ is asserted. The full legal domain is a
distributive lattice; arbitrary phase fibers need not be sublattices.

## 2. Exact Legal-Removal And Response Interface

**Imported proved: RR-R1–R3, R8.** For $L\in\mathcal L_{u,z}$, define

```math
\begin{gathered}
(\mathsf A_{\mathbf g(L)}^{\mathrm{odd}}\mathbf f)_t
=2^{g_t(L)+1}f_{t+1}-3f_t,\qquad t\pmod u,\\
\operatorname{Desc}(L)=\{\mathbf k\in\mathbb Z^{u+1}:k_0=k_u=0,
\ 0\le k_t\le L_t,\ k_{t+1}-k_t\ge-g_t(L)\},\\
\operatorname{DySrc}(\mathbf k)=(2^{k_t}-1)_{0\le t<u},\qquad
\operatorname{Resp}_L(\mathbf k)=
(\mathsf A_{\mathbf g(L)}^{\mathrm{odd}})^{-1}\operatorname{DySrc}(\mathbf k).
\end{gathered}
\tag{SP14D3.5}
```

For $K=L-\mathbf k$, the first equivalence characterizes legal descendants;
the subsequent statements assume $\mathbf k\in\operatorname{Desc}(L)$:

```math
\begin{gathered}
\mathbf k\in\operatorname{Desc}(L)\iff K\in\mathcal L_{u,z},\ K\le L,\\
\operatorname{EndRes}_D(K)=\operatorname{EndRes}_D(L)
\iff\operatorname{DySrc}(\mathbf k)\in
\mathsf A_{\mathbf g(L)}^{\mathrm{odd}}\mathbb Z^u
\iff\operatorname{Resp}_L(\mathbf k)\in\mathbb Z^u,\\
\operatorname{den}(\operatorname{Resp}_L(\mathbf k))
=\frac D{\gcd(D,\rho(w(K))-\rho(w(L)))}.
\end{gathered}
\tag{SP14D3.6}
```

Here vector denominator is the least positive integer clearing all its
coordinates. A nonzero source has strictly positive rational response.
Consequently

```math
\begin{aligned}
L\in\operatorname{MinPhase}_a
\iff{}& L\in\operatorname{PhaseFib}_a\ \land\\
&\operatorname{DySrc}(\operatorname{Desc}(L)\setminus\{0\})
\cap\mathsf A_{\mathbf g(L)}^{\mathrm{odd}}\mathbb Z^u=\varnothing.
\end{aligned}
\tag{SP14D3.7}
```

This is a characterization, not an existence or emptiness theorem for that
intersection. For prime $D$ the response denominator is $1$ or $D$;
no decision-complexity conclusion follows.

### 2.1 Transfer, Gauge And Composition

**Imported proved: RR-R1, R3–R4, R8.** Abbreviate the already defined
operator by $\mathsf A_L:=\mathsf A_{\mathbf g(L)}^{\mathrm{odd}}$ locally.
Put $X^{\mathrm{odd}}(L)=\mathsf A_L^{-1}\mathbf1$ and
$\operatorname{Lin}_L(\mathbf f)=\sum_t2^{j_t(L)}3^{u-1-t}f_t$.
For $0\le\ell<u$ set
$\operatorname{ArcLen}_{t,\ell}=\sum_{i=0}^{\ell-1}(g_{t+i}(L)+1)$.

```math
\begin{gathered}
\det\mathsf A_L=(-1)^{u-1}D,\quad
\operatorname{SNF}(\mathsf A_L)=\operatorname{diag}(1,\ldots,1,D),\\
\operatorname{Lin}_L(\mathsf A_L\mathbf f)=Df_0,\qquad
\mathsf A_L\mathbb Z^u=\ker[\operatorname{Lin}_L]_D,\\
(\mathsf A_L^{-1}\mathbf f)_t
=\frac1D\sum_{\ell=0}^{u-1}
2^{\operatorname{ArcLen}_{t,\ell}}3^{u-1-\ell}f_{t+\ell}.
\end{gathered}
\tag{SP14D3.7a}
```

For $K=L-\mathbf k\le L$ legal, the rational identities are

```math
\begin{gathered}
\mathsf A_L\operatorname{diag}(2^{\mathbf k})
=\operatorname{diag}(2^{\mathbf k})\mathsf A_K,\\
\operatorname{Resp}_{L,t}(\mathbf k)
=2^{k_t}X_t^{\mathrm{odd}}(K)-X_t^{\mathrm{odd}}(L),\\
\sum_{i<t}(g_i(K)-g_i(L))=L_t-K_t=k_t.
\end{gathered}
\tag{SP14D3.7b}
```

The gauge is not generally unimodular. On a supplied zero parent,
an integral response is equivalent to a zero child; both fixed profiles
then have positive odd integer coordinates. For
$J\le K\le L$ in the zero fiber, $\mathbf k=L-K$,
$\boldsymbol\ell=K-J$,

```math
\begin{gathered}
\operatorname{Resp}_L(\mathbf k+\boldsymbol\ell)
=\operatorname{Resp}_L(\mathbf k)
+\operatorname{diag}(2^{\mathbf k})\operatorname{Resp}_K(\boldsymbol\ell),\\
\operatorname{Resp}_{L,0}(L-J)
=\operatorname{Resp}_{L,0}(L-K)+\operatorname{Resp}_{K,0}(K-J).
\end{gathered}
\tag{SP14D3.7c}
```

The composition identity holds for every legal chain, without integrality;
phase-preserving descent composition requires integral intermediate responses. A constant
profile $\mathbf k\equiv c$ before normalization gives only the same raw
fixed profile, with response $(2^c-1)X^{\mathrm{odd}}(L)$; canonical
$k_0=0$ removes this constant gauge. Rotating a relative walk to a minimum
does not ensure that either rotated word has its canonical maximum root.

### 2.2 Positive Averaging And State Reversal

**Imported proved: RR-R5–R6.** For a proper legal descendant put
$H_k=\max_t k_t$,
$\operatorname{Avg}_{L,t}=1+\operatorname{Resp}_{L,t}(\mathbf k)/X_t^{\mathrm{odd}}(L)$,
$\operatorname{Mix}_t=3X_t^{\mathrm{odd}}(L)/(3X_t^{\mathrm{odd}}(L)+1)$.

```math
\begin{gathered}
\operatorname{Avg}_{L,t}
=\sum_{\ell=0}^{u-1}
\frac{2^{\operatorname{ArcLen}_{t,\ell}}3^{u-1-\ell}}
{DX_t^{\mathrm{odd}}(L)}2^{k_{t+\ell}},\qquad
\sum_{\ell=0}^{u-1}
\frac{2^{\operatorname{ArcLen}_{t,\ell}}3^{u-1-\ell}}
{DX_t^{\mathrm{odd}}(L)}=1,\\
\operatorname{Avg}_{L,t+1}
=\operatorname{Mix}_t\operatorname{Avg}_{L,t}
+(1-\operatorname{Mix}_t)2^{k_t},\qquad
\prod_t\operatorname{Mix}_t=3^u/2^n,\\
1<\operatorname{Avg}_{L,t}<2^{H_k},\\
k_t=0\Longrightarrow X_t^{\mathrm{odd}}(K)>X_t^{\mathrm{odd}}(L),\qquad
k_t=H_k\Longrightarrow X_t^{\mathrm{odd}}(K)<X_t^{\mathrm{odd}}(L).
\end{gathered}
\tag{SP14D3.7d}
```

For $\operatorname{Lag}_{L,t}=\operatorname{Avg}_{L,t}-2^{k_t}$,

```math
\operatorname{Lag}_{L,t+1}
=\operatorname{Mix}_t\operatorname{Lag}_{L,t}+2^{k_t}-2^{k_{t+1}},\qquad
\operatorname{sgn}\operatorname{Lag}_{L,t}
=\operatorname{sgn}(X_t^{\mathrm{odd}}(K)-X_t^{\mathrm{odd}}(L)).
\tag{SP14D3.7e}
```

After zero entries are deleted, a weakly increasing arc of $\mathbf k$
has at most one sign transition, $+\to-$; a decreasing arc has at most
one, $-\to+$. These hold without response integrality.

### 2.3 Laminar Removal Identity

**Imported proved: RR-R7.** Put $H_k=\max_t k_t$ and let $\operatorname{Comp}_h(\mathbf k)$ be the
ordinary interval components of $\{t\in\{1,\ldots,u-1\}:k_t\ge h\}$.
For $B_{L;t_-,t_+}=\prod_{t=t_-}^{t_+}10^{g_t(L)}$, define
$\operatorname{Num}_W(X)=\sum_iX^{j_i(W)}(X+1)^{|W|_1-1-i}$,
where $j_i(W)$ are the one positions in $W$.

```math
\begin{aligned}
\operatorname{Num}_{w(K)}(X)-\operatorname{Num}_{w(L)}(X)
={}&(X-1)\sum_{h=1}^{H_k}X^{h-1}
\sum_{[t_-,t_+]\in\operatorname{Comp}_h(\mathbf k)}
X^{j_{t_-}(L)}(X+1)^{u-1-t_+}
\operatorname{Num}_{B_{L;t_-,t_+}}(X).
\end{aligned}
\tag{SP14D3.7f}
```

The quotient by $X-1$ has nonnegative integer coefficients. Components
across levels are disjoint or nested; every block is proper. At $X=2$,
with $\operatorname{Chord}_t=2^{j_t(L)}3^{u-t}X_t^{\mathrm{odd}}(L)$,
$j_u=n$ and $X_u^{\mathrm{odd}}=X_0^{\mathrm{odd}}$,

```math
\begin{gathered}
\operatorname{Chord}_{t+1}-\operatorname{Chord}_t
=2^{j_t(L)}3^{u-1-t},\\
\rho(w(K))-\rho(w(L))
=\sum_{h=1}^{H_k}2^{h-1}
\sum_{[t_-,t_+]\in\operatorname{Comp}_h(\mathbf k)}
(\operatorname{Chord}_{t_++1}-\operatorname{Chord}_{t_-}).
\end{gathered}
\tag{SP14D3.7g}
```

Divisibility of the sum by $D$ does not imply divisibility of its blocks.

### 2.4 Modular Information And Exact Child Intervals

**Imported proved: RR-R9.** For $m\ge1$, $b\ge0$ integers and
$\mathbf k,\mathbf k'\in\operatorname{Desc}(L)$,

```math
\begin{gathered}
\exists\mathbf y\in\mathbb Z^u:\mathsf A_L\mathbf y
\equiv\operatorname{DySrc}(\mathbf k)\pmod m
\iff\gcd(D,m)\mid\rho(w(L-\mathbf k))-\rho(w(L)),\\
[\operatorname{Resp}_L(\mathbf k)]_{2^b}
=[\operatorname{Resp}_L(\mathbf k')]_{2^b}
\iff\min(k_t,b)=\min(k_t',b)\quad(\forall t),\\
\mathbf k\mapsto[\operatorname{Resp}_L(\mathbf k)]_{2^b}
\text{ injective on }\operatorname{Desc}(L)
\iff b\ge\max_tL_t.
\end{gathered}
\tag{SP14D3.7h}
```

Responses have odd denominators; reduction modulo $2^b$ uses their inverse.
For an attained profile $\mathbf h=(\min(k_t,b))_t$,

```math
\begin{aligned}
\operatorname{Child}_{L,b}(\mathbf h)
&=\{K\in\mathcal L_{u,z}:K\le L,\
K_t=L_t-h_t\ (h_t<b),\ K_t\le L_t-b\ (h_t=b)\}\\
&=[K^-,K^+]_{\mathcal L_{u,z}}.
\end{aligned}
\tag{SP14D3.7i}
```

Both coordinatewise endpoints are attained. Coprime-modulus solvability
is automatic; full dyadic information reconstructs heights, not an
independent integrality obstruction.

### 2.5 Response Boxes And Correlated Cell Masses

**Imported proved: RR-R10–R11.** For any legal interval
$K^-\le K\le K^+\le L$, set
$\mathbf f^-=\operatorname{Resp}_L(L-K^+)$ and
$\mathbf f^+=\operatorname{Resp}_L(L-K^-)$.
Suppose all responses have common residue $\mathbf f^{[b]}$ modulo $2^b$
($b=0$ always qualifies). Then

```math
\begin{gathered}
f_t^-\le\operatorname{Resp}_{L,t}(L-K)\le f_t^+,\qquad
\operatorname{BoxInt}_t=[f_t^-,f_t^+]\cap(f_t^{[b]}+2^b\mathbb Z),\\
\exists t:\operatorname{BoxInt}_t=\varnothing
\Longrightarrow\nexists K\in[K^-,K^+]:
\operatorname{EndRes}_D(K)=\operatorname{EndRes}_D(L).
\end{gathered}
\tag{SP14D3.7j}
```

If every box is the singleton $\{f_t^*\}$, a same-phase child exists iff

```math
\exists\mathbf k^*\in\operatorname{Desc}(L):\quad
\mathbf1+\mathsf A_L\mathbf f^*=2^{\mathbf k^*},\qquad
K^-\le L-\mathbf k^*\le K^+.
\tag{SP14D3.7k}
```

It is unique when it exists; proper descent additionally requires
$\mathbf k^*\ne0$. Nonempty larger boxes do not settle joint feasibility.

Use the actual ideal cells
$g(\ell,h)=uz-(\lfloor\ell z/u\rfloor-h+1)u-(u-\ell)z$,
$1\le\ell<u$, $1\le h\le L_\ell$, and define

```math
\begin{gathered}
\operatorname{Wt}_{L,t}(g(\ell,h))
=(D\mathsf A_L^{-1})_{t,\ell}2^{L_\ell-h}\in\mathbb Z_{>0},\qquad
\operatorname{Mass}_{L,t}(F)=\sum_{g\in F}\operatorname{Wt}_{L,t}(g),\\
F=I(L)\setminus I(K)\Longrightarrow
D\operatorname{Resp}_{L,t}(L-K)=\operatorname{Mass}_{L,t}(F),\\
\operatorname{Mass}_{L,0}(F)=4S_+(F),\qquad
2^{j_t(L)}\operatorname{Mass}_{L,t}(F)
\equiv3^t\operatorname{Mass}_{L,0}(F)\pmod D.
\end{gathered}
\tag{SP14D3.7l}
```

For $F^-=I(L)\setminus I(K^+)$, $F^+=I(L)\setminus I(K^-)$,

```math
\operatorname{BoxInt}_t=\varnothing
\iff[\operatorname{Mass}_{L,t}(F^-),\operatorname{Mass}_{L,t}(F^+)]
\cap(Df_t^{[b]}+D2^b\mathbb Z)=\varnothing.
\tag{SP14D3.7m}
```

All coordinates encode the same full-$D$ divisibility on an individual
legal removal; their interval certificates can differ.

**Imported proved counterexample: RR-R12.** On $(n,u,D)=(13,8,1631)$,
$L=(0,0,0,0,0,1,1,2,0)$ and $b=1$, the attained transcript
$\mathbf h=(0,0,0,0,0,1,1,1,0)$ has precisely two children,
$K^-=0$, $K^+=(0,0,0,0,0,0,0,1,0)$, and

```math
\begin{gathered}
\operatorname{BoxInt}_0=[2432/1631,3456/1631]\cap2\mathbb Z=\{2\},\\
\operatorname{BoxInt}_1=[3648/1631,5184/1631]\cap2\mathbb Z=\varnothing,\\
[2432,3456]\cap(2432+1024\mathbb Z)\cap1631\mathbb Z=\varnothing.
\end{gathered}
\tag{SP14D3.7n}
```

This refutes coarse root-box dominance; the finer scalar mass lattice also
rejects. It is a relative-phase example, not an absolute-zero witness.

## 3. Full Phase On Coarea Levels

**Imported proved: IA-R2.11, Packet 14 MW14.19b, CBR-R3.** Put
$\rho_{\mathrm{mech}}=\rho(w(0))$, $H=\max_tL_t$,
$\omega_t=2^{\lfloor tn/u\rfloor}3^{u-1-t}$,
$J_h^{\mathrm{temp}}=\{t:L_t\ge h\}$. Then

```math
\begin{gathered}
\rho(w(L))=\sum_t\omega_t2^{-L_t},\\
\rho_{\mathrm{mech}}-\rho(w(L))
=\sum_{h=1}^{H}2^{-h}\sum_{t\in J_h^{\mathrm{temp}}}\omega_t
=4S_+(I(L)),\\
\operatorname{EndRes}_D(L)=a
\iff\rho_{\mathrm{mech}}-a\equiv
\sum_{h=1}^{H}2^{-h}\sum_{t\in J_h^{\mathrm{temp}}}\omega_t\pmod D.
\end{gathered}
\tag{SP14D3.8}
```

The sum is an exact integer: every contributing $h\le L_t\le\lfloor tn/u\rfloor$.
Modulo $D$, $2^{-h}$ can equivalently be read as an inverse power.
For Knight rank $r=[zt]_u$, put $t(r)=[z^{-1}r]_u$ and
$J_h=\{r:L_{t(r)}\ge h\}$. Both sets and weights transform:

```math
\sum_{t\in J_h^{\mathrm{temp}}}\omega_t
=\sum_{r\in J_h}\omega_{t(r)},\qquad
|\partial_qJ|:=\sum_{r\bmod u}|\mathbf1_J(r)-\mathbf1_J(r-q)|,
\quad q\in\{1,z\},
```

```math
\begin{gathered}
\sum_h|\partial_zJ_h|=2\operatorname{rise}(L)\le2z,\qquad
\operatorname{rise}(L)=\sum_t(L_{t+1}-L_t)_+,\\
\sum_h|\partial_1J_h|=\sum_{r\bmod u}|L_{t(r)}-L_{t(r-1)}|.
\end{gathered}
\tag{SP14D3.9}
```

The latter is height-weighted cyclic variation, not the linearly cut
plateau count in Packet 14 MW14.15g. Its support/bottom/plateau floors
retain their hypothetical-positive-cycle hypotheses; they do not apply
to all phase-minimal ideals at arbitrary nonzero phases.

## 4. Channel Information Boundary

**Imported proved: TRA-S97, specializing XRS-R19.** For a fixed odd-phase
channel $B=[t_0,t_1)$, $0\le t_0<t_1\le u$, set
$u(B)=t_1-t_0$, $A_B=\sum_{t\in B}a_t$,
$W_B(L)=\prod_{t\in B}10^{g_t(L)}$, $n(B;L)=|W_B(L)|$. Then

```math
\begin{gathered}
n(B;L)=u(B)+A_B+L_{t_0}-L_{t_1},\\
\operatorname{DistinctScore}(n(B;L),u(B))
=2^{L_{t_1}-L_{t_0}}
\operatorname{DistinctScore}(u(B)+A_B,u(B)),\\
L_t=\sum_{s=0}^{t-1}(1+a_s-n([s,s+1);L)).
\end{gathered}
\tag{SP14D3.10}
```

The score is defined in §5. Fixed channel endpoints fix all functions of
its composition but need not fix its numerator. An exact example, with
terminal zero included in each height array, is

```math
\begin{array}{c|c|c|c|c}
(n,u)&L&B&\rho(W_B(L))&[\rho(w(L))]_D\\ \hline
(5,3)&(0,0,0,0)&[1,3)&7&3\\
(5,3)&(0,0,1,0)&[1,3)&5&4
\end{array}
\tag{SP14D3.11}
```

Both full-word raw phases are nonzero. Complete indexed adjacent lengths reconstruct
$L$; the fixed-channel example is not a limit on all segment methods.

## 5. Negative Renewal And Composition-Bound Summary

**Imported proved: TRA-S90–S93, S94.3–4, S95–S96.** Here, separately from the positive-row
bridge domain, put $\lambda_3=\log_2 3$. The sequence
$y_0,\ldots,y_N\in\mathbb Z_{>0}$ is an actual orbit of
$\operatorname{MagStep}(y)=y/2$ for even $y$ and $(3y-1)/2$ for odd $y$,
with $U$ odd departures. Nonrepetition
means all $N+1$ states distinct. Define

```math
\begin{gathered}
\operatorname{DistinctScore}(N,U)=
2^{-N}\prod_{j=1}^{U}\left(3-\frac1{2j+1}\right)
=\frac{3^U}{2^N}\operatorname{DistinctLoss}(U),\\
\operatorname{DistinctLoss}(U)=\prod_{j=1}^{U}
\left(1-\frac1{3(2j+1)}\right),\quad
0<\operatorname{DistinctLoss}(U)\le
\left(\frac3{2U+3}\right)^{1/6},\\
\text{nonrepetition}\Longrightarrow
y_N\ge y_0\operatorname{DistinctScore}(N,U).
\end{gathered}
\tag{SP14D3.12}
```

Empty products equal one. No optimality over actual distinct paths is asserted. In particular,
$y_0\operatorname{DistinctScore}(N,U)>y_N$ forces repetition; the
composition score alone supplies neither an actual path nor its terminal.
For any actual path the exact correction is

```math
\log_2(y_N/y_0)=U\lambda_3-N-
\sum_{\substack{0\le j<N\\y_j\text{ odd}}}
\log_2\frac{3y_j}{3y_j-1}.
\tag{SP14D3.13}
```

For the periodic ceiling word on any $0<u<n$, $2^n>3^u$,
$w_j=\lceil(j+1)u/n\rceil-\lceil ju/n\rceil$, every finite segment
of length $N\ge1$, weight $U$, including multiple laps, satisfies

```math
\operatorname{DistinctScore}(N,U)<8/3.
\tag{SP14D3.14}
```

More generally, under fixed $0\le\alpha<1/\lambda_3$, $C\ge0$,

```math
U\le\alpha N+C\Longrightarrow
\operatorname{DistinctScore}(N,U)\le
3^C2^{-(1-\alpha\lambda_3)N}
\left(\frac3{2U+3}\right)^{1/6}.
\tag{SP14D3.15}
```

These composition bounds neither construct a negative realization of a
positive-row segment nor bound its terminal magnitude.

For rank families let $0<b\le a$, $\delta=b/a>1/\lambda_3$, and fixed
$E_N,E_U\ge0$ bound $|N-ak|\le E_N$, $|U-bk|\le E_U$ uniformly over
histories and integer ranks $k$. If $1\le y_N\le H_k$ uniformly and
$\log H_k=o(k)$, then all sufficiently large-rank histories repeat by
their endpoint, and that endpoint is periodic. No start bound is needed.

With a fixed finite terminal set, a terminal cycle of odd density less
than/equal to/greater than $\delta$ respectively permits only bounded
rank/forces bounded transient/does not force bounded transient. The last
statement is a nonimplication; the actual family

```math
2^k\xrightarrow{\ 0^k1^{2k}\ }1\quad(k\ge1)
\tag{SP14D3.16}
```

has transient length $k$ and total density $2/3$, compensated by the
density-one fixed tail. No physical positive-row membership is asserted.

If every periodic terminal has cycle density at most $\delta$, there are
finitely many actual transient/cycle/terminal-phase templates
$P_iV_i^\ell S_i$ containing all sufficiently large-rank histories.
Exact semilinearity additionally assumes positive integer rates $a,b$,
a fixed finite set of integer offsets $(e_N,e_U)$, and the complete
history class with $(N,U)=(ak+e_N,bk+e_U)$, without other rank filters.
Discard the finitely many ranks ending on lower-density cycles. For each
remaining matched template, $a|V_i|_1=b|V_i|$. Putting
$N_i=|P_iS_i|$, $U_i=|P_iS_i|_1$, the branch conditions are

```math
\begin{gathered}
ak+e_N=N_i+\ell|V_i|,\qquad
bk+e_U=U_i+\ell|V_i|_1,\quad \ell\in\mathbb Z_{\ge0},\\
|V_i|_1(e_N-N_i)=|V_i|(e_U-U_i),\qquad
ak\equiv N_i-e_N\pmod{|V_i|},\\
\text{soluble branch rank step}=|V_i|/\gcd(|V_i|,a).
\end{gathered}
\tag{SP14D3.17}
```

Bounded affine errors alone do not imply semilinearity: from magnitude
seven, choose $(101)^k1$ at powers-of-two ranks and $(101)^k$ otherwise.
Both terminals lie on the matched cycle, but the grading is not eventually
semilinear (TRA-S92a). Growing terminal bounds alone do not yield a finite
terminal-cycle set or bounded transients.

## 6. Exposed Bottom-Subset Counterexample

**Imported proved: OAC-R21.** On $(n,u,z)=(13,8,5)$, $D=1631$,

```math
\begin{gathered}
L=(0,0,1,1,2,2,2,3,0),\quad
I=\{1,2,3,4,6,7,9,11,12,14,19\},\\
S_+(I)=1897,\quad\operatorname{Min}_\Gamma I=\{1,2,3,4\},\quad
(s_+(1),s_+(2),s_+(3),s_+(4))=(288,243,256,216),\\
\nexists X\subseteq\operatorname{Min}_\Gamma I:
0<S_+(X)<S_+(I),\quad S_+(X)\equiv S_+(I)\pmod D.
\end{gathered}
\tag{SP14D3.18}
```

Indeed the target is 266, smaller than every pair sum and different from
every singleton; total bottom mass is $1003<D$. This is an ambient legal
counterexample, not an actual-zero or cycle-facing counterexample.

## 7. Common-Terminal Positive Histories

**Imported proved: TRA-S15–S18.** Here $T(x)=x/2$ for even positive
integers and $(3x+1)/2$ for odd ones. Let $\mathcal H$ be any nonempty
finite set of actual histories of length $N\ge1$ and weight
$0\le U\le N$, ending at the same
$x_*\in\mathbb Z_{>0}$. For $H\in\mathcal H$, define

```math
\begin{gathered}
x_j(H)=\frac{2^{N-j}x_*-\rho(H_{[j,N)})}{3^{|H_{[j,N)}|_1}},\qquad
H\preceq_{\mathrm{in}}\widetilde H
\iff p_i(H)\le p_i(\widetilde H)\quad(0\le i<U),\\
H\preceq_{\mathrm{in}}\widetilde H\Longrightarrow
x_j(H)\ge x_j(\widetilde H)\quad(0\le j\le N).
\end{gathered}
\tag{SP14D3.19}
```

For distinct ordered histories, set
$\ell_*=1+\max\{j:H_j\ne\widetilde H_j\}$. The inequality is strict
for $j<\ell_*$ and equality holds for $j\ge\ell_*$. This incoming
one-position order does not independently canonicalize the histories.
For any coordinatewise downward-closed set $\mathcal A$,

```math
\exists H\in\mathcal H:\ (x_j(H))_{j=0}^N\in\mathcal A
\iff\exists H\in\operatorname{Max}_{\preceq_{\mathrm{in}}}\mathcal H:
(x_j(H))_{j=0}^N\in\mathcal A.
\tag{SP14D3.20}
```

An entrance equality $x_0(H)=y_*$ is not downward closed. No small
frontier or efficient frontier construction is asserted.

For two histories, not necessarily ordered,

```math
x_j(H)=x_k(\widetilde H),\quad j<k
\Longrightarrow T^{k-j}(x_*)=x_*.
\tag{SP14D3.21}
```

If every zero completion of a declared coprime row would place this same
absolute $x_*$ on a cycle of least period $n>N$, such a shorter return
rejects all those completions. More generally, a supplied certificate
$\mathcal A_n\subseteq\mathbb Z_{>0}$ with
$T^q(x)\notin\operatorname{Per}_n$ for every $x\in\mathcal A_n$, $q\ge0$,
gives

```math
\exists H\in\mathcal H,\ j:\ x_j(H)\in\mathcal A_n
\Longrightarrow x_*\notin\operatorname{Per}_n,
\tag{SP14D3.22}
```

where $\operatorname{Per}_n$ is the set of least-period-$n$ positive
states. One actual ancestor suffices. A cycle-minimum lower bound alone
is not a certificate for its transient basin.

## 8. Fixed-Carry Bound Summary

**Imported proved: TRA-S74, S86–S88.** This separate word-arithmetic
domain has $k\ge2$, surplus $s\in\mathbb Z_{\ge0}$, baseline
$H_k^-=(101)^k1001100$, and the complete fixed-room carry-55 class

```math
\begin{gathered}
\mathscr H_{k,s}=\{P\in\{0,1\}^{3k+10}:|P|_1=2k+3,\
p_i(P)\ge p_i(H_k^-),\
\rho(P)\equiv189\,9^k-7180\,8^k\pmod{3^{2k+3+s}}\},\\
\operatorname{Gap}(P)=
\frac{\rho(P)-189\,9^k+7180\,8^k}{3^{2k+3}},\qquad
\operatorname{HeadMag}(P)=\operatorname{Gap}(P)+7,\\
1\le\operatorname{Gap}(P)\le547,\qquad
|\mathscr H_{k,s}|\le\lfloor547/3^s\rfloor,\qquad
s\ge6\Longrightarrow\mathscr H_{k,s}=\varnothing.
\end{gathered}
\tag{SP14D3.23}
```

The first $3k+2$ bits are the actual negative-integer itinerary starting
at $-\operatorname{HeadMag}(P)$; the next bit is the first incorrect
parity branch. Capture in $\{-5,-7,-10\}$ by that prefix's endpoint
implies starting magnitude at most $448$ and first entry by time $322$;
avoidance implies $k\le107$. Thus for $k\ge108$ the complete class has
an exact rank-one renewal, not only containment in templates:

```math
\begin{gathered}
P_0\longmapsto(P_0)_{[0,324)}(101)^{k-108}1001101111:
\mathscr H_{108,s}\overset{\sim}{\longrightarrow}\mathscr H_{k,s},\\
\operatorname{Gap}(P)=\operatorname{Gap}(P_0),\qquad
\operatorname{Need}_P(x)=\operatorname{Need}_{P_0}(x)
\quad(\lambda_3\le x<2),\\
\operatorname{Need}_P(x):=\max(0,\max_i(p_i(P)-xi)).
\end{gathered}
\tag{SP14D3.24}
```

The seed class is exactly the length-334, weight-219 words satisfying the
same incoming bounds with
$\rho(P_0)=(c+7)3^{219}-7180\,8^{108}$,
$1\le c\le441$, $3^s\mid c$; each numerator has at most one decoder.
This asserts a finite reduction, not the number of successful seeds.
No positive realization, canonical affordability, full-$D$ neutrality or
coverage of all repair classes follows from this fixed-carry theorem.
