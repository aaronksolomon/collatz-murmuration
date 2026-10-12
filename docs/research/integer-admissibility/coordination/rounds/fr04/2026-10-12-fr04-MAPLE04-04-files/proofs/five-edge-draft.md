# MAPLE04 helper — five-edge fixed-integer nonattainment inside a conditioned formal hull

Date: 2026-10-12. Analytic candidate for MAPLE04. **Author candidate; independent review pending.** No reserved identity is claimed here; no shared record is edited. The source cutoff is c0c5b6fda5b76676836cdbc50b3c3875e5bfe8e7.

This is the successor to the historical four-edge C77 scratch construction in connector_alternative.md. The C77 construction was rejected by its actual-prefix/terminal-marker surplus budget. The five-edge construction below passes that budget and the OAK-J2 two-ended middle-numerator envelope for the declared retained prefix and one-letter suffix. It remains a bounded observation-class control, not a new Collatz invariant, an original ARR mass theorem, or a genuine path/cycle.

## 1. Precise outcome and observation class

There is a nonempty family on the actual FR04 numerical row with all of the following on one numeric scalar x:

- Positive odd, prime-to-three fixed integer endpoints, their exact indexed phases and heights, and the high floor.
- An actual complete left reset block, followed by the actual first reset prefix (1,2) at its image Z.
- An actual one-letter exponent-two incoming suffix at the later reset V, followed by an actual complete right reset block.
- One strictly ordered normalized clock across every retained actual state, the two sides of the unobserved middle, and an optional actual root prefix.
- Nonnegative remaining exponent surplus after subtracting both actual end pieces.
- Membership in the exact formal middle-numerator hull conditioned on those retained pieces, legal heights, and the mod-four reset marker at the middle source.
- An actual incoming54 history at the left complete packet's source; the already reviewed MR54-r2 reset-rich version can also be retained there.

Yet the specified five-edge gap between the fixed integers Z and V is not attained by any positive odd integer trajectory. The failure is already exposed by extending the retained true forward prefix by one additional actual letter.

Here **conditioned formal hull** means exactly the formal positive exponent words with the displayed budgets, indexed heights, retained prefix, retained suffix, and stated mod-four marker. It does not impose all consequences of the full fixed integer at the open middle source. In particular, it does not retain that integer's next exact two-adic valuation. The endpoints themselves remain fixed integers in the normalized difference and in the failed exact endpoint equation.

The gap is between two designated local packets and permits unselected resets. It is not asserted to be one complete next-reset block. This distinction is necessary: one formal extreme below has an interior reset.

## 2. Fixed row and exact mechanical placement

Use the adopted row

$$
(n,u,z)=(217976794617,137528045312,80448749305),\qquad
\beta=z/u,\qquad
\Lambda=2^n/3^u=1+\delta.
\tag{FJ.1}
$$

Write U_j=floor(j beta), alpha_j=U_{j+1}-U_j, m_j=j+U_j, and

$$
e_j=1+L_j+\alpha_j-L_{j+1},\qquad
A_j=\frac{3^j}{2^{m_j-L_j}},\qquad
P_j=\frac{X_j}{A_j}-x.
\tag{FJ.2}
$$

The fixed-row facts used are

$$
\frac7{12}<\beta<\frac{13}{22}<\frac35,\qquad
0<\delta<2^{-40},\qquad
2^{L_j}<A_j<2^{L_j+1}\quad(0<j<u).
\tag{FJ.3}
$$

The last inequality is the adopted fine-phase fact for a legal nonroot state; no phase is assigned by approximation.

Let a be the first index at or after 2^36 for which alpha_a alpha_{a+1}=11. Every factor of length 12 contains at least seven ones because 12 beta>7, and therefore contains adjacent ones. Thus

$$
2^{36}\le a\le2^{36}+10.
\tag{FJ.4}
$$

For theta=[az]_u/u, the adjacent pair means 2-2 beta<=theta<1. Direct rotation gives

$$
\alpha_{a-2}\alpha_{a-1}=10,\qquad
\alpha_a\alpha_{a+1}\alpha_{a+2}\alpha_{a+3}\alpha_{a+4}=11010,
\qquad \alpha_{a+5}=1.
\tag{FJ.5}
$$

