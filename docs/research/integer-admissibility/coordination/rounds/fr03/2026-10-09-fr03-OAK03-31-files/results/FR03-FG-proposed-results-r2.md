# FR03 F-G proposed result sections — same-head root pinning and chronological reset carriers (r2)

Date: 2026-10-09 (America/Los_Angeles). **Status: DRAFT FOR INDEPENDENT REVIEW AND CODEX INTEGRATION; NOT AN AUTHORITATIVE RESULTS FILE.**
Text revision r2: mechanical/source-precision repairs prescribed by independent [ELM03/22](../../2026-10-09-fr03-ELM03-22-rev.md), exact original r1 Git blob `ef0adc1e81ce6ee0fab9d280e7014c3935427569`. This corrected *new* file is an append-only proposed successor; its delta must be checked against the ELM22 review before authoritative integration.
Author/proposal owner OAK03, immutable claim `OAK03-20261009-1fadb81af3b34ae98ebdc071ece86789`.
This file is the **proof-bearing proposed insertion** associated with [OAK03/28 proposal](../../2026-10-09-fr03-OAK03-28-prop.md) and [OAK03/31 proposal delta](../../2026-10-09-fr03-OAK03-31-prop.md). Provisional labels `FG-P1`–`FG-P4` and `FG-H1` are *not canonical codes*. The reviewed premises do not exclude the fixed row; the changed proposed assembly `FG-H1` still needs ELM noncoauthor review.

## Common Result Context

Fix **one hypothetical genuine positive odd-integer cycle of least odd period** \(u\) on the frontier row, with one genuine canonical root \(x=X_0\), one full word \(L\), actual states \(X_t\), and one original compulsory ARR10/ARR11-selected population \(\mathcal A_{\ell_*}\):
\[
\begin{gathered}
(n,u,z)=(217976794617,137528045312,80448749305),\quad n=u+z,\quad \gcd(u,z)=1,\\
D=2^n-3^u>0,\quad\Lambda=2^n/3^u=1+\delta,\quad0<\delta<2^{-40},\\
2^{71}\le\min_tX_t,\quad 2^{71}+3\le x<2^{75},\quad
1\le\ell_*\le44\quad\text{(reviewed PC75)},\\
U_t=\lfloor tz/u\rfloor,\quad m_t=t+U_t,\quad
B_t=m_t-L_t,\quad e_t=B_{t+1}-B_t\ge1,\\
L_0=L_u=0,\quad L_t\ge0,\quad
2^{e_t}X_{t+1}=3X_t+1,\quad X_u=x,\\
q_t=[tz]_u,\quad A_t=3^t2^{-B_t}
=2^{L_t+q_t/u}\Lambda^{-t/u},\quad
w_t=(\Lambda A_t)^{-1}.
\end{gathered}
\tag{FG-C1}
\]
The original selected population is **not** an arbitrary reset-source set: all its actual incoming ARR ancestry, head/root, local full word, positive integer state and true canonical weight belong to this **single cycle**. Accepted FR02-R1/R5/R6 and independently reviewed PC75 imply
\[
W(\mathcal A_{\ell_*})>
\vartheta W>F:=\frac{145893750}{17},
\qquad\vartheta=\frac{7781}{5440000},
\qquad W=\sum_{t<u}w_t=\frac{3\delta x}{\Lambda}.
\tag{FG-C2}
\]
One common selected length \(\ell_*\) is chosen by the **actual** ARR selection. The original \(\ell\le32\) branch remains; no determinant primality or minimum-root convention is imposed. Any full-period proof must cover every licensed root/head and every \(\ell\in[1,44]\).

**Imported proved/reviewed interfaces.** FR02 results rev2, blob `35d2b3d7cd865ab9a2922ee7a1b014b87813cfac` (common context; R1 clock, R5 actual-block map, R6 compulsory selection); PC75-r1, blob `3846da3e9aea1806adf51da682844daee5d16314`, independent ELM03/13 review blob `fb156049b32d620258624ea9294ade4dae9f29f4`; standard exact head parity cylinder and MAPLE03-JG1 *exact gap* numerator identity (latter derivation is source proof, but no independent endorsement of its new results is imported); HP35 and TCC scopes/pinned reviews itemized below.

## FG-P1 — a compulsory common true head pins a root for every later packet

**Status: Proved conditional in the hypothetical-genuine-cycle domain; independently semantically reviewed.** Sources: MAPLE03/12 HP35-r1 blob `cbfb4ecf24c170ede58654b5634840b2de441689`; MAPLE03/13 HP35-r2 gluing blob `ad0496332a44a2cfb87b903d8d29257ca2c8852a`; noncoauthor reviews ASH03/19 blob `e69966f980c10a1cf32b2ccf37b14791e662006c` and SPRUCE03/39 blob `d23bb9b3d617bc1248005b2a52e9cd7f25d46395`.

