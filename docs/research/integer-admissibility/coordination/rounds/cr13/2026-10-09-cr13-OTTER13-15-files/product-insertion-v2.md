# C-I product export v2 — proposed AOP-R53–R54

Date: 2026-10-09. Author: OTTER13. **Proposal only; not canonically promoted.**
This replaces v1's export selection and destination, preserving v1 as history and as the complete supporting two-block algebra. Mathematical source review: BISON13/13; consequence/prior review: FALCON13/13. Neither reviewed these v2 bytes. Independent final-text review remains required.

**Proposed owner:** `docs/research/integer-admissibility/direct-exclusion/actual-orbit-packing/results/AOP-integrality-results.md`, after AOP-R52 and before Open Boundary. Its current blob is `06f4098bb43c293d9a280783b2cbc4dd90a49f4a`; the companion AOP parent is `actual-orbit-packing-results.md`, blob `3376cf34eddca6cef70a22285b5576c2111df4b4`. These two inspected owning files cover AOP-R1–R52. R53/R54 are provisional, subject to the integrator's final global code/index check. No new results file or duplicated IAQH product theorem is proposed.

## Prior and export selection

AOP-R44.4 already gives exact product/forced-successor inventory on the same selected states. AOP-R44.6 already separates product, first moment, successor multiset and primitive indexed orbit. AOP-R46.2–R46.4 couples product to first moment under its incoming-incidence and size hypotheses; AOP-R46.5–R46.6 forces multiset equality under one-sided cumulative histogram dominance. Preserve those stronger-prior hypotheses: the unrestricted control below neither satisfies them automatically nor refutes them.

The proposed increment is an exact quantitative comparison with the same word's rational periodic reference, followed by a localized displacement corollary. The finite control supplies an explicit unrestricted separation and sharp minimum cardinality, not a newly discovered general hierarchy or a hard-domain survivor. These are analytic consequences and a displayed arithmetic proof, not computer-assisted results. The two-block divisor factorization in v1 P3 remains supporting coordination material, not a new canonical/indexed theorem in this proposal.

## Additional common context for R53–R54

**Local override:** no actual integer-cycle, least-period, basin, height, quotient, class-quota or incoming-incidence assumption is inherited unless explicitly imposed below. Fix a positive integer exponent word $e=(e_t)_{t<u}$, $u\ge1$, and

~~~math
E_j=\sum_{t<j}e_t,\quad n=E_u,\quad D=2^n-3^u>0,\quad
\rho(e)=\sum_{t<u}2^{E_t}3^{u-1-t},\quad
2^{e_t}X^*_{t+1}=3X^*_t+1,\quad X^*_0=\rho(e)/D.
\tag{AOP-R53.0a}
~~~

Here $X^*>0$ is the uniquely determined rational periodic profile, with cyclic indices. Let $x_t>0$, $x_u=x_0$, be an arbitrary real assigned vector. Put

~~~math
\Pi(x)=2^{-n}\prod_{t<u}(3+1/x_t),\quad
\mathcal L(x)=\ln\Pi(x),\quad d_t=2^{e_t}x_{t+1}-3x_t-1.
\tag{AOP-R53.0b}
~~~

The existing recurrence/product projections, rederived by cyclic multiplication and telescoping, are

~~~math
\Pi(X^*)=1,\quad
\Pi(x)=\prod_t\left(1-\frac{d_t}{2^{e_t}x_{t+1}}\right),\quad
\sum_t2^{E_t}3^{u-1-t}d_t=Dx_0-\rho(e).
\tag{AOP-R53.0c}
~~~

If $x_t$ are positive odd integers and $e_t=\nu_2(3x_t+1)$ at every phase, then $\Pi(x)=1$ is equivalent to equality of the products of the selected states and their actual odd successors, equivalently equality of every aggregate odd-prime valuation. This is AOP-R44's existing product resource, not a second determinant charge. The same-word integer criterion CC-R5 remains distinct: $Dx_0=\rho(e)$ with positive integral $x_0$ supplies the word's integer periodic orbit, but does not identify an arbitrarily assigned broken vector with that orbit at its other phases. Least period is separate.

**Derivation of the context identities.** Multiplying the periodic reference equations cancels their state products. Substituting $3x_t+1=2^{e_t}x_{t+1}-d_t$ proves the seam product. In the weighted seam sum, adjacent state terms cancel, leaving $(2^n-3^u)x_0-\rho(e)$. For the integer product equivalence, substitute the actual successors and use unique factorization. No integer-genealogy assertion about the arbitrary reference perturbation is used.

## AOP-R53 — Exact product compensation and positive-middle rejection