For completeness, the phases at offsets 2,3,4,5,6 from a are respectively

$$
\theta+2\beta-2,\quad \theta+3\beta-2,\quad
\theta+4\beta-3,\quad \theta+5\beta-3,\quad
\theta+6\beta-4.
\tag{FJ.6}
$$

The interval for theta and FJ.3 determine the stated letters. At a-1 the phase is theta-beta and at a-2 it is theta+1-2 beta, proving the preceding 10. Put rho=alpha_{a+6}, which may be either zero or one; it is not silently fixed.

All subsequent local indices are in [a-56,a+7], well inside (0,u). The root prefix discussed in Section 7 is at indices 0 through 48 and is disjoint from them.

## 3. A single affine integer family and the actual end pieces

For an integer r>=0, define

$$
\begin{array}{lll}
R=616979+3145728r,&Y=925469+4718592r,&Z=347051+1769472r,\\
M=520577+2654208r,&W=390433+1990656r,\\
Q=54905+279936r,&V=41179+209952r,\\
N=61769+314928r,&T=46327+236196r.
\end{array}
\tag{FJ.7}
$$

Every displayed constant is odd and prime to three; every coefficient is divisible by both six and four. Thus all nine integers are positive odd and prime to three. The reset states R,Z,V,T are 3 modulo four, and Y,M,W,Q,N are 1 modulo four.

The following are exact integer identities:

$$
R\xrightarrow{1}Y\xrightarrow{3}Z
\xrightarrow{1}M\xrightarrow{2}W,\qquad
Q\xrightarrow{2}V\xrightarrow{1}N\xrightarrow{2}T.
\tag{FJ.8}
$$

For example, 3Y+1=8Z and 3Q+1=4V. Every target quotient is odd, so every displayed exponent is the actual valuation, not only a divisibility lower bound.

Place these integers and heights as follows.

| Phase | Integer | Height | Retained outgoing exponent |
|---|---|---:|---:|
| a-2 | R | 5 | 1 |
| a-1 | Y | 6 | 3 |
| a | Z | 4 | 1 |
| a+1 | M | 5 | 2 |
| a+2 | W | 5 | middle unobserved |
| a+4 | Q | 2 | 2 |
| a+5 | V | 1 | 1 |
| a+6 | N | 2 | 2 |
| a+7 | T | 1+rho | outside retained pieces |

FJ.2 and the exact phase factor FJ.5 verify every row. No integer at phase a+3 is supplied as part of the retained class.

The left word (1,3) and right word (1,2) are actual complete next-reset blocks, because their starts and terminal states are 3 modulo four and their intervening states are 1 modulo four. The positive entry into R is supplied in Section 6. The entry into V is already the actual exponent-two edge from Q. In the left word, the reset parameters are (r_run,ell,Q_excess)=(1,1,1); in the right they are (1,1,0). The affine parameter r in FJ.7 is unrelated to a reset run length.

The unobserved five-edge gap runs from Z at a to V at b=a+5. It has endpoint heights 4 and 1, mechanical letters 11010, exponent sum E=11, and surplus G=E-5=6. Its actual first all-one run and first positive edge are precisely the retained prefix (1,2), ending at W. The actual last edge is the retained exponent-two suffix from Q.

## 4. The sharp declared formal hull passes, but attainment fails

Removing the actual prefix and suffix leaves a two-edge open middle from W to Q with exponent sum six and surplus four. Its mechanical letters are 01, and its endpoint heights are five and two.

Since W=1 mod4, retain the marker that the first exponent k is at least two. Positivity of the second exponent gives k<=5. Each formal word

$$
(k,6-k),\qquad k\in\{2,3,4,5\},
\tag{FJ.9}
$$

has the legal height profile (5,6-k,2). Its exact affine numerator, if attained, is

$$
C_2=3+2^k\in\{7,11,19,35\}.
\tag{FJ.10}
$$

