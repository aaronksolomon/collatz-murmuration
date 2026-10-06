# RR-R46 — ternary-spacer noncheap phase-minimal controls

Date: 2026-09-24. Status: Proved analytic results after independent REX1 mathematical review; placement under the maintainer-authorized CR03 integration. No worldwide novelty certification.

This file follows the [results standard](../../../../results-file-standard.md). [Independent verification and attribution](../../../coordination/rounds/cr03/2026-09-24-cr03-REX1-04-rev.md).

## Result and attribution

**Bound Result. Status: Proved.** EXPR1's ternary-spacer principal downset has an all-descendants phase-injectivity certificate and scalable early-shift, unit-cell-gcd, exposed rational controls. This is a precisely stated premise-package limit. Existing RR-R23–R25 and TRA-S98–S104 remain the owners of general prefix, gauge and old minimum-family facts. The finite DC Entry 9 controls additionally pass their registered factor-injectivity screens; that property is NOT transferred to this family.

## RR-R46 — ternary-spacer noncheap phase-minimal controls

**Status: Proved.** The domains and comparison restrictions below are part of the conclusion.

## Common context and imported foundations

```math
n=u+z,\quad 0<z<u,\quad \gcd(u,z)=1,\quad D=2^n-3^u>1,
\quad U_t=\lfloor tz/u\rfloor,\quad a_t=U_{t+1}-U_t,
\tag{RR-R46.aux1}
```

```math
\mathcal L_{u,z}=\{L\in\mathbb Z_{\ge0}^{u+1}:L_0=L_u=0,
\ L_{t+1}\le L_t+a_t\},\quad
j_t(L)=t+U_t-L_t,\quad g_t(L)=a_t+L_t-L_{t+1}.
\tag{RR-R46.aux2}
```

Use maximum-walk rooting, $w(L)=\prod_t10^{g_t(L)}$ and

```math
\rho(L)=\sum_{t=0}^{u-1}2^{j_t(L)}3^{u-1-t},\quad
\omega_t=2^{t+U_t}3^{u-1-t},\quad
m_{\mathrm{mech}}=\rho(0)/D.
\tag{RR-R46.aux3}
```

**Imported proved:** the legal ideal/mass dictionary and fixed-row numerator injectivity, as stated in [TRA-S98 and its context][PM] and [RR common context / RR-R2][RR]:

```math
s_+([zt]_u+(h-1)u)=\omega_t2^{-h}/4,\qquad
S_+(I(L))=\frac{\rho(0)-\rho(L)}4,
\tag{RR-R46.aux4}
```

```math
K<L\ \Longrightarrow\quad
[\rho(K)]_D=[\rho(L)]_D
\iff S_+(I(L)\setminus I(K))\in D\mathbb Z_{>0}.
\tag{RR-R46.aux5}
```

All cell masses are positive integers. Write $E(I)=S_+(I)-\min_{g\in\operatorname{Min}_\Gamma I}s_+(g)$ and $m_{\max}(L)=\lfloor E(I(L))/D\rfloor$. Fixed-row numerator injectivity applies even to incomparable profiles.

**Imported proved:** [TRA-S100][PM] gives an effective polynomial upper bound on $m_{\mathrm{mech}}$. [TRA-S101][PM] supplies infinitely many sufficiently large upper-convergent rows of $\log_2 3$, with $0<n-u\log_2 3<1/u$ and $D<3^u/u$. The positive gauge identity used in [TRA-S102][PM] is

```math
X^{\mathrm{odd}}(L)=\operatorname{diag}(2^L)\mathsf A_0^{-1}2^{-L}.
\tag{RR-R46.aux6}
```

No new external logarithmic-form estimate is asserted. [RR-R14][RR] owns the individual first/last mass divisors; [RR-R23–R25][RR] own the prefix-occupancy and cheap-prefix comparisons. The present proof does not use independence of residues, a factorization or prime supply for $D$, an integer-parent assumption, or unrecorded numerical evidence.

## A. Small-terminal-alphabet injectivity criterion

**Status: Proved; lemma; analytic proof below, independently reviewed by REX1.** **Bound Result.** Let $\mathscr C\subseteq\mathcal L_{u,z}$ be a family. Suppose integers $1\le\ell\le u$ and $1\le b\le n$, a real constant $c$, and integers $r(L)$ give

```math
S_+(I(L))=c+3^\ell A(L)+2^{n-b}r(L),\qquad A(L)\in\mathbb Z\quad(L\in\mathscr C).
\tag{RR-R46.aux7}
```

Put $\Delta=\max_{L,L'\in\mathscr C}|r(L)-r(L')|$. If

