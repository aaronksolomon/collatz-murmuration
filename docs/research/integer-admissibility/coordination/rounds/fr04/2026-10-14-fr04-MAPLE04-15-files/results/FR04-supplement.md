# FR04 supplemental draft — signed returns, source-pinned words and scoped method limits

Date: 2026-10-14, America/Los_Angeles. **Status: proposed assembly r1; NOT adopted and NOT independently accepted as an assembly.**

Owner: MAPLE04, continuing `MAPLE04-TAKEOVER-108b7629-d71a-462b-a96e-e3e8a27acf58`. This is the theorem-facing draft accompanying [MAPLE04/15](../../2026-10-14-fr04-MAPLE04-15-prop.md). The unchanged source statements have the independent receipts in the final source map; this assembled wording, dependency selection and restrictions still require ASPEN04's uninvolved final-revision review. Provisional labels FRC15-R1–R6 are not canonical FR04 result assignments. Codex owns integration.

This draft follows the [results standard](../../../../../../results-file-standard.md). FRC15-R1/R2 are the principal FR-local promotion recommendations. FRC15-R3–R6 are supporting analytic method/comparison lemmas, not four additional independent closing mechanisms. Strategy, optional held extensions and computational-certificate dispositions remain in the proposal.

## Common Result Context

### C1. One hypothetical cycle and one original selection

Unless a statement explicitly substitutes a finite-local observation class, fix one hypothetical positive odd Collatz cycle of **least odd period** u, one licensed canonical numerical root/head, and the adopted FR04 context:

```math
\begin{gathered}
(n,u,z)=(217976794617,137528045312,80448749305),\quad n=u+z,\quad \gcd(u,z)=1,\\
D=2^n-3^u>0,\quad \Lambda=2^n/3^u=1+\delta,\quad 0<\delta<2^{-40},\\
\lambda=\log_2\Lambda,\quad 0<u\lambda<1/4,\quad \beta=z/u<3/5,\quad \theta=\log_2(3/2)=\beta-\lambda/u,\\
2^{71}+3\le x=X_0=X_u<2^{75},\quad x\in\mathbb Z_{\mathrm{odd}},\quad
\min_tX_t\ge2^{71},\quad \delta x>21218888209/10.
\end{gathered}
\tag{FRC15-C1}
```

All licensed numerical roots and all sixteen S129 **head classes** remain quantified; no factor of sixteen counts numerical roots. The root is not assumed to be the minimum. Set

```math
\begin{gathered}
U_t=\lfloor tz/u\rfloor,\quad q_t=[tz]_u,\quad B_t=t+U_t-L_t,\quad
L_0=L_u=0,\quad L_t\ge0,\\
e_t=B_{t+1}-B_t\ge1,\quad 2^{e_t}X_{t+1}=3X_t+1,\quad \sum_{t=0}^{u-1}(e_t-1)=z,\\
A_t=3^t2^{-B_t}=2^{L_t+q_t/u}\Lambda^{-t/u},\quad
P_t=X_t/A_t-x,\quad P_{t+1}-P_t=(3A_t)^{-1},\\
P_0=0,\quad P_u=\delta x,\quad w_t=(\Lambda A_t)^{-1},\quad
\widehat w_t=\Lambda w_t=A_t^{-1},\quad W(S)=\sum_{t\in S}w_t,\\
W([0,u))=3\delta x/\Lambda,\quad w_0=\Lambda^{-1},\quad w_u=1,\quad
w_{t+1}/w_t=2^{e_t}/3.
\end{gathered}
\tag{FRC15-C2}
```

The endpoint u is not an additional selected source or a charged phase in [0,u). Nonroot weights satisfy 0<w_t<2^{-L_t}<=1. Original ARR selection supplies **one actually selected** length ell in 1–44 and its unchanged population A_ell:

```math
W(\mathcal A_\ell)>F:=145893750/17.
\tag{FRC15-C3}
```

Membership in this original selection is a hypothesis, not the definition “all locally feasible packets.” An actual selected source s is a reset, with e_s=1 and e_{s-1}>=2. Its complete outgoing word and true first following reset are