Thus [7,35] is the exact convex hull of the formal middle prices under the declared observations. Both endpoint extremes are legal. The upper extreme k=5 has second exponent one and an interior reset, allowed here because the five-edge gap is not a complete next-reset block.

The fixed integers in FJ.7 instead give

$$
64Q-9W=23.
\tag{FJ.11}
$$

Consequently they pass this sharp declared hull and also the generic OAK-J2 envelope [5,35], but no word in FJ.9 attains them. No choice of intermediate integer can repair FJ.11 because affine composition for any actual two-edge path would require 23=3+2^k.

The full five-edge numerator is

$$
2048V-243Z
=3^3\cdot5+2^3\cdot3\cdot23+2^9
=1199.
\tag{FJ.12}
$$

The full formal words retaining the end pieces and marker are

$$
(1,2,k,6-k,2),\qquad k=2,3,4,5,
\tag{FJ.13}
$$

with height profiles (4,5,5,6-k,2,1) and numerators

$$
\{815,911,1103,1487\}.
\tag{FJ.14}
$$

Therefore 1199 also passes their exact formal hull [815,1487], and necessarily passes any weaker full-gap hull obtained by forgetting some of these conditions.

The separate two-ended surplus budget passes: the actual prefix (1,2) contributes one surplus unit, the actual suffix contributes one, and G=6 leaves four. In OAK-J2 notation, p=2, m=1, q_middle=2, H=4. The joined numerator inequalities read 5<=23<=35 and do not reject this declared window.

**Immediate rejecting refinement.** The fixed W is actually 1 modulo eight. Its next exponent is exactly two, and

$$
W\xrightarrow{2}B,\qquad
B=292825+1492992r,\qquad
16Q-3B=5.
\tag{FJ.15}
$$

The remaining prescribed one-edge exponent is four. Any actual one-edge path has affine numerator one, whereas FJ.15 gives five. Thus retaining one additional actual forward letter rejects the candidate; even this residual normalized clock difference is positive. Equivalently, the actual next exponent from B is two and its image is 4Q-1, not Q.

There is no claim to pass the formal hull after conditioning on all exact valuations inferable from W. There is also no claim to defeat OAK-J2 with a maximal jointly compatible incoming suffix: a full later incoming54 includes enough of this short gap to expose the contradiction.

## 5. Nonempty high-floor family with one ordered scalar clock

Fix the numeric scalar

$$
x=2^{74}-5.
\tag{FJ.16}
$$

It is odd, prime to three, x=11 mod12, and 2^71+3<x<2^75. The source OAC-R22.1 proves, for this fixed row independently of a cycle premise,

$$
\delta(2^{71}+3)>2.1218888209\cdot10^9
=B_*:=21218888209/10.
\tag{FJ.17}
$$

This is also the numerical-scalar domain stated expressly in adopted FR03-R9. Hence delta x>B_*>2 billion, while delta x<2^34 by FJ.3. We do not infer this lower bound from an unproved genuine-root claim.

Choose r>=0 in FJ.7 such that

$$
\frac{\delta x}{4}<\frac{Z}{A_a}-x<\frac{\delta x}{3}.
\tag{FJ.18}
$$

The corresponding open interval for Z has width

$$
\frac{A_a\delta x}{12}>\frac43 B_*>1769472,
\tag{FJ.19}
$$

because L_a=4 gives A_a>16. The affine progression for Z has spacing 1769472. Its lower endpoint lies above the progression's initial positive constant. An open interval longer than one spacing therefore contains at least one member with r>=0. This proves nonemptiness without a search; choosing the least admissible r specifies one member.

The exact scale identities on the retained pieces and formal middle budget are

$$
A_{a-2}=\frac{16}{9}A_a,\quad
A_{a+1}=\frac32A_a,\quad A_{a+2}=\frac98A_a,\quad
A_{a+4}=\frac9{64}A_{a+2},\quad
A_{a+5}=\frac34A_{a+4},\quad
A_{a+7}=\frac98A_{a+5}.
\tag{FJ.20}
$$

The unspecified rho in the final height table makes the last equality exact on the actual row.

Every actual edge X_j→X_{j+1} has P_{j+1}-P_j=1/(3A_j). Between the separated pieces, the fixed endpoint equation FJ.11 gives

