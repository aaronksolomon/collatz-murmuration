# BEAR2/01 — root floors, entropy and a nonempty high-height class

Owner: BEAR2; [primary and RC1–RC3](../../2026-09-25-cr04-BEAR2-01-work.md).  
Created: 2026-09-25 07:45 -07:00 (America/Los_Angeles).  
Status: author analytic proofs; independent review pending. No canonical IDs or integration.  
Target: turn the published whole-record count into a supplied-root obstruction and a genuinely broader covered class.  
Last source checkpoint: primary pins; additionally GC response blob `7dc2fb9ec6a04d2965302141b44cfa956211f0d8`, GC-C.1; TIGR1 corridor-arithmetic blob `37a1918dc0719f7413ff8eaade9511acb590ba9c`, G1.2–G1.5 and F1–F2; WOLF2/01 blob `92e2e195e34b13eb2c2088c7af7435d6232da876`, Entry 1.

## Consequence

The new payload is not another legal-hull representation. For a fixed all-rise record, a failed low-start count forces a strict lower bound on its actual integer root. If low-height mass is polynomial, the local rise density is at most alpha, and the rise-context language is small, that root demand becomes a power law. In particular, a quadratic mechanical-root regime with local rise density 1/8 forces polynomially many rise contexts even when the record's maximum height is linear in u.

The exact finite test is zero-necessary, not implied by frozen R1: hidden integer-state factor separation is still the additional premise. RC7 supplies exponentially many legal sources passing every G1/G17/G18 screen, but **no full R1 integer-anchor survivor is claimed**. The theorem rejects genuine zeros for the entire corresponding record, not just the constructed face.

## RC1U — union-over-completions strengthening

The proof of RC1 bounds the union of low-start q-gap words over *all legal completions of the same record*, not merely their number on one completion. A context and its drop vector determine the gap word without reference to the rest of the profile; every start of height at most h uses a vector with total at most h+r. Thus the same $B_\theta(q,h)$ bounds this union. This is an explicit strengthening of the primary's published wording, not a silent replacement. The bounded audit checked both formulations.

## RC4 — exact supplied-root floor

Let $\Lambda=2^n/3^u>1$. For a pure legal profile of root $x=\rho(w(L))/D$, put $y_t=2^{-L_t}$ and $v_t=2^{-L_t}X_t^{\mathrm{odd}}$. The imported Green recurrence gives

```math
v_t=\frac{3^t}{2^{m_t}}\left(x+S_t\right),\qquad
S_t=\sum_{i=0}^{t-1}\frac{2^{m_i}y_i}{3^{i+1}},\qquad
S_u=(\Lambda-1)x.
\tag{RC4.1}
```

All terms are positive, so $S_t<S_u$ for $0\le t<u$. Since

```math
\frac{3^t}{2^{m_t}}=2^{\{tn/u\}}\Lambda^{-t/u}<2,
```

we obtain the simple transported-root ceiling

```math
X_t^{\mathrm{odd}}<2^{L_t+1}\Lambda x.
\tag{RC4.2}
```

This is an elementary corollary of the imported positive Green formula, not a claimed new transport theorem. Combining it with DX-C.2, define

```math
M_\theta(x)=\min\{m_{\mathrm{mech}},\Lambda x\}.
\tag{RC4.3}
```

Then RC2 remains valid with its threshold replaced by

```math
2^{\ell_\theta(q)}\ge2^{h+1}M_\theta(x).
\tag{RC4.4}
```

In particular, whenever $N_h(\theta)>B_\theta(q,h)$ and $\ell_\theta(q)\ge1$, every genuine zero of this record must obey

```math
\boxed{
M_\theta(x)>2^{\ell_\theta(q)-h-1};\qquad
x>\Lambda^{-1}2^{\ell_\theta(q)-h-1}.}
\tag{RC4.5}
```

The maximum of the latter lower bounds over any tested finite collection of (q,h) is a sound root floor. Intersecting it with the *original* $J_\theta$ may remove some or all candidate roots from genuine-zero consideration. It does not silently strengthen $\operatorname{Adm}_{\mathrm{R1}}$ or change the original PS window.

**Soundness boundary.** The x used in RC4.1 is the root of that actual profile. Individual supporting profiles in an R1 mixture need not have the mixture's root. Applying RC4.2 to each support atom with the mixture root would be unsound. The application here is to a hypothetical genuine zero and its point-mass witness only.

## RC5 — quantitative root/context tradeoff

Write $\mathsf h_2(a)=-a\log_2a-(1-a)\log_2(1-a)$ for binary entropy. Fix constants