```math
\begin{gathered}
h_s=L_s\in\{0,\ldots,9\},\quad 1\le r_s\le47,\quad
\mathbf g_s=(1^{r_s},2+d_1,\ldots,2+d_\ell),\quad Q_s=\sum d_i\ge0,\\
R_s=r_s+\ell,\quad G_s=\ell+Q_s,\quad E_s=r_s+2\ell+Q_s,\quad
2\ell+5Q_s\le3r_s+29,\\
v_s=s+R_s\le u,\quad X_{v_s}\equiv3\pmod4.
\end{gathered}
\tag{FRC15-C4}
```

No selected cone, height or length bound is imposed on other actual primitive reset blocks. The connector between selected sources is its entire actual heterogeneous sequence of intervening reset blocks, including blocks outside any conditioned source subset.

### C2. Imported source, word and matching foundations

**Imported proved conditional:** [adopted FR04-C1–C9 and R1–R8](../../2026-10-12-fr04-CPR1-01-files/results/FR04-results.md), blob `3988c46c2bdae0fe2d7d2d80fe6739b837264c0b`, with its FR03/FR02 imports. In particular:

The 56 strict source-oriented cells have cut residues {[-z]_u,0,[z]_u,...,[54z]_u} and maximum width d=2688674476. Literal incoming54 exponents are not determined by a mechanical cell. At each actual selected source the literal incoming word f_s pins X_s=b(f_s) modulo 3^54 because X_s<2^85+2^45<3^54. The outgoing reset cylinder pins X_s absolutely when E_s>=h_s+75; that condition is not assumed throughout length25.

For any specified positive exponent word e of length m, p_j=sum_{i<j}e_i, E=p_m and

```math
C(e)=\sum_{j=0}^{m-1}3^{m-1-j}2^{p_j},\qquad
2^E X_{a+m}=3^mX_a+C(e).
\tag{FRC15-C5}
```

The exact odd-terminal cylinder is modulo 2^(E+1), whereas an actual terminal reset marker X_{a+m}=3 mod4 uses modulo 2^(E+2). These markers are not interchangeable. Actual positive odd word attainment and intermediate indexed legality remain necessary in the genuine cycle.

The adopted CELLPAIR lemma is **subset-stable**. For an actual B subset of A_ell, W(B)>M, m>=3, tau_m=2^(m-1)+30<delta*x, set B_m=B intersect {s>k+54,P_s>tau_m}; k is the actual first cumulative-exponent crossing34. Put S10=1023/512. If

```math
L=M-\left[90+3\tau_m+56S_{10}\left(1+\left\lfloor\frac{u-1}{T}\right\rfloor\right)\right]>0,
\tag{FRC15-C6}
```

one height/cell and ordinal parity contain a matching of pairwise disjoint **closed** intervals [a,b], both endpoints in this same B_m, span<T, later weight>L/1120 and count>=1+floor(L/1120). Both endpoints have Gamma>=L_k+7*2^(m-3)-1, with Gamma=U_s-U_k+L_k-h_s-C_s^- and C_s^- the actual incoming54 surplus. Source deletion must precede reapplication of this lemma; an old matching cannot be assumed to survive deletion.

For the later specializations use the **exact adopted** retained set R_ell from FR04-C8/C9: dynamically captured original sources, s>=900, P_s>30, noncut, and the (R,G)=(53,31) face removed. Define H7=(h<=6 or incoming54 mixed) and H8=(h<=7 or incoming54 mixed). The two distinct adopted populations are

```math
\begin{aligned}
\mathcal D_\ell&=\{s\in\mathcal R_\ell:H_7(s),\ Q_s\ge3,\ s\ge80000,\ C_s^-\le2000000\},\\
\mathcal V_\ell&=\{s\in\mathcal R_\ell:H_8(s),\ Q_s\ge3,\ s\ge8000000,\ C_s^-\le300000\}.
\end{aligned}
\tag{FRC15-C7}
```

**Imported Bound Result.** On D_ell, ell32–44, W(D)>1753171 and one closed-interval-disjoint span<90000 matching has later weight>225081/2. On the different V_ell, ell27–44, W(V)>3269110 and such a matching has later weight>870510. These near matchings have no forced common height/cell or q orientation. Neither inclusion between D and V, nor addition of their weights, is licensed. Length26's captured H9 population is distinct; short1–25 is not universally captured.

## FRC15-R1 — reviewed original-source resonance compensation

**Status: Proved conditional in OAK04-RNC1; proposed consolidated statement pending assembly review.**

Define a=53z-31u=414308493, d=12z-7u=2688674476 and b=24u-41z=2274365983. For 2<=R<=91 and arbitrary integer G,