$$
\begin{aligned}
P_a-P_{a-2}&=\frac{5}{9A_{a-2}}=\frac{5}{16A_a},\\
P_{a+2}-P_a&=\frac5{9A_a},\\
P_{a+4}-P_{a+2}&=\frac{23}{9A_{a+2}}>0,\\
P_{a+5}-P_{a+4}&=\frac1{3A_{a+4}}>0,\\
P_{a+5}-P_a&=\frac{1199}{243A_a},\\
P_{a+7}-P_{a+5}&=\frac5{9A_{a+5}}.
\end{aligned}
\tag{FJ.21}
$$

All retained states are therefore strictly ordered on one normalized clock; the middle's positive difference is the difference of those same fixed integer endpoints.

From A_a>16 and A_{a+5}>2, the total forward price from Z through T is less than one. Including the incoming history in Section 6, every late retained clock lies in

$$
\frac{\delta x}{4}-1<P_j<\frac{\delta x}{3}+1.
\tag{FJ.22}
$$

Thus 0<P_j<delta x at every retained late state. Since each has A_j>1,

$$
X_j=A_j(x+P_j)>x>2^{71},
\tag{FJ.23}
$$

and each lies in its correct fine-phase corridor A_j x<X_j<Lambda A_j x. All heights are legal: the displayed heights are at most six; the elementary incoming construction below has heights at most 383, while U_j is enormous on [a-56,a+7]. The root-age bound also holds, since j>=2^36-56 but P_j<2^34/3+1<j/3.

The formal words FJ.13 also have nonnegative indexed heights bounded by U_j. This certifies their formal endpoint-height class and the hull; it does not certify a formal or actual word attaining the selected price 1199.

## 6. An actual entered left reset and its optional stronger past

Here is an elementary construction of one actual incoming54 at the complete left packet's source R. Starting at its fixed positive odd prime-to-three integer, repeatedly choose the least e in {3,4,5,6,7,8} such that

$$
H=(2^e X-1)/3
\tag{FJ.24}
$$

is integral and prime to three. There are two such choices: among the three exponents of the required parity, multiplication by powers of four cycles the three admissible residues modulo nine, and precisely one choice gives H divisible by three. Every predecessor is positive odd, is 1 modulo four, and enters its target by its exact exponent e>=3.

Assign each backward height by FJ.2. Every reverse step increases height by e-1-alpha, between one and seven. Starting from L_{a-2}=5, 54 steps therefore have heights between zero and 383, bounded by U_j at their interior indices. Each reverse step multiplies A by 2^e/3>=8/3 and loses clock 1/(2^e A)<=1/(8A). The total price lost before R is less than 1/(5A_{a-2}). Adding the actual (1,3) block from R to Z, the loss from Z to the oldest state is less than

$$
\frac5{16A_a}+\frac1{5A_{a-2}}
=\frac{17}{40A_a}<1.
\tag{FJ.25}
$$

This proves FJ.22 for the whole actual past and supplies the positive entry edge into R. It also gives an actual incoming54 at Z by taking the last 54 of the resulting 56 edges. All past states belong to the same scalar and fixed-row phase assignment. This is elementary reuse of the adopted R9 inverse-step mechanism, not a new genealogy restriction.

A stronger inspected local option is available without changing any endpoint or forward state: apply the independently reviewed SPRUCE04 MR54-r2 theorem at R. Its source phase is a-2>900, height is five, R is 3 modulo four and prime to three, its clock is above 30, and its actual complete outgoing word (1,3) has just been certified with legal heights, floor and corridors. At p=26 the theorem gives 2^28 alternative incoming54 histories, each with 26 shared complete earlier reset blocks and at least 22 height changes, losing less than 1/A_{a-2}. Choose one, for example the lexicographically least generated word. It lies wholly before R, so it cannot overlap the missing gap. FJ.22 remains valid.

The alternatives are not simultaneous original trajectories, and their count is not source weight. No incoming54 at V is supplied jointly with this past. Imposing a literal later past that spans the present five-edge gap would expose the exact incompatibility rather than repair it.