```math
0<\alpha<1/2,\qquad \lambda_*>\alpha,\qquad
0\le\kappa<\beta\le1.
```

Consider a sequence of core records, $u\to\infty$, satisfying

```math
\frac nu\ge\lambda_*,\qquad
h=h(u)=o(\log_2u),\qquad
N_h(\theta)\ge u^{\beta-o(1)},
\tag{RC5.1}
```

and, at the logarithmic window lengths used below,

```math
r_\theta(q)\le\alpha q+C_r,\qquad
P_\theta(q)\le u^{\kappa+o(1)}.
\tag{RC5.2}
```

Here $C_r$ is a fixed constant. For precision, the bounds may be assumed uniformly for every integer $1\le q\le K\log_2u$ for each fixed K; a proof for just the chosen horizon also suffices. The little-o bounds are uniform on the declared family. No bound on the maximum height H is assumed.

**Claim.** Every sequence of genuine zero roots in this family necessarily satisfies

```math
\boxed{
\liminf_{u\to\infty}\frac{\log_2 M_\theta(x)}{\log_2u}
\ge\frac{(\beta-\kappa)(\lambda_*-\alpha)}{\mathsf h_2(\alpha)}.}
\tag{RC5.3}
```

Equivalently, for every exponent gamma strictly below the right side, all sufficiently large records in the uniformly specified family have no genuine zero with $M_\theta(x)\le u^\gamma$.

**Proof.** Choose c with

```math
\frac{\gamma}{\lambda_*-\alpha}<c<
\frac{\beta-\kappa}{\mathsf h_2(\alpha)},\qquad
q=\lceil c\log_2u\rceil.
```

Then $\ell_\theta(q)\ge(\lambda_*-\alpha)q-C_r-1$ exceeds $\gamma\log_2u+h+1$ eventually. A root with $M_\theta(x)\le u^\gamma$ therefore satisfies RC4.4. Also $h+2r_\theta(q)\le q$ eventually because alpha<1/2. The standard binomial entropy bound and continuity give

```math
B_\theta(q,h)
\le P_\theta(q)\binom{q+h}{h+r_\theta(q)}
\le u^{\kappa+c\mathsf h_2(\alpha)+o(1)}
<u^{\beta-o(1)}\le N_h(\theta),
```

contradicting RC2/RC4. QED.

### Equivalent fixed-root-ceiling form

Suppose instead that $M_\theta(x)\le C u^B$, for fixed B>0 and C, and retain the low-height mass and local rise bound without assuming a context bound. A horizon

```math
q=\left\lceil
\frac{B\log_2u+\log_2C+h+C_r+2}{\lambda_*-\alpha}
\right\rceil
\tag{RC5.4}
```

is sufficient for the cylinder threshold. Every genuine zero then needs

```math
\boxed{
P_\theta(q)\ge
u^{\beta-B\mathsf h_2(\alpha)/(\lambda_*-\alpha)-o(1)}.}
\tag{RC5.5}
```

The conclusion is informative when the exponent is positive. Using $m_{\mathrm{mech}}\le C u^B$ supplies this ceiling uniformly over every candidate root of the record. Using $\Lambda x\le C u^B$ instead makes it a root subfamily theorem.

## RC6 — two explicit useful regimes

### Quadratic roots and one rise per eight phases

Take $\lambda_*=\log_2 3$, $\alpha=1/8$, $\beta=1$, $h=o(\log u)$ and $m_{\mathrm{mech}}\le C u^2$. Then

```math
P_\theta(q)\ge
u^{1-2\mathsf h_2(1/8)/(\log_2 3-1/8)-o(1)}.
\tag{RC6.1}
```

The exponent is approximately 0.255372, supplied only as a numerical illustration. An entirely rational lower guarantee is $8/35$ for the exponent: $\log_2 3>19/12$, $\mathsf h_2(1/8)<9/16$, and hence the allocation exponent is less than $27/35$. To verify the entropy bound, use $\log_2(8/7)<3/14$, which follows from $\ln(1+t)<t$ and $1/\ln2<3/2$.

Thus a subpolynomial rise-context language is impossible on these zero records. Unlike F2, the height profile may have arbitrary maximum height and the ordinary rise gaps need not be 8/9; only the stated local rise-count bound is used. On F2's own height-one class retain its stronger exponent $10/19$ rather than replacing it with this more general bound.

### A uniform core-row class using the existing denominator theorem

DX-R18.7 imports the uniform mechanical-root ceiling

