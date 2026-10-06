# Deterministic-zero restrictions and source-shift limits

Date: 2026-09-29. Status: canonical theoretical results; CR06 and scoped CR07 integration.
This file follows the [results standard](../../../../results-file-standard.md).
It retains checked CR06 packages with explicit scope corrections and full
derivations, rather than a compact export. The
[integration receipt](../../../coordination/rounds/cr06/2026-09-28-cr06-VINT6-01-int.md)
records source versions, review dispositions and corrections.

## Common Result Context

Unless overridden, let $0<z<u$, $\gcd(u,z)=1$, $n=u+z$ and
$D=2^n-3^u>1$, with integral parameters. Logs without a base are natural.
The following are local abbreviations:
```math
\Lambda=\Lambda_{n,u}=2^n/3^u,\quad \delta=1-\Lambda^{-1},\quad
m_t=\lfloor nt/u\rfloor,\quad
a_t=\lfloor(t+1)z/u\rfloor-\lfloor tz/u\rfloor.
\tag{CBR-Z.1}
```
A legal bridge has integral $L_t\ge0$, $L_0=L_u=0$ and
$L_{t+1}\le L_t+a_t$. Extend heights and gaps periodically and put
```math
M=\operatorname{ht}(L),\quad g_t=a_t+L_t-L_{t+1},\quad
s=r_{\mathrm{def}}(L)=\#\{t:g_t>0\},\quad \sum_tg_t=z.
\tag{CBR-Z.2}
```
A deterministic zero has positive odd integer states $x_t$, root $x=x_0$,
and $2^{g_t+1}x_{t+1}=3x_t+1$. Take least period $u$, so these states
are distinct. No extension to noncoprime rows is implicit. Define
```math
\omega_t=3^{u-1-t}2^{m_t},\quad
m_{\mathrm{mech}}=\frac{\sum_t\omega_t}{D},\quad
\mathcal C=\frac{\sum_t\omega_t(1-2^{-L_t})}{3^u}
=(\Lambda-1)(m_{\mathrm{mech}}-x).
\tag{CBR-Z.3}
```
The last equality uses integer admissibility; the sum defines $\mathcal C$
for any legal bridge. This weighted deficit is not ordinary coarea
$\sum_tL_t$. Write $r_t=[tz]_u$, let $\pi$ invert that permutation,
$L_r^{\mathrm K}=L_{\pi(r)}$, and
```math
\mathcal V_L=\sum_{r=0}^{u-1}2^{M-L_r^{\mathrm K}}X^{u-1-r},\quad
R_p=[(X^p-1)\mathcal V_L]_{X^u=2},\quad
s_p=\#\operatorname{supp}R_p,\quad H_p=\|R_p\|_\infty
\quad(1\le p<u).
\tag{CBR-Z.4}
```
Here $p$ is a local shift index, not a prime.

### Imported foundations