## 7. Optional actual root prefix and verified first-support class

The same numeric scalar FJ.16 has an actual 48-edge initial root prefix with exponents (1,2)^24:

$$
X^{\rm head}_{2j}=3^{2j}2^{74-3j}-5,\qquad 0\le j\le24.
\tag{FJ.26}
$$

Substitution proves each odd quotient and each exact valuation. The indexed heights are

$$
L_{2j}=\lfloor2j\beta\rfloor-j,\qquad
L_{2j+1}=\lfloor(2j+1)\beta\rfloor-j,
\tag{FJ.27}
$$

which are nonnegative and bounded by U_j. The first accumulated-exponent-34 crossing is at index 23. Their clocks satisfy P_0=0 and

$$
0<P_i\le i/3\le16<\delta x,\qquad 1\le i\le48,
\tag{FJ.28}
$$

with equality P_1=1/3 and strict P_i<i/3 for i>=2. Every nonroot prefix state has A_i>1 and hence exceeds x, establishing its floor and exact tube. The entire late incoming54 in Section 6 has clock larger than 16, so the two disjoint actual pieces are ordered on the same scalar. Their intervening trajectory is not supplied.

The exact TRA head-closure source S113/S127/S129 identifies sixteen surviving **first-support classes**, not sixteen root integers. Here L_0 through L_6 are zero and L_7=1, so r_first=7 and FirstShift=m_7-1=10. Its S113 mismatch is

$$
7153x+1568693=7153\,2^{74}+1497\,2^{10},
\tag{FJ.29}
$$

of exact valuation ten. Thus this actual prefix lies in the retained first-support class r_first=7. This is a verified class label, not all licensed-root filters.

It also passes the mechanical root ceiling: the zero-height mechanical A_t<2 yields W(0)>u/(2Lambda), hence

$$
m_{\rm mech}=\frac{\Lambda W(0)}{3\delta}>
\frac{u}{6\delta}>2^{74}>x,
\tag{FJ.30}
$$

using delta<2^-40 and u>6*2^34. No genuine root, original ARR selection, root-to-oldest attachment, or cyclic closure follows from these checks.

## 8. Strongest-prior comparison and exact deficit vector

| Prior | Exact relationship |
|---|---|
| Adopted FR03-R6.3 | Its attained fixed-endpoint numerator criterion already rejects FJ.11. This construction supplies a physical nonempty false positive for a weaker declared observation class; it is not a new independent Collatz obstruction. |
| ASPEN04/02 HULL1, corrected by /03 | The old toy failed the sharp upper hull. This fixed integer family passes both bounds of a stronger hull conditioned on the true prefix, literal suffix and W mod-four marker, as well as the corresponding full-gap hull. It still fails discrete attainment. |
| OAK04/04 J2 | Its existing C229 control passes the global unmarked hull and separate end budgets, but fails its joined residual numerator envelope. The present example passes J2.6 at p=2,m=1,q_middle=2,H=4 and also the stronger marker-conditioned [7,35] hull. This is a strict delta for that bounded window. Extending the true prefix by one letter, or retaining a maximal compatible suffix for this short gap, already rejects it. No defeat of the complete J2 method is claimed. |
| Historical MAPLE helper C77 scratch | C77 passed a coarse marker hull but its forced prefix consumed all surplus before the required terminal reset. FJ.7 passes both the prefix/suffix surplus budget and the conditioned middle envelope. C77 remains historical scratch, not an additional independent result. |
| PINE04/05 MC1 | MC1 carries a larger mass witness but has reversed clocks and, under the reviewed SPRUCE transfer, a full dense class that fails height gluing. Here all retained local states have legal phases and ordered clocks with a nonempty common numeric scalar; no above-F or original-selected mass is claimed. |
| SPRUCE04/01 MR54-r2 and JP1+26; FIR04/07 MR-HS26 | The reset-rich past is directly reused from MR54, without genealogy novelty. JP1+26 has a stronger simultaneous mass and convexified global-joining scope; the present construction has a concrete fixed integer gap passing a sharper local conditioned hull. These scopes are incomparable. |