**Bound Result.** Fix one actual nonroot packet integer \(X_s\) at \(0<s<u\), with its *actual* phase \(s\) and height \(h=L_s\). For a compatible genuine numerical root,
\[
I(X_s,s,h)=\left(a,\Lambda a\right),\qquad
a=\frac{X_s}{\Lambda A_s},\qquad |I|=\delta a<2^{35}.
\tag{FG-P1.1}
\]
Fix one actual root-head exponent prefix
\(\eta=(e_0,\ldots,e_{k-1})\), total exponent \(E_\eta=\sum_{j<k}e_j\), and affine numerator
\[
C_\eta=\sum_{j<k}3^{k-1-j}2^{\sum_{i<j}e_i}.
\tag{FG-P1.2}
\]
The true odd endpoint satisfies
\[
x\equiv c_\eta:=
3^{-k}\bigl(2^{E_\eta}-C_\eta\bigr)
\pmod{2^{E_\eta+1}}.
\tag{FG-P1.3}
\]
If \(E_\eta\ge34\), the set \(I(X_s,s,h)\cap(c_\eta+2^{E_\eta+1}\mathbb Z)\) has **at most one integer**; the possible candidate is the first such class element strictly above \(a\), provided it is also strictly below \(\Lambda a\) and passes every allowed integer root/head test. If the head endpoint is an *actual reset start*, one may instead use its parity \(X_k\equiv3\bmod4\):
\[
x\equiv3^{-k}(3\cdot2^{E_\eta}-C_\eta)\pmod{2^{E_\eta+2}},
\tag{FG-P1.4}
\]
and \(E_\eta\ge33\) suffices.

**Bound Result — genuine all-length bulk.** Let \(k\) be the first actual root-prefix position at which \(E_\eta\ge34\). Every genuine cycle has **one common such head**, with \(1\le k\le34\), and for its original selected packet,
\[
\boxed{W(\mathcal A_{\ell_*}\cap\{s>k\})>F-35.}
\tag{FG-P1.5}
\]
Every retained **actual** source paired with this same head gives the **same true** root, rather than an independently chosen root per source; no exact head-to-source integer path follows from unique root feasibility alone.

**Proof.** The strict interior source corridor is \(A_sx<X_s<\Lambda A_sx\), giving (P1.1); if a genuine root \(x<2^{75}\) is in it, then \(a<x<2^{75}\) so \(\delta a<2^{-40}2^{75}=2^{35}\). Compose the exact root-prefix successor equations and reduce the odd terminal numerator modulo \(2^{E_\eta+1}\) to obtain (P1.3). A lattice of spacing \(2^{E_\eta+1}\ge2^{35}\) meets this shorter open interval at most once; an actual reset endpoint supplies the additional bit (P1.4). Choose the first threshold crossing \(E_\eta\ge34\). Because each \(e_j\ge1\), \(k\le34\). The selected indices \(0\le s\le k\) number at most 35 and each has \(w_s<1\); subtracting them *once from the one genuine selected mass* gives (P1.5). If two genuinely realized gaps start at the same head integer, deterministic accelerated odd Collatz iteration makes their overlapping prefixes equal. This **does not** provide their existence and must not be charged as another independent path restriction. \(\square\)

**Discussion.** This is a root/packet pinning *inclusion*, not root-fiber nonemptiness, a list of sixteen numerical roots, a bound on the number of possible heads, an integer-gap realization, or a whole selected-mass upper.

## FG-P2 — root-inclusive chronological reset chain and sharp formal gap cost

**Status: Proved conditional as a finite target-covering capacity reduction; independently reviewed on the corrected r2 scope.** Sources: OAK03/14 RW1 blob `dc1e633f2c68b254c6ca0ee7ffcb67d48b472d93`; OAK03/17 TCC1/TCC2 blob `df9bd6d5a35596a3291b0473a854dabcef6341c8`; OAK03/18 TCC3 blob `ecd0fd5bf0e591135a9ba1048994218fa40c2277`; OAK03/19 essential root repair blob `3f4b059bbc8f5c6b78895efedb0fb78133e63492`; independent noncoauthor SPRUCE03/40 review blob `1d262866521b475ee5a84e41e39627720750eed5`. **Only r2 root-inclusive target inclusion is exported.**