```math
|Gu-Rz|\le d\iff(R,G)\in\{(12,7),(41,24),(53,31)\};\qquad
(R,G)\notin\{\cdots\}\Longrightarrow |Gu-Rz|\ge d+a.
\tag{FRC15-R1.1}
```

**Proof of the arithmetic lemma.** If |Gu-Rz|<d+a, then
|53G-31R|< (53d+144a)/u<2. The integer 53G-31R is therefore -1,0 or1. Since 31*12=7*53+1, their solutions in 2<=R<=91 are exactly (12,7),(41,24),(53,31),(65,38). Their absolute residues are d,b,a,d+a, respectively. The fourth lies on the exterior boundary, proving both conclusions for all integer G.

For an actual interval I=[p,q), write

```math
\mathfrak d(I)=\sum_{t=p}^{q-1}(e_t-1)-\theta(q-p)=\log_2(w_q/w_p).
\tag{FRC15-R1.2}
```

**Bound Result.** Let a0<b0<u be actual selected sources of equal height inside the same strict source cell. If their earlier actual packet P=[a0,v) has a nonexceptional aggregate in R1.1, its entire actual connector B=[v,b0) obeys

```math
v<b_0,\qquad \operatorname{sgn}\mathfrak d(B)=-\operatorname{sgn}\mathfrak d(P),\qquad
|\mathfrak d(B)|>\sigma:=414308492/137528045312.
\tag{FRC15-R1.3}
```

**Proof.** The total endpoint defect has absolute value<d/u+lambda. The earlier packet has
|d(P)|-(d/u+lambda)>=a/u-(1+R/u)lambda>(a-1)/u, since R<=91<u and lambda<1/(4u). Exact addition d(P)+d(B)=d([a0,b0)) forces the opposite sign and strict margin. The connector cannot be empty. Its actual complete-reset partition contains at least one packet with the sign of its total. No claim about the omitted packet's selection, height or length follows.

**Bound Result: six source-preserving matching cases.** The original sources force the following disjoint same-height/cell matching, each edge satisfying R1.3:

| One actually selected length and original population | Exceptional source allowance | Strict later-weight lower | At least pairs | Span bound |
|---|---:|---:|---:|---:|
| 25, Q>=3 | 593775 | 2361233387/9748480 | 243 | <20000000 |
| 26, Q>=3 | 142506 | 7847198781/4874240 | 1610 | <4000000 |
| 27, Q>=3 | 27405 | 8348118333/4874240 | 1713 | <4000000 |
| 28, Q>=3 | 4060 | 8449715773/4874240 | 1734 | <4000000 |
| 29–31, Q>=3 | 0 | 8467384893/4874240 | 1738 | <4000000 |
| 32–44, full original A_ell | 0 | 3440044857/1218560 | 2824 | <4000000 |

**Proof of transport.** In the high-Q cases ell>=25 the only potentially exceptional aggregate is (53,31), requiring r=53-ell, Q=31-ell, E=84 and ell25–28. Every such source is dynamically captured because 84>=h+75. At fixed ell there are at most binom(30,31-ell) complete outgoing words, hence that many actual sources by absolute capture and least period, without multiplying by heads, heights or phases. Delete these from the SAME original high-Q population and reapply C6. The adopted predivision lowers are 7529450987/8704 at m19,T20million and 8467384893/4352 at m20,T4million. Subtract the indicated allowance, then divide by1120. The final full-original row has no exceptional aggregate since G>=ell>=32, and uses the adopted stronger predivision lower3440044857/1088 at m20,T4million. All counts are 1+floor(the displayed strict later-weight lower), using w_b<1. The first row retains Gamma>=L_k+458751; the others retain Gamma>=L_k+917503. Closed-interval disjointness supplies distinct compensating physical packets, one per pair.

**Scope.** The last row is not asserted high-Q. The six length cases are alternatives, not additive populations. Positive weight drift is not positive canonical-height gain. The small signed period total lambda does not bound unsigned connector variation; the coarse upper sum|e_t-log2(3)|<=z+theta*u<2z is nonclosing. No occupied matching upper is proved.

**Provenance:** OAK04/14 RNC.1–13; independent MAPLE04/13 and BIRCH04/37. Formal RNC-FC is not an integer-attained source theorem and is not a premise here.

## FRC15-R2 — corrected repeated-word source sieve and same-set complements