**Realized on the same witness:** fixed numerical row; one numeric scalar in the adopted interval; actual positive odd prime-to-three flanking integers; indexed legal heights, fine phases and high floor at all retained actual states; entered complete left and right reset blocks; actual first reset prefix and literal one-letter incoming suffix; ordered clocks including the exact fixed-endpoint middle difference; a nonnegative two-ended budget; membership in the exact formal hull for that declared observation class; an actual incoming54 on the left, optionally the reviewed reset-rich version; an actual initial exponent-34-crossing root prefix, its retained S129 first-support class, and the mechanical ceiling.

**Failed:** the fixed five-edge gap Z→V with the displayed budget; its middle target 23 is not in the discrete attainable numerator set. The next true forward letter already rejects it.

**Unproved and not substituted by marginal checks:** all licensed-root predicates; a head-to-oldest attained connector; full canonical continuation; joint incoming54 at the later source sharing this earlier path; original ARR membership and its original common selected length; compulsory original occupied mass; the remaining cyclic path and least-period seam.

This is a rigorously scoped limitation of finite hull relaxation at fixed integer endpoints. It does not meet FR04's strongest joint method-limit outcome and supplies no original-selected occupied-weight upper. The useful next research target remains an original-population bound that retains the actual longer forward/incoming seam, or a nonempty attained long connector with the full licensed head and selector.

## 9. Source identities and execution boundary

All source identities below are repository blobs at the stated cutoff, not local snapshot hashes. Some inherited local snapshots have one extra terminal LF; the remote blob is authoritative.

- Adopted FR03 R5/R6/R8/R9: docs/research/integer-admissibility/coordination/rounds/fr03/2026-10-09-fr03-CPR1-01-files/results/FR03-results.md, blob d8d37cefd34418db592c8c6b9101618cac0e3e46.
- OAK04-J2: docs/research/integer-admissibility/coordination/rounds/fr04/2026-10-10-fr04-OAK04-04-work.md, blob f1a1df9779a8d11a06f172f70a20bb43aa90184d. Equations J2.4–6 and example J2.7–12; its maximal suffix clause is retained in the comparison.
- ASPEN04/02: docs/research/integer-admissibility/coordination/rounds/fr04/2026-10-12-fr04-ASPEN04-02-work.md, blob 63ca3ace33050322b5723d95193acd770bdb468f; /03 correction blob 323a9fa4435121fbc7d07a70c360269a03246bc4. Also inspected /04 c72b9ff5bcbdabd269ec38f7e483df590f4f4967 and /05 02472d9e2b1dfb2d435636cb1569e2c0e87d2107.
- SPRUCE04/01, MR54-r2 Entries 2–3 and JP1+26: docs/research/integer-admissibility/coordination/rounds/fr04/2026-10-10-fr04-SPRUCE04-01-work.md, blob 5b9b90953a46526c14692059d0c4f7db6782b690.
- PINE04/05 MC1: docs/research/integer-admissibility/coordination/rounds/fr04/2026-10-10-fr04-PINE04-05-work.md, blob 90838b5b7f512ecce2bc1755a4ddcbfd6bd01ab2.
- FIR04/07 MR-HS26: docs/research/integer-admissibility/coordination/rounds/fr04/2026-10-12-fr04-FIR04-07-work.md, blob ab5561e36c54ee2cc656f3df6eb35d9b35840474.
- OAC-R22.1: docs/research/integer-admissibility/descent-completion/order-apery-carry/results/order-apery-carry-results.md, blob 2505a435d34b795ee9d2544b58984310c9e73e14. Direct fixed-row numerical bound used in FJ.17; no cycle premise.
- TRA S113/S127/S129: docs/research/integer-admissibility/shared-research/tractable-row-atlas/results/tra-head-closure-results.md, blob 918fb722c083ff3e4a97d4611a336587408fc020. S129 is the sixteen first-support-class classification, with S113 the exact mismatch identity.

Only source inspection, analytic algebra, modular arguments and document writing/checks were used. No numerical research search, new finite experiment, or Lean execution supplied evidence. Independent review of this exact five-edge text is pending.

