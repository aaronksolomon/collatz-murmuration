# SR03 — Native exchange and root conditioning

2026-11-18. Canonical integration of independently reviewed SR03 statements.
This file follows the [Research Results File Standard](../../../../results-file-standard.md).
Signed native-pair interfaces with attribution to OSI-B/C, RWZ and classical antichain bounds.
Source-preserving equation tags are retained; theorem IDs below are canonical.
[Adoption, independent reviews and dispositions](../../../coordination/rounds/sr03/2026-11-18-sr03-CPR1-10-int.md).

## Common Result Context

Binary words are chronological shortcut branches on positive integers.
The two named B1 blocks each have eight bits and **five odd steps**.
Native entrance, endpoint and rational root belong to the same word;
real controls or separate marginal choices do not meet this context.

<a id="srnc-r1"></a>
## SRNC-R1 — Signed exchange of two actual native paths

**Status: Proved.**

Use chronological shortcut branches $T_0(x)=x/2$, $T_1(x)=(3x+1)/2$.
Fix $n,u\ge1$, $D=2^n-3^u>0$, a complete family of pairwise disjoint
eight-bit slots, each either
$A=11101001$ or $B=11100101$, and all other physical bits fixed.
The slots have common start times $j_i$ and odd counts $a_i$ before the slots;
they preserve both $n$ and $u$ and the outside bits. For *each* orientation
choose any actual **positive integer native entrance** $z_w$, including
arbitrary ordinary lifts by $2^n$, and take its **actual** time-$n$ endpoint
$y_w=T_w(z_w)$. Let
$\rho_w$ be its affine numerator and $\xi_w=\rho_w/D$ its positive rational
fixed point. This theorem does **not** assume a cyclic return, least period,
full-$D$ neutrality, or even coprimality of $(n,u)$.

For distinct orientations $w,w'$, let $I$ be the changed slots and let $i_-,i_+$
be their earliest and latest changed slots. Put
$p=j_{i_-}+4$, $A_+=a_{i_+}+4$, $L=j_{i_+}-j_{i_-}$,
$\Delta z=z_{w'}-z_w$ and $\Delta y=y_{w'}-y_w$.
The imported OSI-B1 block numerators have difference $48$ and imply

```math
\Delta\rho=\sum_{i\in I}\varepsilon_i2^{j_i+4}3^{u-a_i-4},
\quad \varepsilon_i\in\{-1,1\},\qquad
v_2(\Delta\rho)=p,\quad v_3(\Delta\rho)=u-A_+.
\tag{SRNC-P1}
```

The unique earliest summand is of smallest dyadic valuation; the unique
latest is of smallest ternary valuation. Since $p<n$ and $0\le u-A_+<u$,
the **same two native affine equations** give

```math
\boxed{v_2(\Delta z)=p,\qquad v_3(\Delta y)=u-A_+.}
\tag{SRNC-P2}
```

**Proof:** subtract
$2^n y_w=3^u z_w+\rho_w$ from its primed copy.
Modulo $2^n$ the odd factor $3^u$ transfers the first exact valuation
to $\Delta z$. Modulo $3^u$ the factor $2^n$ transfers the second exact
valuation to $\Delta y$. Both differences are nonzero; changing lifts
adds a multiple of $3^u$ to each endpoint and cannot remove that valuation.
Therefore two distinct fiber members **cannot share the selected endpoint
at this same $n$-step cut**. Do not generalize to arbitrary equal-signature
words or a later separately encoded continuation: outside this family
$100$ and $001$ have distinct native starts $5,4$ but a shared endpoint $2$.

The signed residual multiplier need not be one. Writing
$\Delta\rho=2^p3^{u-A_+}C$ with $\gcd(C,6)=1$, define
$S=|\Delta z|$, $t=|\Delta\rho|/3^u
=[(2^n-3^u)/3^u]\,|\Delta\xi|$ and
$r_+=2^{j_{i_+}+4}/3^{A_+}$.
The ordinary integer carry is nonzero:

```math
3^{A_+}\Delta z+2^p C=2^n\ell,\quad \ell\in\mathbb Z\setminus\{0\},
\qquad
\boxed{2^L S(S+t)\ge 2^n r_+.}
\tag{SRNC-P3}
```