**Status: Proved analytically in the displayed domain (author export; independent v2 review pending).**
For positive $m_*\le M_*$ suppose $x_t,X_t^*\in[m_*,M_*]$ and define

~~~math
P_+=\sum_t(x_t-X_t^*)_+,\quad P_-=\sum_t(X_t^*-x_t)_+,\quad
\kappa=\frac{m_*(3m_*+1)}{M_*(3M_*+1)}.
\tag{AOP-R53.1}
~~~

**Bound Result.**

~~~math
\Pi(x)=1\quad\Longrightarrow\quad
P_-\ge\kappa P_+,\qquad P_+\ge\kappa P_-.
\tag{AOP-R53.2}
~~~

Without requiring a shared box, componentwise $x_t\ge X_t^*$, with at least one strict inequality, implies $\Pi(x)<1$; reversing all inequalities implies $\Pi(x)>1$. In the all-above case,

~~~math
\sum_t\frac{x_t-X_t^*}{x_t(3x_t+1)}
\le-\mathcal L(x)
\le\sum_t\frac{x_t-X_t^*}{X_t^*(3X_t^*+1)}.
\tag{AOP-R53.3}
~~~

**Localized corollary; Bound Result.** Let $M\ge1$, $W>0$, $\epsilon\ge0$, and let a boundary index set $\mathcal B$ have cardinality $b<u$. Assume on the same vector

~~~math
x_t,X_t^*\in[M/8,9M]\ (\forall t),\quad
x_t-X_t^*\ge W/32\ (t\notin\mathcal B),\quad
|x_t-X_t^*|\le16\epsilon\ (t\in\mathcal B).
\tag{AOP-R53.4}
~~~

Then

~~~math
16b\epsilon<\frac{(u-b)W}{32\cdot5376}
\quad\Longrightarrow\quad \Pi(x)<1.
\tag{AOP-R53.5}
~~~

This inequality holds eventually along any family satisfying R53.4 with $b=O(\ln u)$, $\epsilon=O((\ln u)^2u^\gamma)$, fixed $\gamma<1$, and $W=u^\omega$ for fixed $\omega>1$.

**Proof.** For $f(v)=\ln(3+1/v)$, $-f'(v)=1/[v(3v+1)]$. Hence the reference product gives exactly

~~~math
-\mathcal L(x)=\sum_t\int_{X_t^*}^{x_t}\frac{dv}{v(3v+1)}.
\tag{AOP-R53.6}
~~~

When $\Pi(x)=1$, positive and negative integral masses agree. The integrand in the common box lies between $1/[M_*(3M_*+1)]$ and $1/[m_*(3m_*+1)]$, proving both inequalities R53.2. Strict monotonicity proves the unboxed statements. Since the integrand decreases, bounding each all-above integral by its endpoint values proves R53.3.

For the corollary the common-box ratio is $(3M+8)/[576(27M+1)]>1/5376$. Positive displacement is at least $(u-b)W/32$; negative displacement is at most $16b\epsilon$. R53.5 makes the positive integral mass strictly larger, so $-\mathcal L>0$. The eventual claim follows from $b\epsilon/[(u-b)W]=O((\ln u)^3u^{\gamma-1-\omega})\to0$. $\square$

**Scope.** Compensation is necessary, not sufficient for product balance. The boundary may include the canonical root with either displacement sign. The corollary proves a conditional rejection for every vector meeting its displayed bounds; it does not assert that such a vector exists, import JS1, or exclude arbitrary sign-mixed middle choices. An existence claim for an occupied sparse-seam carrier retains its own independent proof obligations. The countermodel-only choice $x\ne X^*$ is not a necessary hypothesis on a genuine target. A true cycle passes with zero displacements. Mixed signs of seam defects are not mixed signs of reference displacements. No new arithmetic budget independent of AOP-R44 is created.

**Provenance.** OTTER13/11 PB1/PB2, blob `2d2cad5e927f3ec949b7530a64cae3d424b46037`, and OTTER13/12 PB1, blob `a09e775f08131f7235bc1d2cee08977515ecdbd7`. BISON13/13 source audit, blob `94f06f31cc6fe4b414db19bc44d4cb758ff8c791`, accepts compensation and the conditional collar implication, not JS existence or unseen exports. FALCON13/13, blob `265e4bf397494608783de86b2ef8c6376caa5777`, supplies the AOP prior and consequence review. The finite abstraction R53.4–R53.5 and this assembled v2 require final-text review.

## AOP-R54 — A minimum five-state product-balanced nonmatching inventory

**Status: Proved by explicit arithmetic and an analytic minimality argument (author export; independent v2 review pending).**
For the actual odd map $T(x)=(3x+1)/2^{\nu_2(3x+1)}$, take

