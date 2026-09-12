# TRA — Carry-55 Compute Outcome

Date: 2026-09-09. Status: completed bounded probe; exact supporting
evidence, not a promoted empirical or theoretical result.

## Definitions

For a binary word $H$ with weight $U$ and zero-based one positions
$p_0(H)<\cdots<p_{U-1}(H)$, use

```math
\rho(H)=\sum_{i=0}^{U-1}3^{U-1-i}2^{p_i(H)},\qquad
\lambda_3=\log_2 3.
```

Concatenation is read left to right; word powers denote repetition.
The baseline and carry-55 replacement are

```math
\begin{aligned}
H_k^-&=(101)^k1001100,\\
W&=H_k^-1^m0^\ell,\\
\widetilde W&=0^6(101)^{k-2}1001101111\,
H_{\mathrm{tail},m}0^{\ell-(\operatorname{TailLen}_m+3-m)}.
\end{aligned}
```

Here $k\ge2$ and padding exponents must be nonnegative. Incoming order
means every one position of the replacement is at least the corresponding
baseline position, with strict inequality somewhere. One excursion means
one connected region where their prefix odd counts differ. Canonical
admission for a complete row word of length $n$ and weight $u$ means
$n|H_{[0,t)}|_1-ut\ge0$ at every prefix length $t$.

In the defect-tail encoding, apply $T(y)=y/2$ for even $y$ and
$T(y)=(3y+1)/2$ for odd $y$ to the auxiliary seed $-56$ for $m$ steps.
$\operatorname{ShEven}_m$ counts even steps and
$\operatorname{ShMag}_m=|T^m(-56)|$; $R$ is the binary defect tail.
This encoding alone makes no positive-history realization claim.

## Complete Outcome

Exact domain: $4\le m\le128$. The predicate is existence of a binary
$H_{\mathrm{tail},m}$ ending in one, of weight $m$, with
$\rho(H_{\mathrm{tail},m})=7\cdot3^m-2^{m-3}$.
Exactly three of 125 cases admit a tail:

```math
\begin{array}{c|l|r|r|r}
m&H_{\mathrm{tail},m}&\rho&\operatorname{TailLen}_m&\ell_{\min}\\\hline
5&1000110101&1697&10&8\\
14&10110110110011110001011&33478735&23&12\\
15&101101101101001110101011&100438253&24&12
\end{array}
\qquad \ell_{\min}=\operatorname{TailLen}_m+3-m.
```

The other 122 cases fail at every slack: a positive target $v$ bounds
the last one position by $\lfloor\log_2v\rfloor$, making all-length
existence an exact finite predicate. The equivalent defect tails have
$(\operatorname{ShEven}_m,\operatorname{ShMag}_m,\rho(R),R)$ equal to
$(4,5,404,00110101)$, $(7,5,10934,011110001011)$ and
$(7,7,15308,001110101011)$, respectively. No assertion is made for $m>128$
or another carry/head interface.

For the explicit $m=5$ pair in TRA-S56, exactly 31 ranks $2\le k\le32$
were audited over the full slope interval $3/2\le x\le2$. With zero-based
one positions, define the local operator
$\operatorname{Need}_H(x)=\max(0,\max_i(p_i(H)-xi))$.
The 95 exact affine intervals agree with these compact formulas:

```math
\begin{aligned}
\operatorname{Need}_{W}(x)
 &=\max\{2-x,\ 3k+7-(2k+3)x\},\\
\operatorname{Need}_{\widetilde W}(x)
 &=\begin{cases}
 \max\{9-x,\ 25-11x\},&k=2,\\
 \max\{8-x,\ 3k+3-(2k-3)x,\ 3k+19-(2k+7)x\},&3\le k\le32.
 \end{cases}
\end{aligned}
```

They do not depend on trailing-zero padding. For an already canonical
prefix $Q$, with $|Q|=q$, $|Q|_1=B_Q$, a complete $QH$ of row $(n,u)$
has available normalized headroom
$nB_Q/u-q=N-(n/u)U$, where $(N,U)=(|H|,|H|_1)$.
Thus the bypass's exact additional required headroom is
$u(\operatorname{Need}_{\widetilde W}(n/u)-\operatorname{Need}_{W}(n/u))$;
its canonical admission condition is

```math
\ell\ge\max\left\{8,
\left\lceil (2k+8)\frac nu-(3k+12)
 +\operatorname{Need}_{\widetilde W}\!\left(\frac nu\right)
\right\rceil\right\}.
```

This is conditional on a compatible prefix and complete row, with
$\lambda_3<n/u<2$. At $\ell=8$ the bypass ends in one: its penultimate
full-prefix walk value is $n-u>0$, so every such embedding fails canonical
admission. Extra padding is necessary, and the displayed condition tests
whether it is sufficient for the canonical ceiling alone. Order, one
excursion and numerator difference $441\cdot3^{2k+8}$ replay at all 31
ranks. No positive-integer, first-critical, prior-complete or target-connector
realization was tested; these outcomes exclude neither whole rows nor the
remaining incoming cone. Formula coverage beyond the audited ranks is not
claimed here.