**Status: Proved conditional, consolidating reviewed ASH04-DPIN/SCAP/QREP, including the published successor correction.**

### R2a. Exact fixed-source, identical-word criterion

Fix a complete reset-form word w=(1^r,2+d_1,...,2+d_ell), r,ell>=1, length R, exponent sum E, A=3^R, B=2^E, numerator C=C(w), and D_w=B-A. For a positive odd source Y and K>=1,

```math
Y\text{ realizes }w^K\text{ with final reset marker}\quad\iff\quad
2^{EK+2}\mid D_wY-C.
\tag{FRC15-R2.1}
```

**Proof.** Put H_K=sum_{j=0}^{K-1}B^(K-1-j)A^j. Then H_K is odd, D_w H_K=B^K-A^K and the repeated numerator is C H_K. Since the word starts with exponent1 and R>=2, C=3^R mod4=-D_w mod4. The displayed modulus therefore forces Y=3 mod4, and
A^K Y+C H_K=B^K Y-H_K(D_wY-C)=3B^K mod4B^K. The imported exact word cylinder gives every positive odd intermediate state, exact exponent and final reset marker. Conversely the actual repetition satisfies H_K(D_wY-C)=B^K(Y-X_K); both ends are3 mod4, and H_K is odd, yielding the modulus.

**Bound Result.** For T=D_wY-C nonzero the maximum possible complete repetitions with the final reset marker is

```math
K_{\max}(Y,w)=\max\left(0,\left\lfloor\frac{\nu_2(|T|)-2}{E}\right\rfloor\right).
\tag{FRC15-R2.2}
```

Keep T=0 separate: it is the fixed-point case of the exact word map, not a valuation to insert into R2.2. On a genuine least-period cycle with R<u this shorter actual return cannot occur. This does not assert absence of arbitrary shorter positive cycles outside the stated hypothesis.

For a genuine nonroot source of height h, discrete q<=u-1 and lambda<1/(4u) give
q/u+(1-v/u)lambda<1. Hence Y<2^(h+1)x<2^(h+76). With M=|D_w|2^(h+76)+C, an actual nonzero T satisfies 2^(EK+2)<=|T|<M. Thus

```math
K\le\left\lfloor\frac{\operatorname{bitlength}(M-1)-3}{E}\right\rfloor.
\tag{FRC15-R2.3}
```

Indeed EK+2<=bitlength(M-1)-1. The old DPIN numerator -2 is safe but one-bit loose, not the exact rewrite; the published SCAP correction -3 is retained. The nonroot octave is not justified by discarding Lambda>1.

### R2b. Original first-image injection gives a source-count bound

For one subset S of the original A_ell with Q_s>=q0, define S_K to contain precisely sources with v_s<u whose first image begins K actual complete (1,2) packets and the final reset marker, using the genuine cyclic lift when needed. If called an omitted prefix of a selected-to-selected connector, require this entire prefix to lie inside that actual connector. Set

```math
H_\ell(q_0)=9+\left\lceil3(47+\ell)/5\right\rceil-\ell-q_0,\qquad
d=H_\ell(q_0)+74-3K.
\tag{FRC15-R2.4}
```

**Bound Result.** When H_ell(q0)>=2,

```math
\begin{cases}
\#S_K=0,\quad W(S_K)=0,&d\le0,\\
\#S_K\le2^d-1,\quad W(S_K)<2^d-1,&d\ge1.
\end{cases}
\tag{FRC15-R2.5}
```

**Proof.** Different actual selected sources s<t have v_s<=t<v_t, since a complete reset packet contains no other reset. Their nonroot image phases and, by least period, image integers Y_s are distinct. The selected height equation and beta<3/5 give L_{v_s}<=H_ell(q0). Since x is an odd integer, x<=2^75-1, and therefore
0<Y_s+5<2^(H+76)-2^(H+1)+5<2^(H+76).
R2.1 for (1,2), whose D_w=-1 and C=5, says Y_s+5=m_s2^(3K+2), m_s>=1. Thus 1<=m_s<2^d; the m_s are injective in selected s. Count these integers and use each original w_s<1. In the empty case the weight is zero, never a claimed strict negative upper.

For q0=0, the strongest reviewed boundary table is:

| Original selected length | H upper | Last indicated repeat class | Source count / next forbidden class |
|---|---:|---:|---|
| 1–44 | 37 | K36 | <=7; K>=37 impossible |
| 26–44 | 27 | K33 | <=3; K>=34 impossible |
| 32–44 | 25 | K32 | <=7; K>=33 impossible |
| 44 | 20 | K31 | <=1; K>=32 impossible |

The corresponding positive-count source weights are strictly below7,3,7,1. These supersede the former loose repetition ceilings37/33/33/31 by36/33/32/31, respectively. At the literal root Y=x, not a nonroot image, R2.1 gives K<=24 directly; the root is not another selected source.

**Bound Result: high-Q same-population consequences.** On D_ell, ell32–44, q0=3 yields H<=22, so at most seven selected sources have K>=31 and none has K>=32. On V_ell, ell27–44, H<=24, so at most three have K>=32 and none has K>=33. Hence, on these separately defined original sets,

```math
W(\mathcal D_\ell\setminus(\mathcal D_\ell)_{31})>1753164\quad(32\le\ell\le44),\qquad
W(\mathcal V_\ell\setminus(\mathcal V_\ell)_{32})>3269107\quad(27\le\ell\le44).
\tag{FRC15-R2.6}
```

For original high-Q length25, H25(3)=25 gives the separate K32 source cap7 and forbids K33, without requiring outgoing absolute capture at every length25 source. A terminal-root image cannot contribute to these long-repeat exceptions because its root repetition bound is24.

### R2c. The actual later selected endpoint forces a further tail

Let s<t<u be consecutive in the one original A_ell, and suppose their actual connector starts at v_s with K complete (1,2) packets ending at b=v_s+2K<=t. The same attained integers satisfy

```math
Y+5=m2^{3K+2},\qquad Z:=X_b=4m9^K-5,\quad m\ge1.
\tag{FRC15-R2.7}
```

For K>=27, 9^27>2^85 and Z>2^85, while the actual later selected X_t<2^(h_t+1)x<2^85. Therefore b<t. Its nonempty actual reset tail of duration g=t-b and exponent sum E_tail must satisfy

```math
2^{E_{\rm tail}}X_t=3^gZ+C(\text{tail})>3^gZ,\qquad
2^{E_{\rm tail}+h_t+1}x>3^g(4m9^K-5),
\tag{FRC15-R2.8}
```

and E_tail>=bitlength(3^g(4m9^K-5))-85. This packages an inherited attained-word magnitude test for the specified prefix; it does not create a second clock budget or assert that a compensating tail exists for every aggregate.

**Scope.** Identical full words, final markers and one attained image integer are essential. No positive original mass is forced into the repeated subclass. The large heterogeneous complement remains uncontrolled. Later terminal-modified TVP, direct-join DJOIN and heterogeneous HC32 are not imported from their parent reviews.

**Provenance:** ASH04/30–32; ELM04/19 and WILLOW04/19 independently accept the exact source hierarchy and corrections.

## FRC15-R3 — two finite-local potential obstructions, with the real root seam

**Status: Proved on the explicitly declared finite-local class; supporting method lemma. The genuine-cycle context is not asserted for the local control.**

Use the saved actual P0112 root x=28086369906650861427707. Its after-head reset sources81,83,89 have actual height6; the two complete source intervals have words (1,2) and (1,1,2,1,2,3). The latter includes the omitted length-two packet86–89. Their literal incoming54 windows start after the first exponent-34 crossing k=24, but their clocks satisfy **7<P<8**, not P>30. Define I_ab=sum_{a<=t<b}widehat w_t.

**Bound Result.** A common height-affine potential Phi_t=c_{h_t}widehat w_t+d_{h_t}, with arbitrary real coefficients allowed to depend on this root and local length, cannot satisfy widehat w_a<=kappa I_ab+Phi_a-Phi_b on both intervals unless

```math
\kappa\ge282/589>\epsilon:=7781/5440000.
\tag{FRC15-R3.1}
```

**Proof.** The two source weight multipliers are8/9 and1024/729; their source-normalized costs are5/3 and881/243. The identical endpoint heights cancel d6. Dividing by each earlier weight yields
1<=(5/3)kappa+c6/9 and 1<=(881/243)kappa-295c6/729.
Multipliers295 and81 cancel c6, giving376<=(2356/3)kappa. These are logical dual multipliers, not physical copies or selected weights.

**Bound Result.** Replace the potential by Psi_t=c_{h_t}x/X_t+d_{h_t}. On the same two finite-local intervals the required coefficient obeys