[CBR-R4](central-bridge-results.md#cbr-r4--positive-representative-and-full-support-repayment)
and [RBN-R7](../../reciprocal-band-norm/results/reciprocal-band-norm-results.md#8-rbn-r7--exact-integral-repayment-quotient-and-content-test)
give unique integral repayment polynomials $B_Q$ satisfying
$(2X^z-3)B_Q=Q$ modulo $X^u-2$ for these admissible sources.
At exponent $u-1-r_t$, $B_{\mathcal V_L}$ has coefficient
$2^{M-L_t}x_t$. The Green inverse in RBN-R7/R8 gives, without a
unit-coefficient assumption,
```math
\|B_Q\|_\infty<\frac2{3\delta}\|Q\|_1.
\tag{CBR-Z.5}
```
Its positive inverse numerator has coefficients below $2^n/3$, and a
monomial product wraps at most once under $X^u=2$, proving this estimate.

[CBR-R8.3](central-bridge-results.md#cbr-r8--unit-free-row-uniform-boundary-complexity)
uses the **linear** Knight plateau count
$K=\operatorname{plat}_{\mathrm K}(L)
=1+\#\{1\le r<u:L_r^{\mathrm K}\ne L_{r-1}^{\mathrm K}\}$:
```math
(u/K-1)\log3<G(u)+M\log2+\log(4(K+1)/3),\quad
G(u)=C_G\max\{\log(cu)+3.1,1000\},
\tag{CBR-Z.6}
```
where $c=1+2/\log3$, $C_G=7200(3.409+1.705)\log3$.
RBN-R9.3 also gives $\delta\ge e^{-G(u)}/2$.
These are imported proved repository theorems, not new literature claims.

### Elementary envelope and ascent bounds

```math
\omega_t>3^{u-1}/2,\quad
0<x_t<2^{L_t+1}\Lambda x,\quad
\mathcal C>\frac{M-1+2^{-M}}6\quad(M>0).
\tag{CBR-Z.7}
```
For the weight floor,
$\omega_t/3^{u-1}=\Lambda^{t/u}2^{-r_t/u}>1/2$.
Put $v_t=2^{-L_t}x_t$, $y_t=2^{m_t}v_t/3^t$.
The recurrence gives $y_{t+1}=y_t+2^{m_t-L_t}/3^{t+1}>y_t$,
$y_0=x$, $y_u=\Lambda x$. Thus $v_t<2\Lambda x$.
To reach height $M$, a bridge first hits each level $1,\ldots,M$ at
a distinct phase, since upward jumps are at most one. Retaining these
phases gives $6\mathcal C>\sum_{h=1}^M(1-2^{-h})=M-1+2^{-M}$.
Consequently $M<6\mathcal C+1$, also valid when $M=0$.

## CBR-R20 — Bounded genealogy and root-feedback bands

**Status: Proved.** **Bound Result.** Fix integers $h\ge0$, $1\le k<u$.
Set
```math
N_h=\#\{t:L_t\le h\},\quad
W_{k,h}=\sum_{E=\max\{k,\lfloor kn/u\rfloor-h\}}^{\lceil kn/u\rceil+h}
\binom{E-1}{k-1},\quad
c_{h,k}(x)=\left\lceil\frac{2^h\Lambda x}{3^k}\right\rceil.
\tag{CBR-R20.1}
```
Then
```math
(2N_h-u)_+\le W_{k,h}c_{h,k}(x).
\tag{CBR-R20.2}
```
If $W_{k,h}c_{h,k}(x)<u$, then
```math
m_{\mathrm{mech}}-x>
\frac{1-2^{-(h+1)}}{12(\Lambda-1)}
\bigl(u-W_{k,h}c_{h,k}(x)\bigr).
\tag{CBR-R20.3}
```
For an integer $b\ge1$ with $W_{k,h}b<u$, put
```math
\ell_{h,k,b}=\frac{b3^k}{2^h\Lambda},\quad
v_{h,k,b}=m_{\mathrm{mech}}-
\frac{(1-2^{-(h+1)})(u-W_{k,h}b)}{12(\Lambda-1)}.
\tag{CBR-R20.4}
```
Every root satisfies $x<v_{h,k,b}$ or $x>\ell_{h,k,b}$.
Thus $[v_{h,k,b},\ell_{h,k,b}]$ is forbidden when its endpoints are ordered.

**Proof.** For a preceding valuation word $e_i=g_i+1$ put
$E_j=\sum_{i=0}^{j-1}e_{t-k+i}$. Iteration gives
```math
2^{E_k}x_t=3^kx_{t-k}+\sum_{j=0}^{k-1}3^{k-1-j}2^{E_j}.
\tag{CBR-R20.5}
```
One exact word fixes one residue class modulo $3^k$. On $L_t\le h$,
the state bound is $2^{h+1}\Lambda x$; distinct odd states in one class
have spacing at least $2\cdot3^k$, so at most $c_{h,k}(x)$ occur.
At least $(2N_h-u)_+$ endpoints have both $L_{t-k},L_t\le h$.
For them $\sum e_i=m_t-m_{t-k}+L_{t-k}-L_t$ lies in the range of
(CBR-R20.1). Positive composition counting gives $W_{k,h}$ possible
words, proving (CBR-R20.2). Hence at least
$(u-W_{k,h}c_{h,k}(x))/2$ phases exceed $h$. Each contributes more than
$3^{u-1}(1-2^{-(h+1)})/2$ to the deficit. Divide by $D$.
Finally $x\le\ell_{h,k,b}$ makes the ceiling at most $b$ and forces
$x<v_{h,k,b}$.

**Dense-support refinement.** The same population and deficit bounds hold
with $W_{k,h}c_{h,k}(x)$ replaced by
```math
k(z-s)+2^kc_{h,k}(x).
\tag{CBR-R20.6}
```
There are at most $z-s$ sites with $g_t\ge2$. At most $k(z-s)$
preceding words meet them; all remaining words belong to $\{1,2\}^k$.
For forbidden bands replace $u-W_{k,h}b$ by
$u-k(z-s)-2^kb>0$, leaving $\ell_{h,k,b}$ unchanged.

**Scope.** These are alternative bounds on one population and one root.
Do not add their deficit demands; coverage of all roots is not proved.

**Provenance.** RAVN4/05 C14–C19, reviewed in ORCA4/06;
OTTR4/04 Q5/Q6, independently checked at integration.

## CBR-R21 — All-source-shift repayment nonvanishing

**Status: Proved.** For every $1\le p<u$,
```math
B_{R_p}=[(X^p-1)B_{\mathcal V_L}]_{X^u=2},\quad
\#\operatorname{supp}B_{R_p}=u.
\tag{CBR-R21.1}
```
**Bound Result.** Put $U_p=2s_pH_p/(3\delta)$,
$T_p=\lceil\log_3U_p\rceil$. Every repayment-order zero run in
$R_p$ has length at most $T_p-1$, and
```math
s_pT_p\ge u,\quad s_p\ge\left\lceil u/A_{\mathcal C}(u)\right\rceil,\quad
A_{\mathcal C}(u)=
\left\lceil\frac{G(u)+\log(4u/3)+(6\mathcal C+2)\log2}{\log3}\right\rceil.
\tag{CBR-R21.2}
```
For $q_p=[z^{-1}p]_u$, $b_t^{(p)}=\lfloor(r_t+p)/u\rfloor$,
$\eta_t^{(p)}=b_t^{(p)}+L_t-L_{t+q_p}$, one has
```math
s_p=\#\{t:\eta_t^{(p)}\ne0\},\quad
\text{every contiguous block with }\eta_t^{(p)}=0
\text{ has length at most }A_{\mathcal C}(u)-1.
\tag{CBR-R21.3}
```

**Proof.** Uniqueness gives the repayment identity.
Writing $B_{\mathcal V_L}=\sum_jb_jX^j$, its transformed coefficients are
$b_{j-p}-b_j$ for $j\ge p$, or $2b_{u-p+j}-b_j$ for $j<p$.
A zero equates the odd parts of two distinct scaled orbit states,
contradicting least period.
The RBN recurrence
$3\beta_{t+1}=2^{1+a_t}\beta_t-q_{r_{t+1}}$
forces $3^\ell\mid\beta_t\ne0$ across $\ell$ zero source coefficients.
Hence $3^\ell\le|\beta_t|<U_p$ by (CBR-Z.5).
Partition the cyclic word into nonzero sites and preceding zero runs to
get $u\le s_pT_p$.
Coefficient subtraction gives $H_p<2^{M+1}$; combine $s_p\le u$,
$\delta\ge e^{-G(u)}/2$, $M<6\mathcal C+1$ to obtain
$T_p\le A_{\mathcal C}(u)$.

At exponent $u-1-r_t$ the residual coefficient is
$2^{M-L_{t+q_p}+b_t^{(p)}}-2^{M-L_t}$, zero exactly when $\eta_t^{(p)}=0$.
Consecutive repayment exponents increase by $z$, so reverse ranks decrease
by $z$ and temporal phases decrease by one. This proves the block crosswalk.

**Scope.** No unit condition on nonzero residuals is required. This
eliminates supercritical zero runs for deterministic source shifts,
not arbitrary annihilators or rough legal bridges.

**Provenance.** WOLF4/03 T31/T32; IBEX4/03 A1/A2/I14 and IBEX4/02 I8.
FOX-F37–F39 corroborate the same mechanism.

## CBR-R22 — Physical rise mass cancels repayment amplitude

**Status: Proved.** Put $d_t=2^{M-L_t}$ and
$S_\uparrow=\sum_{a_t=1}2^{-L_{t+1}}$. Then
```math
[X^{u-1-r_t}]R_z=d_t(2^{g_t}-1)\ge0,\quad
[X^{u-1-r_t}]B_{R_z}=d_t(x_t+1)/2,\quad
\|R_z\|_1=2^MS_\uparrow.
\tag{CBR-R22.1}
```
**Bound Result.**
```math
x+1<\frac4{3\delta}S_\uparrow
\le\frac4{3\delta}(z-M+1-2^{-M}).
\tag{CBR-R22.2}
```
An independently licensed floor $x\ge F$ implies
```math
M-1+2^{-M}<z-\frac{3\delta}{4}(F+1).
\tag{CBR-R22.3}
```
For $m_s=\lceil z/s\rceil-1$,
```math
x<X_{\mathrm{rise}}(s):=
\frac4{3\delta}(z-m_s+1-2^{-m_s})-1.
\tag{CBR-R22.4}
```

**Proof.** Multiplication by $X^z$ contributes $2^{a_t}$ times
the successor coefficient. Use
$2^{a_t}d_{t+1}=2^{g_t}d_t$ and
$2^{g_t}x_{t+1}-x_t=(x_t+1)/2$.
Summing telescopes to $\sum_{a_t=1}d_{t+1}$.
At the root repayment equals $2^{M-1}(x+1)$, and (CBR-Z.5) cancels $2^M$.
Each first hit of height $h=1,\ldots,M$ occurs on a distinct rise edge,
subtracting $1-2^{-h}$ from $z-S_\uparrow$.
Finally $g_t\le M+1$ gives $z\le s(M+1)$, and
$M-1+2^{-M}$ increases for integral $M\ge0$.

**Provenance.** HAWK4/04 H37/H38/H40/H41, reviewed in ORCA4/09.
ORCA-O35/later O40, WOLF-T36 and COBR-C28 share the exact identities;
they are not separate novelty claims.

## CBR-R23 — Corrected universal deficit threshold

**Status: Proved with the linear-plateau correction below.**
**Bound Result.** Every nonzero legal bridge obeys
```math
N_+:=\#\{t:L_t>0\}<12\mathcal C,\quad
K\le2N_++1<24\mathcal C+1.
\tag{CBR-R23.1}
```
Define for $C\ge0$
```math
\widetilde\Phi_u(C)=
\left(\frac{u}{24C+1}-1\right)\log3-G(u)
-(6C+1)\log2-\log\!\left(\frac{4(24C+2)}3\right).
\tag{CBR-R23.2}
```
Set $\widetilde R_*(u)=0$ if $\widetilde\Phi_u(0)\le0$;
otherwise use its unique positive zero. Every deterministic zero satisfies
```math
\mathcal C>\max\{1/12,\widetilde R_*(u)\},\quad
x<m_{\mathrm{mech}}-
\frac{\max\{1/12,\widetilde R_*(u)\}}{\Lambda-1}.
\tag{CBR-R23.3}
```
Moreover,
```math
\frac{\widetilde R_*(u)}{\sqrt u}\longrightarrow
\frac{\sqrt{\log_2 3}}{12},\qquad
\liminf_{u\to\infty}\frac{\mathcal C(L)}{\sqrt u}
\ge\frac{\sqrt{\log_2 3}}{12}.
\tag{CBR-R23.4}
```
The liminf is along any sequence of zeros in the common context.

**Proof.** A positive phase contributes more than $3^{u-1}/4$ to the
deficit, proving $N_+<12\mathcal C$. Each internal Knight height change
touches a positive phase; each positive phase touches at most two internal
edges. Hence $K-1\le2N_+$.

A zero here is nonmechanical: for $L=0$, $\mathcal V_L=\sum_{j=0}^{u-1}X^j$
is a unit modulo $X^u-2$, with inverse $X-1$. Integral divisibility by
$2X^z-3$ would make multiplication by that element surjective, contradicting
its determinant of absolute value $D>1$ (RBN-R7).
Thus $N_+\ge1$ and $\mathcal C>1/12$.

In (CBR-Z.6), the left side decreases in $K$, the right side increases
in $K,M$. Substitute $K<24\mathcal C+1$, $M<6\mathcal C+1$ to obtain
$\widetilde\Phi_u(\mathcal C)<0$.
Its derivative
$-24u\log3/(24C+1)^2-6\log2-24/(24C+2)$ is negative and its limit at
infinity is negative infinity. This proves both threshold branches.
For fixed $y>0$,
$\widetilde\Phi_u(y\sqrt u)/\sqrt u\to(\log3)/(24y)-6y\log2$.
Bracketing the zero about $y=\sqrt{\log_2 3}/12$ proves the limit.

**Correction and scope.** BEAR-B40 counted cyclic plateaux, whereas
CBR-R2/R8 use linear plateaux. The legal row $(u,z)=(5,3)$ with temporal
heights $(0,0,1,0,0)$ has Knight heights $(0,1,0,0,0)$, $N_+=1$, $K=3$.
Thus its general lemma $K\le2N_+$ is false. The original finite B41/B45
cutoff is not imported. ORCA4/10 missed this distinction.
The corrected threshold may be zero on small rows; its asymptotic
constant is unchanged. This is a corrected corollary of CBR-R8, not a
new square-root exponent or a new mechanical exclusion.

**Provenance.** BEAR4/07 B40–B45, with integration correction in VINT6/01.

## CBR-R24 — Continued-fraction discrepancy interface

**Status: Proved.** Additionally assume $n/u=p_k/q_k$ is a
continued-fraction convergent of $\log_2 3$, $q_k=u$.
This is an explicit branch hypothesis, not a conclusion for every zero.
Write its digits $a_j^{\rm cf}$. For $j<k$ with
$1\le d_j=|nq_j-up_j|<u$, define
```math
z_j=p_j-q_j,\quad \varepsilon_j=\operatorname{sgn}(nq_j-up_j),\quad
\Gamma_j(t)=\sum_{i=t}^{t+q_j-1}g_i-z_j.
\tag{CBR-R24.1}
```
Then
```math
[z^{-1}d_j]_u\equiv\varepsilon_jq_j\pmod u,\quad
s_{d_j}=\#\{t:\Gamma_j(t)\ne0\},\quad
\sum_t\Gamma_j(t)=\varepsilon_jd_j.
\tag{CBR-R24.2}
```
**Bound Result.** For $P_j^\pm=\sum_t(\pm\Gamma_j(t))_+$,
```math
\min(P_j^+,P_j^-)\ge
\frac12\left(\left\lceil u/A_{\mathcal C}(u)\right\rceil-d_j\right)_+.
\tag{CBR-R24.3}
```
At indices where both predecessor convergents are defined,
```math
\Gamma_j(t)=
\sum_{\ell=0}^{a_j^{\rm cf}-1}\Gamma_{j-1}(t+\ell q_{j-1})
+\Gamma_{j-2}(t+a_j^{\rm cf}q_{j-1}).
\tag{CBR-R24.4}
```
At $j=k$, $\Gamma_k=0$.

**Proof.** The identity $zq_j-uz_j=\varepsilon_jd_j$ gives the congruence.
For positive sign, mechanical mass in a $q_j$-window is
$z_j+\lfloor(r_t+d_j)/u\rfloor$; telescoping heights gives
$\Gamma_j(t)=\eta_t^{(d_j)}$.
For negative sign, the complementary $(u-q_j)$-window starting at
$t+q_j$ has adjusted defect $-\Gamma_j(t)$.
Counting windows gives the signed sum. The absolute discrepancy mass is
at least the support, bounded below by CBR-R21; combine with
$|P_j^+-P_j^-|=d_j$. Partitioning the window according to
$q_j=a_j^{\rm cf}q_{j-1}+q_{j-2}$ and the same recurrence for $z_j$
proves (CBR-R24.4).

**Euclidean shift selection.** Put $v=q_{k-1}$.
Consecutive-convergent determinants give $z^{-1}\equiv\pm v\pmod u$.
Let $P_0=1$, $P_1=a_k^{\rm cf}$,
$P_i=a_{k-i+1}^{\rm cf}P_{i-1}+P_{i-2}$.
At defined indices with $1\le P_i<u$,
```math
P_iv\equiv(-1)^iq_{k-i-1}\pmod u,\quad
\operatorname{dist}_{\rm circ}([z^{-1}P_i]_u,0)
=\min\{q_{k-i-1},u-q_{k-i-1}\}.
\tag{CBR-R24.5}
```
Induct using the denominator recurrence. For $i\ge1$,
$q_{k-i-1}<u/2$, so the distance equals $q_{k-i-1}$.
For $i=0$ the minimum is essential: $v$ can exceed $u/2$.
This corrects TIGR-C8.5 without changing its modular identity.

If $\min(v,u-v)\ge cu$, $0<c<1/2$, then $a_k^{\rm cf}<1/c$:
for $a_k^{\rm cf}\ge2$, $v$ is the smaller length and
$u=a_k^{\rm cf}v+q_{k-2}>a_k^{\rm cf}v$; the digit-one case is automatic.
Thus $p=a_k^{\rm cf}$ probes $q_{k-2}$ with bounded degree when these
are defined and $1\le p<u$.

**Scope.** Opposing discrepancy signs are forced only when the support
bound exceeds $d_j$. Adjacent fields are dependent; their costs cannot
be added. No obstruction to the cancelling packets is proved.
The original digit-one second-shift extensions are not needed for this import.

**Provenance.** TIGR4/05 C8–C13, independently checked at integration,
including the negative orientation and the initial-scale correction.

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

**Provenance.** COBR-C29/C36/C40, WOLF-T41 (ORCA4/11–12 reviews);
ORCA-O46 for the height cap. WOLF-T42 is the same composition.

## CBR-R26 — Same-root intersection and feedback

**Status: Proved conditional.** Assume explicitly licensed bounds
$0<F\le x<X_s$ on support class $s$, and a selected set of CBR-R20 forbidden
bands. Let $\mathscr R_s$ be $[F,X_s)$ minus their union.
Every zero has $x\in\mathscr R_s$; an empty set excludes the stratum.
For one band $[v,\ell]$, $X_s\le\ell$ and $v\le F$ suffice.

**Bound Result.** With $K_s=\lceil(u-s)/s\rceil$,
```math
3^{K_s}-1<
4\Lambda x\,2^{6(\Lambda-1)(m_{\mathrm{mech}}-x)}.
\tag{CBR-R26.1}
```
Thus the stratum is excluded if
```math
\sup_{x\in\mathscr R_s}
4\Lambda x\,2^{6(\Lambda-1)(m_{\mathrm{mech}}-x)}
\le3^{K_s}-1.
\tag{CBR-R26.2}
```
An empty domain rejects before taking a supremum.

**Proof.** Some zero-gap run has length $\ell\ge K_s$.
Along it $2^\ell(x_t+1)=3^\ell(x_{t-\ell}+1)$, so $x_t+1\ge3^\ell$.
The state envelope and $M<6\mathcal C+1$ yield
$3^{K_s}-1\le x_t<2^{M+1}\Lambda x<4\Lambda x2^{6\mathcal C}$.
Intersect the root domain.
For $a=6(\Lambda-1)\log2$, the expression is a positive constant
times $xe^{-ax}$. On $[A,B]\subset(0,\infty)$ its maximum is at
$\min\{B,\max\{A,1/a\}\}$, giving an exact evaluation on a finite union
of closed intervals. Closing strict endpoints weakens a rejection test safely.

**Licensed inputs.**

| Input | Use on the same zero |
|---|---|
| CBR-R20 general/binary genealogy | Remove forbidden closed bands. |
| CBR-R22 | Minimize root/height ceilings. |
| CBR-R23 | Use the corrected deficit cutoff only. |
| Other proved demands $\mathcal C>D_i$ | Take $\max_iD_i$, not a sum without disjoint charging. |
| CBR-R28 actual-root floor | Retain its candidate/branch quantifier and the same witness. |
| A separately proved floor $F$ | Retain its exact domain; no numerical basin is assumed here. |
| CBR-R25 | Evaluate capacity in a window for the same root and height. |

For example, a proved height cap $M\le\widehat M_s(x)$ licenses
$B=2^{\widehat M_s(x)+1}\Lambda x$ in CBR-R25.
Rejection needs every possible root/histogram to fail an applicable
condition. Separately passing projections do not supply a common survivor.

**Scope.** This consolidates scissors, not their uniform success.

**Provenance.** OTTR-Q7, HAWK-H41, RAVN-C30/C31 and the first ORCA-O41,
titled “valuation-one run / root-deficit feedback.” The second O41 is
a different claim.

## CBR-R27 — Legal all-shift resistance at fixed height histogram

**Status: Proved for legal bridges; integer admissibility is not assumed.**
**Bound Result.** Put $\alpha=\log_2(3/2)$.
For every sufficiently large row in the common row domain, there exists
a height-one legal bridge with exactly $\lfloor(z-1)/2\rfloor$ positive
heights such that simultaneously for every $1\le p<u$,
```math
s_p\ge\alpha u/16,\qquad \ell_p<48\log_2u,
\tag{CBR-R27.1}
```
where $\ell_p$ is the longest residual zero run in repayment order,
equivalently the longest adjusted temporal chord-equality block.
Within the following construction, conditioned on that histogram,
the fraction of successful bridges tends to one uniformly over the rows.

**Proof.** Choose independent fair height bits on Knight ranks
$S=\{1,\ldots,z-1\}$ and zero elsewhere.
A temporal transition into $S$ has $a_t=1$; if $a_t=0$ its target
rank is at least $z$ and its height is zero. Every choice is legal and
$L_0=0$. Also $z>\alpha u>u/2$.

For a shift $p$, retain directed edges $r\mapsto[r+p]_u$ with source
in $S$. A vertex-disjoint matching retains at least $|S|/3$ edges:
a chosen directed edge conflicts with at most three such edges including
itself (a two-cycle has only two).
For large $u$ this is at least $\alpha u/4$.
Each matched edge has a random endpoint; its residual is nonzero with
probability at least $1/2$, independently across the matching.
The binomial Chernoff bound
$\Pr\{\operatorname{Bin}(m,1/2)<m/4\}\le e^{-m/16}$
bounds the probability $s_p<\alpha u/16$ by $e^{-\alpha u/64}$.

No three consecutive temporal ranks lie outside $S$:
$r\ge z$ maps into $S$, and $0\mapsto z\mapsto2z-u\in S$.
A block of $\ell\ge12$ distinct consecutive phases contains
at least $\lfloor\ell/3\rfloor$ random-source equations.
The matching retains at least $\ell/12$ independent equations.
Nonwrapped zero equations equate heights; wrapped ones require target
height to equal source height plus one. Each has probability at most
$1/2$, so a prescribed all-zero block has probability at most $2^{-\ell/12}$.

Take $\ell=\lceil48\log_2u\rceil\le u$ for large $u$.
Union over fewer than $u$ shifts and $u$ starts gives failure probability
at most $u^{-2}$. Including support failures gives
$u e^{-\alpha u/64}+u^{-2}=o(1/u)$.
The central binomial layer of weight $\lfloor(z-1)/2\rfloor$ has
probability at least $1/z\ge1/u$. Conditioning still makes failure
probability tend to zero. Absence of a run of length
$\lceil48\log_2u\rceil$ implies the stated strict bound.

**Scope.** Legality, row selection and the fixed **height** histogram
cannot force a sparse source shift or a long adjusted chord block.
These bridges need not satisfy full-$D$ divisibility, integer genealogy,
or the root/capacity intersections. Their histogram is not WOLF-T47's
physical-gap histogram.

**Provenance.** LYNX4/04 L4-T2/T4, independently checked at integration.
FOX-F40 is related intrinsic-support evidence, not a duplicate promotion.

## CBR-R28 — Source-shift mismatch and actual-root connector

**Status: Proved.** Retain the common least-period deterministic-zero context
and fix $1\le p<u$. In repayment order put
$q_t=[X^{[tz]_u}]R_p$, $\beta_t=[X^{[tz]_u}]B_{R_p}$.
CBR-R21 gives $\beta_t\ne0$ at every phase.
List the nonzero source positions as cyclically lifted
$\sigma_1,\ldots,\sigma_{s_p}$, and define
```math
\ell_j=\sigma_j-\sigma_{j-1}-1,\quad
r_j=v_3(\beta_{\sigma_j}),\quad
d_j=r_{j-1}-\ell_j=v_3(\beta_{\sigma_j-1}),\quad
m_j=v_3(q_{\sigma_j}).
\tag{CBR-R28.1}
```
Valuations of signed nonzero integers mean valuations of their absolute values.
At a nonzero source site the recurrence
$3\beta_{\sigma_j}=2^{1+a_{\sigma_j-1}}\beta_{\sigma_j-1}-q_{\sigma_j}$
defines the nonnegative cancellation depth
$\kappa_j=r_j+1-\min(d_j,m_j)$.
Put
```math
E_p=\sum_j(d_j-m_j)_+,\qquad
K_p=\left\lceil\frac{u+E_p}{s_p}\right\rceil.
\tag{CBR-R28.2}
```
Then the exact mismatch balance and its concentration consequence are
```math
\sum_j\kappa_j=u+E_p,\qquad
\max_jv_3(\beta_{\sigma_j})\ge K_p-1.
\tag{CBR-R28.3}
```

**Bound Result.** Define
$M_\theta(x)=\min\{m_{\mathrm{mech}},\Lambda x\}$.
For $U_p=2s_pH_p/(3\delta)$ and $T_p=\lceil\log_3U_p\rceil$ as in
CBR-R21, one has simultaneously
```math
K_p\le T_p,\qquad u+E_p\le s_pT_p,\qquad
M_\theta(x)>\frac{3^{K_p-2}}{2^{M+1}},\qquad
x>\frac{3^{K_p-2}}{\Lambda2^{M+1}}.
\tag{CBR-R28.4}
```
Also, for $x_*=\min_tx_t$,
```math
x_*>\frac{x}{\Lambda}>
\frac{3^{K_p-2}}{\Lambda^22^{M+1}}.
\tag{CBR-R28.5}
```

**Proof.** Across the preceding zero-source run, the recurrence decreases
ternary valuation by exactly one per step; hence $d_j=r_{j-1}-\ell_j$
and $d_j\ge0$. The valuation-of-a-difference inequality gives
$\kappa_j\ge0$ and
$\kappa_j=r_j-r_{j-1}+\ell_j+1+(d_j-m_j)_+$.
Summing uses $\sum_j(\ell_j+1)=u$, proving the balance.
Some $\kappa_j\ge K_p$, so $r_j+1\ge K_p$.
Thus $3^{K_p-1}\le|\beta_{\sigma_j}|<U_p$ by (CBR-Z.5);
integrality of $K_p$ gives $K_p\le\lceil\log_3U_p\rceil$.

For completeness, the same-source mechanical envelope
$v_t=2^{-L_t}x_t<2M_\theta(x)$ follows as in
[RR-R49.1](../../../descent-completion/relative-response/results/RR-integer-island-results.md#rr-r491--two-ended-integrality-and-the-same-source-state-bound).
Its root part was proved in (CBR-Z.7). For the other part, the positive cyclic
Green inverse sends $2^{-L_t}\le1$ to at most the mechanical response.
The mechanical exponents in the cycle rerooted at $t$ are
$m_{t+j}-m_t\in\{m_j,m_j+1\}$; the $j=0$ exponent is zero.
Termwise comparison of the positive numerator with twice the root
mechanical numerator therefore gives a strict bound $2m_{\mathrm{mech}}$.

Each coefficient $b_j$ of $B_{\mathcal V_L}$ equals $2^Mv_t$, so
$0<b_j<2^{M+1}M_\theta(x)$.
Every transformed repayment coefficient is $b_a-b_b$ or $2b_a-b_b$,
giving the conservative bound
$0<|\beta_t|<3\cdot2^{M+1}M_\theta(x)$.
Combine with $3^{K_p-1}\le|\beta_{\sigma_j}|$ to prove (CBR-R28.4).
The factor three is sufficient, not optimal.

Finally the positive prefix expansion in the proof of (CBR-Z.7) yields
$v_t\ge(3^t/2^{m_t})x>x/\Lambda$ for $0\le t<u$;
at $t=0$ the second inequality follows from $\Lambda>1$.
Since $x_t\ge v_t$, (CBR-R28.5) follows.

### Row-arithmetic corollaries and their dominance boundary

**Status: Proved.** **Bound Result.** Set
```math
\mathfrak a_{n,u}=
\begin{cases}
2,&n/u\text{ is not a convergent of }\lambda_3,\\
a_++2,&n/u\text{ is a convergent, with next digit }a_+,
\end{cases}
\quad
\mathcal A_{n,u}(M)=
2+\log_3\!\left(
\frac{\Lambda^22^{M+1}\mathfrak a_{n,u}u^2}{3\log2}
\right).
\tag{CBR-R28.6}
```
Then
```math
x_*<\frac{\mathfrak a_{n,u}u^2}{3\log2},\quad
x<X_{\mathrm{row}}:=\frac{\Lambda\mathfrak a_{n,u}u^2}{3\log2},\quad
K_p<\mathcal A_{n,u}(M),\quad
s_p>\frac{u+E_p}{\mathcal A_{n,u}(M)}.
\tag{CBR-R28.7}
```
On a convergent row this includes
```math
a_++2>
\frac{3\log2}{u^2}\frac{3^{K_p-2}}{\Lambda^22^{M+1}}.
\tag{CBR-R28.8}
```

**Proof.** The cycle product gives
$0<n/u-\lambda_3
=\sum_t\log(1+1/(3x_t))/(u\log2)<1/(3x_*\log2)$.
Use the classical continued-fraction facts imported with TIGR-C1/C2:
a reduced nonconvergent has error at least $1/(2u^2)$
(Legendre's criterion), while a convergent with next digit $a_+$
has error greater than $1/((a_++2)u^2)$.
The latter also follows from the exact convergent-tail formula
$|\lambda_3-p_k/q_k|
=1/(q_k(\alpha_{k+1}q_k+q_{k-1}))$,
where $a_+<\alpha_{k+1}<a_++1$.
This proves the state ceiling directly on both branches, without a
large-minimum assumption. Combine with (CBR-R28.5); the strict bound on
$K_p$ yields the support and next-digit corollaries.
TIGR-C1/C2 and RAVN-C20 were independently accepted in ORCA4/07.

**Discussion.** The row-arithmetic support bound is a subordinate
corollary, not a stronger replacement for the Green bound when both retain
the same $E_p$. More precisely, put $G_p=1+\log_3U_p$. Then
```math
K_p\le T_p<G_p<\mathcal A_{n,u}(M).
\tag{CBR-R28.9}
```
Indeed the above error lower bounds give
$\log\Lambda\ge\log2/(\mathfrak a_{n,u}u)$.
For $\Lambda>1$,
$\Lambda^2\delta=\Lambda(\Lambda-1)>\log\Lambda$.
Using $H_p<2^{M+1}$ and $s_p\le u$,
```math
3^{\mathcal A_{n,u}(M)-G_p}
=\frac{3\Lambda^22^M\mathfrak a_{n,u}u^2\delta}
{s_pH_p\log2}
>\frac{3u}{2s_p}\ge\frac32.
\tag{CBR-R28.10}
```
This establishes strict dominance at the common mismatch-aware scope.
It does not compare a bound retaining $E_p$ with one that has discarded it.

### Actual-root use and quantifiers

For one candidate zero, define
$X_{\mathrm{src}}(p)=3^{K_p-2}/(\Lambda2^{M+1})$.
Its root must lie in $(X_{\mathrm{src}}(p),X_{\mathrm{row}})$ and in
every licensed CBR-R20/CBR-R26 root region.
If one forbidden band $[v,\ell]$ has
$X_{\mathrm{src}}(p)\ge v$ and $\ell\ge X_{\mathrm{row}}$,
that candidate cannot be a zero.

A whole branch is rejected only when these conditions are established
uniformly for every possible zero in it. For example, branch bounds
$M\le\overline M$, $s_p\le\overline s$, $E_p\ge\underline E$
license the root floor
$3^{\lceil(u+\underline E)/\overline s\rceil-2}/
(\Lambda2^{\overline M+1})$.
The shift may depend on the candidate if its existence and bounds are
proved with that quantifier. Merely evaluating a candidate-dependent floor
does not exclude its entire row.

**Scope and prior relationship.** The exact $E_p$ identity refines the
COBR-C15/WOLF-T34 demand. The Green consequence refines CBR-R21 using that
same identity. The actual-root transfer is a useful common-root interface;
its scissors are an application of CBR-R26, not a separate mechanism.
If $E_p$ is discarded, the floor with $K_p=\lceil u/s_p\rceil$ already
follows by combining the existing longest-zero-run argument with the same
actual-state envelope. Positive mismatch strengthens the exponent only
when it raises the ceiling in $K_p$.
Neither a useful shift nor uniform exclusion is proved.

**Provenance.** RABT4/05 R8.1–R8.5; exact balance and root constants
independently checked in
[VINT6/02](../../../coordination/rounds/cr06/2026-09-28-cr06-VINT6-02-rev.md).
COBR4/03 C15 supplies the recurrence; CBR-R21 supplies nonvanishing.
The mismatch-aware Green formulation and the explicit dominance comparison
record the integration review's consolidation.

## CBR-R29 — One-sided factor uniqueness at the common state scale

**Status: Proved.** Retain the common least-period deterministic-zero context.
Write $\mathbf g=(g_t)_t$ and let $p_{\mathbf g}(k)$ count its distinct
cyclic length-$k$ factors (incoming or forward). For each integer $1\le k<u$,
```math
3^k\ge2^M m_{\mathrm{mech}}
\quad\Longrightarrow\quad p_{\mathbf g}(k)=u.
\tag{CBR-R29.1}
```

**Bound Result.** With $G(u)$ as in (CBR-Z.6), define
```math
k_*(u,M)=\left\lceil
\frac{G(u)+(M+1)\log2+\log(u/3)}{\log3}
\right\rceil.
\tag{CBR-R29.2}
```
Then $k_*\ge1$, and
```math
k_*<u\Longrightarrow p_{\mathbf g}(k_*)=u.
\tag{CBR-R29.3}
```
For any family with $u\to\infty$ and $M=O(\log u)$, one has
$k_*=O(\log u)<u$ eventually. No numerical cutoff is asserted.

**Proof.** Equal incoming gap words give equal exponent words $g_t+1$.
By (CBR-R20.5), their endpoint states agree modulo $3^k$. Distinct phases
have distinct odd states, so their difference has absolute value at least
$2\cdot3^k$. CBR-R28's same-source envelope gives
$0<x_t<2^{M+1}m_{\mathrm{mech}}$ at every phase. Thus the difference is
strictly smaller than $2^{M+1}m_{\mathrm{mech}}$, contradicting the threshold
in (CBR-R29.1). Cyclic reindexing identifies incoming and forward factors.

For $0\le t<u$, $2^{m_t}\le2^{nt/u}$ and
$\omega_t\le3^{u-1}\Lambda^{t/u}<3^{u-1}\Lambda$.
Consequently, using the imported bound after (CBR-Z.6),
```math
m_{\mathrm{mech}}<\frac{u}{3\delta}
\le\frac{2u}{3}e^{G(u)},\qquad
3^{k_*}\ge\frac{2^{M+1}u}{3}e^{G(u)}
>2^M m_{\mathrm{mech}}.
\tag{CBR-R29.4}
```
Here $u\ge2$, $M\ge0$ and the explicit positive $G$ make $k_*\ge1$.
Equation (CBR-R29.1) proves (CBR-R29.3).
The constants in (CBR-Z.6) are fixed, hence $G(u)=O(\log u)$;
the asserted eventual radius follows.

**Scope and prior relationship.** This is a corollary of CBR-R20, CBR-R28
and the imported row-separation bound, not a new residue theorem or row
exclusion. It does not require the mixed-prime O9 argument.

**Provenance.** MANT5 O18.1–O18.6, independently checked in
[CINT7/01](../../../coordination/rounds/cr07/2026-09-29-cr07-CINT7-01-int.md).

## CBR-R30 — Exclusion of the balanced reset-rich critical comb

**Status: Proved.** Fix positive constants $c_q,C_q,c_d,C_d$.
Consider legal bridges on common rows whose cyclic event word on the
mechanical-one phases is a concatenation of $q$ blocks
```math
(0,1)^{H_i}(H_i+1)1^{U_i}\quad(1\le i\le q),\qquad
U_i\in\mathbb Z_{\ge0},\quad H_i\in2\mathbb Z_{\ge1},
\tag{CBR-R30.1}
```
with $g_t=0$ on mechanical-zero phases. Put
$s=\#\{t:g_t>0\}$ as in (CBR-Z.2), and require
```math
\sum_iH_i=z-s,\qquad
\overline H:=\frac{z-s}{q},\qquad
2\le H_i\le\overline H+2,\qquad
\sum_i U_i=z-2(z-s)-q\ge0,
\tag{CBR-R30.2}
```
```math
c_q\frac{u}{\log u}\le q\le C_q\frac{u}{\log u},\qquad
c_du\le z-s\le C_du.
\tag{CBR-R30.3}
```
There exists $u_0=u_0(c_q,C_q,c_d,C_d)$ such that no such bridge with
$u\ge u_0$ is a least-period deterministic integer zero. Mountain order
and padding lengths are arbitrary. No numerical value of $u_0$ is asserted.

**Proof.** The event construction raises the height by one on each $0$,
keeps it fixed on the following $1$, and drops by $H_i$ on $H_i+1$.
Padding and mechanical-zero phases keep it fixed. Since a legal bridge has
minimum height zero, $M=\max_iH_i\le\overline H+2=O(\log u)$.
If it were an integer zero, CBR-R29 would supply an integer
$k=k_*(u,M)=O(\log u)<u$ with $p_{\mathbf g}(k)=u$.

**Short-core count.** Call a core $(0,1)^{H_i}(H_i+1)$ short if
$H_i<\overline H/2$. The balance of deviations from the mean gives
```math
\sum_i(\overline H-H_i)_+
=\sum_i(H_i-\overline H)_+\le2q,
\qquad
\#\{i:H_i<\overline H/2\}\le\frac{4q}{\overline H}
=O\!\left(\frac{u}{(\log u)^2}\right).
\tag{CBR-R30.4}
```
Every core has length at most $2\overline H+5=O(\log u)$.
Call an event start bad if its next $k$ event symbols meet a short core.
A core of length $b$ affects at most $k+b-1$ cyclic starts, so there are
$O(u/\log u)=o(u)$ bad starts. There are exactly $z$ event starts, and
$D>0$ implies $z>(\log_2 3-1)u$; hence $\Theta(u)$ starts are good.

**Good-factor count.** At a good start, each core met by a length-$k$
event factor has length at least $\overline H+1$.
All but the first and last cores met are wholly contained in the factor.
Thus it meets at most $2+k/(\overline H+1)=O(1)$ cores, uniformly under
(CBR-R30.3). Their heights each have $O(\log u)$ possible values.
Padding lengths matter only after truncation at $k$, also $O(\log u)$
choices. A start inside a core has $O(\log u)$ possible offsets; a start
inside padding is specified by its distance to the next core, truncated
at $k$. This encodes all such factors with a bounded number of
$O(\log u)$-valued entries. Allowing any prefix length at most $k$ costs
at most a further factor $k+1$. The number of good event factors of all
these lengths is therefore $(\log u)^{O(1)}$.

**Temporal lift.** Associate every good event start with its mechanical-one
temporal phase. Its length-$k$ temporal factor uses at most $k$ consecutive
event symbols, so the preceding count applies. The mechanical word has
at most $k+1$ length-$k$ factors: writing $\alpha=z/u$ and
$\theta=\{t\alpha\}$, its first $j$ cumulative increments are
$\lfloor j\alpha+\theta\rfloor$, for $1\le j\le k$.
The $k$ thresholds partition $[0,1)$ into at most $k+1$ half-open intervals
of constant word. The mechanical factor and the event labels determine
the physical gap factor by inserting zeros at mechanical-zero positions.
Hence the $\Theta(u)$ good temporal starts realize only
$(\log u)^{O(1)}=o(u)$ different length-$k$ gap words.
Two distinct starts repeat a word, contradicting CBR-R29.3.

**Scope.** This excludes precisely the event grammar and uniform critical
scaling above (the P15 family). It does not exclude all logarithmic-height
zeros or prove that arbitrary zeros have this grammar. Non-P15 and
larger-deficit/irregular bridges remain uncovered. The family's rational
realizations and its local-method-limit role are not invalidated.

**Provenance.** LYNX5 P15 construction; MANT5 O17a–O17c and O19, with
O18 replacing O9. Independent proof and source audit:
[CINT7/01](../../../coordination/rounds/cr07/2026-09-29-cr07-CINT7-01-int.md).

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

**Proof of the finite count.** Put $N_+=\#\{t:L_t>0\}$.
The imported mechanical coprimality in
[RR's foundations](../../../descent-completion/relative-response/results/relative-response-results.md#imported-foundations)
excludes $L=0$. Each positive-height phase contributes strictly more than $1/12$ to
$\mathcal C$ by (CBR-Z.3/Z.7), so $N_+<12\mathcal C$.
The mechanical $q$-window sums take values $r,r+1$, with exactly $p$
occurrences of $r+1$. Discard starts with $L_t>0$ or $L_{t+q}>0$.
The retained population has size greater than $p-24\mathcal C$.

At a retained start, the first $q$ physical gaps sum to $r+1$ and
$g_t=a_t-L_{t+1}\le1$. Stars and bars gives exactly $K_{q,r}$
nonnegative $q$-tuples of that mass with first entry at most one.
Also $g_{t+q}\in\{0,1\}$; hence at most $2K_{q,r}$ exact
$(q+1)$-gap patterns occur. The count is positive, including
$q=1,r=0$, where it equals one before the last-gap extension.

Fix one pattern and put $y=x_{t+1}$ and
$E_t=q+\sum_{i=1}^q g_{t+i}$.
Iteration gives $2^{E_t}x_{t+q+1}=3^qy+A_t$, with $A_t$ fixed
by the future $q$ exponents. Oddness of the terminal state fixes one
residue class of $y$ modulo $2^{E_t+1}$.
Every cycle state is a unit modulo three: its incoming odd-state equation
has right side $3x+1$. Thus $y$ lies in at most two CRT classes modulo
$Q=3\cdot2^{E_t+1}$. No matched-payer shell is needed.

For this fixed pattern, $E_t=q+r+1-g_t+g_{t+q}$ is fixed, and
(CBR-Z.7) gives the single uniform interval
```math
0<y<2^{2-g_t}\Lambda x,\qquad
\frac{2^{2-g_t}\Lambda x}{Q}
=\frac{\Lambda x}{3\cdot2^{q+r+g_{t+q}}}
\le\frac{\Lambda x}{3\cdot2^{q+r}}.
\tag{CBR-R31.6}
```
Here $L_{t+1}=a_t-g_t\le1-g_t$. Distinct phases give distinct states,
so a pattern occurs at most
$2\lceil\Lambda x/(3\cdot2^{q+r})\rceil$ times.
Summing the $2K_{q,r}$ bounds and using $\lceil v\rceil<v+1$
proves (CBR-R31.2).

**Proof of the row comparison and limits.** Let $x_* =\min_t x_t$.
This common domain excludes the trivial cycle, so $x_*\ge5$:
$1$ lies on the trivial cycle, and $3$ is forbidden by the three-free
property. CBR-R28.5 and the imported proved
[AOP-R8.2](../../actual-orbit-packing/results/actual-orbit-packing-results.md#aop-r8-three-free-odd-state-packing-and-even-run-parity)
give
```math
x<\Lambda x_*,\qquad
x_*<\frac52+\frac{3u}{2^{9\varepsilon}-1},\qquad
2^{9\varepsilon}<1+\frac65u.
\tag{CBR-R31.7}
```
Multiplying the root comparison by $\Lambda/u$ proves (CBR-R31.3).
It also gives $\varepsilon=O(\log u)$ and $2^{2\varepsilon}/u=o(1)$.

Set $\alpha_0=\lambda_3-1$. For each fixed positive integer $q$,
eventually $r=r_q=\lfloor q\alpha_0\rfloor$ and
$p/u\to\theta_q=\{q\alpha_0\}\in(0,1)$, since $\alpha_0$ is irrational.
Write $K_q=K_{q,r_q}$ and $\Gamma_q=\Gamma_{q,r_q}$.
For $N_q=q+r_q$,
```math
K_q\le\binom{N_q}{r_q+1},\qquad
\frac{r_q+1}{N_q}\to1-\frac1{\lambda_3}<\frac12.
\tag{CBR-R31.8}
```
The elementary estimate $\binom Nk\le2^{N H_2(k/N)}$ follows by
retaining one term in $(a+(1-a))^N$ with $a=k/N$;
$H_2(a)=-a\log_2a-(1-a)\log_2(1-a)<1$ for $a\ne1/2$.
Consequently $K_q/2^{N_q}$ decays exponentially and $\Gamma_q\to\infty$.

The function $F(v)=3\,2^{2v}/(2^{9v}-1)$ is strictly decreasing on
$v>0$: its logarithmic derivative is
$\log2\,[2-9\,2^{9v}/(2^{9v}-1)]<0$.
If $\varepsilon\ge E>0$ eventually, first taking the large-row limit
in (CBR-R31.3) for each fixed $q$ yields
```math
\liminf\frac{\mathcal C}{u}
\ge\frac1{24}\left(\theta_q-\frac{F(E)}{\Gamma_q}\right).
\tag{CBR-R31.9}
```
Irrational rotation gives arbitrarily large $q$ with $\theta_q\to1$.
Optimizing the already obtained fixed-$q$ bounds proves (CBR-R31.4).
If (CBR-R31.5) failed, an infinite subsequence would have
$\varepsilon\ge E>0$, contradicting (CBR-R31.4) on that subsequence.

**Scope and prior relationship.** RR-R29.9 supplies a positive universal
linear floor, including rows with excess tending to zero. This result adds
the stronger $1/24$ floor on excess-separated families and the precise
fixed-margin localization consequence. It proves neither a universal
$1/24$ floor nor a literal whole-sequence disjunction between that floor
and excess tending to zero. The latter can fail as an inference for
oscillating sequences. No growing-$q$ estimate is used or asserted.

**Provenance.** RABT6 M6/M7; independent source and proof audit, including
the CP1 wording correction, in
[CINT7/03](../../../coordination/rounds/cr07/2026-09-29-cr07-CINT7-03-int.md).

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

**Provenance.** COBR5 C2–C8, independently derived from CBR-R25 with the
positive-distance correction in
[CINT7/03](../../../coordination/rounds/cr07/2026-09-29-cr07-CINT7-03-int.md).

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

**Proof.** A positive-height phase contaminates at most $k+1$ of the
cyclic windows, proving the lower bound. In a clean window all $k$
incoming gaps equal their mechanical increments $a_t$. The cyclic mechanical
word has at most $k+1$ length-$k$ factors: as its starting intercept varies,
the prefix counts change only at the $k$ thresholds $[-jz]_u$, $1\le j\le k$.
For a fixed incoming factor, CBR-R20.5 fixes one residue class for the
endpoint modulo $3^k$. All endpoints are distinct odd integers and, since
their heights are zero, lie in $(0,2Y)$ by CBR-R28's envelope. Their spacing
is at least $2\cdot3^k$, so each factor contributes at most
$\lceil Y/3^k\rceil$ endpoints. This proves the first inequality in
(CBR-R33.2). The second follows from $\lceil v\rceil\le v+1$, including
when its right side is nonpositive. At $k_Y$, the ceiling is one; if the
positive part vanishes the asserted conclusion is already weaker than
$u\le(k_Y+1)N_+$. Finally CBR-R29.4 gives $3^{k_0}>m_{\mathrm{mech}}\ge Y$
and $k_0=O(\log u)$, proving (CBR-R33.4).

**Scope and prior relationship.** This retains a finite support/root
constraint. Its positive-height count is distinct from RR-R29.9's stronger
generic *weighted-deficit* floor. It does not force a linear support count
or exclude all integer zeros. It subsumes the ORCA6 T5 component-capacity
inequality: with that source's $k=\max\{1,\lceil\log_3(2Y)\rceil\}$ and
$\ell=2\lceil\log_6(2^M Y)\rceil$, one has $k_Y\le k$ and $k_Y\le\ell$.
Indeed $3^\ell\ge6^{\ell/2}\ge2^M Y\ge Y$; in this zero context $Y>1$.
Thus T5's premise $\ell<u$ permits (CBR-R33.3), which is stronger than
$u\le(k+1)N_++(k+2)\ell+1$ on the same witness.

**Provenance.** PUMA5/02 C12 and its support consequence; ORCA6 T5 supplies
the comparator. Independent proof and consolidation review:
[CINT7/04](../../../coordination/rounds/cr07/2026-09-29-cr07-CINT7-04-int.md).

## Open boundary

These packages impose simultaneous necessary conditions and retain a
legal method-limit family. They do not construct a common integer
survivor, prove its nonexistence, establish a packet-to-state capacity
charge, or uniformly exclude the middle/dense-support range.


Exact outgoing-gap factor multiplicity and merged-residue state selection
are consolidated in [AOP-R44](../../actual-orbit-packing/results/actual-orbit-packing-results.md#aop-r44-common-state-slot-costs-and-successor-compatibility).
The [CR08 pruning disposition](../../../coordination/rounds/cr08/2026-09-30-cr08-LOP8-31-int.md#pruning-disposition)
preserves the reviewed entropy/two-sided-factor dominance boundary,
strict-ceiling offset correction and universally nonfiring per-length
capacity test. None is a proof that every finite refinement is redundant.

## Source map

Exact source blobs and correction dependencies are recorded in
[VINT6/01](../../../coordination/rounds/cr06/2026-09-28-cr06-VINT6-01-int.md)
and the [RABT connector review](../../../coordination/rounds/cr06/2026-09-28-cr06-VINT6-02-rev.md).

| Package | Principal source claims |
|---|---|
| CBR-R20 | RAVN4/05 C14–C19; OTTR4/04 Q5/Q6 |
| CBR-R21 | WOLF4/03 T31/T32; IBEX4/02 I8; IBEX4/03 A1/A2/I14 |
| CBR-R22 | HAWK4/04 H37/H38/H40/H41 |
| CBR-R23 | BEAR4/07 B40–B45, with seam correction |
| CBR-R24 | TIGR4/05 C8–C13, with initial-scale correction |
| CBR-R25 | COBR4/04 C36/C40; COBR-C29; WOLF4/04 T41; ORCA-O46 |
| CBR-R26 | OTTR-Q7; RAVN-C30/C31; ORCA first O41 |
| CBR-R27 | LYNX4/04 L4-T2/T4 |
| CBR-R28 | RABT4/05 R8.1–R8.5; COBR-C15; TIGR-C1/C2; RAVN-C20 |
| CBR-R29 | MANT5 O18.1–O18.6; CINT7/01 independent review |
| CBR-R30 | LYNX5 P15; MANT5 O17/O19; CINT7/01 independent review |
| CBR-R31 | RABT6 M6/M7; CINT7/03 independent derivation and quantifier audit |
| CBR-R32 | COBR5 C2–C8; CINT7/03 independent order/surcharge audit |
| CBR-R33 | PUMA5/02 C12; canonical one-sided genealogy and same-source envelope; CINT7/04 consolidation of ORCA6 T5 |