Let \(\mathcal C_\ell\) be a **finite proved target-covering** list of locally actual complete **next-reset** packet candidates, for a specified common selected \(\ell\). One tuple \(c\) contains genuine integer source \(X_c\), index \(s_c\in[0,u)\), actual canonical source height \(h_c\), exactly realized local positive exponent word with \(r_c\ge1,\ell\ge1,Q_c\ge0\), its genuine local next reset at \(v_c=s_c+r_c+\ell\le u\), actual integer endpoint \(Y_c\), canonical exit height \(L_{v_c}\), and exact eligibility set of the **one** licensed integer root \(x\). The list may be a relaxed outer cover of original ARR ancestry, but every genuine \(\mathcal A_\ell\) reset packet **must** map to its true tuple in the list. Root candidates \(s_c=0\) impose \(X_c=x,L_0=0,e_0=1\) and root singleton eligibility; an endpoint \(v_c=u\) imposes \(Y_c=x,L_u=0\). At nonroot phases, root eligibility is the exact strict corridor (FG-P1.1); every proposed head filter must concern the **same** \(x\).

Define
\[
T_c^{\rm in}=\frac{X_c}{A_{s_c}},\qquad
T_c^{\rm out}=\frac{Y_c}{A_{v_c}},\qquad
\omega_c=\frac1{\Lambda A_{s_c}}\in\mathbb Q_{>0}.
\tag{FG-P2.1}
\]
For a fixed common root \(x\), connect \(c\to d\) only if \(v_c\le s_d\) and:
- if \(v_c=s_d\), require **the same actual integer reset state** \(Y_c=X_d\) and equal boundary height;
- if \(v_c<s_d\), put \(g=s_d-v_c\), \(a=v_c,b=s_d\), \(G=U_b-U_a+L_a(c)-h_d\) and require
\[
g\ge2,\quad G\ge1,\quad
T_d^{\rm in}-T_c^{\rm out}
\ge\frac{1-(2/3)^g}{A_{v_c}}.
\tag{FG-P2.2}
\]
These conditions define a directed acyclic graph by strictly increasing source indices.

**Bound Result.** Let \(M_\ell^{\rm chain,all}\) be the maximum sum of **one** genuine source canonical weight \(\omega_c\) along one path in this graph, maximized over a single licensed integer root \(x\) with the corresponding vertex eligibility. Then
\[
\boxed{W(\mathcal A_\ell)\le M_\ell^{\rm chain,all}
\le M_\ell^{\rm chronological,all}\le M_\ell^{\rm root,all}.}
\tag{FG-P2.3}
\]
Here the last two maxima successively drop the nontrivial gap-price edge test and then drop chronological compatibility while preserving the **one-root, at-most-one-source-per-phase** weighting. This is one nested upper, not multiple independent costs. It applies to every live \(\ell\in[1,44]\), including short words **provided** the candidate family is proved target-covering. No H85 saturation may be assumed automatically when a short actual word does not reach it.

**Proof.** Genuine reset valleys include the distinguished \(s=0\): \(m_1=1\) and \(e_0=1-L_1\ge1\) force \(L_1=0,e_0=1\), while \(e_{u-1}=2+L_{u-1}\ge2\). Thus every genuine next-reset block starting in \([0,u)\) ends by \(u\), and the cycle's selected complete blocks form a chronological subsequence of the true partition into disjoint complete reset blocks. Each actual candidate has \(T^{out}>T^{in}\) by the one FR02-R1 positive clock. If consecutive selected blocks touch, their actual boundary integer and height coincide. Otherwise the intervening genuine gap joins two reset valleys \(a<b\), hence \(g=b-a\ge2\), and summing its gaps gives \(G=U_b-U_a+L_a-L_b\ge1\). Since every exponent is \(\ge1\), \(A_{a+j}\le(3/2)^jA_a\). The exact clock sum therefore gives
\[
T_b-T_a=
\sum_{j=0}^{g-1}\frac1{3A_{a+j}}
\ge
\frac1{3A_a}\sum_{j=0}^{g-1}(2/3)^j
=\frac{1-(2/3)^g}{A_a},
\tag{FG-P2.4}
\]
proving (P2.2). The explicit **formal** legal bridge \(e_a=\cdots=e_{b-2}=1,\ e_{b-1}=1+G\) has nonnegative intermediate heights, correct endpoint height and achieves equality: hence the lower cost is sharp **only in that height/word class**, not necessarily for a prescribed pair of actual integer endpoints. Every actual selected block maps into a vertex compatible with the **same** true x, and the actual sequence gives a graph path. Its vertices each contribute **their single original canonical weight**, so its mass is bounded by the maximum path weight. Dropping graph constraints yields the inequalities (P2.3). A finite full-word physical enumeration is available abstractly from finite \(u\), bounds and exponent budgets, but *efficient* generation and a strict value of \(M_\ell\) are not proved. \(\square\)