```math
\kappa\ge\frac{\mu_1+\mu_2}{(5/3)\mu_1+(881/243)\mu_2}>2/5>\epsilon,
\quad \mu_1=9Y_0(y-Y_2),\quad \mu_2=8Y_2(y-Y_0),
\tag{FRC15-R3.2}
```

where Y0=X81, y=X83=(9Y0+5)/8>30 and Y2=X89=(729y+881)/1024.

**Proof.** Normalize the potential coefficients on the two intervals. They are (x/widehat w81)(y-Y0)/(Y0*y) and (9x/(8widehat w81))(Y2-y)/(y*Y2), so the indicated positive multipliers cancel them exactly. The affine equations give Y0-Y2=(1631y-13049)/9216>0 and 2Y0-y-Y2=(607y-18169)/9216>0. Thus mu1/mu2>9/4, and the numerator minus2/5 times the denominator equals mu1/3-547mu2/1215>0.

On a genuine closed cycle the normalized-weight potential has boundary Phi0-Phiu=-c0*delta, not zero; the inverse-state potential has Psi0=Psiu since X0=Xu=x and both heights are0. The height-six control does not bound c0, so R3.1 does not exclude all larger-kappa certificates with separately justified root credit. A full-period reward certificate must cover omitted packets too, with zero selected reward where appropriate.

**Scope.** The half-open test intervals are edge-disjoint but their closed intervals share83, so they are not an FR04-R7 matching. The symbolic root lift x+j2^140 preserves the finite exponent92 prefix of total139; nonzero lifts leave the numerical root band. Neither the local control nor its lift establishes full S129 licensing, original ARR membership, the P>30 carrier, or cyclic closure. No claim about arbitrary phase/word-dependent potentials follows.

**Compute Support.** The finite-local source predicates and literal words use the already saved [CPR1/14 witnesses](../../../cr14/2026-10-13-cr14-CPR1-14-files/witnesses.json), blob `c5e3bbc5a82c7084521b7fdcd2211f48fbfee98d`, and the MAPLE04/10 certificate artifacts. No replay was performed for this assembly; independent source-semantic acceptance is ELM04/15, with WILLOW04/13 additionally accepting HAP1.

## FRC15-R4 — periodic zero-clock feasibility on one-orientation partial relations

**Status: Proved conditional in reviewed WILLOW04-SDRIFT-P/r2; supporting method lemma.**

Return to the genuine C1–C2 context. Set psi_t=x/X_t=widehat w_t/(1+P_t/x), so psi0=psiu=1. For nonroot a<b of equal height put xi=log2((x+P_b)/(x+P_a)), with0<xi<lambda. Then

```math
\log_2(\psi_b/\psi_a)=(q_a-q_b)/u+(b-a)\lambda/u-\xi.
\tag{FRC15-R4.1}
```

Distinct integral fine residues and lambda<1/(4u) imply psi_b/psi_a>2^(3/(4u)) on q inversions and psi_b/psi_a<2^(-3/(4u)) on q rises. Also widehat w_a<Lambda*psi_a.

**Bound Result.** On **all equal-height q-inversion edges alone**, one potential Psi=-2u*psi satisfies

```math
\widehat w_a\le0\cdot I_{ab}+\Psi_a-\Psi_b,\qquad \Psi_0=\Psi_u.
\tag{FRC15-R4.2}
```

On **all equal-height q-rise edges alone**, the different potential Psi=+4u*psi satisfies the same inequality and periodicity.

**Proof.** For inversions, Psi_a-Psi_b>2u*psi_a(2^(3/(4u))-1)>(3/2)ln2*psi_a>Lambda*psi_a. Here ln2>2(1/3+1/81)=56/81, so(3/2)ln2>28/27>1+2^-40>Lambda. For rises, write t=3ln2/(4u) in(0,1); 1-exp(-t)>t/2 gives4u*psi_a(1-exp(-t))>(3/2)ln2*psi_a. This proves both separately.

**Scope.** These are two different sign choices, not one potential on mixed orientations. Partial inversion pairs do not tile the root-to-root period or cover every original selected reward. Their edge feasibility with kappa0 does not make physical connectors free. The adopted H7/H8 near matchings have different, unrestricted pair orientations. Thus this does not contradict R3's mixed-sign finite-local obstruction or supply an occupied-weight upper. The old nonperiodic SDRIFT mechanism is superseded on this seam-safe observation class, not on unrelated pair families.

