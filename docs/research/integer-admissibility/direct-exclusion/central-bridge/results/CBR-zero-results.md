# Deterministic-zero restrictions and source-shift limits

Date: 2026-09-28. Status: canonical theoretical results; CR06 integration.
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

## Open boundary

These packages impose simultaneous necessary conditions and retain a
legal method-limit family. They do not construct a common integer
survivor, prove its nonexistence, establish a packet-to-state capacity
charge, or uniformly exclude the middle/dense-support range.

## Source map

Exact source blobs and correction dependencies are recorded in
[VINT6/01](../../../coordination/rounds/cr06/2026-09-28-cr06-VINT6-01-int.md).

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