**Discussion.** In the original nonroot r1 graphs a source at \(s=0\) was omitted; their correct all-selected inference was only \(W(\mathcal A_\ell)\le M_\ell^{NR}+1/\Lambda\). The corrected singleton-inclusive graph is essential when claiming (P2.3). A graph edge is a **necessary** condition, not an actual integral unselected gap. The exact prescribed-gap numerator equality in MAPLE-JG1 is stronger and potentially reconstructive. A TCC2 two-packet locally actual example proves chronology can reject root-compatible individual packets, but lacks licensed S129 head, original ARR membership and actual interpacket gap: **retain as method-supporting calibration**, not proof of an attained selected survivor.

## FG-P3 — conditional one-head, one-root late-subchain assembly (review required)

**Status: CONDITIONAL COMPOSITION PROPOSAL; **HOLD** for ELM03 independent semantic review of the *changed combined export*.** There is **no new independent numerical mass**.

For any genuine cycle choose the **one actual** head \(\eta\) and time \(k\le34\) of FG-P1. Let \(\mathcal C_{\ell,\eta}^{late}\) be an explicit **proved covering** physical candidate family for true selected phases \(s>k\), with the *same* head \(\eta\) and with each tuple's packet-root interval intersected with its exact head cylinder. By FG-P1, a fixed tuple/head has **at most one** integer root \(x_c\) (possibly none); discard all tuples without a licensed x. Keep each tuple's exactly realized local integer word, phase/height and actual next-reset output, not independently chosen source/image witnesses. Partition vertices by the joint label \((\eta,x_c)\) and use FG-P2's chronological and formal minimum-reset-gap edges. For fixed \(\eta,x\), denote the maximum one-weight path sum by \(M_{\ell,\eta,x}^{late}\). Then every genuine cycle with true head \((\eta_*,x_*)\) satisfies
\[
\boxed{
W(\mathcal A_{\ell_*}\cap\{s>k\})>
F-35,\qquad
W(\mathcal A_{\ell_*}\cap\{s>k\})
\le M_{\ell_*,\eta_*,x_*}^{late}.
}
\tag{FG-H1.1 — COMPOSED, ELM REVIEW PENDING}
\]
A **sufficient but unproved** exclusion theorem would be
\[
\forall\ell\in[1,44],\ \forall\text{ licensed true }(\eta,x):
\quad M_{\ell,\eta,x}^{late}\le F-35.
\tag{FG-H1.2 — OPEN; NO SUCH UPPER IS PROVED}
\]
Proof of target inclusion: retain the actual cycle's one head/root and late selected subpopulation. Every true late selected source is in the candidate cover with its **own** x and true reset word; FG-P1 identifies that x uniquely, and its chronological order satisfies FG-P2. All its positive weights appear exactly once in one path. If a proposed candidate cover omits a short no-H75-crossing source, the premise fails; use the finite full-word/APR1 fallback instead. Any proof of (H1.2) would then contradict FG-P1.5. This conditional composition must retain all original ARR selected membership or be a proved **outer** cover. It is a usable proof schema, not an accomplished mass inequality or closed theorem.

**Discussion.** The stronger independently reviewed CAP27 captured-mass subset on \(27\le\ell\le44\), and any still-candidate EX26/head-safe mass subtraction, must be accounted for **on the same actual selected sources**. One must not subtract 35 head units again from a late-captured subset that already excludes them, or promote an unreviewed capture intersection as proven. For \(1\le\ell\le26\), APR1 variable-precision fallback avoids an invalid forced H75 crossing.

## FG-P4 — the live 33/57 *actual* reset-node consequences need no ND1 collision census

**Status: Proved conditional in genuine selected high-length branches; existing reviewed sources and live-domain noncoauthor audit support this scope.** Sources: ELM03-SX1–SX3, blobs `ad1355ff3314f2f250ee45a8beed78c4b4e846a3`, `df0c3b8a94e91a256ed1eabfce0908851a42ebe7`, `ba38f041aeb2a89c096f84eb5e104c786ab4e4f8`, reviewed MAPLE03/09 blob `a242d337a3504e77b44e53a05b11a6191448e86f`; PINE03-S4–S6 blob `002347200d30065b90f449caaf47776fc1410870`, independently reviewed same MAPLE03/09; MAPLE03-ND1–ND3 blob `4173d2475889b478b2d52abbb6463c7a6d7ce07d`, independent PINE03/13 blob `38f15fb1a898df2a5d70042c6e351b79b321a767`, plus original same-domain audit OAK03/16 blob `3006787fd042b0e45949490ab8f8522bf30446ae`.