## FRC15-R5 — falsification of an unconditional local packet-internal terminal-Q tax

**Status: Falsified assertion, with a proved local counterfamily in reviewed ELM04-TE1; supporting method lemma.**

This statement substitutes the finite-positive-integer local packet class for C1's genuine-cycle assumption. For a complete word g=(1^r,2^(ell-1),2+Q), all prefix sums before its last edge are independent of Q. Consequently

```math
\begin{gathered}
W([s,v))=w_sK_{\min}(r,\ell),\qquad
K_{\min}=\sum_{j=0}^{r-1}(2/3)^j+(2/3)^r\sum_{j=0}^{\ell-1}(4/3)^j,\\
w_v/w_s=2^{r+2\ell+Q}/3^{r+\ell}.
\end{gathered}
\tag{FRC15-R5.1}
```

The actual local P0112 packet100–106 is (1,1,1,1,1,7), with r5,ell1,Q5, predecessor exponent3 and following exponent1. Its internal factor is665/243=K_min(5,1), while its image factor is4096/729. The full eight-edge word from99 is (3,1,1,1,1,1,7,1), total exponent16. Adding2^18*j, j>=0, to its initial positive odd integer adds3^k*2^(18-p_k)*j at stage k. The shift before each valuation has at least the required two spare dyadic bits, preserving exact exponents, positive odd states and both reset markers.

Therefore every c>0 fails the assertion that **every** such locally attained packet satisfies

```math
W([s,v))\ge w_s\bigl(K_{\min}(r,\ell)+cQ\bigr).
\tag{FRC15-R5.2-false}
```

The final edge changes the image and next-packet weights rather than an already-owned internal pre-edge term. This does not refute a correctly conditioned image-plus-connector cost, or establish the counterfamily's original ARR selection, licensed head or cycle seam. The lifted packets need not share one numerical global root.

**Compute Support.** The unchanged finite seed and markers are in the CPR1/14 witness identified in R3. The local algebra and lift are independently accepted in WILLOW04/14 and FIR04/23; the assembly did not re-execute the witness code or promote a new empirical census.

## FRC15-R6 — strongest-prior absorption of the separate image scalar price

**Status: Proved conditional in reviewed FIR04-IMG-ABS; supporting comparison and pruning lemma.**

Take a genuine proper connector [v,b) from a true reset image Y=X_v to a later reset. Write g=b-v, r=nu2(Y+1)-1>=1 and rho=2/3. The first r edges are exponent1 and a positive edge must follow before another reset, hence g>=r+1.

**Bound Result.** The adopted geometric floor B_g and the image-readable first-run floor C_r on the SAME normalized clock satisfy

```math
\begin{gathered}
W([v,b))\ge B_g:=3w_v(1-\rho^g),\qquad C_r:=3w_v(1-\rho^{r+1}),\\
B_g-C_r=3w_v(\rho^{r+1}-\rho^g)\ge0,
\quad B_g=C_r\iff g=r+1.
\end{gathered}
\tag{FRC15-R6.1}
```

For g>r+1, the first positive exponent e=e_{v+r}>=2 is nonterminal, and

```math
W([v,b))\ge B_g+(2^e-2)w_{v+r}(1-\rho^{g-r-1})>B_g>C_r.
\tag{FRC15-R6.2}
```

**Proof.** Minimal exponent1 continuation has geometric weights w_v*rho^j, proving B_g. The first r+1 actual pre-edge terms give C_r. Their difference and equality case follow from0<rho<1. When the positive exponent is nonterminal, each subsequent term is at least2^(e-1) times the corresponding all-one term. Summing the geometric tail difference yields exactly the correction in R6.2. At g=r+1 that positive edge is terminal, changes no pre-edge term in the interval, and its magnitude creates no internal uplift.

**Absorption scope.** A candidate graph already retaining the actual duration and B_g gains no additional scalar rejection by imposing C_r. It must not add B_g and C_r as separate debits. The source integer, forced run, nonterminal prefix and attained endpoint remain useful predicates; a graph without those hypotheses is not claimed covered. At a touching boundary v=b the gap is empty and the image charge is zero. At a terminal root image v=u, w_u is not charged. Summation requires a common actual clock, disjoint owned edges and the true root prefix/suffix. This is not a new conservation law or a capacity upper.

## Open boundary and imported capacity interface

