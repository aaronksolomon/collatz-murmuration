# LR03 native root alignment

2026-12-06 · Adopted analytic results of LR03 wave 3. The five statements below use the four manuscripts and the [independent consolidation](../../../coordination/rounds/lr03/2026-12-06-lr03-GARNET3-01-rev.md). Credits specify contributions within this project.

## Common Result Context

Observe a positive integer trajectory $x=x_0,\ldots,x_n=y$ of the shortcut map, with every state above two. Its word $W$ records each source parity, with $u>0$ odd steps $v\mapsto(3v+1)/2$ and the remaining steps $v\mapsto v/2$. Assume $\theta=3^u/2^n<1$, write $g=1-\theta$, $\Lambda=-\log\theta$, $\alpha=\log_2 3$ and $\mu=\alpha-1$. Use the actual entrance, including its lift above the least positive address. Logs without subscript are natural. If $\xi$ is the rational fixed point of the affine word, set

```math
R=\xi/x,\qquad c(v)=\log(1+1/(3v)),\qquad
m=\min_{i<n:\,x_i\ \mathrm{odd}} x_i,\qquad
\Omega=\sum_{i<n:\,x_i\ \mathrm{odd}}c(x_i),\qquad C=e^\Omega .
\tag{LRNA-0}
```

The product rule and affine endpoint give $y/x=\theta C=\theta+gR$ and $R=(e^\Omega-1)/(e^\Lambda-1)$. Each occurrence of a repeated odd value pays separately. Fixing $0<\kappa<1$, call $\kappa\le R\le2-\kappa$ a retained band. Available raw bits are $\max(0,-\log_2|1-R|)$, infinite at closure. Vanishing of their supremum over $n\ge N$ as $N\to\infty$ means eventual avoidance of every such fixed band.

## LRNA-R1

**Proved.** **Bound Result.** Let $\lambda_*=\alpha\mu$. Uniformly as $n\to\infty$, $R\to0$ on each population below, with parameters fixed before taking the limit.

```math
\begin{array}{ll}
\text{(i)}&c(m)\ge\Omega/3;\\
\text{(ii)}& \lambda_*<\lambda\le1,\ K_0\ge0,\ m\ge M_0(K_0,\lambda),
 \quad C\le1+(1+K_0m^{-\lambda})/m;\\
\text{(iii)}&\lambda_*<\lambda\le1,\ K\ge0,\ m\ge M_1(K,\lambda),
 \quad c(m)/\Omega\ge 1/3-Km^{-\lambda}.
\end{array}
\tag{LRNA-R1}
```

Here $M_0(K_0,\lambda)=\max\{3,1+\lceil[9K_0(4/3)^\mu]^{1/(\lambda-\mu)}\rceil\}$ and $M_1(K,\lambda)=\max\{M_0(6K+8,\lambda),4,\lceil(6K)^{1/\lambda}\rceil\}$. Clause (iii) gives $\Omega\le(1+6Km^{-\lambda})/m$ and hence (ii) with $K_0=6K+8$ by the exponential bound at this cutoff. These minimum cutoffs specify membership. The length threshold is qualitative.

**Proof.** Suppose $n\to\infty$ with $R\ge\kappa$. In (i), $C\le(1+1/(3m))^3$. In both cases $C-1=O(1/m)$, $\Lambda\le(C-1)/\kappa$, $y\ge\kappa x$ and $1-g\le y/x\le C$. These last bounds also control an ascending endpoint with arbitrarily large $R$.