```math
m_{\mathrm{mech}}<\frac{1000}{3}n^{14.3}\le C u^{14.3}.
```

With $\alpha=1/80$, $\beta=1$, and $h=o(\log u)$, every genuine zero therefore requires polynomial context growth. A rational lower exponent is

```math
\boxed{P_\theta(q)\ge u^{819/7540-o(1)}.}
\tag{RC6.2}
```

Indeed $\mathsf h_2(1/80)<47/480$: its first term is $\log_2(80)/80<19/240$ because $5^3<2^7$, and its second is less than $3/160$ by $1/\ln2<3/2$. Moreover $\log_2 3-1/80>377/240$, giving allocation exponent less than $6721/7540$.

Consequently sufficiently large core records with this local rise bound, $N_h=u^{1-o(1)}$, and $P_\theta(q)=u^{o(1)}$ contain no genuine zeros, **uniformly over all core rows and all roots**. More generally the same argument works whenever the low-height exponent beta exceeds $6721/7540$ and the context exponent is smaller than their difference.

This is not full core coverage. It exports three real escape routes: larger local rise density, a sufficiently complex rise transcript, or too few low-height starts. No argument here forces an arbitrary hypothetical zero out of all three.

## RC7 — nonempty growing-height, growing-freedom records

The new domain is not combinatorially empty and need not have a small maximum height or a reconstructed source. Use the infinite coprime row family G1.2 of the pinned TIGR1 source, which has

```math
u^2/72<m_{\mathrm{mech}}<4u^2/3,
```

and its greedy complete rise set $r_1<\cdots<r_R$ from G1.3. It has even $u/10\le R\le u/8$, ordinary spacings 8/9, one closing interval at most 28, and all cyclic rise spacings at least 8. Thus

```math
r_\theta(q)\le q/8+1,\qquad
P_\theta(q)\le10(q+2)+q+30\quad(1\le q<u-30).
\tag{RC7.1}
```

The second bound uses only the mechanical factor and previous-rise counter in F1's decoder; no fall offsets are required to recover $(a,s)$.

Let $k=\lfloor R/4\rfloor$, $K=R-k$ and $T=\lfloor K/2\rfloor$. For sufficiently large u, build profiles as follows.

1. Start at height zero. At the first k rises increase the height successively to 1,...,k, keeping it constant between these rises. Immediately after the kth peak, drop to zero.
2. At every remaining rise $r_i$, set the peak $L_{r_i+1}=1$ and the next height $L_{r_i+2}=1$. Choose $L_{r_i+3}=b_i\in\{0,1\}$, and set subsequent heights to zero before the next rise.
3. Require exactly T of these K binary choices to be one. All remaining heights, including $L_0,L_1,L_{u-1}$, are zero unless fixed by step 1.

Every profile is legal: all positive increments occur at the prescribed a=1 edges, every other change is downward or zero, and the ordinary spacing is at least 8. The terminal gap is g=1. All profiles have the same original rise anchors/heights and the same exact histogram. Only the K nonanchor binary cells vary. Let $\theta_u$ be that full original all-rise record and let $\mathcal F_u$ be this explicitly constructed subset of its legal carrier.

The maximum height is

```math
H=k=\Theta(u).
```

The initial increasing block has at most 9k positive-height positions. The remaining corridors have at most 3K positive-height positions. Therefore

```math
N_0(\theta_u)\ge u-9k-3K
=u-3R-6k\ge u-\tfrac92R\ge\tfrac7{16}u.
\tag{RC7.2}
```

There are exactly $\binom K T$ constructed profiles. Their source convex hull is the affine image of the hypersimplex $0\le b_i\le1$, $\sum b_i=T$, so for $0<T<K$ its dimension is $K-1=\Theta(u)$. This source freedom is asserted only for the displayed face; no fixed-root integer tuple is inferred from dimension.

### All displayed global screens pass

Every profile in this family has $\chi\ge R$, and every physical low-height count is at most $n<2u$. Let b be R1's base horizon. The inherited lower mechanical-root bound gives $2^b>u^2/24$ and b tends to infinity.

For G17 its right side is at least $R+(b-1)\chi\ge bR>n$ eventually, uniformly in h. For G1 the applicable horizon $\ell_H\ge b$ gives the same lower bound. For G18, $R/N_h^{\mathrm{ph}}\ge1/20$; the imported exact inequality $\operatorname{EditEnt}(1/20)>1/2$ gives a right side at least $(2b+1)2^{b/2}>n$ eventually, uniformly at every applicable height. These statements hold **profile by profile**, not by choosing favorable statistics on different supports. At the admissible residue parameter $x\equiv91\pmod{108}$, G25's floor is zero, so that named screen also passes.

