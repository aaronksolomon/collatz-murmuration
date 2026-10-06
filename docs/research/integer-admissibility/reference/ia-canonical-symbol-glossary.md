# Integer Admissibility Canonical Symbol Glossary

Date: 2026-07-27; maintained through 2026-09-03

Status: sole maintained canonical symbol registry for current and new Collatz research

## Purpose And Scope

This is the canonical notation registry for the integrated IA spine, current
post-integration result layers, and persistent objects admitted by the Phase C
historical companions. It presents each mathematical object and definition
before its notation so that notation remains subordinate to mathematical
meaning rather than historical spelling.

The integrated [`ia-canonical-results.md`](../results/ia-canonical-results.md) and every
current result layer created after its frozen integration boundary use this
registry. The Phase C
[`ia-canonical-historical-results.md`](../results/ia-canonical-historical-results.md)
uses existing canonical notation where translation is exact and defines
selector- or grammar-local objects in place. The complete typed audit and
RT/RE disposition of all 60 historical rows is recorded in
[`canonical-historical-symbol-translation.md`](../canonical-results-consolidation/reference/canonical-historical-symbol-translation.md).
The frozen project glossary and historical source files retain their original
notation for provenance. Historical aliases here are migration notes rather
than authorization for inferred replacement.

New persistent symbols are added only here. A current result may introduce a
theorem-local abbreviation when it is explicitly defined and does not collide
with a reserved persistent base; such an abbreviation need not be promoted.

The governing rules are:

1. one persistent base glyph denotes one semantic family;
2. decorated forms share a base only when an explicit map, reindexing, factorization, or specialization relates them;
3. secondary scalar invariants use descriptive operators when a new glyph would add no structure;
4. standard expressions are preferred when a persistent alias is unnecessary;
5. theorem-local variables remain local and cannot reuse a reserved persistent base in the same statement or proof block; and
6. a symbol enters the global canonical glossary only when it is foundational shared scope or is referenced across multiple live canonical result families. Repeated use inside one `IA-Rk` family creates family-local notation, not another global canonical object.

## Coordinate Indices, Indeterminates, And Residues

### Coordinate Indices

| Object | Definition or domain | Canonical notation |
|---|---|---|
| Physical phase | Element of $\mathbb Z/n\mathbb Z$ | $j$ |
| Temporal odd-step or bridge phase | Element of $\mathbb Z/u\mathbb Z$ | $t$ |
| Knight rank | Element of $\mathbb Z/u\mathbb Z$ after the canonical Knight permutation | $r$ |
| Sheet index | Element of $\mathbb Z/d\mathbb Z$ | $s$ |
| Contracted source or span index | Index in the ordered occupied-source set | $i$ |
| Bridge superlevel | Positive height level in the layer decomposition | $h$ |
| Rational prime | Prime divisor or theorem-local rational prime | $p$ |
| Prime-power depth | Valuation depth, normally with $p^e\parallel D$ | $e$ |
| Other theorem-local integers | Locally declared integers with explicit domains | $k,\ell,m$ |

The letters $j,t,r,s,i,h,p,e$ are not interchangeable generic indices in canonical prose.

The polynomial-coordinate namespace is fixed: $X$ is the coprime repayment indeterminate, $Y$ is the reduced Knight coordinate, and $S$ is the sheet coordinate. A theorem-local change of indeterminate must be explicit rather than inferred from context.

### Residue, Reduction, And Coefficient Conventions

For every positive integer $m$ and integer $x$, the scalar bracket

```math
[x]_m
\in
\{0,\ldots,m-1\}
```

denotes the unique least nonnegative residue congruent to $x$ modulo $m$.

The centered representative is a distinct operator:

```math
\operatorname{cent}_m(x)
:=
\text{the unique }c\in\mathbb Z
\text{ such that }
c\equiv x\pmod m
\text{ and }
-\frac m2<c\le\frac m2.
```

For even $m$, the endpoint class is represented by $+m/2$, not $-m/2$. For odd $m$, this reduces to the usual symmetric interval $\{-(m-1)/2,\ldots,(m-1)/2\}$.

These scalar conventions are distinct from polynomial notation. The expression $[F]_{P_i}$ denotes the unique degree-bounded representative of $F$ modulo the monic polynomial $P_i$; $[F]_{X^u=2}$ is the same reduction written by its defining relation; and $[X^r]F$ denotes coefficient extraction. None of these polynomial brackets is a scalar residue operator.

## Row Arithmetic

| Object | Mathematical definition | Canonical notation | Historical alias or disposition |
|---|---|---|---|
| Row | Length and odd-step count | $(n,u)$ | Retained |
| Zero-step count | $z:=n-u$ | $z$ | Retained |
| Sheet divisor and reduced row | $(n,u,z)=d(n_0,u_0,z_0)$ with $d=\gcd(n,u)$ | $d,n_0,u_0,z_0$ | Retained |
| Full row determinant | $2^n-3^u$ | $D$ | Retained |
| Reduced dyadic and ternary powers | $2^{n_0}$ and $3^{u_0}$ | $\mathsf U,\mathsf V$ | Retained; bare persistent $U,V$ are prohibited in the same sheet-theory block |
| Reduced determinant | $\mathsf U-\mathsf V$ | $D_{\mathrm{red}}$ | $D_0$ |
| Sheet cofactor determinant | $D/D_{\mathrm{red}}=\sum_{s=0}^{d-1}\mathsf U^s\mathsf V^{d-1-s}$ | $D_{\mathrm{cof}}$ | $S_d$ |
| Determinant factorization | $D=D_{\mathrm{red}}D_{\mathrm{cof}}$ | No additional symbol | Explicit identity |
| Universal Collatz slope | $\log_2 3$ | $\lambda_3$ | Retained |
| Additive row separation | $n-u\lambda_3$ | $\varepsilon_{n,u}$ | Total row excess |
| Multiplicative row expansion | $2^n/3^u=2^{\varepsilon_{n,u}}$ | $\Lambda_{n,u}$ | Retained |
| Separation per odd step | $\varepsilon_{n,u}/u=n/u-\lambda_3$ | $\bar\varepsilon_{n,u}$ | Normalized row excess |
| Natural-log separation | $n\log2-u\log3=(\log2)\varepsilon_{n,u}=\log\Lambda_{n,u}$ | No persistent symbol | Historical $\mathcal L_{n,u}$ becomes an explicitly defined theorem-local abbreviation when needed |
| Per-odd-step expansion | $\Lambda_{n,u}^{1/u}=2^{\bar\varepsilon_{n,u}}$ | No persistent symbol | Historical bare $\eta$ retired |
| Normalized determinant gap | $D/2^n=1-\Lambda_{n,u}^{-1}=1-2^{-\varepsilon_{n,u}}$ | No persistent symbol | Historical bare $\delta$ retired |

## Word, Cylinder, Gap, Lift, And Carry Data

For a rooted parity word $w=(w_j)_{j\in\mathbb Z/n\mathbb Z}$, use the branch maps $T_0(x)=x/2$ and $T_1(x)=(3x+1)/2$. Let $R=(R_j)_j$ be its canonical least parity-cylinder residue profile, let $X=(X_j)_j$ be its rational fixed-point profile, and define the canonical physical carry representative $\kappa=(\kappa_j)_j$ by

```math
R_{j+1}
=
T_{w_j}(R_j)
+
\kappa_j2^{n-1}.
```

| Object | Mathematical definition | Canonical notation | Historical alias or disposition |
|---|---|---|---|
| Rooted parity word and necklace | Binary rooted word and its cyclic rotation class | $w,[w]$ | Retained |
| Temporal zero-gap word | $g_t$ is the number of zero steps following temporal odd step $t$; when the bridge coordinates below are declared, equivalently $g_t=a_t+L_t-L_{t+1}$ | $\mathbf g=(g_t)_{t\in\mathbb Z/u\mathbb Z}$ | $\boldsymbol\gamma=(\gamma_t)_t$ |
| Cyclic past zero-gap block | Length-$s$ block immediately preceding temporal phase $t$ | $\operatorname{Past}_s(\mathbf g;t):=(g_{t-s},\ldots,g_{t-1})$ | RWZ-R2; received $B_s(t)$ is not retained because $B$ is used for coarea and boundary families |
| Cyclic zero-gap factor complexity | Number of distinct cyclic past blocks of length $s$ | $p_{\mathbf g}(s):=\#\{\operatorname{Past}_s(\mathbf g;t):t\in\mathbb Z/u\mathbb Z\}$ | RWZ-R3; word-indexed to avoid collision with prime $p$ |
| Physical lift coordinate | $\upsilon_j:=(X_j-R_j)/2^n$, so $X_j=R_j+2^n\upsilon_j$ | $\upsilon_j$ | Retained; historical closure gap is the derived value $-2\upsilon_j$ |
| Canonical carry representative | The vector determined by the displayed parity-cylinder recurrence | $\kappa=(\kappa_j)_j$ | Concrete representative, not the cokernel class $\mathfrak c(w)$ |
| Gap-compressed carry | $\kappa_{j_t}+\sum_{\ell=1}^{g_t}2^\ell\kappa_{j_t+\ell}$ across odd step $t$ and its following zero gap | $\widehat\kappa_t$ | Exact compression of $\kappa_j$, not a second carry class |
| Translation numerator of a rooted word, bridge, or gap word | The established integral translation numerator evaluated on the declared rooted object; $\rho(L)$ is the numerator of the rooted word reconstructed from $L$ and is not rerooting-invariant | $\rho(w),\rho_j(w),\rho(L),\rho_i(\mathbf g)$ | $F(L),F_i(\mathbf g)$ migrate into the $\rho$-family after argument checks |
| Exact binary cylinder pair | For a binary block $W$ of length $N$, the least entrance $\operatorname{ent}(W)\in[0,2^N)$ and endpoint $\operatorname{end}(W):=T_W(\operatorname{ent}(W))$ | $\operatorname{Cyl}(W):=(\operatorname{ent}(W),\operatorname{end}(W))$ | RBN-R1 family-local; historical $\mathcal C(W)=(R(W),H(W))$ is retired in live migration |

If $j_t$ is the physical position of temporal odd step $t$, then

```math
j_{t+1}-j_t
=
1+a_t+L_t-L_{t+1}
=
g_t+1.
```

Thus $g_t$ counts only the zero steps after odd step $t$, whereas the physical segment from odd phase $t$ to odd phase $t+1$ has length $g_t+1$. In particular, $g_t=0$ means $j_{t+1}=j_t+1$: the two odd phases are consecutive, and the intervening physical segment has length $1$.

## Bridge And Coordinate Realizations