Indeed $\ell=0$ would force $3\mid C$; then
$2^n\le 3^{A_+}(S+t)
=2^{L+p}(S+t)/r_+\le 2^L S(S+t)/r_+$.
The last inequality is the **exact** valuation $v_2(\Delta z)=p$.
The factor $2^L$ must not be dropped in the multisite case.

**Additional height-two phase hypothesis.** Suppose every family word
has one common feasible phase $\phi\in[0,3)$, at
$\lambda=n/u\in[\log_2 3,5/3]$.
The imported OSI-B1 interval at each slot is

```math
\phi-5+(a_i+2)\lambda<j_i
 \le\phi-7+(a_i+4)\lambda.
\tag{SRNC-P4}
```

If for these **same** two native paths
$|\Delta z|\le H$, $|\Delta y|\le J$, with $H,J>0$,
then the binary and ternary valuations in (P2) imply
$p\le\log_2H$ and $u-A_+\le\log_3J$.
The last-slot phase lower bound yields
$j_{i_+}+4>n-\lambda\log_3J-(2\lambda+1)$.
Subtracting $p$ gives

```math
\boxed{
L>n-\log_2H-\frac{\lambda}{\log_2 3}\log_2 J-(2\lambda+1).
}
\tag{SRNC-P5}
```

**Bound Result.** The span statement is **finite and conditional**: it controls the physical
distance between the first and last changed slot starts, not their number.
If instead **both** sources obey $z_w,z_{w'}\le H$
and **both** positive roots obey $\xi_w,\xi_{w'}\le R$,
the actual endpoints satisfy
$0<y_w,y_{w'}\le Y=(3^u/2^n)H+(D/2^n)R$;
hence (P5) applies with $J=Y$. This is a **joint ordinary
source/root rectangle**, not an assumed independence law.

For the following asymptotic corollary fix $\nu=4.1163051+\sigma$, $\sigma>0$,
with the unevaluated positive constant of [SRRP.LG](SR02-return-precision-results.md).
Under one fixed $\epsilon>0$, a sequence $n\to\infty$ of such common-phase
fibers with two actual members each satisfying
$|y-z|\le z^{1-\epsilon}$ inherits from the geometric numerator
envelope and the adopted SRRP.LG separation
$\xi=O(n^{\nu+1})$ and $z=O_\epsilon(n^P)$,
$P=\max(\nu+1,\nu/\epsilon)$.
Then (P5) yields $L\ge n-O_\epsilon(\log n)$, and the changes reach within
$O(\log n)$ of both ends. **No two-member existence claim is made.**
This polynomial scale is an inherited SRRP/geometric resource and its
unevaluated constant is retained. The original local-address-minimum
corollary is a one-slot consumer of SRRP-R2, not a further independent
theorem.

**Priority/novelty scope.** OSI-B1 (Weaver, rStation 132/v2) owns the block
exchange, OSI-C1/C2 (Merle–Macindoe L-A5) the adjacent-transfer algebra,
and [RWZ-R6/R7](../../root-word-zero-exclusion/results/root-word-zero-exclusion-results.md)
already own first/last edge divisibility, a positive neutral multiplier
budget and the $n-O(\log n)$ boundary-span *phenomenon* on the appropriate
neutral-filter/height-two overlap. The retained delta is the **signed,
nonneutral, actual-native pair** with exact terminal valuation, arbitrary
lifts and simultaneous entrance/endpoint/root rectangles. It does
not subsume the RWZ neutral-filter theorem. The RWZ-R31/XRS-R25 cyclic
mechanical-reference edit statistic is not the fixed-cut $L$ above.
External priority of this exact formulation remains unverified.

<a id="srnc-r2"></a>
## SRNC-R2 — Conditional character bound on a fixed root interval

**Status: Proved conditional.** **Bound Result.**

Use a **complete** OSI-B2 record fiber of $s$ fair A/B orientation bits,
odd initial source, fixed $(n,u)$ with $D>0$, and root charges
$d_i=2^{j_i+4}3^{u-a_i-4}/D>0$.
The exact least positive native representatives retain modular wrapping:
$r_\epsilon=[-3^{-u}\rho_\epsilon]_{2^n}$.
The reviewed fixed-phase control chooses groups of 16 eight-bit blocks,
$Z_iA^{15}$, $Z_i\in\{A,B\}$, with
$(n,u)=(128m,80m)$ and one feasible phase interval $[3/5,9/5)$.
Write $R=(243/256)^{16}<1/2$ and
$c=(48/243)R$, $C=c/(1-R)$.
The fixed event $\xi\le347/13+C/2$ selects **exactly** the final
orientation bit zero, with probability $1/2$, while an explicitly
specified odd-numerator source character at conductor exponent
$128(m-1)+5$ has unconditional mean zero and conditioned modulus
greater than $1-\pi^2/24>1/2$.

**Scope and proof:** each root charge is positive; the last charge
exceeds half the full root-charge sum because $R<1/2$.
Fixing that bit deletes the unique zero cosine in the complete
character product. Its numerator and conductor are exactly
$h=3^{80(m-1)+4}$ and $k=128(m-1)+5$.
The ordinary wrap is a multiple of $2^n$, hence invisible modulo $2^k$.
The example is *not* within OSI-B3's specified small-frequency/mark-abundance
transfer and is already eliminated as a precision adversary by the
contracting-dictionary SRRP-R9: its roots lie between 26 and 27,
its ordinary least sources grow and relative endpoint gap tends to one.

For integer character numerator $h$ and conductor exponent $1\le k\le n$,
the **finite replacement** selects before orientation exposure a fixed
real root interval $I$ with event mass $p_I>0$ and a nonempty
resampling-coordinate set $G$ with $N=s-|G|\ge1$.
Put $W_G=\sum_{i\in G}d_i$,
$d_{\min}=\min_{i\notin G}d_i>0$,
$B_N=2^{-N}\binom{N}{\lfloor N/2\rfloor}$, and
let $b_I\le2$ count finite endpoints (two if needed for a point interval).
Then

```math
\beta_G=\min\left\{1,\,
b_I\bigl(1+\lceil W_G/d_{\min}\rceil\bigr)B_N
\right\},\quad
C_G(h,k)=\prod_{i\in G}
\left|\cos(\pi h\Delta r_i/2^k)\right|,
\tag{SRNC-P6}
```

```math
\boxed{
\left|\mathbf E(e^{2\pi i h r/2^k}\mid\xi\in I)\right|
\le\min\{1,C_G(h,k)+\beta_G/p_I\}
},\quad 1\le k\le n.
\tag{SRNC-P7}
```

Here $\Delta r_i$ is a modular increment; it is **not** a fixed ordinary
increment without wrap. **Derivation:** freeze the bits outside $G$.
An entire $G$ cube inside $I$ keeps the exact cosine product; an empty
cube contributes zero. A partial cube's *closed root span meets* a finite
interval endpoint, including equality and point intervals.
The positive-weight subset sums of the outside bits in a half-open
interval of width $d_{\min}$ form an antichain.
The classical Sperner/Littlewood–Offord bound and an endpoint cover
give $\beta_G$; dividing the character's unnormalized event expectation
by $p_I$ gives (P7). The underlying antichain argument belongs to
P. Erdős, *On a lemma of Littlewood and Offord* (1945), Theorem 1;
this specialization is not claimed as a new anti-concentration theorem.

If $b_I\ge1$, the **reported numerical bound** obtained using
$\beta_G$ is at least $1/(s+1)$, for every admissible $G$.
Substituting only these nonnegative per-frequency values into the
specified usual Erdős–Turán $1/h$ certificate cannot prove
$o(H/2^n)$ discrepancy for polynomial $H$.
This is **not** a lower bound on the actual conditional character,
boundary mass or discrepancy, nor a prohibition on other methods.
A genuine power-precision event also centers its root window at the
**varying** native address, whereas (P7) requires a record-fixed interval.
Do not promote (P7) as a solution to source/root independence.


## Open boundary

The pair theorem concerns the specified complete disjoint B1 fiber, not all
words of the same length and weight. The conditional character statement uses
a record-fixed root interval, not a window centered on the varying address.
Neither supplies a precise-return pair or an unconditional distribution law.

## Source and review map

Derived from [2026-11-16-sr03-QUARTZ3-04-prop.md](../../../coordination/rounds/sr03/2026-11-16-sr03-QUARTZ3-04-prop.md), with exact source
pins, independent delta review and integration changes recorded in the adoption
receipt above. Historical proposals and reviews remain frozen. No external
priority claim or generic cycle exclusion is asserted.