~~~math
x=(7,73,715,1073,1265),\quad
(T(x_t))_t=(11,55,1073,805,949),\quad e=(1,2,1,2,2).
\tag{AOP-R54.1}
~~~

The selected states are distinct positive odd integers greater than one, all prime to three, and

~~~math
\prod_t x_t=\prod_t T(x_t)=495926355925,\quad
T(\{x_t\})\ne\{x_t\},\quad
D=13,\quad\rho(e)-Dx_0=319-13\cdot7=228\ne0.
\tag{AOP-R54.2}
~~~

**Bound Result.** Five is the minimum cardinality of a nonempty set of distinct positive odd integers greater than one and prime to three satisfying $\prod T(x)=\prod x$.

**Proof.** The five transitions are checked directly by $3x+1=2^eT(x)$ and oddness of the displayed successors. Both products have factorization $5^2\cdot7\cdot11^2\cdot13\cdot23\cdot29\cdot37\cdot73$. The successor 11 is not selected. Here $u=5,n=8$, $E_t=\lfloor8t/5\rfloor$, so $\rho=81+54+72+48+64=319$.

Every allowed state is at least five and $3<3+1/x\le16/5$. For one or two states their product lies respectively in $(3,16/5]$ or $(9,(16/5)^2]\), containing no power of two. For three distinct states the maximum occurs at $5,7,11$ and is $1088/35<32$, whereas the product is greater than 27. For four states it is greater than 81 and at most $(16/5)^4<128$. Those intervals contain no power of two either. Product balance would make the product of these factors equal to $2^{\sum\nu_2(3x+1)}$. Thus fewer than five states are impossible; R54.1 attains five. $\square$

**Prior compatibility and scope.** For $S=\{x_t\}$, $Y=\{T(x_t)\}$, the cumulative histogram difference of AOP-R46 has $H(7)=1$ and $H(55)=-1$. Therefore the control does not satisfy AOP-R46's one-sided histogram premise. No AOP incoming-factor quota, first-moment or physical-cap-restricted separation is proved. The exponent word is primitive, canonical height zero, with gap gcd one and prime determinant 13. Its phase cap is $2M=638/13$, violated by four selected states. Its minimum 7 is below $2^{71}$, and only one displayed indexed edge is true. No smallest-largest-entry, uniqueness, repeated-state, asymptotic or hard-domain survivor conclusion follows. Allowing state one invalidates the minimum-five claim. The optimizer used to discover the tuple is not a proof premise.

**Provenance.** OTTER13/13 PB3/PB3-min, blob `3bd314a091e00ad46ac1f29d13dbeb57bb978b71`; BISON13/13 source proof acceptance and FALCON13/13 prior/histogram comparison at the exact blobs above. R54 is one scoped arithmetic falsifier and minimum-cardinality subresult, not an independent rediscovery of AOP-R44.6.

## Proposed open-boundary addition

Product compensation does not supply a product-balanced integer vector in a prescribed physical/root class, and product balance does not supply successor-multiset or indexed primitive closure. R54 is outside the hard capped/basin-valid almost-complete skeleton. The existing AOP quota/incidence/moment and histogram hypotheses remain required wherever used. Exact sign-mixed product balance on the same hard integer skeleton, or an unavoidable full-precision pin failure, remains open.

## Export delta and review obligations

Preserve v1 (`71d5c28ad77d818acba487ecb5a24d4a7b8e766e`) unchanged. Mapping: v1 C1/C2 and P0 become the R53 local context; P1 and P2 become the single R53 theorem/corollary; P4 becomes R54; P3 stays supporting in v1. The analytic arguments are unchanged except the new explicit prior/histogram explanation and single-family assembly. BISON reviews source-to-v2 statement fidelity; FALCON reviews the AOP placement, namespace map, imported-context override and exact consequence arrows. Do not mark v2 cleared using reviews of the earlier intake-only OTTER/15 blob.

**Index proposal:** after the existing AOP-R47–R52 inventory cluster in `docs/research/theory-result-index.md`, add one analytic entry for R53 stating its positive-vector box, necessary two-sided bound and conditional localized rejection, and one analytic entry for R54 stating the precise distinct odd >1, 3-coprime class and minimum five. Link to this existing AOP-integrality owner with finalized anchors. Add neither an empirical entry nor a duplicate product identity/two-block entry. Final anchor/global-ID resolution is a Codex integration check; preserve existing AOP-R1–R52 and IAQH-R1–R7. No new compact companion is proposed; no covered existing theorem statement is changed. The final lead proposal records component/export holds separately.