| Object | Mathematical definition | Canonical notation | Historical alias |
|---|---|---|---|
| Temporal canonical bridge | Legal bridge height vector in temporal order | $L=(L_t)_{t\in\mathbb Z/u\mathbb Z}$ | Retained |
| Mechanical increment word | $\left\lfloor (t+1)z/u\right\rfloor-\left\lfloor tz/u\right\rfloor$ | $a=(a_t)_t$ | Retained |
| Temporal bridge-change count | Number of cyclic temporal edges on which the bridge height changes | $\operatorname{chg}(L):=\#\{t:L_t\ne L_{t+1}\}$ | RWZ-R3; replaces received $\eta(L)$, which conflicts with retired expansion notation |
| Common-clock zero-prefix coordinate | $U_t-L_t=\sum_{s=0}^{t-1}g_s(L)$ for displayed $0\le t\le u$ | $\mathfrak p_t(L)$ | GES-R1; avoids bare $P_t$, which is reserved elsewhere for a suffix multiplier |
| Legal-ideal Frobenius row edges | Least legal-ideal coordinate and greatest ambient-staircase coordinate on row $b$ | $\ell_L(b):=\min\{a:(a,b)\in I(L)\}$; $r_F(b):=\max\{a_i:b_i\ge b\}$ | RWZ-R6; received bare $\ell_b,r_b$ are typed by the truncating ideal and generated filter |
| Actual filter occupied rows and extrema | Nonempty legal-ideal Frobenius rows where $\ell_L(b)\le r_F(b)$ and their highest/lowest coordinates | $\mathcal R_L:=\{b:\exists a\ (a,b)\in I(L)\}$; $\mathcal B_F:=\{b\in\mathcal R_L:\ell_L(b)\le r_F(b)\}$; $b_{\mathrm{top}}(F):=\max\mathcal B_F$; $b_{\mathrm{bot}}(F):=\min\mathcal B_F$ | RWZ-R6; `top` and `bot` prevent reversal of the decreasing Frobenius $b$-coordinate |
| Monotone filter cap profile | Largest generator $a$-coordinate active by temporal phase $t$ | $\operatorname{cap}_F(t):=\max(\{a_i:u-b_i\le t\}\cup\{0\})$ | RWZ-R7; replaces received $A_t$, which conflicts with the anchored ideal polynomial $A_I(Y)$ |
| Actual filter support endpoints | First and last temporal phases whose Frobenius rows meet the actual truncated filter | $t_{\mathrm{first}}(F):=u-b_{\mathrm{top}}(F)$; $t_{\mathrm{last}}(F):=u-b_{\mathrm{bot}}(F)$ | RWZ-R7; replaces received $t_-,t_+$ and distinguishes actual support from generator depth |
| Neutral-filter binary and ternary edges | Exact dyadic/common-prefix edge and bottom-row ternary divisor depth when $S_+(F)=mD$ | $\operatorname{edge}_2(F):=2+\nu_2(m)$; $\operatorname{edge}_3(F):=b_{\mathrm{bot}}(F)-1$ | RWZ-R6--RWZ-R7; the ternary edge is a divisor depth, not necessarily an exact valuation |
| Neutral-filter edge budget | Row- and generator-count-dependent upper bound for the binary--ternary edges | $\mathfrak B_k(n,u):=\log_2(k\Lambda_{n,u}/(\Lambda_{n,u}-1))$ | RWZ-R7; received $\mathfrak L_k$ is not retained because $L$ is the bridge family |
| Common-clock scaled odd state | $2^{\mathfrak p_t(L)}x_t(L)$ for a positive integer-admissible legal profile | $X_t^{\mathrm{clk}}(L)$ | GES-R1; scaled state, not a new Green operator and not the retired historical mechanical-response $Z$ |
| Global Green-crossing flux | $\sum_t2^t3^{u-1-t}f_t^{\mathrm{cr}}$ for an oriented pair in the GES-R3 envelope construction | $\Phi_{\mathrm{cr}}(M,L)$ | GES-R4; $D$-neutrality is a conditional branch, not part of the definition |
| Knight-ordered bridge | $L_r^{\mathrm K}:=L_{\pi(r)}$, where $\pi$ inverts $t\mapsto[tz]_u$ | $L_r^{\mathrm K}$ | $H_r^{\mathrm K}$ |
| Rooted reduced bridge on sheet $s$ | The endpoint-marked path $(L_t^{[s]})_{0\le t\le u_0}$ with $L_0^{[s]}=L_{u_0}^{[s]}=0$ in the proved reduced-block decomposition domain | $L^{[s]}$ | $K^{(j)}$ |
| Bridge height | $\max_tL_t=\max_rL_r^{\mathrm K}$ | $\operatorname{ht}(L)$ | $M(L)$ |
| Top-superlevel component count | Number of cyclic temporal components of $\{t:L_t=\operatorname{ht}(L)\}$ | $m_{\mathrm{top}}(L)$ | Received local $m$ is not used without the descriptive subscript |
| Coarea slack | For $H=\operatorname{ht}(L)$, $z+1-H-m_{\mathrm{top}}(L)$; by CTF-R15a it is also the unused-one count plus the excess lower-superlevel component count | $\operatorname{slack}_{\mathrm{co}}(L)$ | Received local $\varsigma$ |
| Exceptional top-arc count | Number of top-to-top arcs whose full CTF-R3 data are not the standard $(8,9,5)$ contraction with increment word $10$ and height pattern $H-1,H,H-1$ | $e_{\mathrm{exc}}(L)$ | Received local $e$ |
| Exceptional-skeleton rank | Vertex count after maximal standard-run contraction; equal to $e_{\mathrm{exc}}(L)$ by definition | $\operatorname{rank}_{\mathrm{exc}}(L)$ | “Rank” is combinatorial vertex count, not matrix rank |
| Positive-gap defect rank | Number of temporal odd phases with positive zero gap | $r_{\mathrm{def}}(L):=\#\{t:g_t>0\}$ | CTF-R19; received bare $K$ is retired and this rank is distinct from $\operatorname{rank}_{\mathrm{exc}}(L)$ |
| Positive-gap defect data | At cyclic positive-gap sites $\tau_i$, gap height, least-positive cyclic distance to the next such site, and following zero-run length | $h_i^{\mathrm{def}}:=g_{\tau_i}$, $d_i^{\mathrm{def}}\in\{1,\ldots,u\}$ with $d_i^{\mathrm{def}}\equiv\tau_{i+1}-\tau_i\pmod u$, $\ell_i^{(0)}:=d_i^{\mathrm{def}}-1$ | Positive-$D$ CTF crosswalk to NDC-R10's $h_i,d_i$; in rank one $d_i^{\mathrm{def}}=u$; received $\delta_i,\ell_i$ are not retained |
| Signed descent-return map | First return from one post-positive-gap odd magnitude to the next | $\Psi_s(r):=\operatorname{odd}(3^{\nu_2(r+s)}\operatorname{odd}(r+s)-s)$ for local $s=\operatorname{sgn}(D)$ | SDP-R2; excludes the negative terminal boundary $r=1$ |
| Signed tight-ray state | Unit-quotient state for the descent map | $\operatorname{Ray}_s(p):=2^p-s$ | SDP-R9 onward; replaces local $R_s(p)$, which collides with canonical cylinder residues and an existing source-local prefix sum |
| Tight-ray first-return exponent | Exponent of the first later signed tight ray met by the $\Psi_s$ orbit | $\operatorname{Ret}_s(p)$ when defined | Replaces local $\Phi_s(p)$, which collides with an existing CTF return map; the negative boundary may occur before a ray return |
| Descent-polygon exponent | Lifted-height exponent at positive-gap site $\tau_i$ | $E_i^{\mathrm{desc}}:=-uL_{\tau_i}-r_{\tau_i}$ | SDP-R3; increment $uh_i-zd_i$ |
| Laurent descent boundary | Positive-gap boundary compression of the lifted-height character | $\operatorname{Bd}_{\mathrm{desc}}(L;Y):=\sum_tY^{-uL_t-r_t}(Y^{ug_t}-1)$ | SDP-R3; equals $(Y^z-1)\mathcal P_L(Y)$ and is not a second obstruction |
| Positive sparse descent polynomial | Coefficient-positive coprime polynomial encoding the same boundary | $\operatorname{Poly}_{\mathrm{desc}}(L;X):=\sum_{t:g_t>0}2^{\operatorname{ht}(L)-L_t}(2^{g_t}-1)X^{u-r_t}$ | SDP-R7; received $F_L$ retired to avoid the translation-numerator family |
| Shifted defect state | Half of the actual odd state shifted by one at a positive-gap site | $W_i^{\mathrm{def}}:=(X_{\tau_i}^{\mathrm{odd}}+1)/2$ | CTF-R19; $2W_i^{\mathrm{def}}$ is NDC-R10's positive-sign shifted magnitude |
| Slack-localized gap mass and token set | Total gap mass on the CTF-R18a ascent and the transported $\{2,3\}$-unit occurrences in its contracted source | $G_I^{\mathrm{gap}}:=\sum_{j\in I}g_j$, $\mathcal T_I^{\mathrm{def}}$ | CTF-R18a/CTF-R19; ternary exponents distinguish source edges and binary exponents distinguish tokens on one edge |
| Full-lap defect source | Contracted source at defect root $i$ | $q_{\mathrm{lap},i}^{\mathrm{def}}:=DW_i^{\mathrm{def}}$ | Replaces the received $\Theta_i$, which conflicts with established interval-contraction notation |
| Linear Knight jump set | $\{r\in\{1,\ldots,u-1\}:L_r^{\mathrm K}\ne L_{r-1}^{\mathrm K}\}$ | $\operatorname{Jump}_{\mathrm K}^{\mathrm{lin}}(L)$ | Makes the plateau definition precise |
| Linear Knight plateau count | $1+\#\operatorname{Jump}_{\mathrm K}^{\mathrm{lin}}(L)$ | $\operatorname{plat}_{\mathrm K}(L)$ | $K(L)$ |
| Dyadic bridge-profile coefficient | $2^{\operatorname{ht}(L)-L_r^{\mathrm K}}$ | $v_r(L)$ | $d_r(L)$ |
| Dense bridge-profile polynomial | $\sum_{r=0}^{u-1}v_r(L)X^{u-1-r}$ | $\mathcal V_L(X)$ | Retained and clarified |
| Diagonal bridge gauge | $\operatorname{diag}(2^{L_0},\ldots,2^{L_{u-1}})$ | Use $\operatorname{diag}(2^L)$ directly | $D_L$ retired |
| Weighted bridge lattice | $\operatorname{diag}(2^{-L})\mathbb Z^u=\{y\in\mathbb Q^u:2^{L_t}y_t\in\mathbb Z\ \forall t\}$ | $\operatorname{Lat}(L)$ | $\Lambda_L$ |
| Mechanical rooted-loss weight | $2^{t+\lfloor tz/u\rfloor}3^{u-1-t}$ | $\omega_t$ | Retained and reserved for the rooted-loss weight family |
| Rooted mechanical loss | $\sum_{h\ge1}2^{-h}\sum_{t:L_t\ge h}\omega_t$ | $\Delta_{\mathrm{mech}}^{\mathrm{root}}(L)$ | $\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)$; `mech` names the mechanical baseline rather than the narrower AB presentation |
| Mechanical physical edit data | For $w_{\mathrm{mech}}:=w(0)$, the differing physical phases of $W$ and the minimum cardinality of a cyclic interval containing them | $\operatorname{Edit}_{\mathrm{mech}}(W):=\{i\in\mathbb Z/n\mathbb Z:W_i\ne(w_{\mathrm{mech}})_i\}$; $\operatorname{EditSpan}_{\mathrm{mech}}(W)$ | RWZ-R31/XRS-R25; replaces received $M=M_{n,u}$, $\operatorname{Edit}_M$, and $\operatorname{edspan}_M$, which collide with modulus and row-denominator notation |
| Mechanical bridge displacement band | Ordinary physical interval containing every moved mechanical one-position $m_t$ and displaced position $m_t-L_t$ for $L_t>0$ | $\operatorname{DispBand}_{\mathrm{mech}}(L):=\max_{L_t>0}m_t-\min_{L_t>0}(m_t-L_t)+1$ for $L\ne0$ | RWZ-R31 proper-loss family statistic; received $\operatorname{Band}_M$ is not retained |
| Mechanical inverse shift | Least positive physical shift whose multiplication by $u$ is $1$ modulo $n$ | $\operatorname{Shift}_{\mathrm{mech}}(n,u):=[u^{-1}]_n$ | RWZ-R32; replaces received $\iota_{n,u}$, which collides with live typed $\iota$ uses |
| Mechanical deleted-edge interval and phase graph | Root-anchored starts whose length-$\ell$ windows meet physical boundary bits $0$ or $n-1$, and the inverse-shift graph with exactly those outgoing edges deleted | $\mathcal B_\ell^{\mathrm{mech}}:=\{n-\ell,\ldots,n-1,0\}$; $\mathcal G_\ell^{\mathrm{mech}}$ | RWZ-R32; graph components are exactly the length-$\ell$ mechanical factor fibers |
| Edit start shadow and clean starts | Starts whose length-$\ell$ windows meet $E$, and starts whose windows contain no mechanical edit of $W$ | $\operatorname{Sh}_\ell(E)$; $\operatorname{Clean}_\ell(W):=(\mathbb Z/n\mathbb Z)\setminus\operatorname{Sh}_\ell(\operatorname{Edit}_{\mathrm{mech}}(W))$ | XRS-R26 pathwise partial-transversal theorem |
| Support-derived transport band and shadow | For temporal support component $[a_i,b_i]$, the physical edit cover and the union of its length-$\ell$ start shadows | $\mathcal J_i^{\mathrm{tr}}(L):=[m_{a_i}-1,m_{b_i}]$; $\mathcal A_\ell^{\mathrm{tr}}(L):=\bigcup_i\operatorname{Sh}_\ell(\mathcal J_i^{\mathrm{tr}}(L))$ | XRS-R26; covers the actual edits but intentionally discards interior height and cancellation data |
| Central transport-band defect | Total excess, beyond one per mechanical factor path, of starts outside the support-derived transport shadow | $\operatorname{CentBandDef}_\ell(L):=\sum_{\mathcal C\in\pi_0(\mathcal G_\ell^{\mathrm{mech}})}(|\mathcal C\setminus\mathcal A_\ell^{\mathrm{tr}}(L)|-1)_+$ | XRS-R26 proper-loss displayed-row exclusion statistic |
| Rooted phase-cover carrier | Exact labeled transport-shadow incidence in every rooted mechanical factor component, optionally enriched by temporal support | $\operatorname{PhaseCov}_\ell(L):=(\mathcal A_\ell^{\mathrm{tr}}(L)\cap\mathcal C)_{\mathcal C\in\pi_0(\mathcal G_\ell^{\mathrm{mech}})}$; $\operatorname{SuppPhaseCov}_\ell(L):=(\operatorname{PhaseCov}_\ell(L),\operatorname{supp}(L))$ | XRS-R27--XRS-R28; replaces received $Q_{\mathrm{ph}}$ and $Q_{\mathrm{supp}}$ and retains absolute component labels |
| Legal fixed-support fiber | All legal bridges with one exact temporal support | $\mathcal F_{\mathrm{supp}}(S):=\{L\in\mathcal L_{u,z}:\operatorname{supp}(L)=S\}$ | XRS-R27 alias-or-reconstruction theorem |
| Bridge endpoint residue and zero predicate | Canonical rooted endpoint residue modulo the full row determinant and its distinguished zero indicator | $\operatorname{EndRes}_D(L):=[\rho(w(L))]_D$; $\operatorname{Zero}_D(L):=\mathbf1_{\{\operatorname{EndRes}_D(L)=0\}}$ | XRS-R27--XRS-R28; received $\chi_D$ is rejected because it collides with the signed-character family |
| Boundary-jet carrier | Support-enriched rooted phase cover together with an exact physical prefix and the suffix containing the final $c$ one-bits | $\operatorname{BoundaryJet}_{\ell;b,c}(L):=(\operatorname{SuppPhaseCov}_\ell(L),P_b(w(L)),V_c(w(L)))$ | XRS-R30; adds bounded word jets to a global support/phase observation and includes no endpoint or quotient state |
| Boundary-jet quotient residues | Quotient residues forced by the prefix modulo $2^b$, by the final-$c$-one suffix modulo $3^c$, and by their CRT combination | $\operatorname{PrefState}_b(P):=[-3^{-|P|_1}\rho(P)]_{2^b}$; $\operatorname{SufState}_c(V):=[2^{-|V|}\rho(V)]_{3^c}$; $\operatorname{JetState}_{b,c}(P,V)$ | XRS-R30 overflow-or-pinning gate; received $\operatorname{DyState}$, $\operatorname{TerState}$, and $\operatorname{CRTState}$ are replaced by block-descriptive names |
| Boundary-completion and partial-height fibers | Legal inputs with one fixed boundary-jet value, or the support/phase carrier enriched by exact heights on declared temporal coordinates | $\operatorname{CompFib}_{b,c}(q)$; $\operatorname{HeightJet}_{\ell;J}(L):=(\operatorname{SuppPhaseCov}_\ell(L),(L_t)_{t\in J})$ | XRS-R31 connected distributive-lattice and unit-edge factorization firewall; replaces received generic $\mathfrak F(q)$ and $Q_J$ |
| Saturated numerator decoder and jet retraction | Partial fixed-length/weight reconstruction from $xD$, and the induced idempotent map from a saturated boundary value to the decoded word's carrier value | $\operatorname{NumDec}_{n,u,D}(x)$; $\operatorname{JetRetr}_{b,c}(q)$ | XRS-R32; exact endpoint reformulation, not an independent zero-exclusion oracle; replaces received $\operatorname{Dec}_{n,u,D}$ and $\Phi_{b,c}$ |
| Mixed-radix boundary-address data | Normalized endpoint addresses in a carrier, the pullback of one descendant envelope, accumulated lower/upper endpoint debits, and the target query phase modulo $Q\mid D$ | $\operatorname{Addr}_M(C)$; $\operatorname{PathEnv}(C_0\supset\cdots\supset C_k)$; $\operatorname{LowDeb}_k,\operatorname{HighDeb}_k$; $\operatorname{TgtPhase}_Q(C,M;a):=[M^{-1}(a-\rho^-(C))]_Q$ | XRS-R35--XRS-R37; `PathEnv` is an integer arithmetic progression, not the canonical binary cylinder pair $\operatorname{Cyl}(W)$; the bare received $A_k,B_k,R_k,\zeta_Q$ and address-polynomial indeterminate are not retained |
| Determinant-factor lift data | CRT lift digit from compatible phases modulo coprime $Q,R$ to the phase modulo $QR$, the number of $Q$-lifts fitting below width $W$, and the integral wrap under one boundary refinement | $\operatorname{PhaseLift}_{Q,R}(C,M;a)$; $\operatorname{LiftCap}_Q(W,\phi)$; $\operatorname{PhaseWrap}_Q(C,C')$ | XRS-R40; replaces received $\kappa_{Q,R}$, $K_Q(W,r_Q)$, and $\ell_Q$ because $\kappa$, $K$, $r_Q$, and $\ell$ have existing canonical or family-local uses |
| Completion-fiber freedom measures | Number of nonconstant one-position coordinates, total coordinate rank difference between carrier extrema, and the critical edge depth before subtracting bridge height | $\operatorname{Var}(C)$; $\operatorname{RankDiam}(C)$; $\operatorname{CritDepth}_t(b,c;D)$ | XRS-R41; replaces received $v(C)$, $R(C)$, and $\chi_t(b,c;D)$ to avoid the bridge vector, parity-cylinder residue, and established $\chi$ families |
| Coprime positive Frobenius gap coordinate | $\mathcal T_{u,z}:=\{(a,b)\in\mathbb Z_{>0}^2:a<z,\ b<u,\ au+bz<uz\}$ and $\Phi(a,b):=uz-au-bz$; for temporal $(t,h)$, $a=\lfloor tz/u\rfloor-h+1$, $b=u-t$, and $\Phi(a,b)=[tz]_u+u(h-1)$ | $\Phi(a,b)$ with canonical $a$ only | SDP-R18e/RWZ-C.1a--C.1b; if $\widehat a:=z-a$ is introduced locally, then $\Phi(a,b)=\widehat a u-bz$ but the positive weight becomes $2^{n-\widehat a-b}3^b$ |
| Positive Frobenius gap weight | For $x=\Phi(a,b)$, $2^{u+a-b}3^b$; on sheet gaps use the same formula on $\Phi_d^{\mathrm{sh}}(a,b)$ | $\operatorname{wt}_{+}(x)$; $\operatorname{wt}_{+}^{\mathrm{sh}}(x)$ | SDP-R18f/SDN-R3a; the sheet decoration preserves the torsion-sheet type |
| Positive filter mass | Sum of the positive Frobenius weights on a finite filter | $W_{+}(F)$; $W_{+}^{\mathrm{sh}}(F)$ | Full-$D$ neutrality is exact divisibility of this mass by $D$ in the stated positive scopes |
| Normalized positive cell weight | Positive cell weight divided by $24$ | $s_{+}(x):=\operatorname{wt}_{+}(x)/24$; use $s_{+}^{\mathrm{sh}}$ when the sheet type must remain explicit | OAC scalar weight; the $s$ base avoids collision with the canonical physical carry $\kappa$ |
| Normalized positive mass | Sum of normalized cell weights, equivalently positive mass divided by $24$ | $S_{+}(A):=\sum_{x\in A}s_{+}(x)=W_{+}(A)/24$; use $S_{+}^{\mathrm{sh}}$ on typed sheet sets | Shared SDP/SDN/OAC mass; full-$D$ neutrality is $D\mid S_{+}(F)$ because $D$ is coprime to $24$ |
| Normalized minimum cell weights | Minimum normalized weight among global bottom cells, or among all cells in the stated sheet ideal | $s_{+,\min}^{\mathrm{bot}}(I)$; $s_{+,\min}^{\mathrm{sh}}(I)$ | The bottom minimum governs OAC exposure; the sheet-wide minimum retains the stronger SDN-R7g condition |
| Top phase-zero quotient below the mechanical floor | Largest $X\in\mathbb Z_{>0}$ with $X\equiv3\pmod4$ and $DX<\rho_{\mathrm{mech}}(n,u)$ | $X_\star(n,u)$ | Defined whenever this arithmetic class is nonempty, whether or not its target numerator decodes; received $x_\star$ normalized to the canonical state-coordinate type |
| Ground positive loss mass | $6(\rho_{\mathrm{mech}}(n,u)-DX_\star(n,u))\in(0,24D]$ | $W_{\mathrm{ground}}(n,u)$ | Do not use received $R_4$; it collides with cylinder residues and differs from the least row residue $R_{u,z}^{+}$ |
| Normalized ground residue | $(\rho_{\mathrm{mech}}(N,U)-(2^N-3^U)X_\star(N,U))/4=W_{\mathrm{ground}}(N,U)/24$ | $G_0(N,U)$; $G_0^{\mathrm{red}}:=G_0(n_0,u_0)$; $G_0^{\mathrm{full}}:=D_{\mathrm{cof}}G_0^{\mathrm{red}}$ | Shared SDP/SDN/OAC loss-ladder residue; use theorem-local $G$ only after selecting the coprime or full-sheet branch |
| Full-zero loss-ladder level | Unique nonnegative integer in $W_{+}(I(L))=W_{\mathrm{ground}}+24D\operatorname{lev}_{4D}(L)$; use $W_{+}^{\mathrm{sh}}$ on sheets | $\operatorname{lev}_{4D}(L)$ | Replaces received bare $k$, which collides with the sheet Bézout coefficient and cap levels |
| Decoded full-zero rung set | Levels for which a nonzero full-zero legal rooted profile exists | $\operatorname{Rung}_D(n,u)$ | Do not use received $\mathcal K_{n,u}$, which is confusable with the arithmetic quotient $\mathscr K_{n,u}$ |
| Temporal support size | Number of positive bridge phases | $\sigma(L):=|\{t:L_t>0\}|$ | Shared by SDP-R18l and OAC-R4; distinct from height $\operatorname{ht}(L)$ and Knight plateau count $\operatorname{plat}_{\mathrm K}(L)$ |
| Semimodule generator excess | Zero-gap mass beyond the number of positive-gap generators | $\operatorname{exc}_{\mathrm{gen}}(L):=z-\delta(L)=\sum_t(g_t-1)_+$ | Shared SDP/SDN cap-filling and braid-defect quantity; replaces received $\kappa(L)$, which collides with the physical carry family |
| Bottom-gap count | Number of global gap-poset minimal elements contained in a nonempty legal ideal | $b_{\min}(I):=|\operatorname{Min}_{\Gamma}(I)|$ | Replaces received $r(I)$; keep $r$ available for Knight residues and theorem-local ranks |
| Nearest-lattice repayment shadow | Coordinatewise nearest integer to $\boldsymbol\eta=(\mathsf A_a^{\mathrm{br}})^{-1}\mathbf v(L)$ | $\mathbf m^{\mathrm{snap}}(L)$ | Typed `snap` to distinguish the persistent pseudocycle object from local nearest-integer proof variables |
| Signed nearest-lattice error | Difference between the nearest shadow and rational Green repayment | $\boldsymbol\xi^{\mathrm{snap}}(L):=\mathbf m^{\mathrm{snap}}-\boldsymbol\eta$ | Bare $\xi_t$ remains proof-local elsewhere |
| Nearest-lattice transfer residual | Integral source mismatch of the nearest shadow | $\mathbf q^{\mathrm{snap}}(L):=\mathsf A_a^{\mathrm{br}}\mathbf m^{\mathrm{snap}}-\mathbf v(L)$ | Not the canonical physical carry $\kappa$ and not an OAC exact carry/neutral filter |
| Centered nearest-shadow character residue | Centered scalar obstruction at temporal root $t$ | $\mathfrak r_t^{\mathrm{snap}}(L):=D(\eta_t-m_t^{\mathrm{snap}})$ | Lies in $(-D/2,D/2)$; avoids collision with cylinder residues $R_j$ |
| Nearest-shadow valuation defect | Actual minus bridge-prescribed dyadic valuation | $\delta_t^{\mathrm{snap}}(L):=\nu_2(m_t^{\mathrm{snap}})-(H-L_t)$ | APS-R12 transport variable; replaces the probe-local bare $\delta_t$ |
| Valuation-coherent window length and failure covering radius | Longest cyclic interval disjoint from $\operatorname{supp}\boldsymbol\delta^{\mathrm{snap}}$ and maximum cyclic distance to that support | $W_{\mathrm{coh}}(L)$; $R_{\mathrm{fail}}(L)$ | APS-R10 diagnostics; neither quantity is a proper-window holonomy |
| Inverse-top nearest-debt residual | Nearest-lattice residual of the top debt $\mathbf b^J$ | $\mathbf q^{\mathrm{top}}(J):=\mathbf b^J-\mathsf A_a^{\mathrm{br}}\operatorname{nint}((\mathsf A_a^{\mathrm{br}})^{-1}\mathbf b^J)$ | APS-R11 collision partner of $\mathbf q^{\mathrm{snap}}(K)$ |
| Snap-collision source and state | Bounded source and integral response emitted by an exact inverse top lift | $\mathbf c^{\mathrm{col}}:=\mathbf e^J+2\mathbf q^{\mathrm{snap}}(K)$; $\mathbf s^{\mathrm{col}}:=(\mathsf A_a^{\mathrm{br}})^{-1}\mathbf c^{\mathrm{col}}$ | Typed `col` avoids collision with scalar correction rank $s$ and generic source/state symbols |
| Snap-collision state envelope and source-gap bounds | Height-free real state ceiling, binary zero-run bound, and ternary predecessor bound | $Y_{\mathrm{snap}}(n,u):=1+2/[3(2^{\varepsilon_{n,u}/u}-1)]$; $B_{\mathrm{snap}}:=\lceil\log_2Y_{\mathrm{snap}}\rceil$; $B_{\mathrm{snap},3}:=1+\lfloor\log_3Y_{\mathrm{snap}}\rfloor$ | APS-R11--APS-R14; typed $B_{\mathrm{snap},3}$ avoids OAC's $B_3(x)$ |
| Snap-residual rank | Support size of the canonical nearest-shadow residual | $r_{\mathrm{snap}}(K):=|\operatorname{supp}\mathbf q^{\mathrm{snap}}(K)|$ | Distinct from APS excursion rank $s$ and OAC generator rank |
| Parent phase minimax | Maximum normalized centered phase residue of the inverse-top collision source | $\mu(K,J):=\max_t|r_t^{\mathrm{near}}(K,J)|/D$ | APS-R15 identifies it with the parent nearest-lattice distance; it is not an independent closure obstruction |
| Canonical truncation tower | Own-height truncation, superlevel mask, snap residual, and error at level $h$ | $L^{[h]}$, $\mathbf e^{[h]}$, $\mathbf q^{[h]}$, $\boldsymbol\xi^{[h]}$ | APS-R17; brackets denote height truncation, not a sheet or rotation |
| Legal mask-chain obstruction | Cokernel class of the full source reconstructed from a height-$H$ nested legal mask chain | $\operatorname{Obs}_{\mathrm{mask}}(\mathbf e^\bullet):=[2^H\mathbf1-\sum_{h=1}^H2^{H-h}\mathbf e^{[h]}]\in\operatorname{coker}\mathsf A$ | SSR-R3; its zero fiber is the positive integral bridge fiber, and its character expansion is the same target problem in Fourier-dual form |
| Sparse zero-avoidance legal language and spectrum | Coprime normalized legal set, its cardinality, a declared exact obstruction pushforward, normalized Fourier transform, and unnormalized twisted sum | $\mathcal L_{u,z}:=\operatorname{Legal}(a)$; $N_{u,z}:=|\mathcal L_{u,z}|$; $\mu_\chi$; $\widehat\mu_\chi$; $Z_\chi$ | SZA-R1--SZA-R3; $\chi$ must name its proved source presentation and affine target and is not a new independent obstruction |
| Endpoint collision and joint-coverage data | Collision power sums for a declared endpoint map; number of legal flat-core zero hits modulo a determinant divisor; downward-closed complex of jointly covered full prime-power factors | $\operatorname{Col}_q(\chi)$; $\operatorname{Hit}_{u,z}(M)$ for $M\mid D$; $\operatorname{CovCx}_{u,z}$ | EIS-R2--EIS-R5; avoids the Fourier $Z_\chi$ and arithmetic/rung $\mathcal K$ families; flat-core $E_M$ and cell weight $\omega_M(g)$ remain theorem-local |
| Endpoint positive-mass and anchored-target data | Unit converting normalized positive mass to the flat endpoint, its distinguished target residue, historical maximum minimal-nonface size, target-anchored legal polynomial, and positive fixed-ray cleared integer | $\kappa_M:=24(\alpha-1)2^{-n}$; $\operatorname{Tgt}_{S_+}(M):=-\kappa_M^{-1}$; $h_{\mathrm{CRT}}(u,z)$; $A_I(Y):=Y^n\sum_{g\in I}Y^g-\sum_{j=0}^{z-1}Y^j$; $\operatorname{AnchInt}_{a,b}(I)$ | EIS-R6, EIS-R9, and Direction 12; $\operatorname{Tgt}_{S_+}$ avoids the GES threshold $\tau_M(h)$; $h_{\mathrm{CRT}}$ uses $\max\varnothing:=0$ but is demoted from primary strategy by EIS-R11; $A_I$ is ideal-indexed and distinct from profile-indexed Apéry $A_L$ |
| Rooted endpoint polynomial code and ambient Pascal quotient | Polynomial lifts of the rooted numerator and determinant, positive carry quotient, reverse-run reciprocal code, ambient cell shadow and normal form, weighted prefix depth, and distinct-replica collision count | $\operatorname{Num}_w(X)$; $\operatorname{Det}_{n,u}(X)$; $\operatorname{Car}_{w,x}(X)$; $\operatorname{Rev}_w(T)$; $\operatorname{Pas}_u$; $\operatorname{NF}_u^{\mathrm{Pas}}$; $\operatorname{pdepth}(p)$; $\operatorname{Col}^{\ne}_q(\rho;D)$ | EIS-R17--EIS-R21; $T$ is an explicitly local reciprocal indeterminate and does not replace the reserved reduced Knight coordinate $Y$; descriptive operators avoid the persistent gap-poset $P_{u,z}$, upper-filter $F$, branch-map $C_b$, parity projection $\Pi_{\mathbf e}$, and endpoint increment $\omega_M$ families |
| Rational carry-torsor data | Positive rational carry, universal row carry kernel, integral numerator divided difference, coefficient denominator, and rooted/necklace target cofactor | $\operatorname{Car}^{\mathbb Q}_w(X)$; $\operatorname{CarKer}_{n,u}(X)$; $\operatorname{NumDD}_w(X)$; $\operatorname{den}(F)$; $\operatorname{Cof}_D(w):=D/\gcd(D,\rho(w))$ or $\operatorname{Cof}_D(\mathfrak N)$ | EIS-R26--EIS-R28; $\operatorname{CarKer}$ replaces received $\mathcal K_{n,u}$, which conflicts with the arithmetic quotient and rung-set families; target cofactor is not the noncoprime sheet cofactor $D/D_{\mathrm{red}}$ |
| Cyclic carry-section data | Positive orbit carry coefficient, ambient path current, and exact cyclic arc carry | $c_t^{\mathrm{orb}}$; $\Xi_w^{\mathrm{car}}$; $\operatorname{ArcCar}_w(t,\ell;X)$ | EIS-R28; replaces received $\delta_t$, $\Gamma_w$, and $H_A$ to avoid the canonical defect, numerical semigroup, and generic height families |
| Borel–Hall categorical lift | Normalized affine Borel, nonnegative-weight exact representation category, categorical Pascal basis object, positive zero-fiber carry, denominator-cleared cyclic carry rank, and standard phase presentation | $B^{\mathrm{aff}}:=\mathbb G_a\rtimes\mathbb G_m$; $\operatorname{Rep}_{\ge0}(B^{\mathrm{aff}})$; $\operatorname{PasRep}_{a,b}$; $\operatorname{CarObj}_w$; $\operatorname{CarRank}_t(w):=\operatorname{Cof}_D(w)c_t^{\mathrm{orb}}$; $\operatorname{PhCar}^{\mathrm{clr}}_t(w)$ | BHC-R1--BHC-R13; descriptive operators replace received $E_{a,b}$, $\mathcal C_w$, and $a_t$, avoiding the endpoint $E_M$, cell $\mathcal C_\Delta$, Pascal coordinate $a_t$, and configuration/core families; standard phase transport is split under absolute cyclic labels, while no filtered relative category, canonical legal incidence map, or Hall action is established |
| Critical-cylinder matching data | Determinant bit deficit, first-critical weighted depth and type, exact numerator diameter, critical target/type counts, prefix and suffix residue images, target-anchored critical factorial moments, and the directly rooted cyclic detector | $d_2(D):=n-\log_2D$; $\operatorname{CritDepth}(D):=u+d_2(D)$; $\operatorname{ctype}_D(w)$; $\operatorname{diam}_{\rho}(N,U)$; $\mathcal Z_D^{\mathrm{crit}}(\vartheta)$; $H_D^{\mathrm{crit}}(\vartheta)$; $H_D^{\mathrm{cyc}}(\vartheta,\mathfrak N)$; $\operatorname{Pref}_D(\vartheta)$; $\operatorname{PreRes}_D(\vartheta)$; $\operatorname{SufRes}_D(\vartheta)$; $\operatorname{CritCol}^{\ne}_q(0;D)$; $\operatorname{CycCritCol}^{\ne}_3(0;D)$; $\operatorname{RotCritCol}^{\ne}_3(0;D)$ | EIS-R22--EIS-R24; $\vartheta$ is a critical-type value, not a phase; descriptive operators avoid the canonical defect $\delta$, contraction $\Theta$, gap-poset $P_{u,z}$, and physical-residue $R_j$ families; $\operatorname{CycCritCol}$ presupposes the zero-necklace partition, whereas $\operatorname{RotCritCol}$ is defined directly on rooted rotations |
| Ternary critical genealogy | Last-$m$-one suffix residue code and capped ternary coincidence depth | $\operatorname{Ter}_m(s)$; $\operatorname{tdepth}_U(s,t)$ | EIS-R29; replaces received $\Theta_m$ and $\tau_U$ to avoid interval contraction and established threshold/lift variables; it is not a longest-common-bit-suffix statistic |
| Signed canonical-Frobenius polynomial obstruction | Restricted legal-cell Pascal map, its signed integer image, and the relative polynomial class | $\operatorname{Pas}^{\mathrm{leg}}_{u,z}$; $\operatorname{Span}^{\mathrm{leg}}_{u,z}$; $\operatorname{RelPoly}_{u,z}(F)$ | EIS-R30; vanishing types signed integer realization only, not nonnegative, $0/1$, ideal/filter, containment, or decoding feasibility |
| Exact temporal-block channels | Attainable numerator and target-centered defect sets with absolute cut and endpoint heights retained | $\operatorname{AttNum}_B(h_-,h_+)$; $\operatorname{AttDef}_B(h_-,h_+;x)$ | XRS-R19; replaces received $\mathcal R_B,\mathcal D_B$ to avoid physical-residue and generic defect families; sufficient for audited temporal concatenation, not automatically every Farey seam |
| IA physical-cut continuation decomposition | Canonical physical-cut type, distinct legal-incidence rows, maximum anchor ambiguity within one incidence class, distinct joint incidence/anchor pairs, target-parametric continuation relation/complexity, and exact cut correlation | $\tau_j(P):=|P|_1$; $\operatorname{LangComp}(n,u)$; $\operatorname{AnchorAmb}(n,u)$; $\operatorname{JointComp}(n,u)$; $\operatorname{TgtRel}_{j,\mathfrak t}^{\zeta}(P,V)$; $\operatorname{TgtComp}_{\zeta}(n,u)$; $\operatorname{CutCorr}_j(\zeta)$ | XRS-R22--XRS-R24; XRS-R22 proves $\operatorname{LangComp}=0$ and $\operatorname{AnchorAmb}=\operatorname{JointComp}$ for this type; XRS-R24 proves cut invariance and the zero-target emptiness boundary; former $\operatorname{ShapeComp}$ and $\operatorname{StateComp}$ are replaced by $\operatorname{LangComp}$ and $\operatorname{JointComp}$; bare $\operatorname{ZeroComp}$ is not retained because finite zero-free rows make it vacuous without an absolute-phase interface |
| Endpoint primitive-shape data | Minimum-exponent primitive positive mass of a finite signed Frobenius-cell configuration and its two coordinate spans | $W_{+,\mathrm{prim}}(\xi)$; $\operatorname{span}_{a-b}(\xi)$; $\operatorname{span}_b(\xi)$ | EIS-R12; extends the existing positive-filter primitive mass linearly and replaces received $\Theta(B)$, $R(\xi)$, $A(\xi)$, and $B(\xi)$ |
| Rooted affine endpoint multiplicity | Number of rooted length-$n$, weight-$u$ words whose translation numerator is $r$ modulo $M$ | $N_{\rho,M}^{\mathrm{root}}(r)$ | EIS-R14; avoids collision with the physical cylinder residues $R_j$; branch permutation matrices remain theorem-local $\mathsf T_b^{(M)}$ |
| Residual-tower suffix code | Weighted canonical branch sum and depth-determined dyadic mask sum through suffix scale $k$ | $\mathbf S_k^{\mathrm{tow}}$; $\mathbf E_k^{\mathrm{tow}}(\mathbf r^{\mathrm{dep}})$ | SZA-R5; typed `tow` avoids WFE's scalar $S_k(\Lambda)$ and generic energy notation |
| Top parity projection and residual | Nearest integer vector to $\boldsymbol\alpha$ in parity class $\mathbf e+2\mathbb Z^u$, and its bounded transfer residual | $\Pi_{\mathbf e}(\boldsymbol\alpha)$; $\mathbf q^{\mathrm{par}}(\mathbf e)$ | APS-R18 proves $\mathbf q^{\mathrm{par}}(\mathbf e^J)=\mathbf q^{\mathrm{top}}(J)$; `par` is top-mask parity, not a physical parity word |
| Quantizer mismatch and integer pseudo-parent | Difference of the child snap and top parity residuals, and its exact integer pseudo-parent state | $\Delta\mathbf q:=\mathbf q^{\mathrm{snap}}(K)-\mathbf q^{\mathrm{par}}(\mathbf e^J)$; $\mathbf U^\sharp:=2\mathbf m^{\mathrm{snap}}-\mathbf s^{\mathrm{par}}$ | APS-R20; $\mathsf A\mathbf U^\sharp=\mathbf v^++2\Delta\mathbf q$ |
| Parent-depth path and clipped-child source depth | Height-complement coordinates of a legal parent and the source exponent of its canonical top-clipped child | $r_t^{\mathrm{dep}}(L):=H-L_t$; $d_t^{\mathrm{clip}}:=(r_t^{\mathrm{dep}}-1)_+$ | APS-R23; typed notation replaces the received bare $r_t,d_t$ and forces the inverse-top mask by $e_t^J=\mathbf1_{\{r_t^{\mathrm{dep}}=0\}}$ |
| Zero-corridor seam data and abstract primitive seam | For a zero-mismatch corridor $I$ with complement $S=I^c$: corridor binary mass, seam temporal length and binary mass, integral seam charge, and the fixed ambient transfer word | $N_I:=\sum_{t\in I}(a_t+1)$; $\ell_S:=|S|$; $N_S:=\sum_{t\in S}(a_t+1)=n-N_I$; $h_I$; $\boldsymbol\delta^\star=(0,1,-2,1,0,1,0,\ldots,0)$ | APS-R20--APS-R24; typed $\ell_S,N_S$ replace the received collision-prone $r_S,M_S$; $\boldsymbol\delta^\star$ is not claimed to be jointly legally realizable |
| Binary neutral-mask envelope and zero-gap bound | Positive Green ceiling and maximum certified cyclic zero-run length | $B_{n,u}^{\mathrm{bin}}:=\lVert\mathsf A^{-1}\mathbf1\rVert_\infty$; $G_{n,u}^{\mathrm{bin}}:=\min\{\lfloor\log_2B_{n,u}^{\mathrm{bin}}\rfloor,\lfloor\log_3B_{n,u}^{\mathrm{bin}}\rfloor\}$ | APS-R19; typed `bin` distinguishes these from snap-collision and OAC bounds |
| Rational common-clock Green response | All-legal-profile extension of the GES scaled state | $X_t^{\mathrm{clk},\mathbb Q}(L):=2^{U_t-H}\eta_t$ | Equals $X_t^{\mathrm{clk}}(L)$ on positive integral repayments; $\mathbb Q$ records the rational domain |
| Near-resonant common-clock parameters | Scaling base and contraction multiplier | $\alpha_{n,u}^{\mathrm{clk}}:=2^{z/u}$; $r_{n,u}^{\mathrm{nr}}:=3/(2\alpha_{n,u}^{\mathrm{clk}})=2^{-\varepsilon_{n,u}/u}$ | Typed to avoid the sheet Bézout coefficient $c$ and generic local $r$ symbols |
| Periodic near-resonant response and forcing | Conjugated rational response and its positive source | $Y_t^{\mathrm{nr}}:=(\alpha_{n,u}^{\mathrm{clk}})^{-t}X_t^{\mathrm{clk},\mathbb Q}$; $b_t^{\mathrm{nr}}:=2^{-1-z/u-L_t-\{tz/u\}}$ | APS-R8 normal form; not the GES pairwise difference $Y_t$ used only in received source material |

The full bridge-profile vector is

```math
\mathbf v(L)
:=
\left(
v_0(L),\ldots,v_{u-1}(L)
\right).
```

The rooted mechanical loss is one row-parametric functional, not separate full-row and reduced-row objects. On a declared row $(n_\ast,u_\ast)$ with $z_\ast=n_\ast-u_\ast$, define

```math
\Delta_{\mathrm{mech}}^{\mathrm{root}}
(L;n_\ast,u_\ast)
:=
\sum_{t=0}^{u_\ast-1}
2^{t+\lfloor tz_\ast/u_\ast\rfloor}
3^{u_\ast-1-t}
\left(1-2^{-L_t}\right).
```

When one row is in scope, suppress the row arguments and write $\Delta_{\mathrm{mech}}^{\mathrm{root}}(L)$. When the full row and reduced row occur together, write the arguments explicitly; in particular, the reduced evaluation is $\Delta_{\mathrm{mech}}^{\mathrm{root}}(L^{[s]};n_0,u_0)$.

The type convention for a reduced block is fixed. The symbol $L^{[s]}$ always denotes the rooted path with indices $0\le t\le u_0$, including its repeated terminal endpoint. Every cyclic operator, coefficient vector, maximum, and weighted sum uses the restriction

```math
\left(L_t^{[s]}\right)_{0\le t<u_0}
```

unless the endpoint is explicitly displayed. The value $L_{u_0}^{[s]}=L_0^{[s]}=0$ certifies closure and legal concatenation; it is not an additional cyclic coordinate.

## Twisted Knight And Sheet Ambient Algebra

Choose $c,k\in\mathbb Z$ with

```math
cu_0+kz_0=1.
```

The all-row twisted sheet Knight ring is

```math
\mathscr K_d
=
\mathbb Z[S,S^{-1},Y]\big/(S^d-1,\;Y^{u_0}-2S^k).
```

It is free of rank $du_0=u$ as an abelian group, with basis $S^sY^r$ for $0\le s<d$ and $0\le r<u_0$. For $0\le t<u$, define

```math
\lambda_t=\left\lfloor\frac{tz_0}{u_0}\right\rfloor,
\qquad
\bar r_t=tz_0-u_0\lambda_t,
\qquad
s_t\equiv-ct-k\lambda_t\pmod d,
```

and

```math
e_t=S^{s_t}Y^{u_0-1-\bar r_t}.
```

The elements $e_t$ permute the monomial basis, so the temporal-to-sheet coordinate transform

```math
\Psi_d:\mathbb Z^u\overset{\sim}{\longrightarrow}\mathscr K_d,
\qquad
\Psi_d(v)=\sum_{t=0}^{u-1}v_te_t,
```

is a unimodular abelian-group isomorphism.

Define the sheet and coprime transfer factors before forming their quotients:

```math
f_d:=2S^cY^{z_0}-3\in\mathscr K_d,
\qquad
f_1:=2Y^z-3\in\mathscr K_1.
```

The two coprime objects have different types and both remain canonical. When $d=1$,

```math
\mathscr K_1
=
\mathbb Z[Y,Y^{-1}]/(Y^u-2)
```

is the ambient Laurent ring on which multiplication by the coprime transfer factor acts. The finite arithmetic Knight quotient is

```math
\mathscr K_{n,u}
:=
\mathbb Z[Y,Y^{-1}]/(Y^u-2,Y^n-3)
\cong
\mathscr K_1/(f_1)
\cong
\mathbb Z/D\mathbb Z,
```

because $Y^n-3\equiv2Y^z-3=f_1\pmod{Y^u-2}$. Thus $\mathscr K_1$ is not an alias for $\mathscr K_{n,u}$: the first is the ambient rank-$u$ ring and the second is its finite transfer quotient.

| Object | Mathematical definition | Canonical notation | Historical alias or disposition |
|---|---|---|---|
| Twisted sheet Knight ring | $\mathbb Z[S,S^{-1},Y]/(S^d-1,Y^{u_0}-2S^k)$ after choosing $cu_0+kz_0=1$ | $\mathscr K_d$ | Retained |
| Temporal-to-sheet transform | $\Psi_d(v)=\sum_{t=0}^{u-1}v_tS^{s_t}Y^{u_0-1-\bar r_t}$ with $\lambda_t,\bar r_t,s_t$ as above | $\Psi_d$ | Retained |
| Coprime ambient Knight ring | $\mathbb Z[Y,Y^{-1}]/(Y^u-2)$ | $\mathscr K_1$ | The $d=1$ specialization of $\mathscr K_d$ |
| Coprime arithmetic Knight quotient | $\mathbb Z[Y,Y^{-1}]/(Y^u-2,Y^n-3)\cong\mathscr K_1/(f_1)\cong\mathbb Z/D\mathbb Z$ | $\mathscr K_{n,u}$ | Retained as distinct from $\mathscr K_1$ |

### Transfer Elements And Sheet Defect

| Object | Mathematical definition | Canonical notation | Historical alias or disposition |
|---|---|---|---|
| Transfer factor in the sheet Knight ring | $2S^cY^{z_0}-3\in\mathscr K_d$ | $f_d$ | $h$ |
| Coprime transfer factor | $2Y^z-3$ | $f_1$ | Coprime specialization of $f_d$ |
| Coprime dyadic modulus polynomial | $X^u-2$ | $P_2(X)$ | Historical local $f$ |
| Sheet-defect polynomial | $\sum_{s=0}^{d-1}\delta_s^{\mathrm{sh}}S^{-s}$, where $\delta_s^{\mathrm{sh}}$ is the reduced block-loss defect relative to the declared common baseline | $\delta^{\mathrm{sh}}(S)$ | Historical positive-power polynomial transported into the outer sheet orientation $S=\mathsf V/\mathsf U$ |

The sheet defect vector is

```math
\boldsymbol\delta^{\mathrm{sh}}
:=
\left(
\delta_s^{\mathrm{sh}}
\right)_{s\in\mathbb Z/d\mathbb Z}.
```

IA-R3 abbreviates this vector to $\boldsymbol\delta$ once sheet scope is declared. The orientation checksum against CRF-R48 is

```math
\Theta
\left(
\boldsymbol\delta^{\mathrm{sh}}
\right)
:=
\sum_{s=0}^{d-1}
\mathsf U^s
\mathsf V^{d-1-s}
\delta_s^{\mathrm{sh}}
=
\mathsf V^{d-1}
\delta^{\mathrm{sh}}
\left(
\frac{\mathsf V}{\mathsf U}
\right).
```

Thus the inverse exponents are forced by the outer factor $\mathsf U S-\mathsf V$, whose distinguished value is $S=\mathsf V/\mathsf U$. For $d=3$,

```math
\mathsf V^2
\left[
\delta_0^{\mathrm{sh}}
+
\delta_1^{\mathrm{sh}}S^{-1}
+
\delta_2^{\mathrm{sh}}S^{-2}
\right]_{S=\mathsf V/\mathsf U}
=
\delta_0^{\mathrm{sh}}\mathsf V^2
+
\delta_1^{\mathrm{sh}}\mathsf U\mathsf V
+
\delta_2^{\mathrm{sh}}\mathsf U^2.
```

This is the same weighting as the positive-power CRF polynomial evaluated at $\mathsf U/\mathsf V$; no defect-index reversal is present.

## Transfer Operators And Green Inverses

### Forward Transfer Operators

All members of this table are connected by proved elimination, gauge transport, unimodular intertwining, or exact factorization and therefore share the base $\mathsf A$.

| Object | Mathematical definition | Canonical notation | Historical alias |
|---|---|---|---|
| Physical cyclic branch transfer | $(\mathsf A_w^{\mathrm{ph}}v)_j:=2v_{j+1}-3^{w_j}v_j$ on $\mathbb Z^n$ | $\mathsf A_w^{\mathrm{ph}}$ | $A_w$ |
| Odd-phase zero-gap transfer | $(\mathsf A_{\mathbf g}^{\mathrm{odd}}x)_t:=2^{g_t+1}x_{t+1}-3x_t$ on $\mathbb Z^u$ | $\mathsf A_{\mathbf g}^{\mathrm{odd}}$ | $\mathcal B_{\boldsymbol\gamma}$ |
| Mechanical bridge transfer | $(\mathsf A_a^{\mathrm{br}}y)_t:=2^{a_t+1}y_{t+1}-3y_t$ | $\mathsf A_a^{\mathrm{br}}$ | $\mathcal G_a$ |
| Ring transfer | Multiplication by $f_d$ on $\mathscr K_d$ | $\mathsf A_{f_d}^{\mathrm{ring}}:=m_{f_d}$ | $m_h$ |
| Outer sheet transfer | $(\mathsf A_d^{\mathrm{out}}\mathbf r)_s:=\mathsf U r_{s+1}-\mathsf V r_s$ on $\mathbb Z^d$ | $\mathsf A_d^{\mathrm{out}}$ | $\mathcal T_d$ |

### Obstruction And Carry Classes

For the physical operator $\mathsf A_w^{\mathrm{ph}}$, let $\mathbf w=(w_0,\ldots,w_{n-1})^{\mathsf T}$. The concrete residue and carry profiles defined above satisfy

```math
\mathsf A_w^{\mathrm{ph}}R
=
\mathbf w+2^n\kappa.
```

The foundational lift-independent classes are

```math
\mathfrak o(w):=[\mathbf w],
\qquad
\mathfrak c(w):=[\kappa]
\quad\text{in}\quad
\operatorname{coker}\mathsf A_w^{\mathrm{ph}},
```

and satisfy

```math
\mathfrak o(w)=-2^n\mathfrak c(w),
\qquad
\mathfrak o(w)=0
\Longleftrightarrow
\mathfrak c(w)=0
\Longleftrightarrow
D\mid\rho(w).
```

| Object | Mathematical definition | Canonical notation | Historical alias or disposition |
|---|---|---|---|
| Cyclic obstruction class | $[\mathbf w]\in\operatorname{coker}\mathsf A_w^{\mathrm{ph}}$ | $\mathfrak o(w)$ | Retained as foundational shared IA-R1 notation |
| Lift-independent carry class | $[\kappa]\in\operatorname{coker}\mathsf A_w^{\mathrm{ph}}$ | $\mathfrak c(w)$ | Retained as foundational shared IA-R1 notation |

### Genuine Green Operators

The base $\mathsf G$ is reserved exclusively for rational source-to-response inverse operators. Integral cofactors such as $W,W^{(2)},W^{(3)}$ are not Green operators.

| Object | Mathematical definition | Canonical notation | Historical alias or disposition |
|---|---|---|---|
| Mechanical bridge Green operator | $(\mathsf A_a^{\mathrm{br}}\otimes\mathbb Q)^{-1}$ | $\mathsf G_a^{\mathrm{br}}$ | $\mathcal G_a^{-1}$ |
| Mechanical response vector | $\sum_{h\ge1}2^{-h}\mathsf G_a^{\mathrm{br}}\mathbf1_{\{L\ge h\}}$ | No persistent symbol proposed | Historical $Z$ retired |
| Point-source response at temporal phase $t$ | $\frac12\mathsf G_a^{\mathrm{br}}e_t$ | No persistent symbol proposed | Historical $Z^{(p)}$ retired; $p$ is reserved for primes |

### IA-R3 Integral Cofactor Factorization

The following integral cofactor elements are local to IA-R3:

```math
W_{\mathrm{in}}
:=
\sum_{r=0}^{u_0-1}
3^{u_0-1-r}
\left(
2S^cY^{z_0}
\right)^r,
```

```math
W_{\mathrm{out}}
:=
\sum_{\ell=0}^{d-1}
(\mathsf U S)^\ell
\mathsf V^{d-1-\ell},
\qquad
W:=W_{\mathrm{in}}W_{\mathrm{out}}.
```

Their exact inner--outer factorization is

```math
f_dW_{\mathrm{in}}
=
\mathsf U S-\mathsf V,
\qquad
(\mathsf U S-\mathsf V)W_{\mathrm{out}}
=
D,
\qquad
f_dW=D.
```

These three names are retained because they identify the inner reduction, outer sheet cofactor, and total repayment cofactor separately inside IA-R3. They do not enter the global canonical glossary: IA-R1 defines the ring transfer and its cokernel but does not use these cofactor elements.

The cofactors are integral Green numerators, not Green operators. The associated rational inverses are written directly as

```math
\left(
\mathsf A_{f_d}^{\mathrm{ring}}\otimes\mathbb Q
\right)^{-1}
=
\frac1D m_W,
\qquad
\left(
\mathsf A_d^{\mathrm{out}}\otimes\mathbb Q
\right)^{-1}
=
\frac1D m_{W_{\mathrm{out}}}.
```

No persistent $\mathsf G$ aliases are assigned to these IA-R3-local transported inverses.

## Boundary Complexes And Source Polynomials

Persistent capital $Q$ is reserved for source, boundary, or cap polynomials in the canonical circuit-polynomial family.

| Object | Mathematical definition | Canonical notation | Historical alias |
|---|---|---|---|
| Twisted Knight boundary map | $\partial^{\mathrm K}v:=(2v_0-v_{u-1})+\sum_{r=1}^{u-1}(v_r-v_{r-1})X^{u-r}$ | $\partial^{\mathrm K}$ | $\partial_u$ |
| Canonical bridge boundary polynomial | $\partial^{\mathrm K}\mathbf v(L)$ | $Q_L^{\mathrm K}$ | $Q_L^\partial$ |
| Sheet boundary inclusion | $\xi\mapsto((Y-1)\xi,(S-1)\xi)$ for $\xi\in\mathscr K_d$ | $\partial_0^{\mathrm{sh}}$ | Historical $\partial_d$ |
| Sheet compatibility map | $(Q_Y,Q_S)\mapsto(S-1)Q_Y-(Y-1)Q_S$ | $\partial_1^{\mathrm{sh}}$ | Historical compatibility $\delta$ |
| Height-one cap bridge | $(L_J)_r^{\mathrm K}:=\mathbf1_J(r)$ | $L_J$ | Clarified |
| Cap boundary polynomial | $[X^{B-u}Q_{L_J}^{\mathrm K}]_{X^u=2}$, where $B:=1+\max J$ | $Q_J^{\mathrm K}$ | $Q_J$ |
| Reciprocal cap boundary | $X^BQ_J^{\mathrm K}(X^{-1})=1-(1-X)\sum_{r\in J}X^r$ | $\widetilde Q_J^{\mathrm K}$ | $P_J$ |

The cap orientation has the following one-interval checksum. For

```math
J=[a,b]\subseteq\{1,\ldots,u-1\},
\qquad
B=b+1,
```

one has

```math
\partial^{\mathrm K}\mathbf1_J
=
X^{u-a}-X^{u-B},
\qquad
Q_{L_J}^{\mathrm K}
=
2-X^{u-a}+X^{u-B}.
```

Therefore

```math
Q_J^{\mathrm K}(X)
=
\left[
X^{B-u}Q_{L_J}^{\mathrm K}
\right]_{X^u=2}
=
1-X^{B-a}+X^B,
```

and its reciprocal representative is

```math
\widetilde Q_J^{\mathrm K}(X)
=
X^BQ_J^{\mathrm K}(X^{-1})
=
1-X^a+X^B.
```

The first polynomial is exactly the live CRF one-interval orientation $X^{b+1}-X^{b+1-a}+1$. More generally, for $J=\bigsqcup_\nu[a_\nu,b_\nu]$,

```math
Q_J^{\mathrm K}(X)
=
X^B
-
\sum_\nu X^{B-a_\nu}
+
\sum_\nu X^{B-b_\nu-1},
```

which agrees with CRF-R51 and specializes to the retained RBN two-interval cap. The reciprocal identity agrees with RBN-R12b.

The sheet boundary maps form the split exact sequence

```math
0
\longrightarrow
\mathscr K_d
\xrightarrow{\partial_0^{\mathrm{sh}}}
\mathscr K_d^2
\xrightarrow{\partial_1^{\mathrm{sh}}}
\mathscr K_d
\longrightarrow
0,
```

with

```math
\partial_0^{\mathrm{sh}}\xi
=
((Y-1)\xi,(S-1)\xi),
\qquad
\partial_1^{\mathrm{sh}}(Q_Y,Q_S)
=
(S-1)Q_Y-(Y-1)Q_S.
```

For $m\in\mathbb Z$, let $J_m(X):=(X^m-1)/(X-1)\in\mathbb Z[X,X^{-1}]$. With

```math
J_Y:=J_{u_0}(Y)=1+Y+\cdots+Y^{u_0-1},
\qquad
J_S:=J_k(S),
```

the contracting identity is

```math
J_Y(Y-1)-2J_S(S-1)=1.
```

## Repayment Rings And Representatives

| Object | Mathematical definition | Canonical notation | Historical alias |
|---|---|---|---|
| Dyadic quotient ring and modulus | $\mathbb Z[X]/(P_2)$ with $P_2(X):=X^u-2$ | Use $\mathbb Z[X]/(P_2)$ directly; retain $P_2$ | Ring alias $\mathscr A_2$ retired; modulus formerly denoted locally by $f$ |
| Ternary quotient ring and modulus | $\mathbb Z[X]/(P_3)$ with $P_3(X):=X^n-3$ | Use $\mathbb Z[X]/(P_3)$ directly; retain $P_3$ | Ring alias $\mathscr A_3$ retired |
| Dyadic scaled-inverse cofactor | $\sum_{r=0}^{u-1}3^{u-1-r}(2X^z)^r$ | $W^{(2)}$ | $W_2$ |
| Ternary scaled-inverse cofactor | $\sum_{j=0}^{n-1}2^{n-1-j}X^{uj}$ | $W^{(3)}$ | $W_3$ |
| Dyadic repayment Green map | $D^{-1}m_{W^{(2)}}$ on $(\mathbb Z[X]/(P_2))\otimes\mathbb Q$ | $\mathsf G_{f_1}^{(2)}$ | $W_2$ was historically called a Green inverse |
| Ternary repayment Green map | $-D^{-1}m_{W^{(3)}}$ on $(\mathbb Z[X]/(P_3))\otimes\mathbb Q$ | $\mathsf G_{P_2}^{(3)}$ | $W_3$ was historically called a Green inverse |
| Dyadic rational repayment representative | $\mathsf G_{f_1}^{(2)}Q=D^{-1}[QW^{(2)}]_{P_2}$ | $\beta_Q^{(2)}$ | $B_Q$ |
| Ternary rational repayment representative | $\mathsf G_{P_2}^{(3)}Q=-D^{-1}[QW^{(3)}]_{P_3}$ | $\beta_Q^{(3)}$ | $C_Q$ |
| Dyadic repayment coefficient vector | $\boldsymbol\beta^{(2)}[Q]_r:=[X^r]\beta_Q^{(2)}$ for $0\le r<u$ | $\boldsymbol\beta^{(2)}[Q]\in\mathbb Q^u$ | Knight-coordinate coefficient vector |
| Ternary repayment coefficient vector | $\boldsymbol\beta^{(3)}[Q]_j:=[X^j]\beta_Q^{(3)}$ for $0\le j<n$ | $\boldsymbol\beta^{(3)}[Q]\in\mathbb Q^n$ | Physical-length coefficient vector |
| Dyadic resultant | $\operatorname{Res}(Q,P_2)$ | $\operatorname{Res}_2(Q)$ | $R_2(Q)$ |
| Ternary resultant | $\operatorname{Res}(Q,P_3)$ | $\operatorname{Res}_3(Q)$ | $R_3(Q)$ |

No persistent glyph is assigned to either repayment quotient ring. The modulus names already make the direct expressions $\mathbb Z[X]/(P_2)$ and $\mathbb Z[X]/(P_3)$ short and type-complete, while avoiding collisions with the reserved transfer base $\mathsf A$, physical-residue base $R$, and Knight-ring base $\mathscr K$.

The two Green maps intentionally invert different elements. In the dyadic quotient, put $f_1(X):=2X^z-3$. Then

```math
f_1W^{(2)}
=
D
\quad\text{in}\quad
\mathbb Z[X]/(P_2),
```

so

```math
\mathsf G_{f_1}^{(2)}
=
\frac1D m_{W^{(2)}}.
```

In the ternary quotient,

```math
P_2W^{(3)}
=
-D
\quad\text{in}\quad
\mathbb Z[X]/(P_3),
```

so the minus sign is required:

```math
\mathsf G_{P_2}^{(3)}
=
-\frac1D m_{W^{(3)}}.
```

Thus the superscripts $(2)$ and $(3)$ identify the dyadic and ternary quotient interfaces; they do not claim that the same element is inverted in both rings.

The polynomial representatives and their coefficient vectors have different types. In particular,

```math
\beta_Q^{(2)}
=
\sum_{r=0}^{u-1}
\boldsymbol\beta^{(2)}[Q]_rX^r,
\qquad
\beta_Q^{(3)}
=
\sum_{j=0}^{n-1}
\boldsymbol\beta^{(3)}[Q]_jX^j.
```

No component notation with a temporal subscript is implicit.

## Contracted Spans And Pin-Lift Data

### Contracted Sources And Spans

For a Knight-boundary source polynomial $Q$, define the Knight rank associated with temporal phase $t$ by

```math
r_t:=[tz]_u\in\{0,\ldots,u-1\},
```

and define its coefficient in temporal order by

```math
q_t:=[X^{r_t}]Q.
```

Thus $[X^{r_t}]Q$ means the coefficient of $X^{r_t}$ in $Q$; $r_t$ is the canonical temporal-to-Knight permutation, not an informal expression “$tz$ mod $u$.”

| Object | Mathematical definition | Canonical notation | Historical alias |
|---|---|---|---|
| Occupied temporal source set | $\{t\in\{0,\ldots,u-1\}:q_t\ne0\}$ | $\operatorname{Src}(Q)$ | Replaces prose-only enumeration |
| Number of occupied sources | $\#\operatorname{Src}(Q)$ | Use the cardinality expression directly | Proposed $\operatorname{nsrc}(Q)$ rejected as an unhelpful alias |
| Ordered occupied temporal source | Increasing enumeration $0\le t_1^\star<\cdots<t_{\#\operatorname{Src}(Q)}^\star<u$, extended by $t_{\#\operatorname{Src}(Q)+1}^\star=t_1^\star+u$ | $t_i^\star$ | $s_i$ |
| Corresponding Knight source coordinate | $[zt_i^\star]_u$ | $r_i^\star$ | $\sigma_i$ |
| Span odd-step count | $t_{i+1}^\star-t_i^\star$ | $\ell_i$ | $m_i$ |
| Span zero-step count | $\sum_{t=t_i^\star}^{t_{i+1}^\star-1}a_t$ | $z_i$ | $\nu_i$ |
| Span physical length | $\ell_i+z_i$ | $n_i^{\mathrm{sp}}$ | $\alpha_i$ |
| Primitive repayment amplitude | $\boldsymbol\beta^{(2)}[Q]_{r_i^\star}/3^{\ell_i-1}$ | $y_i$ | Undefined historical temporal-component alias retired |
| Contracted span transfer matrix | Cyclic matrix defined by $(\mathcal C_{\mathrm{span}}\mathbf y)_i:=2^{n_i^{\mathrm{sp}}}y_i-3^{\ell_{i+1}}y_{i+1}$ | $\mathcal C_{\mathrm{span}}$ | Retained as the shared IA-R5/IA-R6 interface |

When repeated endpoint subscripts would make a proof unreadable, that proof may set the theorem-local integer $m:=\#\operatorname{Src}(Q)$. This does not create another persistent source-count symbol.

The transport from the polynomial coefficient vector to temporal source order is explicit:

```math
\beta_t^{\mathrm{temp}}[Q]
:=
\boldsymbol\beta^{(2)}[Q]_{r_t},
\qquad
r_t=[zt]_u.
```

This theorem-local abbreviation may be used only after it is declared. At an occupied temporal source $t_i^\star$,

```math
y_i
=
\frac{
\boldsymbol\beta^{(2)}[Q]_{r_i^\star}
}{
3^{\ell_i-1}
},
\qquad
r_i^\star=[zt_i^\star]_u.
```

Thus $t_i^\star$ indexes the temporal source and $r_i^\star$ indexes the corresponding coefficient of the dyadic repayment polynomial.

### CRT Pins And Correction Circuit

| Object | Mathematical definition | Canonical notation | Historical alias |
|---|---|---|---|
| Adjacent CRT pin modulus | $2^{n_{i-1}^{\mathrm{sp}}}3^{\ell_{i+1}}$ | $\mathcal N_i^{\mathrm{pin}}$ | Retained with strict modulus-family reservation |
| Refined window modulus | $\left(\prod_{k=1}^{b_-}2^{n_{i-k}^{\mathrm{sp}}}\right)\left(\prod_{k=0}^{b_+-1}3^{\ell_{i+k+1}}\right)$ for backward and forward radii $b_-,b_+\ge1$ | $\mathcal N_i^{(b_-,b_+)}$ | New related modulus form; avoids reusing Knight-rank $r$ as a radius |
| Least positive adjacent-pin representative | Unique integer in $[1,\mathcal N_i^{\mathrm{pin}}]$ satisfying the two adjacent CRT congruences | $\mu_i^{\mathrm{pin}}$ | $\mu_i$ |
| Nonnegative lift correction | Unique $\tau_i^{\mathrm{pin}}\ge0$ satisfying $y_i=\mu_i^{\mathrm{pin}}+\mathcal N_i^{\mathrm{pin}}\tau_i^{\mathrm{pin}}$ | $\tau_i^{\mathrm{pin}}$ | $t_i$ |
| Integral pin defect | $\dfrac{q_{t_{i+1}^\star}-2^{n_i^{\mathrm{sp}}}\mu_i^{\mathrm{pin}}+3^{\ell_{i+1}}\mu_{i+1}^{\mathrm{pin}}}{2^{n_i^{\mathrm{sp}}}3^{\ell_{i+1}}}$ | $\delta_i^{\mathrm{pin}}$ | $d_i^{\mathrm{pin}}$ |

The exact correction circuit is

```math
2^{n_{i-1}^{\mathrm{sp}}}\tau_i^{\mathrm{pin}}
-3^{\ell_{i+2}}\tau_{i+1}^{\mathrm{pin}}
=\delta_i^{\mathrm{pin}}.
```

To make the shifted exponent explicit, set

```math
A_i:=2^{n_i^{\mathrm{sp}}},
\qquad
B_i:=3^{\ell_{i+1}},
\qquad
q_i:=q_{t_{i+1}^\star},
\qquad
\mathcal N_i^{\mathrm{pin}}=A_{i-1}B_i.
```

Substitution into $A_iy_i-B_iy_{i+1}=q_i$ gives

```math
A_i\mathcal N_i^{\mathrm{pin}}\tau_i^{\mathrm{pin}}
-
B_i\mathcal N_{i+1}^{\mathrm{pin}}\tau_{i+1}^{\mathrm{pin}}
=
q_i-A_i\mu_i^{\mathrm{pin}}+B_i\mu_{i+1}^{\mathrm{pin}}.
```

After division by $A_iB_i$,

```math
\frac{\mathcal N_i^{\mathrm{pin}}}{B_i}
=
A_{i-1}
=
2^{n_{i-1}^{\mathrm{sp}}},
\qquad
\frac{\mathcal N_{i+1}^{\mathrm{pin}}}{A_i}
=
B_{i+1}
=
3^{\ell_{i+2}}.
```

Thus the correction-edge ternary exponent is $\ell_{i+2}$, while the defect denominator and numerator on edge $i$ correctly use $B_i=3^{\ell_{i+1}}$.

### Area, Costs, And Lift Budget

| Object | Mathematical definition | Canonical notation | Historical alias |
|---|---|---|---|
| Weighted bridge area | $\sum_{r=0}^{u-1}(1-2^{-L_r^{\mathrm K}})\theta^{u-1-r}$ | $\operatorname{area}(L;\theta)$ | $\mathcal A_\alpha(L)$ |
| Exact available bridge budget | $2^{\operatorname{ht}(L)}[1-(2^{1/u}-1)\operatorname{area}(L;2^{1/u})]$ | $\operatorname{budget}(L)$ | $R_L$ |
| Span cost coefficient | $2^{r_i^\star/u}3^{\ell_i}(\Lambda_{n,u}^{\ell_i/u}-1)$ | $\operatorname{cost}_i^{\mathrm{sp}}$ | $\Phi_i^{\mathrm{span}}$ |
| One-unit pin-lift cost | $\mathcal N_i^{\mathrm{pin}}\operatorname{cost}_i^{\mathrm{sp}}$ | $\operatorname{cost}_i^{\mathrm{lift}}$ | $W_i^{\mathrm{lift}}$ |
| Pin-base budget gap | $\sum_i\operatorname{cost}_i^{\mathrm{sp}}\mu_i^{\mathrm{pin}}-\operatorname{budget}(L)$ | $\operatorname{gap}_0^{\mathrm{pin}}(L)$ | $\mathfrak G_0(L)$ |
| Certified first-lift lower estimate | $\sum_B\lambda_B\mathcal W_B$ over proper maximal zero-defect blocks | $\underline{\operatorname{cost}}_1^{\mathrm{pin}}(L)$ | $\mathfrak L_1^{\mathrm{pin}}(L)$ |

The underlined first-lift quantity is a proved lower estimate, not an asserted minimum or infimum.

## Prime-Local And Chord Data

### Knight Unit, Subgroup, And Order

On a coprime row, choose $q_{\mathrm K},k_{\mathrm K}\in\mathbb Z$ with

```math
q_{\mathrm K}u-k_{\mathrm K}n=1.
```

The global Knight unit is

```math
\gamma
:=
2^{q_{\mathrm K}}3^{-k_{\mathrm K}}
\in
(\mathbb Z/D\mathbb Z)^\times.
```

It is the unique class satisfying $\gamma^u=2$ and $\gamma^n=3$ modulo $D$. For every $p^e\parallel D$, let $\gamma_{p^e}$ be its image in $(\mathbb Z/p^e\mathbb Z)^\times$, and let $\overline\gamma_p$ be the further reduction in $\mathbb F_p^\times$. Equivalently, $\gamma_{p^e}$ is the unique simultaneous solution of

```math
\gamma_{p^e}^u=2,
\qquad
\gamma_{p^e}^n=3
\quad\text{in}\quad
\mathbb Z/p^e\mathbb Z.
```

| Object | Mathematical definition | Canonical notation | Historical alias or disposition |
|---|---|---|---|
| Global Knight unit | The unique $\gamma\in(\mathbb Z/D\mathbb Z)^\times$ satisfying $\gamma^u=2$ and $\gamma^n=3$ | $\gamma$ | Retained |
| Prime-power Knight unit | Image of $\gamma$ in $(\mathbb Z/p^e\mathbb Z)^\times$ for $p^e\parallel D$ | $\gamma_{p^e}$ | Historical $\gamma_p\pmod{p^e}$ |
| Finite-field Knight unit | Reduction of $\gamma_{p^e}$ in $\mathbb F_p^\times$ | $\overline\gamma_p$ | Reserved for finite-field statements |
| Knight subgroup | Cyclic subgroup generated by $\overline\gamma_p$; it equals $\langle2,3\rangle$ for $p\mid D$ in the stated coprime domain | $\langle\overline\gamma_p\rangle=\langle2,3\rangle$ | $\mathsf K_p,H_p,N_p$ retired |
| Knight subgroup order | $\operatorname{lcm}(\operatorname{ord}_p(2),\operatorname{ord}_p(3))$ | $\operatorname{ord}_p(\overline\gamma_p)$ | $o_p^{\mathrm K}$ retired |

No independent glyph is assigned to the subgroup.

### Prime-Local Repayment Data

Assume $p^e\parallel D$.

For a residue class $x\in\mathbb Z/p^e\mathbb Z$, define its intrinsic capped valuation by

```math
v_{p,e}(x)
:=
\min\{e,v_p(\widetilde x)\},
```

where $\widetilde x\in\mathbb Z$ is any lift. This is independent of the lift, with $v_{p,e}(0)=e$.

| Object | Mathematical definition | Canonical notation | Historical alias |
|---|---|---|---|
| Distinguished Knight depth | $v_{p,e}(Q(\gamma_{p^e}))$ | $\operatorname{depth}_p^{\mathrm K}(Q)$ | $d_p$; historical $\min\{e,v_p(Q(\gamma_p))\}$ repaired |
| Dyadic all-root depth | $\min\{e,v_p(\operatorname{Res}_2(Q))\}$ | $\operatorname{depth}_p^{(2)}(Q)$ | $a_p$ |
| Ternary all-root depth | $\min\{e,v_p(\operatorname{Res}_3(Q))\}$ | $\operatorname{depth}_p^{(3)}(Q)$ | $b_p$ |
| Dyadic off-distinguished-root contribution | Tame-prime valuation contribution from roots other than the distinguished dyadic Hensel lift | $\operatorname{off}_p^{(2)}(Q)$ | $s_{2,p}$ |
| Ternary off-distinguished-root contribution | Tame-prime valuation contribution from roots other than the distinguished ternary Hensel lift | $\operatorname{off}_p^{(3)}(Q)$ | $s_{3,p}$ |
| Aggregate admissible divisor | $\prod_{p^e\parallel D}p^{\operatorname{depth}_p^{\mathrm K}(Q)}$, equivalently $\gcd(D,\widetilde{Q(\gamma)})$ for any integer lift | No independent symbol | $G_D(Q)$ retired |

The Knight depth is defined at every $p^e\parallel D$ and does not require a tame-prime hypothesis. For the off-root decomposition only, assume $p\nmid un$ and define the two distinct Hensel lifts

```math
\widetilde\gamma_p^{(2)},
\widetilde\gamma_p^{(3)}
\in\mathbb Z_p
```

by

```math
\left(
\widetilde\gamma_p^{(2)}
\right)^u
=2,
\qquad
\left(
\widetilde\gamma_p^{(3)}
\right)^n
=3,
\qquad
\widetilde\gamma_p^{(2)}
\equiv
\widetilde\gamma_p^{(3)}
\equiv
\gamma_{p^e}
\pmod{p^e}.
```

Hensel's lemma gives each lift uniquely because $p\nmid u$ and $p\nmid n$, respectively. They generally differ beyond modulus $p^e$ and must not be identified. In a common finite extension of $\mathbb Q_p$ containing the relevant roots of unity, with all valuations normalized by $v_p(p)=1$, the theorem-local off-root terms are

```math
\operatorname{off}_p^{(2)}(Q)
:=
\sum_{\zeta\in\mu_u\setminus\{1\}}
v_p
\left(
Q(\widetilde\gamma_p^{(2)}\zeta)
\right),
```

```math
\operatorname{off}_p^{(3)}(Q)
:=
\sum_{\xi\in\mu_n\setminus\{1\}}
v_p
\left(
Q(\widetilde\gamma_p^{(3)}\xi)
\right).
```

Thus $\overline\gamma_p$ is reserved for finite-field subgroup, chord, and reduction statements; prime-power valuations use $\gamma_{p^e}$ or the explicitly typed Hensel lifts.

### Knight-Chord Row Data

Assume $1\le k<u$ on a coprime row and use the global least-residue convention above.

| Object | Mathematical definition | Canonical notation | Historical alias |
|---|---|---|---|
| Chord odd-step count | $[kz^{-1}]_u$ | $u_k^{\mathrm{ch}}$ | $j_k^{\mathrm{ch}}$ |
| Chord physical length | $(nu_k^{\mathrm{ch}}-k)/u$ | $n_k^{\mathrm{ch}}$ | $N_k^{\mathrm{ch}}$ |
| Chord determinant | $2^{n_k^{\mathrm{ch}}}-3^{u_k^{\mathrm{ch}}}$ | $D_k^{\mathrm{ch}}$ | Retained with determinant-family status |

## Mechanical Bounds And Complexity Statistics

### Mechanical Row Bounds

| Object | Mathematical definition | Canonical notation | Historical alias |
|---|---|---|---|
| Mechanical row floor | $\min_jX_j(w_{\mathrm{mech}})=\max_w\min_jX_j(w)$ | $m_{\mathrm{mech}}(n,u)$ | $M(n,u),m_A$ |
| Mechanical translation numerator | $\rho_{\min}(w_{\mathrm{mech}})=D\,m_{\mathrm{mech}}(n,u)$ | $\rho_{\mathrm{mech}}(n,u)$ | $M_{u,z}$ |
| Proved all-orbit ceiling | $(3/2)^u(m_{\mathrm{mech}}(n,u)+1)-1$ | $\overline X_{\mathrm{orb}}(n,u)$ | $M_{n,u}^{\mathrm{orb}}$ |
| Imported verified-basin ceiling | Exact externally verified upper bound declared by the imported verification theorem | $X_{\mathrm{known}}$ | Retained |

The overline denotes a proved upper bound; it does not assert that the ceiling is attained.

### Polynomial Support And Ordered Zero Sets

For a reduced circuit polynomial $Q(X)=\sum_kq_kX^k$:

| Object | Mathematical definition | Canonical notation | Historical alias |
|---|---|---|---|
| Coefficient support | $\{k:q_k\ne0\}$ | $\operatorname{supp}(Q)$ | Retained standard notation |
| Support cardinality | $\lvert\operatorname{supp}(Q)\rvert$ | Use the standard expression directly | $s_Q$ |
| Coefficient height | $\max_k\lvert q_k\rvert$ | $\lVert Q\rVert_\infty$ | $H_Q$ |
| Knight-ordered coefficient-zero set | $\{t\in\mathbb Z/u\mathbb Z:[X^{[tz]_u}]Q=0\}$ | $\mathcal Z_{\mathrm K}(Q)$ | Replaces the opaque $\mathcal Z_3(Q)$; underlies historical $\ell_3(Q)$ |
| Dual dyadic coefficient-zero set | $\{t\in\mathbb Z/n\mathbb Z:[X^{[tu]_n}]Q=0\}$ | $\mathcal Z_{\mathrm{dual}}(Q)$ | Replaces the opaque $\mathcal Z_2(Q)$; underlies historical $\ell_2(Q)$ |
| Longest cyclic-interval length | $\max\{\lvert I\rvert:I\subseteq S\text{ is a cyclic interval}\}$ | $\ell_\circ(S)$ | New precise statistic |
| Knight-order zero-run length | $\ell_\circ(\mathcal Z_{\mathrm K}(Q))$ | Use the composed expression directly | $\ell_3(Q)$ |
| Dual-order zero-run length | $\ell_\circ(\mathcal Z_{\mathrm{dual}}(Q))$ | Use the composed expression directly | $\ell_2(Q)$ |
| Multiplicative Mahler measure | Standard Mahler measure of $P$ | $\mathcal M(P)$ | Retained standard notation |

The subscripts on $\mathcal Z_{\mathrm K}$ and $\mathcal Z_{\mathrm{dual}}$ identify the ordering directly. In Knight temporal order, a zero source run in $\mathcal Z_{\mathrm K}(Q)$ iterates the homogeneous relation

```math
3\beta_{t+1}
=
2^{1+a_t}\beta_t
```

and produces the power-of-$3$ divisibility bound. In the dual order, a zero run in $\mathcal Z_{\mathrm{dual}}(Q)$ produces the power-of-$2$ bound from the ternary quotient recurrence. These recurrence bases remain part of the mathematical statement rather than being encoded opaquely in the zero-set names.

## Historical Companion Symbol Boundary

Phase D distinguishes persistent companion objects from theorem-local source notation. A companion symbol is promoted here only when it recurs across admitted statements or is required to state a canonical historical result without ambiguity. The typed statement-level decision remains in the [Phase D audit](../canonical-results-consolidation/reference/canonical-historical-symbol-translation.md).

### Mixed-Radix And Ordered-Grammar Objects

| Object | Mathematical definition | Canonical notation | Historical alias or disposition |
|---|---|---|---|
| Exact binary cylinder pair | Least binary entrance and its endpoint under the declared rooted block $W$ | $\operatorname{Cyl}(W):=(\operatorname{ent}(W),\operatorname{end}(W))$ | Historical $\mathcal C(W)=(R(W),H(W))$; source statements retain the alias |
| Contact-factor prefix numerator | $2^B\operatorname{ent}(U)-3^k\operatorname{end}(V)$ for the declared no-lift factorization $W=UV$ | $\Xi(U,V)$ | Persistent only with the cut lengths $B,k$ explicitly declared |
| Ordered fixed-point cross determinant | $D_V\rho(U)-D_U\rho(V)$ for an ordered rooted pair $(U,V)$ | $\Omega(U,V)$ | Order-sensitive; $\Omega(V,U)=-\Omega(U,V)$ |

The mechanical cuts $B_k$, suffix lengths $\ell_k$, suffix weights $m_k$, binary residues $r_k$, ternary endpoints $h_k$, carry digits $q_k$, contact residuals $K_B$, and one-digit coefficients $c(U,V)$ remain source-local. Their definitions depend on a declared cut, root, or ordered grammar node and do not create additional global symbol families.

### Selector And Terminal Objects

| Object | Mathematical definition | Canonical notation | Historical alias or disposition |
|---|---|---|---|
| Selector odd modulus | $3^{o_p}$ at the declared selector phase $p$ | $\Pi_p$ | Retained |
| Selector residue class | $2^{-\ell_p}c_p\pmod{\Pi_p}$ in the one-residue active-window regime | $r_Q$ | The subscript is a selector label, not a polynomial |
| Active-cell width | $\beta_p-\alpha_p+1$ for $I_p=[\alpha_p,\beta_p]\cap\mathbb Z$ | $W_p$ | Retained |
| Backward selector offset | $[\beta_p-r_Q]_{\Pi_p}$ | $\tau_p$ | Endpoint orientation is backward from $\beta_p$ |
| Unsigned terminal residue | $[rD^{-1}]_{2^m}$ | $\eta_m$ | Least nonnegative representative |
| Signed terminal residue | Centered representative of $\eta_m$ in $(-2^{m-1},2^{m-1}]$ | $\eta_m^{\pm}$ | The positive endpoint convention is mandatory |

Beatty support indices, Hensel candidates, prefix-carry states, and terminal zero/top boundary pairs remain source-local. The canonical selector symbols do not imply that an RT/RE transfer hull preserves the selected active cell or its endpoint orientation.

### Explicit Historical No-Promotion Decisions

No additional persistent glyph is assigned to:

- the Sturmian wall cylinders, determinant-ray depths, or continued-fraction arrival thresholds;
- centered reset contacts and their theorem-local shifted margins;
- run-skeleton potentials, reflected-cut maps, critical slopes, suffix clearances, or Farey neighbors;
- the partial closure budget $\mathscr E(U;R)$ or its complementary suffix instance;
- the two span--pin certificate gap functions; or
- finite-panel record fields and diagnostic branch partitions.

These objects remain fully importable through their stable source result codes and exact local definitions. Their omission from the persistent glossary is a type decision, not a claim that the results are obsolete.

## Family-Local Resolution Items

The coverage audit found older live-core names that require clean notation inside one canonical family but do not meet the threshold for global canonical objects:

| Object | Exact current definition | Canonical-family scope | Proposed treatment |
|---|---|---|---|
| Triangular branch monodromy | $\left(\begin{smallmatrix}3^u&\rho(w)\\0&2^n\end{smallmatrix}\right)$ | IA-R1 only | Use the family-local descriptive form $\operatorname{Mon}(w)$ if repeated; otherwise display the matrix directly. |
| Lifted determinant height | $nt-uj_t=r_t+uL_t$ on a coprime row | IA-R2 only | Introduce no named object. State the identity directly where the Laurent representation is derived. |
| Coprime Knight Laurent section | $\sum_tY^{-(r_t+uL_t)}$ | IA-R2 only | If repetition requires a local name, use the family-local descriptive form $\operatorname{Laur}(L;Y)$; do not reserve another global $P$- or $L$-family glyph. |
| Integral sheet-potential class | Gauge class of pairs $(q,\mathbf r)$ satisfying $\boldsymbol\delta=q\mathbf1+\mathsf A_d^{\mathrm{out}}\mathbf r$, with $(q,\mathbf r)\sim(q-D_{\mathrm{red}}k,\mathbf r+k\mathbf1)$ | IA-R3 only | Assign no base glyph to the class. Use the normalized operators $\operatorname{Pot}_0^{\mathrm{sh}}$ and $\operatorname{Pot}_{\min}^{\mathrm{sh}}$ when a representative is required. |
| Sheet carries | Common cyclic gradient of the anchored and minimum-normalized sheet potentials | IA-R3 only | Use the family-local identity $\mathbf c^{\mathrm{sh}}(\boldsymbol\delta)=\nabla\operatorname{Pot}_0^{\mathrm{sh}}(\boldsymbol\delta)=\nabla\operatorname{Pot}_{\min}^{\mathrm{sh}}(\boldsymbol\delta)$ and coordinates $c_s^{\mathrm{sh}}(\boldsymbol\delta)$. |
| Reduced-block obstruction code | Reduced rooted mechanical loss modulo $D_{\mathrm{red}}$, after the exact rooted block extraction below | IA-R3 only | Use the family-local code $\chi_{\mathrm{sh}}(L^{[s]})$ with no implicit rerooting or reversal. |
| Contracted span numerator vector | Adjugate of the locally defined contracted matrix applied to $\mathbf q$ | IA-R6 only | Define it locally only if repeated; otherwise use the adjugate expression directly. |
| Legal Hall wedge and closure categories | Interval inequalities of BHC-R8 and the additive, extension/Karoubi, and thick categories they define | BHC-R8--BHC-R10 only | Use $\operatorname{Wall}_{u,z}$, $\operatorname{Add}^{\mathrm{leg}}_{u,z}$, and $\operatorname{ExtKar}^{\mathrm{leg}}_{u,z}$ locally; do not promote a generic $G$, $K$, or $\Theta$ base. |
| One-seam defect and displacement traces | Fixed-state word defect, its integral seam quotient, and exact forward/backward channel images | XRS-R20 only | Use $\operatorname{Def}_x$, $\operatorname{Disp}_j$, $\operatorname{FwdTrace}$, $\operatorname{BackTrace}$, and $\operatorname{DivTrace}$ locally; received $\eta$, $\mathfrak F$, and $\mathfrak B$ are not persistent bases. |
| Signed legal projection | Integral projection onto the exact signed legal Pascal span | EIS-R33 only | Use $\operatorname{Proj}^{\mathrm{leg}}_{u,z}$ locally; do not extend the canonical parity-projection base $\Pi_{\mathbf e}$. |
| Covariant rooted-ball data | Multiplicative rotation kernel, intrinsic arc overlap, transported root neighborhood, and centered target residuals | EIS-R34 only | Use the descriptive `HitKer`, `ArcOv`, `RootNbr`, `SelfRes`, and `PairRes` operators locally; received $K$, $\Omega$, $\mathcal B$, $\mathcal E$, and $\mathcal P$ are not retained. |

The scalar elimination numerator currently written $\Theta_0^{\mathrm{span}}(\mathbf q)$ is likewise IA-R6-local. Its displayed sum and its relationship to the vector adjugate expression should be stated in that family rather than promoted into the global glossary.

### Accepted IA-R3 sheet conventions

For a cofactor-admissible defect vector $\boldsymbol\delta=\boldsymbol\delta^{\mathrm{sh}}\in\mathbb Z^d$, the underlying potential object is the gauge class of pairs satisfying

```math
\boldsymbol\delta
=
q\mathbf1
+
\mathsf A_d^{\mathrm{out}}\mathbf r,
\qquad
(q,\mathbf r)
\sim
(q-D_{\mathrm{red}}k,\mathbf r+k\mathbf1).
```

No persistent base glyph is assigned to this affine class. Its two useful normalized potential vectors are

```math
\operatorname{Pot}_0^{\mathrm{sh}}(\boldsymbol\delta),
\qquad
\left(
\operatorname{Pot}_0^{\mathrm{sh}}(\boldsymbol\delta)
\right)_0=0,
```

for the anchored short decoder, and

```math
\operatorname{Pot}_{\min}^{\mathrm{sh}}(\boldsymbol\delta),
\qquad
\min_s
\left(
\operatorname{Pot}_{\min}^{\mathrm{sh}}(\boldsymbol\delta)
\right)_s
=0,
```

for coarea and superlevel arguments. Their common gauge-invariant cyclic gradient is

```math
\mathbf c^{\mathrm{sh}}(\boldsymbol\delta)
:=
\nabla
\operatorname{Pot}_0^{\mathrm{sh}}(\boldsymbol\delta)
=
\nabla
\operatorname{Pot}_{\min}^{\mathrm{sh}}(\boldsymbol\delta),
\qquad
c_s^{\mathrm{sh}}(\boldsymbol\delta)
=
\left(
\operatorname{Pot}_0^{\mathrm{sh}}(\boldsymbol\delta)
\right)_{s+1}
-
\left(
\operatorname{Pot}_0^{\mathrm{sh}}(\boldsymbol\delta)
\right)_s.
```

The same coordinate formula holds with $\operatorname{Pot}_{\min}^{\mathrm{sh}}$ in place of $\operatorname{Pot}_0^{\mathrm{sh}}$. No undeclared generic potential operator is used.

For a full bridge in the proved concatenated reduced-block domain, sheet $s$ is the rooted ordered block

```math
L^{[s]}
:=
\left(L_t^{[s]}\right)_{0\le t\le u_0},
\qquad
L_t^{[s]}
:=
L_{su_0+t},
\qquad
0\le t\le u_0,
\qquad
L_0^{[s]}=L_{u_0}^{[s]}=0.
```

The local temporal root $t=0$ is inherited from the chosen root of the full bridge. Individual blocks are not identified under cyclic rotation or reversal. Sheet $0$ is inherited from the full root, and the forward successor $s\mapsto s+1$ is the orientation used by

```math
\left(
\mathsf A_d^{\mathrm{out}}\mathbf v
\right)_s
=
\mathsf Uv_{s+1}
-
\mathsf Vv_s.
```

All reduced-row operators, coefficient vectors, and sums below act on the cyclic restriction $(L_t^{[s]})_{0\le t<u_0}$. The terminal zero is used only when the endpoint or concatenation is part of the statement. Throughout this IA-R3 subsection, $\Delta_{\mathrm{mech}}^{\mathrm{root}}(L^{[s]})$ means evaluation on the reduced row $(n_0,u_0)$.

With reduced-row mechanical weights

```math
\omega_t^{(0)}
:=
2^{t+\lfloor tz_0/u_0\rfloor}
3^{u_0-1-t},
```

define

```math
\Delta_{\mathrm{mech}}^{\mathrm{root}}
\left(
L^{[s]}
\right)
:=
\sum_{t=0}^{u_0-1}
\omega_t^{(0)}
\left(
1-2^{-L_t^{[s]}}
\right).
```

The normalized reduced obstruction code is then

```math
\chi_{\mathrm{sh}}
\left(
L^{[s]}
\right)
:=
\left[
\mathsf U^{-1}
\Delta_{\mathrm{mech}}^{\mathrm{root}}
\left(
L^{[s]}
\right)
\right]_{D_{\mathrm{red}}}.
```

The bracket in this definition is the least nonnegative residue in $\{0,\ldots,D_{\mathrm{red}}-1\}$. Centered decoder differences use

```math
\operatorname{cent}_{D_{\mathrm{red}}}
\left(
\chi_{\mathrm{sh}}(L^{[s]})
-
\chi_{\mathrm{sh}}(L^{[0]})
\right).
```

Here $D_{\mathrm{red}}=\mathsf U-\mathsf V$ is odd, so the even-modulus endpoint convention does not arise in the live sheet decoder.

This code is root-sensitive. Treating $L^{[s]}$ as a necklace or rerooting a block independently would generally change the weighted loss and invalidate the sheet-boundary derivative and short decoder.

## Explicit No-Symbol Decisions

This glossary intentionally assigns no new persistent symbol to:

- the historical physical closure gap, because it equals $-2\upsilon_j$;
- the principal transfer ideal, because the standard notation $(f_d)\subseteq\mathscr K_d$ is already unambiguous;
- the two repayment quotient rings, because $\mathbb Z[X]/(P_2)$ and $\mathbb Z[X]/(P_3)$ are already concise and avoid another persistent ring base;
- another scripted bridge-lattice glyph, because $\operatorname{Lat}(L)$ is descriptive and avoids collision with the established $\Lambda$-family;
- the natural-log row separation, per-step expansion, and normalized determinant gap, because each has a short exact expression;
- the diagonal gauge, because $\operatorname{diag}(2^L)$ states its mathematical structure exactly;
- the Knight subgroup, because generated-subgroup notation is standard and shorter;
- the aggregate admissible divisor, because its exact gcd/product expression is clearer;
- the mechanical and point-source response vectors, pending evidence that a repeated alias improves canonical statements; and
- extremal formulas that characterize an already named floor or ceiling.

## Use And Migration Rules

Final review confirmed that:

1. each object definition has the intended theorem scope;
2. each shared base is justified by an explicit structural relation;
3. the canonical descriptive operators are readable in dense proofs;
4. each family-local treatment above is readable without adding a global reservation; and
5. no live or admitted historical-companion persistent object is absent.

The object-coverage, structural-order, orientation, namespace, exactness, and typing gates are closed. The exact 62-result live classification is recorded in [`canonical-live-symbol-coverage.md`](../canonical-results-consolidation/reference/canonical-live-symbol-coverage.md) and its machine-readable companion. The 56 admitted historical statements and four archive-only provenance rows are covered by [`canonical-historical-symbol-translation.md`](../canonical-results-consolidation/reference/canonical-historical-symbol-translation.md) and its CSV companion.

The integrated canonical theorem, its retained family-draft build inputs, and the exact translated objects in the Phase C historical companion use this glossary. Existing source theorem text retains its historical notation. No source theorem or historical family may be migrated by an inferred search-and-replace: every replacement must preserve type, coordinate order, rooting, hypotheses, and equation references. Phase D promotes no theorem-for-theorem RT/RE equivalence or corollary; its shared connectors do not authorize notation replacement.