Use the native boundary estimates [MICA3/01 §§9–10, 13, 18](../../../coordination/rounds/lr03/2026-11-30-lr03-MICA3-01-work.md) with the [one-sided extension, MICA3/03 §5](../../../coordination/rounds/lr03/2026-12-04-lr03-MICA3-03-work.md). For bounded $m$ the recovery budget from the first minimum bounds $y$, hence $x$. Each fixed entrance has finitely many odd record minima and the recovery bound allows only finitely many endpoints after each first hit. Thus $m\to\infty$. The established polynomial lower bound on $\Lambda$ gives $m=O(n^\nu)$ for a fixed $\nu$ and $u\sim n/\alpha$. The recovery estimates rule out an extra odd after the terminal reset and leading or trailing even strings, since $y/x\to1$. They give an initial odd run $J$ and a terminal odd run from the first $m$, of length $1\le r\le k=v_2(m+1)$. Charging the first incoming reset and at least two later odd sources against the allowance remaining after the terminal run gives $2^{J+r}\gg m^{p'}$, with $p'=1/\mu$ in (i) and $p'=\lambda/\mu$ in (ii). The one-sided estimate required here is $1/y-1/x\le g/y=O(m^{-2})$. [Run and reset estimates M3.40–46, M3.65–69](../../../coordination/rounds/lr03/2026-11-30-lr03-MICA3-01-work.md) · [detuning bound CH3.7](../../../coordination/rounds/lr01/2026-11-23-lr01-CHERT1-03-work.md).

Move $h=k-r$ initial odd steps to the end, as licensed by the two runs. With $B=(m+1)/2^k$, the shifted entrance and endpoint plus one are $X,Y$, with $2^{j}\mid X$, $j=J-h>0$ eventually, and $Y=3^kB$ odd. Both original coordinates plus one scale by $(3/2)^h$. Thus $|X-Y|\ll Y/m$, $2^{j+k}\gg m^{p'}$ and $\max(X,Y)\ll m^\alpha$. Use forms $(s-t,t)$ at infinity and $(s,t)$ at 2 and 3. Their product of absolute values is
$\Pi=|X-Y|Y|XY|_2|XY|_3\ll (m+1)^2(3/2)^k/(m2^{j+k})\ll m^{\alpha-p'}$.
Dividing by the gcd divides this product by the square of its part prime to six. The primitive pair has height $H\ll m^\alpha$, tending to infinity because its unequal coordinates have ratio tending to one. Since $p'>\alpha$, the normalized product is at most $H^{-2-\delta}$ for some fixed $\delta>0$. The Subspace Theorem confines the pairs to finitely many rational lines. Their ratios approach one, while the even/odd pair excludes the diagonal. This contradicts an infinite sequence. The result treats lifts, both endpoint directions and closing observations within its hypotheses. Joint band conclusion by CHERT3/MICA3, one-sided strengthening by MICA3. [CHERT3/03 §6](../../../coordination/rounds/lr03/2026-12-04-lr03-CHERT3-03-work.md) · [Evertse–Ferretti §1.1, (1.1)](https://annals.math.princeton.edu/wp-content/uploads/annals-v177-n2-p04-p.pdf).

## LRNA-R2

**Proved.** **Bound Result.** For positive native prefixes, fix a bound on the number of odd runs. Alternatively, fix a finite dictionary of nonempty words and a bound on the number of pieces $P^\ell$ from it, and require distinct odd sources. For every fixed $\varepsilon>0$ and all sufficiently long prefixes,

```math
n\le(1+\varepsilon)\log_2(x+1).
\qquad
\text{On contracting paths with }u>0:\quad
\limsup_{n\to\infty}n^{-1}\log_2 R\le-1/\alpha .
\tag{LRNA-R2}
```

The duration assertion alone requires no contraction. With repetitions allowed in the dictionary case, a sequence violating duration by a fixed exponent has a subsequence with a bounded terminal suffix removed on which the last growing block repeats from an actual positive integer fixed point of that block. A hypothetical positive cycle must be kept in that exception.

**Proof (MICA3).** On a violating subsequence fix the list of blocks, separate bounded and growing exponents, and trim the bounded suffix. Then $x2^{-n}\le 2^{-cn}$ for some $c>0$. At cut $p$ after $q_p$ odds put $M_p=2^p/3^{q_p}$. The ordered sum $S=\sum_{i=0}^{u-1}2^{p_i}/3^{i+1}$ over odd positions satisfies $x+S=2^ny/3^u$. The contribution of copies of $P$ is a fixed rational multiple of the difference of the two boundary $M_p$, by a geometric sum. Group cuts at bounded distances and take a subsequence fixing their relative positions and odd counts. After removing zero coefficients, $S=\sum c_i M_i$ with fixed coefficients and separated 2-adic valuations. For an all-even word $2^n\mid x$ settles duration.

For the vector $(x,M_1,\dots,M_s)$ use coordinate forms at infinity and 3, and replace the first coordinate at 2 by $x+\sum c_iM_i$. The unnormalized product is at most $x2^{-n}$ since the $M_i$ are units outside 2 and 3. Every outside-place sup norm is one and the height is at most $6^n$. Thus the Subspace Theorem gives a fixed nonzero rational linear relation on a subsequence. Separated 2-adic valuations preclude a relation among the $M_i$ alone. Express $x$ in their span. In $x+S$ the first surviving term has valuation $p_i+O(1)\ge n$. Since the last block grows, the only such cut is its end. Hence $x+S$ is a fixed rational multiple of $2^n/3^u$ and $y$ is fixed. The final block contains an odd step. For that block, of length $d$, odd count $v$ and fixed point $\xi_P$, iteration gives $2^{d\ell}(y-\xi_P)=3^{v\ell}(z-\xi_P)$ at block entrance $z$. The denominator of $\xi_P$ is prime to three. Letting $\ell\to\infty$ forces $y=\xi_P=z$. Distinct odd sources exclude this tail. For runs, the odd letter fixes $-1$ and an all-even terminal block contributes no end term.

The largest possible affine intercept is at most $(3/2)^u$ by deleting halvings. Consequently $R\le(3/2)^u/(gx)$, $u<n/\alpha$, and the polynomial detuning estimate gives $\log_2(1/g)=o(n)$. The duration bound yields the exponent. It is sharp over the fixed-run class on $W=0^{n-u}1^u$, $n=\lceil\alpha u\rceil+1$, with least entrance $2^{n-u}(2^u-1)$ and endpoint $3^u-1$. For two consecutive maximal odd runs of lengths $a,c$ starting at $q$, the duration bound includes their intervening halvings. CHERT3 constructs actual heads $q=2^a-1$ with $a+c-\log_2(q+1)$ unbounded. The relative estimate admits these additive exceptions. [MICA3/03 §§7–8, including the reset estimate (8)](../../../coordination/rounds/lr03/2026-12-04-lr03-MICA3-03-work.md) · [CHERT3/03 §7, including the separate nonclosing boundary inequality (31) and its closing cases](../../../coordination/rounds/lr03/2026-12-04-lr03-CHERT3-03-work.md).

**Reset and final-run bounds.** In an initial actual block $1^J0^E1^K$, put $x+1=2^J A$ and $(z/2^E)+1=2^KD$ for the peak $z=3^JA-1$. The duration bound on the entire prefix gives $2^{E+K}\le A(x+1)^\varepsilon$, hence $D\ge3^J(x+1)^{-\varepsilon}$ for large $x$. For an arbitrary retained nonclosing parent, write $J=v_2(x+1)$, let $v$ start the final observed odd stretch, $k=v_2(v+1)$ and $s$ count its trailing even steps. CHERT3's independent boundary comparison gives, for each fixed $\eta>0$,

```math
g x\,(v+1)^{1+\eta}\gg_{\kappa,\eta}2^{J+k}.
\tag{LRNA-R2a}
```

Indeed, $U=2^s(x+1)$ and $V=2^sy+1$ are distinct. Write $N=\max(U,V)$ and let $(UV)_{6'}$ denote the part prime to six. Using the smaller coordinate as the second real form in the proof of R1 gives $|U-V|(UV)_{6'}/N\gg_\varepsilon N^{-\varepsilon}$ for unequal positive pairs. Each exceptional line has one primitive positive generator, and scaling back multiplies the form product by the square of the prime-to-six part of the gcd. The actual final run gives $V=3^t(v+1)/2^t$ for its length $t\le k$. Thus $(UV)_{6'}\le(x+1)(v+1)/2^{J+k}$, $N\ll_\kappa(v+1)^\alpha$, and $|x-y+1-2^{-s}|\le2|x-y|\le2(1-\kappa)gx$. Combine these with $N\ge 2^s(x+1)$ and $\varepsilon=\eta/\alpha$. At closure with $s>0$ the shifted miss is $1-2^{-s}$, giving $2^{J+k}\ll_\eta(v+1)^{1+\eta}$. When $s=0$ at closure the forms are diagonal and this inference is unavailable.

## LRNA-R3

**Proved.** Fix **any** detuning floor $\lambda_0>0$ and consider $\Lambda\ge\lambda_0$. Let $\mathcal E(N)$ be the supremum of available raw bits for $n\ge N$ on the indicated population, with zero included.

```math
\begin{aligned}
\mathcal E_{\rm all}(N)\to0
 &\iff \text{every positive orbit reaches 1},\\
\mathcal E_{M}(N)\to0
 &\iff \text{there is no nonperiodic divergent positive orbit}
 \qquad(M\ge1\text{ fixed}).
\end{aligned}
\tag{LRNA-R3}
```

The second population caps occurrences of **each odd source** at $M$. The same conclusion holds for state-distinct paths. For bounded multiplicity, a retained sequence with positive diffuse remainder in a coordinatewise limit of ranked indexed shares must have $\Omega\to0$, $m\to\infty$ and $\Lambda\to0$. Infinitely many positive limiting shares can still sum to one.

**Proof (RUTILE3).** Fix $H_2(1/\alpha)<\sigma<1$, with $H_2$ binary entropy. In a half-open interval of width $D$, a single trajectory visits $O_\sigma(D^\sigma)$ distinct values. To see this, take $L=\lceil\log_2 D\rceil$ on the distinct prefix before any repetition and discard at most $L$ terminal positions. Choose $1/2<p<1/\alpha$ with $H_2(p)<\sigma$. More than $pL$ odds give at most $2^{LH_2(p)}$ possible words, each admitting at most one start in the interval. For each smaller odd count $b$, the images have common slope $3^b/2^L$ and intercept in $[0,(3/2)^b-1]$, hence occupy a translated interval of width $O(3^{pL})$. Their time-shifted indices remain distinct. Induction on $D$ closes since $(L+1)D^{p\alpha\sigma}=o(D^\sigma)$.

Dyadic summation of $c(v)\le1/(3v)$ gives $\Omega\ll_\sigma M m^{\sigma-1}$. In decreasing share order $p_j$, the $j$th height is $\gg_\sigma(j/M)^{1/\sigma}$, so $\Omega\sum_{j>J}p_j\ll_\sigma M^{1/\sigma}J^{-(1-\sigma)/\sigma}$. A positive diffuse remainder therefore forces $\Omega\to0$ and then $m\to\infty$. Retention gives $\Omega\ge\log(1+\kappa(e^\Lambda-1))\ge\kappa\Lambda$. At a fixed floor this forces a bounded $m$. If arbitrarily long paths with capped multiplicity retain a band, pass to a common $m$. A finite forward orbit of $m$ would bound $y$, hence $x$ since $y\ge\kappa x$. From finitely many entrances only finitely many steps can then be observed before the cap is exceeded. Thus an infinite nonperiodic orbit exists. In the uncapped case a repeated state above two already yields a nontrivial cycle, and state-distinct observations obey the preceding argument.

Conversely choose any odd $v>2$ on a divergent orbit, $y=T^j(v)$, and pad the front with actual halvings from $x=2^kv$, taking the least $k\ge0$ with $x\ge By$, for fixed $B\ge\max(2,e^{\lambda_0})$. Eventually $By\le x<2By$, $C\ge e^{c(v)}$, $\theta<1/B$, and $1>R\ge(1-e^{-c(v)})/(2B)>0$. Any return to a padded state would force a repeat of $v$. The entrance is least for large $j$ because $x/2^{j+k}=v/2^j<1$. Finally, repetitions of a nontrivial cycle have $R=1$ and unbounded $\Lambda$. Padding one halving before those laps even yields descending nonclosing observations with $R\to1/2$. This proves the two equivalences and accounts for their different right sides. [RUTILE3/03 §§7–8, including occupancy priors](../../../coordination/rounds/lr03/2026-12-04-lr03-RUTILE3-03-work.md) · [PRC1 padding construction](../../../coordination/rounds/lr03/2026-11-30-lr03-PRC1-02-rev.md) · [CHERT3 bounded-core comparison](../../../coordination/rounds/lr03/2026-11-30-lr03-CHERT3-01-work.md).

## LRNA-R4

**Proved conditional.** **Bound Result.** Assume a retained sequence $n\to\infty$ in the product window of LRNA-R1(ii) with $\lambda=\lambda_*$ and the same $M_0$ formula. Set $L=\log_2m$. From the original entrance follow the initial odd run of length $J$ to its peak $z$. The middle $V$ runs from $z$ to the first $m$, excluding that minimum as a source. The terminal odd run has length $r$. Set $k=v_2(m+1)$, $B=(m+1)/2^k$, $h=k-r$. Write $E_i$ for the number of middle even steps before its $i$th odd source, indexing from zero, and $b$ for its odd count. Then

```math
B^{\mu^2}2^{\lambda_* h}\sum_{i<b}2^{E_i-\mu i}\le m^{o(1)},
\qquad C_V-1\ll m^{-1-\lambda_*}.
\tag{LRNA-R4}
```

For each fixed $d>0$ the **first** $\lceil dL\rceil$ steps from $z$ contain $\Theta_d(L)$ odd sources. At least half have height $\gg_d m^{1+\lambda_*}L$. For each fixed $\delta>0$ the number of odd runs in the first $\lceil(1+\delta)L\rceil$ steps after $z$ tends to infinity. The number of fragments needed from any fixed finite periodic dictionary does likewise, counting an impossible representation as infinite.

**Proof.** The boundary extraction used in R1 remains valid at this exponent since $\mu<\lambda_*$. Set $a=J+r-\alpha L\ge-O(1)$. Applying the same forms to $x+1=2^JA$ and $y+1=3^r2^hB$ gives $\Pi\ll B^{-\mu}2^{-\alpha h-a}$. A strict negative power of $m$ would force the same finite-line contradiction, because $J>h$ excludes equality. Hence $\mu\log_2B+\alpha h+a\le o(L)$. In particular $r=L+o(L)$, $J=\mu L+o(L)$, $\log_2(x+1)=\alpha L+o(L)$ and $z+1=(1+o(1))m^{1+\lambda_*}2^{\mu a}$.

Subtract the actual initial-run correction from the prefix budget after reserving the terminal run. Writing $s=(2/3)^J$, the cited reset estimates give $C_{\rm pre}-1-1/x\le C_0m^{-1-\lambda_*}$ for a fixed $C_0$, $s/x\ll m^{-1-\lambda_*}$, and $C_J=1+(1-s)/x$. Thus $C_V-1\ll m^{-1-\lambda_*}$. The ordered affine sum gives $\sum_i2^{E_i-\mu i}=3z(C_V-1)\ll2^{\mu a}$. Substitution yields R4. A prefix of length $\ell$ with $j$ odd steps and an odd source still ahead has $\ell-\alpha j\le\log_2\sum_i2^{E_i-\mu i}=o(L)$ by the next summand. All fixed $dL$ prefixes here precede the first $m$, since $L=O(\log n)$ and $b\sim n/\alpha$. The correction bound and $c(v)\ge1/(4v)$ give the height claim. Also, for each fixed $0<\gamma<1/\nu$, the proportion of all middle indices with $E_i-\mu i\ge-\gamma L$ tends to zero: their number is at most $m^{\gamma+o(1)}$, whereas $b\asymp n\gg m^{1/\nu}$. The longer prefix starting at $x$ lasts $(\alpha+\delta)L+o(L)$, incompatible with bounded complexity by R2. Its states are distinct because a repetition would propagate to an earlier hit of $m$. This proves the fragment claim with its stated origin and duration. [MICA3/03 §§6, 10](../../../coordination/rounds/lr03/2026-12-04-lr03-MICA3-03-work.md) · [CHERT3/03 (35)–(38), including the rare low-growth cuts](../../../coordination/rounds/lr03/2026-12-04-lr03-CHERT3-03-work.md).

## LRNA-R5

**Proved.** **Bound Result.** In a chain of $b$ accelerated edges $2^{a_i}v_{i+1}=3v_i+1$ on distinct odd states, let $A>0$ bound their total source correction. Fix $0<\epsilon<1/16$. Outside the primes dividing $6F$, with $\omega_{\ge5}(F)=o(\log b)$, there are, for large $b$,

```math
k=\lfloor(1/16-\epsilon)\log_2 b\rfloor
\quad\text{independent ordinary valuation vectors on states of height }\gg b/A,
\quad\text{pairwise separated by }\gg_\epsilon b/\log b\text{ steps}.
\tag{LRNA-R5}
```

Independence is over $\mathbb Q$ on the **same selected visits**. On R4's first $dL$ physical steps this gives at least $(1/16-\epsilon)\log_2 L-O_d(1)$ independent states of height $\gg_d m^{1+\lambda_*}L$, separated by $\gg_{d,\epsilon} L/\log L$ steps, with $\omega_{\ge5}(F)=o(\log L)$. On a complete retained path with fixed odd multiplicity cap $M$, there are at least $(1/16-\epsilon)\log_2 n-O_M(1)$ such states of height $\gg_{\sigma,\kappa,M}\max(n/\Lambda,n^{1/\sigma})$, separated by $\gg_{\epsilon,M} n/\log n$ steps. Here $\sigma$ is as in R3 and any $F$ polynomial in $n$ is allowed.

**Proof (ZIRCON3).** Alternate $2k$ windows and buffers of $w=\lfloor b/(4k)\rfloor$ edges. At least $k$ windows spend at most $A/k$. By $c(v)\ge1/(4v)$, in each of these a sufficiently small constant $c$ leaves at most $w/4$ sources below $cb/A$. Discard both incident edges of a low source and allow for the uncharged right endpoint and a possible initial source divisible by three. There remain $\gg w$ distinct high-edge pairs $(2^{a_i}v_{i+1},-3v_i)$ satisfying $X+Y=1$. If the rank of endpoint vectors away from 2 and 3 is $d'$, the pairs lie in a multiplicative group of rank at most $2d'+2$. The bound $2^{8r'+8}$ at rank $r'$ gives $d'\ge(\log_2 w)/16-O(1)$. Deleting the $\omega_{\ge5}(F)$ prime rows leaves at least $k$ dimensions per good window. Select one vector from each outside the span of the preceding choices. The buffers guarantee separation. [Beukers–Schlickewei, Theorem 1.1](https://webspace.science.uu.nl/~beuke106/s-units.pdf).

For the first window from $z$, R4 gives $\Theta_d(L)$ odd sources and the budget of the entire middle. For the multiplicity version, the initial distinct odd prefix has at least $u/M$ sources. R3's correction tail gives $\Omega=O_M(1)$, and $\kappa\Lambda\le\Omega\le(2-\kappa)\Lambda$ gives $u=n/\alpha-O_{M,\kappa}(1)$. In the chain of $b\asymp_M n$ edges, the number of sources below $\max(cb/\Omega,c_\sigma b^{1/\sigma})$ is at most $b/64$ by the correction bound and the occupancy estimate in R3, choosing the constants small enough. At least $k$ windows then have at most $w/4$ low sources. The rank selection applies to those very windows. [ZIRCON3/03 §§6, 10–11](../../../coordination/rounds/lr03/2026-12-04-lr03-ZIRCON3-03-work.md).

For a second **ordinary** contact $p\mid v_i,v_j$ at the ends of a connector of length $\ell$ with $q$ odds, $p\mid\rho(U)=2^\ell v_j-3^q v_i$. Its log correction is at least $1-e^{-\Omega_U}=\rho(U)/(2^\ell v_j)\ge 2^{-\ell}/(v_j/p)$. A mixed contact yields divisibility of a shifted numerator and requires a separate cost estimate. The independent minor implies distinct prime representatives. It does not force a second contact or a cost exceeding the remaining allowance.

## Open boundary

At $\lambda_*$ the two-end estimate loses its strict power saving. GARNET3 §3 gives a symbolic parity sequence with positive drift, many odd visits and changes of run, yet a bounded ordered correction sum. Realizing the first hit of the prescribed $m$ from the original integer entrance with one fixed miss constant, the original counts and band is open at growing length. The general case includes slow approach to one third from below, several substantial visits, fully diffuse correction near zero detuning, and growing repetitions of a possible cycle. R3 is an equivalence to open dynamical assertions. None of these results supplies a numerical cutoff on the 485/306 row. [Review and evidence dispositions](../../../coordination/rounds/lr03/2026-12-06-lr03-GARNET3-01-rev.md).
