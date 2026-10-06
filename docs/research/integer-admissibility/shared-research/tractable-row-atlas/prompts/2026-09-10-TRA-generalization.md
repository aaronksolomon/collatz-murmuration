# Beyond Fixed-Carry Stabilization

Date: 2026-09-10. Follow-on to your negative-prehistory interpretation.
This update supplies the needed definitions, subsequent compute outcomes
and local theory; no repository access is needed.

**Request:** audit the new argument, then seek broader structural theorems,
not sharper numerical cutoffs or another finite catalogue. The fixed class
has simplified substantially. Which mechanism generalizes, and where does
its useful scope end? Alternative representations are welcome; the questions
below are not a prescribed proof architecture.

## 1. Model And Your Proved Reduction

Binary words are temporal, with zero-based one positions $p_i(H)$.
For length $N$ and weight $U$, put

```math
\rho(H)=\sum_{i=0}^{U-1}3^{U-1-i}2^{p_i(H)},\qquad
T_H(y)=\frac{3^Uy+\rho(H)}{2^N},\qquad
\operatorname{Need}_H(x)=\max(0,\max_i(p_i(H)-xi)).
```

Empty-weight demand is zero. Actual integer dynamics use $y/2$ when
even and $(3y+1)/2$ when odd; affine evaluation need not be an actual
itinerary. Write $H\prec_{\mathrm{in}}H'$ for equal composition with
$p_i(H)\le p_i(H')$ for every $i$, at least one strict.
Here $\lambda_3=\log_2 3$, $k\ge2$ is an integer head rank and
$s\ge0$ an integer ternary surplus:

```math
\begin{gathered}
H_k^-=(101)^k1001100,\qquad U_0=2k+3,\\
A_k=189\,9^k-7180\,8^k,\\
\mathscr H_{k,s}=\{P\in\{0,1\}^{3k+10}:|P|_1=U_0,\
p_i(P)\ge p_i(H_k^-),\
\rho(P)\equiv A_k\pmod{3^{U_0+s}}\},\\
c=\frac{\rho(P)-A_k}{3^{U_0}}\in3^s\mathbb Z_{>0},
\qquad M=c+7,\qquad
T_P(-M)=-1795/256.
\end{gathered}
```

$A_k$ and $M$ are local target and negative-magnitude notation.
This releases every head position but fixes room three and carry 55;
it is not the whole incoming cone.

Your reduction (TRA-S79–S82): $P=AB$, $|A|=3k+2$, $|B|=8$.
$A$ is an actual negative-integer itinerary from $-M$ to $-\tau_B$;
the first bit of $B$ is the first parity mismatch. Its exact terminal
catalogue is

```math
\begin{gathered}
e_B=|B|_1,\qquad \tau_B=(1795+\rho(B))/3^{e_B},\\
\mathcal B=\{B\in\{0,1\}^8:e_B\ge2,\
p_{e_B-2}(B)\ge1,\ p_{e_B-1}(B)\ge2,\
\tau_B\in\mathbb Z_{>0}\},\qquad |\mathcal B|=17,\\
\left(\max_{\substack{B\in\mathcal B\\e_B=e}}\tau_B\right)_{e=2}^{7}
=(235,89,35,13,5,2),\qquad |A|_1=2k+3-e_B.
\end{gathered}
```

The entire incoming corridor and $M\equiv7\pmod{3^s}$ must still be
checked. Capture means visiting $\{-5,-7,-10\}$ by time $3k+2$.
It occurs exactly when $B=01101111$, $\tau_B=5$; then
$3|A|_1-2|A|=-13$. These are statements about this head class, not
general negative-orbit convergence.

## 2. This Round's Finite Supporting Outcomes

Exhaust every $P\in\mathscr H_{k,s}$ with
$\operatorname{Need}_P(x_k)\le\beta$, on the exact domain

```math
\begin{gathered}
K=\{2,\ldots,32,40,48,64,96,102,128,192,256,384,512\},\\
q_k=2^{\lceil\log_2(2k+3)\rceil},\qquad
x_k=\frac{\lfloor\log_2(3^{q_k})\rfloor+1}{q_k},\qquad
0<x_k-\lambda_3<1/q_k\le1/(2k+3),\\
\beta\in\{6,8,10\},\qquad s\in\{0,1,2,3,4\}.
\end{gathered}
```

There are 894 distinct $(k,P)$ pairs; 293 of 615 rank/budget/surplus
cases are empty. For every tested $k\ge9$, budgets eight and ten give
surplus counts $(21,8,2,0,0)$, with surplus-zero gaps

```math
\mathcal G_*=\{231,259,291,316,317,327,328,355,364,365,367,
369,375,392,399,401,409,420,421,425,441\}.
```

Avoidance or capture too late for a full loop occurs only at tested
$k\le8$. The seven budget-six heads at $k=10$ all fail predecessor
affordability at the same slope $51/32$: predecessor demand is
$195/32=6+3/32$. There is no incoming-order deletion failure.
Every tested head at $k\ge11$ admits deletion within its budget at
both the current and predecessor panel slopes; capture time is at most 24.

Tracing the 17 catalogue terminals to repetition gives eight orbits
reaching the negative fixed point, seven reaching the length-three cycle,
and two reaching a length-eleven, weight-seven cycle; maximal transient
is 25. This classifies these terminals only. No positive physical row
population was sampled; $k$ is not row length.

## 3. New Local Theory: A Complete Finite Reduction

The following are locally proved claims (TRA-S85–S88), offered for audit.
No observed cutoff or unproved negative convergence enters the proofs.
Use local rates $r=26/9$, $g=r^2/8=169/162>1$.

**Avoidance inequality.** Any actual negative-integer path with initial
magnitude $M>0$, terminal magnitude $M'>0$, length $L$ and $a$ odd steps,
avoiding $\{-5,-7,-10\}$ and with $M'\ne1$, satisfies

```math
M'\ge\frac{12}{13}M\,\frac{r^a}{2^L}.
```

It cannot visit magnitude one, and can visit three at most once
($-3\to-4\to-2\to-1$). Other odd magnitudes are at least nine:
their multipliers are at least $13/9=r/2$. The possible odd step at
three costs exactly the prefactor $12/13$.
For an avoiding head the catalogue therefore gives

```math
Mg^k\le\frac{13}{3}\tau_Br^{e_B-3}
\le\frac{26}{3}r^4,\qquad k\le107,\qquad M\le554.
```

**Captured heads.** The defect $-13$ fixes the first-entry alternatives.
Writing $t$ for entry time, $a$ for its preceding odd count and $j$
for a local integer phase count:

```math
\begin{array}{c|c|c|c}
\text{entry}&t&a&\text{bound}\\\hline
-7&3j&2j-4&Mg^j\le7r^4\\
-10&3j+1&2j-3&Mg^j\le20r^3
\end{array}
\qquad j\ge2.
```

Before entry all odd magnitudes are at least nine. First entry at $-5$
would require an already captured predecessor; $M\ge8$ and the
phase/weight constraint exclude starts inside the cycle.
Hence $M\le448$ and $t\le322$;
the coarse rank bound uses $g^{108}>81$.

**Deletion and stabilization.** If $t\le3k-1$, deleting a full cycle
gives the unique same-gap predecessor
$A_{[0,3k-1)}01101111\in\mathscr H_{k-1,s}$ for $k\ge3$.
Its demand is

```math
\max\{\operatorname{Need}_{A_{[0,3k-1)}}(x),
(k-1)(3-2x)+3+3x\},\qquad 3/2<x<2.
```

Thus all heads at $k\ge108$ delete. Conversely, for every
$P_0\in\mathscr H_{108,s}$ and integer $h\ge0$,

```math
\operatorname{Ext}_h(P_0)=(P_0)_{[0,324)}(101)^h1001101111
```

is a same-gap bijection onto $\mathscr H_{108+h,s}$, with identical
demand for every $\lambda_3\le x<2$. Incoming bounds survive deletion
and extension; numerator injectivity makes the maps inverse. Connector
demand terms are negative in this slope range.

This is complete-class stabilization, without a budget assumption.
The eventual seed inventory reduces to only $1\le c\le441$:
decode $\rho(P)=(c+7)3^{219}-7180\,8^{108}$ at length 334, weight 219,
and test incoming order (plus $3^s\mid c$).
**That finite test has not been run; the exact eventual 21-seed claim
is not yet established.** Optimizing or completing this inventory is
not the main requested advance.

## 4. Generality, Physical Scope, And Requested Advance

The local replacement meaning is as follows. For any admitted tail ending
in one with weight $m\ge4$ and numerator $7\,3^m-2^{m-3}$, write its
length as $t_m$ and set $\ell_0=t_m+3-m$. For $\ell\ge\ell_0$,
$W=H_k^-1^m0^\ell$ and
$W(P)=P H_{\mathrm{tail},m}0^{\ell-\ell_0}$ have equal composition,
$W\prec_{\mathrm{in}}W(P)$ and
$\rho(W(P))-\rho(W)=c3^{U_0+m}$.
But no such tail exists at $m\in5+192\mathbb Z_{\ge1}$.

The larger target remains canonical positive rows:
$n=u+z$, $0<z<u$, $\gcd(n,u)=1$, $D=2^n-3^u>1$,
$D\mid\rho(w)$, with $n|w_{[0,t)}|_1-ut\ge0$ at every prefix;
$w$ has length $n$ and weight $u$.
For $w=QH$, $|H|=N$, $|H|_1=U$, $q=|Q|=n-N$,
and a canonical prefix $Q$, suffix admission is exactly
$\operatorname{Need}_H(n/u)\le N-(n/u)U$. For a proposed positive
cycle value $x_*$,

```math
\operatorname{PreIn}_H(x_*)=\frac{2^Nx_*-\rho(H)}{3^U},\qquad
\rho(QH)-Dx_*=2^q3^U
\bigl(T_Q(x_*)-\operatorname{PreIn}_H(x_*)\bigr).
```

A repair changes the entrance by $-c$; it does not preserve zero.
Actual integrality, positivity, canonicality and the original retained
observation transcript remain obligations. Failed repair is not baseline
exclusion; family realization is not coverage of hypothetical zeros.
Prime $D$ remains allowed, without an assumed infinitude.

Please prioritize general statements over isolated examples:

1. What reusable theorem lies behind finite capture and stabilization?
   Vary core density, terminal interface, carry or room. Identify the
   decisive quantitative hypotheses, including growing terminals and
   repeated exceptional visits, rather than merely replacing constants.
   How does control degenerate toward critical density? Is a broader
   finite-state or renewal structure available?
2. Where does that structure genuinely constrain positive row admission
   or zero coverage, and where does it only classify arithmetic repairs?
   A new connector or a sharply scoped no-go theorem would both matter.
   Do not presume this laboratory represents every possible cycle.
3. If uniform generalization fails, give the surviving free parameter,
   counterfamily or exact additional hypothesis. Other unifying structures
   are welcome, including mechanisms relevant to severity, zero-selective
   geometry, target-preserving descent, reconstruction or cross-root
   arithmetic.

Our “near-worst-case” heuristic is a falsifiable guide, not a desired
conclusion: small structure can move the binding obstruction, but this
round produced a genuine collapse of one full class. Seek the strongest
proved or clearly conditional general result with a derivation. For an
unresolved branch, preserve its precise obstruction and next discriminator;
if useful, propose one small adversarial compute connector, not a larger
census. Neither local stabilization nor local failure establishes a
general exclusion or an all-method intractability theorem.