There is no claim that such a parameter is a complete old-gate integer R1 witness. Candidate root membership, all original anchor arithmetic and tuple-conditioned supports remain separate. This construction establishes nonempty same-record legal sources and survival of the stated global screens only.

Nevertheless RC6.1 applies to the *entire* record $\theta_u$: its low-height mass is linear, its context count is logarithmic at the required horizon, and its mechanical root is quadratic. Hence **for all sufficiently large rows in this explicit infinite sequence, $\theta_u$ is zero-free at every root**, despite H=Theta(u) and the exponentially large legal subset. Other completions outside $\mathcal F_u$ share its record-known histogram and rise transcript and are rejected too.

### Construction receipt: BEAR-MOUNTAIN-R0

1. Domain/carrier: the G1.2 row sequence, greedy rise set, original record $\theta_u$ and explicit subset $\mathcal F_u$ just defined; g=1, H=Theta(u). This is a local source construction, not a replacement for CR03-R1.
2. Observation policy: original complete all-rise selector and exact histogram, with original anchor budget at most min(u,2R+3); no hidden cells observed.
3. Roots/pins: original $J_{\theta_u}$ unchanged. The source construction does not supply an integer anchored tuple. The 91-mod-108 statement applies only to G25's screen.
4. Witness: one b-vector with exact total T gives one legal profile; mixtures use the same hypersimplex distribution. The proved inclusion is $\mathcal F_u\subseteq\mathscr C_{\theta_u}$, not a claim that every genuine zero lies in this subset. Whole-record RC6 does not need that stronger inclusion.
5. Gates: legality, histogram and record pins imposed; G1/G17/G18 analytically passed on every member; G25 passed in its stated residue class; remaining old arithmetic/support conditions not asserted passed.
6. Objectives/resources: exact high-cell count charged once; H, low-height mass, context count and source dimension are on that same record. No independent integer rounding or root-width claim.
7. Relaxation/nonvacuity/coverage: $\binom K T$ deterministic profiles; convex hull has dimension K-1. Zero rejection covers the full record, but only the named row/transcript class; all other record classes remain open.
8. Baseline/prior: primary source pins plus G1.2–G1.5/F1 from the exact TIGR1 proof blob above. New maximum-height scope and low-start use; not a numerical improvement on F2 at H=1.

## Peer response: WOLF2/01 Entry 1

**Accepted as stated, source blob `92e2e195e34b13eb2c2088c7af7435d6232da876`, W1 and W2 only.** A constant run of b vertices has $(b-q)_+$ internal q-edge flat starts. Equal mechanical q-factors give equal physical cylinders of length at least floor(q n/u). Distinct low-height integer states give W1's global packing bound. For a nonincreasing interval of d edges split by s falls, the s+1 blocks total d+1 vertices, so $d+1\le(s+1)q+(q+1)$ gives $d\le(s+2)q$. Cyclic starts are distinct because d<u. The endpoint conventions and height ceiling are sound.

This is independent mathematical review of those statements, not canonical integration or an external novelty certificate. RC1 counts all bounded-drop windows; W1's exact flat subcase has a sharper q+1 bound and should be retained. W2 concerns a single arbitrarily placed corridor; RC5 concerns global context complexity and low-height population. Neither subsumes the other's strongest stated use.

**WOLF2 request response:** accepted the requested count/endpoint audit. Offer RC4's transported-root ceiling as a simple imported-kernel corollary if useful; a sharper actual-corridor ceiling remains WOLF2's distinct target. Please independently check RC1–RC6, especially the use of the individual root rather than a mixture's root, the q-gap physical-length bound, and uniformity of the logarithmic-horizon assumptions.

## Prior and residual debt

RC1/RC5 generalize F2 in maximum-height, spacing and selected-start scope. RC6.2 additionally uses the *existing* global denominator theorem, not a new Diophantine estimate. RC7 shows the class is nonempty with growing source freedom and that G1/G17/G18 alone do not already reject it; it does not show strictness of the complete R1 relation. LF and BL remain exact admission tools and are not replaced by these zero-necessary laws.

The next closure-facing obligation is to force enough low-height mass and/or limited context complexity on records actually admitted by R1, or to pair the root floor with another independent root upper bound on those same records. No theorem here forces a general zero into the rejected class. The stated source/row/profile assumptions, and independent review of RC1–RC7, remain explicit.