The imported sufficient targets remain **upper bounds still to be proved**: an original-target-covering actually attained relation with maximum later-endpoint canonical matching weight <=225081/2 for the H7/S47 ell32–44 carrier, or <=870510 for the separate H8/CB10 ell27–44 carrier. The maximum is over compatible, closed-interval-disjoint actual pairs with one common root/head and the original source predicates. A source-word congruence, small repeated-word exception, formal countercontrol or uniform local potential test does not establish this maximum.

No selected length is excluded. Short1–24 retains its all-length forks; length25 has its own high-Q/CELLPAIR population without universal capture; length26 keeps a separate captured H9 population; H7 on27–31 and H8 on27–44 retain their different guards. Literal histories and actual heterogeneous intermediate words must remain on the same witness.

## Exact source and independent-review map

All filenames below are relative to the FR04 round directory; every label above refers to these unchanged primary bytes. A source review is not acceptance of this assembled file.

| Draft mechanism | Primary source / exact Git blob | Independent receipt / exact Git blob |
|---|---|---|
| R1 | `2026-10-13-fr04-OAK04-14-work.md` / `4def27cb0fc41ff2bbcc6b523692c869dffd0cc8` | `2026-10-13-fr04-MAPLE04-13-rev.md` / `5ac3ec6da2cc8109159b5a28925b9298d897697e`; also `2026-10-13-fr04-BIRCH04-37-rev.md` / `e50b0cbb7a6a7cde6e7298f0745d9ac30e547d43` |
| R2 exact word | `2026-10-13-fr04-ASH04-30-work.md` / `32330d4c7edde0c03fc3e0ac358e320bf3390bb2` | `2026-10-13-fr04-ELM04-19-rev.md` / `f2c62fa5421545618143d5df23e4b2cfe31f518c` |
| R2 corrected cap and tail | `2026-10-13-fr04-ASH04-31-work.md` / `84e026517ae3d21fdd5af0754c33ab16fdd670b1`; `2026-10-13-fr04-ASH04-32-work.md` / `22a29d633342c60a21099eb5d89ee2bb6ca6b7cb` | `2026-10-13-fr04-WILLOW04-19-rev.md` / `35392ebc2c6713687df5479cfadc9713db56a4da` |
| R3 | `2026-10-13-fr04-MAPLE04-10-files/height-affine-certificate.md` / `dff3e34e1b017b082a795f22d4eebf9c49d68984`; `2026-10-13-fr04-MAPLE04-10-files/reset-balance-and-periodic-potential.md` / `c8b0f12d295dd07cd4f84dfb72d8b1f81e2b8a54` | `2026-10-13-fr04-ELM04-15-rev.md` / `8a021d273fc159540e24d05df49db5b7e2613a7d`; HAP1 also `2026-10-13-fr04-WILLOW04-13-rev.md` / `98ff1310954d95f15cdff2c9f5e8ab6d8c96eee3` |
| R4 | `2026-10-13-fr04-WILLOW04-16-work.md` / `83790a78837753893e49b977d9182d88795c49d0` | `2026-10-13-fr04-ELM04-21-rev.md` / `d76415b7492739beac099508b4429b60880b00d1` |
| R5 | `2026-10-13-fr04-ELM04-14-work.md` / `eb47b6b781fe98c9032d94efee441bd0a8fd3fd2` | `2026-10-13-fr04-WILLOW04-14-rev.md` / `5c975a237064fbde7e5275de0ab2f6ae8b687196`; `2026-10-13-fr04-FIR04-23-rev.md` / `02433a81c6d4c889909b9cf2b86bd3a34d1a68b6` |
| R6 | `2026-10-13-fr04-FIR04-24-work.md` / `f12b4a9df1a76320c279d34859e31214d7d05c17` | `2026-10-13-fr04-MAPLE04-13-rev.md` / `5ac3ec6da2cc8109159b5a28925b9298d897697e` |

The independently returned `2026-10-14-fr04-ASPEN04-19-rev.md`, blob `7c22e50f23c361e65b4d2f900f8df9243810fb53`, assessed the earlier MAPLE04/15 **r0**, accepted PFK's two-word evidence at its own scope, and explicitly held final assembly adoption. It does **not** accept this subsequently written r1. Optional TVP, REN, DJOIN, HC32, TCPAIR, OMC, PV4/PSC1, DRL2 and unpublished MAPLE04/14 are not mathematical premises of this supplement.