```math
\Delta<2^b,\qquad 3^\ell>2^{b-2}m_{\mathrm{mech}}+\Delta,
\tag{RR-R46.aux8}
```

then the raw phase map is injective on $\mathscr C$. If $\mathscr C$ is a principal legal downset, every member is fully minimal in its occupied phase.

**Proof.** Suppose two profiles have the same phase. Because $D$ is odd, their mass difference is $mD$ for an integer $m$, and positivity of numerators gives $|m|<m_{\mathrm{mech}}/4$. Let $r=r(L)-r(L')$. Reducing the displayed mass difference modulo $3^\ell$, using $D\equiv2^n\pmod{3^\ell}$, and multiplying by $2^b$ gives

```math
2^bm\equiv r\pmod{3^\ell},\qquad
|2^bm-r|<2^{b-2}m_{\mathrm{mech}}+\Delta<3^\ell.
\tag{RR-R46.aux9}
```

Thus $2^bm=r$. Since $|r|<2^b$, both integers vanish. The masses and hence numerators coincide; numerator injectivity gives $L=L'$. In a principal downset, every descendant of any member remains in the same family. This gives full phase-minimality, not merely irreducibility under a selected removal repertoire. QED.

**Scope.** This is a sufficient arithmetic criterion for phase injectivity, not an occupancy or descent theorem. It is elementary bounded congruence separation; the proposed new content is the legal, noncheap, unit-gcd realization below. Treat its general congruence mechanism as explanatory infrastructure unless broader novelty review supports more.

## B. Explicit legal carrier

Restrict to $1/2<z/u<2/3$. Let $\ell\ge4$ be the least integer satisfying

```math
3^\ell>64m_{\mathrm{mech}}+23,
\qquad q:=u-\ell-1\ge2.
\tag{RR-R46.aux10}
```

Here $q$ is only the temporal cutoff. Define the legal ceiling $C$ by

```math
C_t=\begin{cases}
U_t,&0\le t\le q,\\
0,&q<t<u-3,\\
1,&u-3\le t<u,\\
0,&t=u.
\end{cases}
\qquad \mathscr C=[0,C]_{\mathcal L}.
\tag{RR-R46.aux11}
```

**Status: Proved; proposition; analytic proof below, independently reviewed by REX1.** The phase map is injective on $\mathscr C$; every $L\le C$ is fully phase-minimal.

**Proof.**

1. The early ceiling $U_t$ is legal, a downward transition to zero is legal, and the slope restriction gives

   ```math
   (a_{u-4},a_{u-3},a_{u-2},a_{u-1})=(1,0,1,1).
   \tag{RR-R46.aux12}
   ```

   Hence the terminal heights $111$ are legal. Since $\ell\ge4$, the early and terminal regions are separated by at least one zero column.

2. Every occupied cell in a column $t\le q$ has mass divisible by $3^\ell$. The three possible terminal height-one cell masses, in temporal order, are

   ```math
   2^{n-8}(9,6,8).
   \tag{RR-R46.aux13}
   ```

   A contained legal terminal triple is one of $000,001,100,101,110,111$, with coefficient set $\{0,8,9,15,17,23\}$. There are no other occupied columns.

3. Apply A with $c=0$, $b=8$ and $\Delta=23$. In particular a putative equal-phase pair gives the exact bounded congruence

   ```math
   256m\equiv r\pmod{3^\ell},\qquad |r|\le23,
   \qquad |m|<m_{\mathrm{mech}}/4,
   \tag{RR-R46.aux14}
   ```

   which forces $m=r=0$. QED.

The complete tail alphabet is important: proving injectivity for only one fixed tail would not certify full minimality against arbitrary contained children.

## C. Two-tail selector with an independently empty zero-root window

Keep the early region arbitrary and the spacer zero. Consider the two terminal patterns $\tau_0=001$ and $\tau_1=111$. For either pattern put

```math
c_i=\left[2^{-n}\sum_{t=q+1}^{u-1}
2^{t+U_t-(\tau_i)_t}3^{u-1-t}\right]_{3^\ell},
\tag{RR-R46.aux15}
```

where $(\tau_i)_t=0$ on the spacer and has the displayed three terminal values. Define the necessary integer-root window

```math
\mathscr W_i=\{x\in\mathbb Z:1\le x\le m_{\mathrm{mech}},\quad
x\equiv c_i\pmod{3^\ell}\}.
\tag{RR-R46.aux16}
```

**Status: Proved; corollary; ordinary root-congruence specialization, not a new independent obstruction.** At least one $\mathscr W_i$ is empty. Choose $i_*=0$ if $\mathscr W_0=\varnothing$, and $i_*=1$ otherwise. Every legal profile with this spacer and terminal pattern $\tau_{i_*}$ has nonzero phase, regardless of its early heights.

**Proof.** Early numerator terms vanish modulo $3^\ell$. For a zero profile, $D\equiv2^n\pmod{3^\ell}$ therefore gives the displayed root congruence, while $0<\rho(L)/D\le m_{\mathrm{mech}}$ supplies the interval. The two tail masses differ by $15\,2^{n-8}$, so

```math
64(c_1-c_0)\equiv-15\pmod{3^\ell}.
\tag{RR-R46.aux17}
```

If both windows had members $x_0,x_1$, then $64(x_1-x_0)+15$ would be divisible by $3^\ell$ and have absolute value less than $64m_{\mathrm{mech}}+15<3^\ell$. It would be zero, impossible for integer $x_1-x_0$. Thus one window is empty. Because $3^\ell>m_{\mathrm{mech}}$, each window is tested directly from its least residue, without enumerating early completions. QED.

**Scope.** This explicitly identifies the missing integer-root condition of the rational controls. These controls do not survive every necessary integer test. The corollary gives special-carrier rejection, not a selecting cover of hypothetical zeros.

## D. Exponential noncheap, unit-gcd, exposed minimal controls

Let

```math
\mathscr A=\{t:3\le t\le q,\ a_{t-1}=1\},\qquad
|\mathscr A|=U_q-1.
\tag{RR-R46.aux18}
```

For independent $k_t\in\{0,1\}$ at $t\in\mathscr A$, set

```math
L_t=\begin{cases}
0,&t=0,1,\\
1+k_t,&2\le t\le q,\\
0,&q<t<u-3,\\
(\tau_{i_*})_t,&u-3\le t<u,\\
0,&t=u,
\end{cases}
\tag{RR-R46.aux19}
```

with $k_t=0$ outside $\mathscr A$. Call this family $\mathscr F$.

**Status: Proved; proposition; analytic proof below, independently reviewed by REX1.** **Bound Result.** Every member is legal, has nonzero phase, and is fully phase-minimal. Moreover

```math
|\mathscr F|=2^{U_q-1},\qquad
\gcd\{s_+(g):g\in I(L)\}=1,\qquad
\operatorname{FirstShift}(L)=2,
\tag{RR-R46.aux20}
```

```math
\operatorname{ht}(L)\le2,\quad \max_tg_t(L)\le3,\quad
\sigma(L)=q+2i_*.
\tag{RR-R46.aux21}
```

Along all sufficiently large upper-convergent rows of $\log_2 3$,

```math
\ell=O(\log u),\quad U_q=z-O(\log u),\quad
|\mathscr F|=2^{z-O(\log u)},\quad \sigma(L)=u-O(\log u),
\tag{RR-R46.aux22}
```

```math
\frac{E(I(L))}{D}>\frac{u(\sigma(L)-4)}{48},\qquad
m_{\max}(L)=\Omega(u^2),\qquad
\min_jX_j^{\mathrm{ph}}(L)>u^2/24.
\tag{RR-R46.aux23}
```

These are positive rational physical states, not an integer cycle. In particular the RR-R14 cheapness inequality $m_{\max}(L)<2^{\operatorname{FirstShift}(L)-2}$ fails eventually.

**Proof.**

1. Since $U_2=1$, the first rise to height one is legal. Every optional height-two rise occurs where $a_{t-1}=1$ and $U_t\ge2$; all other early steps are flat or downward. Thus $L\le C$ is legal. B gives full minimality and phase separation; C gives nonzero phase. Independent choices give the cardinality.

2. Every member contains the cells $(t,h)=(2,1)$ and $(u-1,1)$, whose masses are

   ```math
   3^{u-3},\qquad 2^{n-5}.
   \tag{RR-R46.aux24}
   ```

   Therefore its occupied-cell mass gcd is one. Since $L_2=1$, $j_2=2$ is the first shifted position. Heights lie in $\{0,1,2\}$, giving $g_t\le3$. The support consists of $q-1$ early positions and either one or three terminal positions.

3. The S100 polynomial bound implies $\ell=O(\log u)$; hence $q=u-O(\log u)$ and $U_q=z-O(\log u)$. On the upper-convergent rows, $\omega_t>3^u/6$. Every supported column therefore contributes more than $3^u/48$ to mass. The cell at $(2,1)$ is a minimal semigroup cell, so retaining it is legal and gives

   ```math
   E(I(L))\ge S_+(I(L))-3^{u-3}
   >\frac{\sigma(L)-4}{48}3^u.
   \tag{RR-R46.aux25}
   ```

   For the eventually positive right-hand side, divide by $D<3^u/u$.

4. Every entry in the numerator of the mechanical Green inverse is greater than $3^{u-1}/2$: a mechanical arc length differs from its mean $kn/u$ by less than one, and $2^{n/u}>3$. Consequently $X_t^{\mathrm{odd}}(0)>u^2/6$ on these rows. Positivity of the gauge and $0\le L_t\le2$ give $X_t^{\mathrm{odd}}(L)\ge X_t^{\mathrm{odd}}(0)/4>u^2/24$. Every intermediate physical state is a nonnegative power of two times the next odd state, so the physical minimum has the same lower bound. QED.

**High-rise subfamily.** Choose every second site of $\mathscr A$; these sites are nonadjacent in temporal order. With $d=\lfloor|\mathscr A|/2\rfloor$, select exactly $\lceil d/2\rceil$ of them as height-two peaks and set the remaining optional heights to one. There are $\binom d{\lceil d/2\rceil}\ge2^d/(d+1)$ such members; each selected isolated peak contributes one rise. Thus an exponentially large subfamily also has $\operatorname{rise}(L)=\Omega(u)$. This does not claim near-maximal ideal area for the height-two family.

**Separate tall control.** Set $L_t=U_t$ for $t\le q$, keep the spacer zero, and use the same selected tail. This is also nonzero and fully phase-minimal with unit cell gcd, FirstShift two and the same exposure lower bound. Its height is $U_q$, rise is $U_q+1$, and its area differs from the full staircase by $O(u\log u)$. The height-two rational-state lower bound is not asserted for this tall control.

## E. Abundant admitted first disagreements, but no neutral child

**Explanatory corollary of D and RR-R23, not a new occupancy theorem.** For each parent $L\in\mathscr F$ put $M=m_{\max}(L)$ and $x_L=\rho(L)/D$. For every odd $m\in[1,M]$,

```math
\operatorname{Par}_3(x_L+4m)=110\in\operatorname{DescPref}_L(3),
\qquad w(L)[0:3]=111.
\tag{RR-R46.aux26}
```

Thus at least $\lceil M/2\rceil$ bounded trials have an admitted first-disagreement prefix. Nevertheless

```math
\{K\in\mathcal L_{u,z}:0<K<L,\quad
S_+(I(L)\setminus I(K))\in D\mathbb Z\}=\varnothing.
\tag{RR-R46.aux27}
```

**Proof.** The first two gaps are zero, so the parent starts $111$ and $x_L\equiv7\pmod8$ in the odd-denominator localization. Adding $4m$ for odd $m$ gives the entrance class $3\pmod8$ of $110$. The mechanical child has prefix $110$ because $U_2=1$, and is contained in $L$; hence this prefix is admitted. Full minimality was proved in B. QED.

**Critical qualification.** This says only three physical bits are admitted. It does not assert that a complete accelerated valuation step, a full first period, or a matched endpoint survives. Nor does absence of neutral children alone assert that every rational trial is rejected by an RR-R24 prefix tree before time $n$.

## F. Exact method boundary and zero-facing interface

The following phase-blind premise package does **not** imply a proper neutral descendant, even on infinitely many positive coprime near-critical rows:

- exposure $m_{\max}=\Omega(u^2)$ and unit occupied-cell mass gcd;
- FirstShift two, failure of cheapness, and $\Omega(m_{\max})$ admitted first disagreements;
- support $u-O(\log u)$, height at most two, bounded zero gaps, and rational physical states greater than $u^2/24$;
- optionally, linear rise on the displayed exponentially large subfamily.

D–E give exact counterfamilies to that specified implication. The result is a **premise-package limit**, not a lower bound for every observation policy or analytic algorithm. The empty exact survivor spectrum is an imported characterization; B supplies a separate short all-descendants certificate and D supplies controls satisfying the additional premises.

The actual missing zero condition is explicit: the selected terminal class has an empty necessary integer-root window in C. No member is a positive full zero, a CR03 shared-model survivor, or a counterexample to MCC. No claim is made that these profiles pass every DX factor/ancestry screen, the frontier basin hypotheses, or the all-rise common-source relation. Neither all-root/all-row coverage nor independent no-wrap exclusion is supplied.

[PM]: ../../../shared-research/tractable-row-atlas/results/tra-phase-minimal-results.md
[RR]: relative-response-results.md


## Evidence and status boundary

**Compute Support.** The proofs are analytic. Independent bounded checks and their exact limitations are recorded in the [REX1 audit](../../../coordination/rounds/cr03/2026-09-24-cr03-REX1-04-rev.md) and its [run record](../../../coordination/rounds/cr03/2026-09-24-cr03-REX1-04-files/run.md). These checks are supporting evidence, not a separately promoted empirical result, formal verification, or a substitute for the proofs.
