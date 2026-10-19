# Proposed AOP corollary — first actual loss on a prescribed native/PIN root

**Destination:** after AOP-R60 in direct-exclusion/actual-orbit-packing/results/AOP-integrality-results.md. Codex assigns the canonical identifier. Not adopted. Source: OTTER15B/01 §§1–2,4 (Git blob d7e0ae38be793ef1b55f3c6096dabc7ad3d0dde6); supporting ufloss-support.txt (blob 0144e7a2bf72b7f006327bebc11c1d519afaf2f6); independent ufloss-review.txt and assembly-review.txt (blobs 58d6d375188ace7c2f4b7fbf02054c6905e3681f and 393225c02e6d0751eeca790525108be3dc421f8b). Attained UF2 root supplied by ORCA15/02, blob 851bcb2023128eed9896c7ede5bde81fd57f2e26. Changed export requires noncoauthor review.

**Statement.** Fix a canonical positive exponent word with $u<n<2u$, cumulative exponents $E_j$, mechanical $m_j=\lfloor jn/u\rfloor$, heights $L_j=m_j-E_j\ge0$, and $D=2^n-3^u>0$. Write $q_j=\rho_j(e)/D$, $M=\rho_{\rm mech}/D$, and $U_j=2^{L_j+1}M$. Canonical legality forces $e_0=1$. For any positive odd ordinary root $x_0$ with nonzero reference defect $A=Dx_0-\rho_0$ and $v=\nu_2(A)$, its actual orbit follows the initial $j$ prescribed odd exponents exactly if and only if $E_j<v$. Its first wrong outgoing exponent is at the unique zero-based phase $j$ with $E_j<v\le E_{j+1}$, when such a phase occurs. If $v<E_{j+1}$ the actual exponent is $v-E_j<e_j$; at equality it strictly exceeds $e_j$. If $A=0$, the ordinary root equals the rational periodic reference and its periodic itinerary is retained. Furthermore every prescribed affine prefix from any licensed $0<x_0\le M$ obeys $0<x_j\le2^{L_j}X_j^{\rm mech}<U_j$, where $M\le X_j^{\rm mech}<2M$. Hence original upper-cap failure cannot precede the first wrong exponent of a still-matching actual root; lower basin needs a separate guard.

For incoming depth $p\ge0$, put $W=4\cdot3^p$, $g=\gcd(D,\rho_0)$, and $d_{\rm rat}=D/g$. Assume $0<\eta=n-u\log_2 3\le1$. Every positive nonreference ordinary start $r\equiv q_0\bmod W$ with $|r-q_0|\le W$ loses a prescribed exponent during its FIRST turn. In particular the ORCA UF2 family freezes the greatest member $a_0<q_0$ of this native/PIN class, and every family parameter shares that actual first-turn loss. Under the UF2 lower-basin hypotheses, writing $\kappa=1/[3(2^\eta-1)]>T+W$, all actual sources through the first wrong step satisfy $T<\kappa-W<x_j<q_j<U_j$. Independently assigned pasts at other centers are not glued. A different nonreference start in the same incoming class that follows a full period needs at least $g/[2(1-2^{-\eta})]$ native-class spacings from $q_0$; changing $a_0$ by $kW$ requires $|k|\ge g/[2(1-2^{-\eta})]-1$. The ordinary periodic-reference case $r=q_0$ is EXEMPT; it can be only one spacing above $a_0$ and supplies a genuine periodic itinerary.

**Proof.** While exponents agree,
$D(x_j-q_j)=3^j(Dx_0-\rho_0)/2^{E_j}$.
The binary valuations of the two terms of the next numerator are $e_j$ and $v-E_j$. Their unequal valuations take the minimum; equal odd units add to a strictly higher valuation, proving the first-loss clock. The normalized mechanical recurrence for $z_j=2^{-L_j}x_j/X_j^{\rm mech}$ is
~~~math
z_{j+1}=\frac{3X_j^{\rm mech}}{3X_j^{\rm mech}+1}z_j+
\frac{2^{-L_j}}{3X_j^{\rm mech}+1}.
~~~
It preserves $0<z_j\le1$ from $x_0\le M$ and proves the upper caps along matching prefixes. The nearest-class condition gives nonzero integer
~~~math
c(r)=\frac{Dr-\rho_0}{gW},\qquad
0<|c(r)|\le d_{\rm rat}.
~~~
Since $e_0=1$, a matching $j$-prefix requires $2^{E_j-1}\mid c(r)$. A full turn would require $2^{n-1}\le d_{\rm rat}$, impossible because $0<\eta\le1$ implies $D<2^{n-1}$. The same defect calculation yields the stated native-class radius for an arbitrary nonreference full-turn replacement. For the UF2 nearest lower root $q_0-a_0\le W$, positivity of affine prefixes gives $x_j/q_j\ge a_0/q_0>1-W/\kappa$, and $q_j>\kappa$, proving the stated basin and upper caps up to the wrong source. QED.

**Disposition:** The native clock and denominator are inherited AOP-R60/MIX3 resources. This export proposes ONLY their scoped attained UF2-family consequence and phase-cap priority as dependent corollaries. It does NOT provide the full original indexed joins or an exact product-one integer point, and does not cover a genuine cycle's unselected root.