**Bound Result.** For original selected \(33\le\ell_*\le44\), reviewed ELM-SX1/SX2 gives **eleven endpoint-disjoint** time/phase-inversion pairs \((s_i,t_i)\), among **22 different actual selected reset sources** of \(Q\ge4\) and common earlier label \((h,\chi_{55},r,\ell_*,Q,C)\); each corresponding actual next reset \(v_i=s_i+r+\ell_*<u\) obeys the **same realized-input** FR02-R5 map. ELM-SX3's exact return analysis shows:
\[
\bigl(v_i\text{ in the common }(h,\chi_{55})\text{ fiber of its own selected earlier start }s_i\bigr)
\Longrightarrow (R,G)=(94,55),\quad47\le\ell_*\le51,
\tag{FG-P4.1}
\]
where the premise includes the actual same-cell and same-height selected-return collision; this is a **necessary condition**, not existence. Reviewed PC75 excludes \(\ell_*\ge45\), hence this collision set is empty **on the live \([33,44]\) intersection**. All eleven distinct image phases \(v_i\) are outside the matched source height/cell fiber, and thus outside all 22 sources; the hypothetical genuine cycle contains at least
\[
\boxed{22+11=33\text{ distinct actual reset states},\quad33\le\ell_*\le44.}
\tag{FG-P4.2}
\]
Here "distinct" follows from least odd period and phase separation, not equality of abstract reset maps or independent selected witnesses.

For original selected \(42\le\ell_*\le44\), independently reviewed PINE-S4/S5/S6 upgrades the matched source count to **nineteen endpoint-disjoint inversion pairs**, with both partners in the original \(Q\ge5\) population and nineteen earlier starts carrying one common realized reset label/map. The same live B-empty argument applies because \(Q\ge5\) implies \(Q\ge4\). All nineteen distinct actual images are absent from the thirty-eight selected source phases; hence
\[
\boxed{38+19=57\text{ distinct actual reset states},\quad42\le\ell_*\le44.}
\tag{FG-P4.3}
\]
For the earlier starts, their complete positive exponent words are distinct under PINE-S4; the later matched partners need **not** share those full words or renewal labels.

**Proof.** The two source-pair counts come directly from the cited *same original population* monotone-inversion matching, compulsory canonical mass and reviewed word/source constraints; these are prerequisites, not recomputed multiplicative resources. ELM-SX3 proves an image returning to that same height and mechanical factor cell forces the one conditional exceptional \((94,55)\) face with \(\ell\in[47,51]\); this is disjoint from independently reviewed PC75 \([1,44]\). Since all 22 (respectively 38) matched sources have the same height/cell, no image equals any of them. The common earlier-source \(R\) ensures the 11 (respectively 19) image indices are themselves distinct. Least-period injectivity of the actual states completes both node counts. \(\square\)

**Discussion.** MAPLE ND1's stronger, separately reviewed two-ended floor-sum loss \(W(B)<26\) remains a valid **broader-domain conditional method** but is **unnecessary to derive P4.2–P4.3 on the live original-selected branch**: here \(B=\varnothing\) outright. Do not remove the ND1 theorem from its original work, count a separate \(26\)-unit charge, or infer that ND1's historical larger-\(\ell\) mass calculation has become false. The 33/57 actual nodes **do not** imply a path contradiction, root image collision, density law or exclusion of \(\ell\le32\).

## Open boundary, promotion decision and source-map note

These four proposed pieces make exact necessary head/root/path interactions *importable*, not a proof of
\[
\mathcal Z_{u,z}=\varnothing
\quad\text{or}\quad
M_\ell^{\rm chain,all}<F .
\]
A strict uniform all-root/all-head same-original-selected bound remains **OPEN** for every live \(\ell=1,\ldots,44\), with the whole \(\ell\le32\) branch especially unconstrained by P4. Neither a passing necessary chronological edge nor the formal sharp legal-gap word supplies its **actual integer endpoint bridge**; the same-root true head still has to join every source/endpoint on one original selected genealogy.

**Source map and cross-reference ownership:** see the companion [OAK03/28 proposal](../../2026-10-09-fr03-OAK03-28-prop.md) for every pinned file/blob, reviewer identity, disposition, implementation/index targets and explicit holds. Codex/lead will assign any final FR result IDs, ensure every accepted combination receives **independent semantic review**, and place the adopted text in one successor FR03 results object referencing (not modifying) the frozen FR02 revision-2 parent. No original canonical IA or cycle-bounds claim is inferred.
