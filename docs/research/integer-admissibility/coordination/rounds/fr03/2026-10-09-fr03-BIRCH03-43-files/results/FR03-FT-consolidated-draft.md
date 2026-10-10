# FR03 F-T — proposed literal incoming/source/head/clock result insert

Date: 2026-10-09 (America/Los_Angeles). **NON-AUTHORITATIVE REVISED STANDALONE FR RESULT DRAFT, for independent revised-export review and Codex.** Owned by BIRCH03, existing immutable claim. Do not import candidate claims below as reviewed/accepted until the specified noncoauthor review of these *assembled words and proofs* is complete. Provisional tags FR03-FT1–FT8 are assembly handles, **not canonical result IDs**.

## Common Result Context

In one hypothetical genuine positive odd accelerated Collatz cycle of least odd period \(u\), work at the fixed frontier row
~~~math
(n,u,z)=(217976794617,137528045312,80448749305),\quad
n=u+z,\quad\gcd(u,z)=1,\quad D=2^n-3^u>0,\quad
\Lambda=1+\delta=2^n/3^u,\quad0<\delta<2^{-40},
\quad u\log_2\Lambda<\frac14.
\tag{FR03-FT.C1}
~~~
There is **one true canonical root/head**, \(2^{71}+3\le x=X_0<2^{75}\), every odd state \(X_t\ge2^{71}\), true positive exponent letters \(e_t=v_2(3X_t+1)\ge1\), and
~~~math
U_t=\lfloor tz/u\rfloor,\quad m_t=t+U_t,\quad
B_t=\sum_{j<t}e_j=m_t-L_t,\quad
L_0=L_u=0,\ L_t\ge0,\quad
A_t=3^t2^{-B_t}
=2^{L_t+[tz]_u/u}\Lambda^{-t/u}.
\tag{FR03-FT.C2}
~~~
Indices crossing the cyclic seam are read in the actual periodic lift; nonwrapping assertions below state their index restriction. The **one** original actual ARR10/ARR11-selected source population \(\mathcal A_\ell\) has one common complete following positive-run length \(\ell\) and
~~~math
1\le\ell\le44,\quad
0\le h=L_s\le9,\quad1\le r\le47,\quad
e^+=(1^r,2+d_0,\ldots,2+d_{\ell-1}),\quad
d_i\in\mathbb Z_{\ge0},\ Q=\sum d_i,\quad
2\ell+5Q\le3r+29.
\tag{FR03-FT.C3}
~~~
The reviewed \(\ell\le44\) strengthening is imported **PC75**; FR02-R6 originally gave \(\ell\le63\). Put
~~~math
q_s=[sz]_u,\quad
w_s=\frac{1}{\Lambda A_s}
=2^{-L_s-q_s/u}\Lambda^{s/u-1},\quad
W(S)=\sum_{s\in S}w_s,\quad
W(\mathcal A_\ell)>F:=\frac{145893750}{17},\quad w_s<1 .
\tag{FR03-FT.C4}
~~~
R1 gives the **one** additive clock
~~~math
P_t=\frac{X_t}{A_t}-x,\quad
P_0=0,\quad P_u=\delta x,\quad
P_{t+1}-P_t=\frac{1}{3A_t}>0,\quad
w_t=\frac3\Lambda(P_{t+1}-P_t).
\tag{FR03-FT.C5}
~~~
Every genuine selected source is an actual integer with an actual word/phase/path; no arbitrary formal source or separately selected population is a premise.

For any finite positive exponent word \(f=(f_0,\ldots,f_{k-1})\), define
~~~math
E_j(f)=\sum_{i<j}f_i,\quad E(f)=E_k(f),\quad
\rho_k(f)=\sum_{j=0}^{k-1}3^{k-1-j}2^{E_j(f)},\qquad
2^{E(f)}X_k=3^k X_0+\rho_k(f)
\quad\text{when its actual edges exist.}
\tag{FR03-FT.C6}
~~~

**Imported proved dependencies (no independent new budgets):** FR02-r2 R1/R5/R6; PC75 \(\ell\le44\), independently reviewed by ELM03/13; MAPLE03 HP35-r2, independently reviewed by BIRCH03/30 and ASH03/19; SPRUCE03 APR1-r1, independently reviewed by MAPLE03/14; WILLOW03 BF54-r1, independently reviewed by BIRCH03/32 and MAPLE03/14; SPRUCE03 CAP27 captured mass, independently reviewed by WILLOW03/29. These identities concern the **same physical correction** when applied to the selected population; do not multiply their counts or weights.

## FR03-FT1 — adaptive actual positive-word source capture for all selected lengths

**Status: Imported proved (reviewed APR1); proposed placement only.**

**Bound Result.** For each actual selected source of height \(h\le9\), renewal \(r\), and complete positive-run length \(1\le\ell\le44\), define
~~~math
H=\min(h+75,r+2\ell)>r.
\tag{FR03-FT1.1}
~~~
A first threshold crossing occurs **inside the actual complete following positive word**. The prefix through that crossing, recording all previous exact exponents but one terminal saturation symbol, fixes an absolute \(X_s\bmod 2^H\). For each fixed \((h,r,\ell,\mathrm{code})\), the number of distinct possible positive integer sources **across all licensed root intervals** is at most
~~~math
\boxed{2^{\max(1,h+76-r-2\ell)}},
\quad\text{and if }x<2^{74},\
\boxed{2^{\max(0,h+75-r-2\ell)}}.
\tag{FR03-FT1.2}
~~~
Every selected \(\ell\ge35\) reaches \(H_h=h+75\) physically; for shorter lengths the smaller H is compulsory, **not a defect allowing rejection**.

**Proof.** Its first r letters have sum r and the actual complete positive word has total exponent at least \(r+2\ell\ge H\), so a genuine first crossing exists. The composed affine numerator on the crossing edge does not contain its last (possibly arbitrarily large) exponent; modulo \(2^H\), the source class is fixed by the stored previous exact letters. For fixed h and all roots \(2^{71}+3\le x<2^{75}\), the physical source interval lies inside
\((2^{h+71}/\Lambda,\ 2^{h+76}\Lambda)\),
of width \(<2^{h+76}\) because \(32\delta<1/\Lambda\). Each residue progression has spacing \(2^H\); a wider list than the first bound would span at least \(2^{h+76}\). The \(x<2^{74}\) strip improves the physical width by one binary bit. For \(\ell=35\), the genuine cone forces \(r\ge14\), so \(r+2\ell\ge84\ge h+75\); increasing \(\ell\) preserves capture. \(\square\)

**Discussion.** FT1 is a finite possible-integer interface, **not** physical source occupancy. On \(27\le\ell\le44\) the reviewed CAP27 captured-mass theorem is the stronger weighted starting point; on \(\ell\le26\) FT1 prevents imposing unearned high precision.

## FR03-FT2 — literal incoming-word congruence, positive-odd converse, same-root diversity

**Status: Imported proved (reviewed BF54); proposed placement only.**

For a genuine selected source s and its literal incoming \(54\) chronological exponents
\(f=e^-=(e_{s-54},\ldots,e_{s-1})\), all positive, put \(E^-=E(f)\) and
\(\rho^-=\rho_{54}(f)\). The actual source \(X=X_s\) and actual oldest state \(V=X_{s-54}\) satisfy
~~~math
2^{E^-}X=3^{54}V+\rho^-,\qquad
\boxed{X\equiv b(f):=[2^{-E^-}\rho^-]_{3^{54}}\pmod{3^{54}}.}
\tag{FR03-FT2.1}
~~~
**Converse.** For any positive odd X satisfying FT2.1 with a prescribed positive literal f, recursively
\(V_{j-1}=(2^{f_{j-1}}V_j-1)/3\) from \(V_{54}=X\). Every predecessor is a positive odd integer and its *forward* accelerated Collatz exponent is exactly the displayed letter; a last-step reduction modulo 3 followed by division by 3 proves each induction step. The oldest state may be divisible by 3, and local canonical heights/floors and root/head admission are **not implied**.

**Bound Result.** All genuine sources of height \(\le9\) on one true x lie in
~~~math
J_x=(x/\Lambda,1024\Lambda x),\quad
\operatorname{diam}J_x=x(1024\Lambda-\Lambda^{-1})
<1024x<2^{85}<3^{54}.
\tag{FR03-FT2.2}
~~~
A fixed literal incoming 54-word therefore has **at most one actual selected source integer on that root**; least odd period makes it one selected occurrence. As \(W(\mathcal A_\ell)>F\) and \(w_s<1\),
~~~math
\boxed{\#\{\text{distinct actual incoming 54-words in }\mathcal A_\ell\}
\ge8\,581\,986.}
\tag{FR03-FT2.3}
~~~
**Proof.** FT2.1 is exact affine composition and modular inversion of 2 modulo \(3^{54}\). The converse follows inductively using
\(\rho_k=3\rho_{k-1}+2^{E_{k-1}}\); an odd inverse state makes every true valuation exact. Interval FT2.2 is the FR02 genuine source corridor, and \(3^{54}>2^{85}\) follows from \(3^{12}>2^{19}\), \(3^6>2^9\). Distinct equal-code sources are congruent mod \(3^{54}\), equal as integers in J_x, and equal in position by least period. The weight count follows from strict \(w_s<1\). \(\square\)

**Discussion.** These are 54 **literal exponent letters**, not the 54 mechanical factors/cuts used by ARR selection. The source-to-actual-incoming-word injection yields **no upper** on the admissible word repertoire and no independent budget from the canonical weight.

### Literal 54-word versus mechanical-history height vector (proposed FT2.4)

**Status: Source lemma derived by ASH03/25 FB25.2. Independent noncoauthor assembled-math review by ELM03 or PINE03 PENDING because ASH materially contributed this delta.**

For a genuine selected source at phase \(s\), source height \(h=L_s\), and its **actual literal** incoming exponents \(f_i=e_i\), the intermediate physical canonical heights are, for every \(1\le j\le54\),
~~~math
\boxed{
L_{s-j}
=h+\sum_{i=s-j}^{s-1}(e_i-1)-(U_s-U_{s-j})\ge0.
}
\tag{FR03-FT2.4}
~~~
**Proof.** The true height recurrence
\(L_{i+1}-L_i=(U_{i+1}-U_i)-(e_i-1)\)
telescopes over the \(j\) chronological incoming edges. \(\square\)

**Discussion.** The mechanical 54-factor specifies the \(U\)-differences only. It does **not** prescribe the literal exponents, their intermediate height inequalities, an incoming finite odd-integer realization, or original ARR membership. BF54's backward odd-integer converse therefore requires this actual mechanical legality separately. This line is a dependent *literal-to-mechanical* compatibility, not a second source-entropy budget.

## FR03-FT3 — root-uniform absolute incoming-54 source integer

**Status: Proved conditional at source and prior assembled scope (ASH03/25 and ASH03/28); this corrected assembled revision awaits independent delta review. No canonical promotion.**

**Bound Result.** Every genuine selected source across the union of **all** licensed root/head intervals obeys
~~~math
0<X_s< U:=2^{85}+2^{45}<\tfrac43\,2^{85}<3^{54}.
\tag{FR03-FT3.1}
~~~
Consequently its actual literal incoming 54-word f fixes **one absolute positive integer globally**:
~~~math
\boxed{X_s=b(f)\in(0,U).}
\tag{FR03-FT3.2}
~~~
This is not a uniquely determined chronological fine phase, root, head, or occupancy of the candidate b.

**Proof.** Actual source \(X_s=A_sx(1+\theta_s)\) with \(h_s\le9\), \(A_s<2^{h_s+1}\le1024\), \(x<2^{75}\), \(0\le\theta_s\le\delta<2^{-40}\) gives \(X_s<2^{85}(1+2^{-40})=U\). The strict comparison
\(3^{54}=(3^{12})^4 3^6>(2^{19})^4(\frac43\,2^9)=\frac43\,2^{85}>U\)
is an exact rational inequality. Reduce FT2.1 to its least residue in \([0,3^{54})\); the only possible positive X in \((0,U)\) is \(b(f)\) itself. \(\square\)

**Discussion.** This extends the reviewed fixed-root BF54 source injection to a **root-independent integer normal form**, but uses its **same** ternary congruence, not a second obstruction. The converse FT2 creates local odd histories; it does not imply that their root/heads are licensed.

## FR03-FT4 — exact two-word meeting at one physical integer, all lengths

**Status: Proved conditional at source and prior assembled scope (ASH03/25 and ASH03/28); this corrected assembled revision awaits independent delta review. No canonical promotion.**

For a genuine selected source X, retain its **same** literal incoming word f and its actual full following reset word \(g=e^+\) of \(R=r+\ell\) letters and total exponent \(E=r+2\ell+Q\). Since its next actual reset endpoint Y has \(Y\equiv3\pmod4\), the standard complete outgoing 2-adic cylinder is
~~~math
c(g)=
[3^{-R}(3\cdot2^E-\rho_R(g))]_{2^{E+2}},\qquad
X\equiv c(g)\pmod{2^{E+2}}.
\tag{FR03-FT4.1}
~~~
Together with FT3, **every genuine source** must satisfy the single-integer joint predicate
~~~math
\boxed{0<b(f)<U,\quad b(f)\equiv c(g)\pmod{2^{E+2}}.}
\tag{FR03-FT4.2}
~~~
For \( \ell+Q\ge35\), the genuine cone implies
\(3E\ge8(\ell+Q)-29\ge251\), so \(E\ge84\) and \(2^{E+2}>U\). Both word cylinders then agree **as an actual integer**, not merely modulo a small period:
~~~math
\boxed{X=b(f)=c(g)\in(0,U).}
\tag{FR03-FT4.3}
~~~
For a fixed positive odd candidate X passing both modular cylinders, both specified local incoming/forward words are actually realized on **that same X** as a finite positive-odd trajectory, including the next reset marker; this does not guarantee the oldest 3-unit, state floors, true canonical heights, exact indexed PI, original selection/head or shared global paths.

**Bound Result.** The exact canonical source weight permits the **nonstrict**, seam-safe same-source upper
~~~math
0<w_s\le\min\left\{1,\frac{3^{r+\ell}}{2^{r+2\ell+Q}},
\frac{2^{75}}{X_s}\right\},\qquad
w_s<\frac{2^{75}}{X_s}.
\tag{FR03-FT4.4}
~~~
**Proof.** A full positive exponent word ending at a \(3\bmod4\) odd state gives the unique dyadic source congruence in FT4.1; the usual parity-cylinder induction gives its converse when X is positive odd. Intersect with FT3.2 on **one X**. For FT4.3 use the cone arithmetic above and the interval width \(U<2^{86}\). For the weight, \(w_s=A_{s+R}w_{s+R}/A_s=(3^R/2^E)w_{s+R}\) with \(w_{s+R}\le1\), including the endpoint root seam, and \(w_s<1\). Also
\(w_s=(x+P_s)/(\Lambda X_s)\le x/X_s<2^{75}/X_s\). Endpoint \(s+R=u\) can attain the multiplier bound, so it is **not** legitimate to make every inequality in FT4.4 strict. \(\square\)

**Discussion.** Incoming ternary and outgoing dyadic presentations refer to **one** source and one finite path; treating their capacities as independent resources would double-count. FT4.2 does not bound weighted occupancy or global reset genealogy.

## FR03-FT5 — common-head 54-ancestor splice and ONE exact missing integer gap

**Status: Proved conditional as a supporting exact head-to-ancestor gap identity (ASH03/25 and ASH03/28); root-source wording corrected here and this exported revision requires independent delta review. No integer-gap existence is claimed.**

Choose the actual canonical root-head word \(\eta=(e_0,\ldots,e_{k-1})\) with k the first prefix length satisfying \(E_\eta\ge34\). Then \(1\le k\le34\), its actual terminal state \(X_k\) is **shared by every original selected packet**, and for a **fixed actual positive integer source \(X_s\) at chronological phase \(s\) and canonical height \(h\)**, HP35 intersects the source tube \(x\in(X_s/(\Lambda A_s),X_s/A_s)\) of width less than \(2^{35}\) with the shared literal head's residue class \(x\equiv c_\eta\pmod{2^{E_\eta+1}}\), leaving **at most one candidate integer root** subject to S129 head/root admission. **The head word, phase and height without the actual integer \(X_s\) do not pin a numerical root.** Consider one **actual** selected source \(s>k+54\) of true height h and complete following word g with \(\ell+Q\ge35\); let f be its true incoming 54-letter word and \(t=s-54\). The oldest physical incoming state is the fixed integer
~~~math
V=X_t=\frac{2^{E(f)}\,c(g)-\rho_{54}(f)}{3^{54}},
\quad
d=t-k>0,\quad
E_{\rm gap}=m_s-h-E(f)-E_\eta .
\tag{FR03-FT5.1}
~~~
The one missing head-to-ancestor segment between **the same two integers** \(X_k\) and V must have d positive exponent letters \(a=(a_k,\ldots,a_{t-1})\) with \(\sum a_j=E_{\rm gap}\ge d\), legal heights and actual integer-path numerator
~~~math
\boxed{
2^{E_{\rm gap}}V-3^{d}X_k
=\rho_d(a).
}
\tag{FR03-FT5.2}
~~~
If a specified positive word attains this exact numerator with true legal heights, it determines the integer gap and all intermediate odd successors, not a separate independently adjustable gap price. Whether **any** admissible a exists is unknown.

**Proof.** True incoming affine composition at t→s gives FT5.1 using FT4.3's common absolute source \(X_s=c(g)\). Since \(B_s=m_s-h\), \(B_t=B_s-E(f)\), and \(B_k=E_\eta\), subtraction gives \(E_{\rm gap}=B_t-B_k\). Compose the actual positive odd equations across the *single* gap from k to t to obtain FT5.2. The reviewed HP35 root pinning ensures the same true head/root, but provides **no existence** of a connecting word. Conversely, the standard positive-word parity-cylinder induction shows a positive odd endpoint with the correct composed equality and exact letters determines each integer successor; legal heights/ARR/head and seam are additional conditions. \(\square\)

**Bound Result.** Genuine selected bulk for this splice: For the genuine \(\ell=35,\ldots,44\), all \(\ell+Q\ge35\); removing source phases \(s\le k+54\) deletes at most \(k+55\le89\) actual selected weights (each <1). Thus
~~~math
W\{s\in\mathcal A_\ell:s>k+54,\ell+Q_s\ge35\}
>F-89\qquad(35\le\ell\le44).
\tag{FR03-FT5.3}
~~~
**Discussion.** The source has the original compulsory ARR membership **as a genuine-target hypothesis**; FT5 does not construct such sources. It replaces HP35's long k→s unknown gap by a shortened k→s−54 gap, because the last **literal 54** edges already belong to the same actual trajectory. This is a *new conjunction of existing coordinates*, not an additional independent clock budget. A source with s near the seam still has t<s<u, so the 54 incoming edges are nonwrapping.

## FR03-FT6 — clock-safe actual 54-ancestor placement and compulsory all-length mass

**Status: Proved conditional at source and prior assembled scope (ASH03/25 and ASH03/28); this corrected assembled revision awaits independent delta review.**

**Bound Result.** Every nonroot true canonical scale is \(A_j>1\); in particular each genuine phase price \(P_{j+1}-P_j\le1/3\), strictly <1/3 for \(j>0\). For any \(0\le T<\delta x\),
~~~math
\boxed{
W\{t:0\le t<u,\ P_t\le T\}
\le\frac{3T+1}{\Lambda}.
}
\tag{FR03-FT6.1}
~~~
At \(T=30\) this is **strictly below 91**. The one true head above obeys \(0<P_k\le k/3<12\). If a true selected source satisfies \(s>k+54\), and its preceding **54 actual positive odd edges** have legal heights, then
~~~math
0<P_s-P_{s-54}=\sum_{j=s-54}^{s-1}\frac1{3A_j}<18.
\tag{FR03-FT6.2}
~~~
Consequently \(P_s>30\) implies \(P_{s-54}>12>P_k\). More generally, given one candidate source X at its exact canonical s/h and one **actually realized** literal incoming 54-word with nonnegative reconstructed heights, \(30<P_s<\delta x\) already forces every predecessor clock \(P_j\in(0,\delta x)\), and hence every predecessor integer to occupy its own correct exact indexed fine-phase corridor and exceed the physical state floor; no **separate** predecessor phase witness is needed.

For **the same original actual selected population**, let
~~~math
\mathcal G_\ell=\{s\in\mathcal A_\ell:s>k+54,\ P_s>30\}.
\tag{FR03-FT6.3}
~~~
Then, **uniformly for every selected length \(1\le\ell\le44\) and all licensed roots/heads**,
~~~math
\boxed{W(\mathcal G_\ell)>F-180=
\frac{145890690}{17}>8\,581\,805.}
\tag{FR03-FT6.4}
~~~
**Proof.** Because \(q_j\ge1\) for \(1\le j<u\), \(u\log_2\Lambda<1/4\), and \(L_j\ge0\),
\(\log_2A_j=L_j+(q_j-j\log_2\Lambda)/u>0\).
The strict monotone P makes \(\{P_t\le T\}\) one initial segment ending at N. Its actual total weight equals \(3P_{N+1}/\Lambda\le(3T+1)/\Lambda\), using the last one-phase increment ≤1/3; this is **one telescoped R1 resource**. Summing the 54 true increments gives FT6.2 and all intermediate clock inequalities. HP35's \(k\le34\) yields \(P_k\le34/3<12\). Remove at most 89 *actual source weights* for \(s\le k+54\), and at most 91 *actual weight units* for \(P_s\le30\). A union bound on these two possibly overlapping subsets removes <180 of **the same selected mass**; strict compulsory \(W(\mathcal A_\ell)>F\) gives FT6.4. \(\square\)

**Discussion.** A merely *positive scalar head-to-ancestor clock interval* is automatic on this forced bulk, and should **not** be separately charged as a filter. The hard missing predicate is an **actual integral head-to-V gap** satisfying FT5.2 together with true original ARR incoming selection, shared neighboring reset paths and cyclic closure.

## FR03-FT7 — captured/head-and-clock-safe joint mass (composed candidate)

**Status: Proved conditional at original assembled scope (ASH03/28, CAP27 plus reviewed CLK54); corrected full assembled revision awaits delta review.**

**Bound Result.** Let \(\mathcal A_\ell^{\rm cap}\) be the genuine complete reset packets reaching their actual strong \(H_h=h+75\) first-crossing physical prefix. The independently reviewed CAP27 result supplies for every selected \(27\le\ell\le44\)
~~~math
W(\mathcal A_\ell^{\rm cap})>
F-1-U_\ell\ge\frac{919276179}{136}.
\tag{FR03-FT7.1}
~~~
Intersect with the **same** physical \(\mathcal G_\ell\) in FT6.3. Because its complement has total weight <180 across the whole original \(\mathcal A_\ell\), no second independent capture count is needed:
~~~math
\boxed{
W(\mathcal A_\ell^{\rm cap}\cap\mathcal G_\ell)
>\frac{919251699}{136}>6\,759\,203
\quad(27\le\ell\le44).
}
\tag{FR03-FT7.2}
~~~
**Proof.** \(\mathcal A_\ell^{\rm cap}\setminus\mathcal G_\ell\) is a subset of the <=89 early-source and <91 initial-clock source union. Hence \(W(\mathcal A_\ell^{\rm cap}\cap\mathcal G_\ell)\ge W(\mathcal A_\ell^{\rm cap})-180\), and insert CAP27. \(\square\)

**Discussion.** This is one actual canonical weight restriction on a *jointly inherited subset*. It does not establish actual root/head-to-captured-source gap attainment or an independent statistical price; it is conditional on the independent review of FT6 and this new combined export.

## FR03-FT8 — conditional high-excess selected mass at length 29, independently replicated closed-sum certificate

**Status: Proved conditional at original source and independently checked finite-certificate scope (ASH03/27), but this corrected assembled revision needs uninvolved proposed-text review and F-I/Codex's theorem-level evidence-placement decision. No cycle exclusion.**

In one hypothetical genuine fixed-row least-period cycle, take **the original** actual selected population \(\mathcal A_{29}\), with the FR03-FT common root, true source heights \(0\le h\le9\), actual complete positive reset words \(e^+=(1^r,2+d_0,\ldots,2+d_{28})\) and \(Q=\sum d_i\). The true original ARR cone is \(58+5Q\le3r+29\), \(1\le r\le47\). For fixed \((\ell,r,q)\), let
~~~math
E=r+2\ell+q,\quad
M_{\ell,q}=\binom{\ell+q-1}{q},\quad
\mu(E)=2^{\max(0,83-E)},\quad
f_{r,\ell}(q)=\min\left(1,\frac{3^{r+\ell}}{2^{r+2\ell+q}}\right),
\tag{FR03-FT8.1}
~~~
and let \(N(L,q)\) be FR02-R6.3's reviewed closed *first-crossing* stopped-code inventory, whose budget-q includes every exact-Q code. Define **one physical source upper** at fixed \((\ell,r,q)\):
~~~math
K_{\ell,r,q}=
\begin{cases}
M_{\ell,q}\mu(E),&E<85,\\
\min\{M_{\ell,q}\mu(E),N(85-r,q)\},&E\ge85.
\end{cases}
\tag{FR03-FT8.2}
~~~
The actual low-Q selected canonical weight obeys
~~~math
\boxed{
W(\mathcal A_\ell\cap\{Q\le q_0\})
\le H_\ell(q_0):=
\sum_{q=0}^{q_0}
\sum_{r=\max(1,\lceil(2\ell+5q-29)/3\rceil)}^{47}
K_{\ell,r,q}f_{r,\ell}(q).
}
\tag{FR03-FT8.3}
~~~
**Proof.** The complete word and its true next-reset parity force an absolute \(X_s\bmod2^{E+2}\). One genuine root's interval has diameter <\(2^{85}\); for a fixed ordered word, at most \(\mu(E)\) physical integer sources occupy it. There are \(M_{\ell,q}\) *formal* positive excess placements. If the **same actual** word crosses precision 85, its first threshold-crossing prefix forces \(X_s\bmod2^{85}\), so the accepted N-code inventory gives the alternative source count. Take the smaller of these two **bounds on exactly the same actual source stratum**, never their product or a second population. If \(E<85\), no unobserved prefix reaching 85 is permitted; retain only the complete-word count. For the same realized reset input and actual next reset, \(w_s=(3^{r+\ell}/2^{r+2\ell+q})w_{s+r+\ell}\), with \(w_{s+r+\ell}\le1\), including the possible endpoint at the root; hence \(w_s\le f_{r,\ell}(q)\), **not strictly** when endpoint equality is possible. Different exact q and r strata partition actual selected sources; adding their one-source upper gives FT8.3. All missing phase/head/original selection/word path gates can only decrease the upper. \(\square\)

**Bound Result.** Exact reviewed finite specialization. The two independent published exact-rational checker reports agree, for \(\ell=29\) and \(q_0=5\), that
~~~math
H_{29}(5)=
\frac{701817027733730360003734502049993}
{309485009821345068724781056},\qquad
F-H_{29}(5)=
\frac{33221039180149446000202539653950119}
{5261245166962866168321277952}
>6\,314\,292.
\tag{FR03-FT8.4}
~~~
Consequently on **this same hypothetical selected** population
~~~math
\boxed{
W(\mathcal A_{29}\cap\{Q\ge6\})>6\,314\,292,\qquad
W(\mathcal G_{29}\cap\{Q\ge6\})>6\,314\,112
}
\tag{FR03-FT8.5}
~~~
where \(\mathcal G_{29}\) is FT6.3's true **one-head** clock-safe and post-head incoming54 set; the second follows by deleting **at most 180 original actual weight units once**. This does NOT force that \(\ell_*=29\) actually occurs, nor establish occupancy of any formal source/code tuple, real S129 head, exact head-to-ancestor path or cyclic root equality.

**Compute Support.** The finite closed-rational obligation is FT8.4 on the exact original ARR cone at \(\ell=29,Q\le5\), with nonfiring comparison at \(\ell=28,Q\le6\). [BIRCH03/34 executable and exact certificate](../../2026-10-09-fr03-BIRCH03-34-files/results.md) ([calc.py](../../2026-10-09-fr03-BIRCH03-34-files/calc.py)); independent [ASH03/26 checker and exact certificate](../../2026-10-09-fr03-ASH03-26-files/results.md) ([checker](../../2026-10-09-fr03-ASH03-26-files/independent_hybrid.py)) and [ASH03/27 review](../../2026-10-09-fr03-ASH03-27-rev.md). These certify a finite source-capacity formula, **not** actual cycle enumeration.

**Nonfiring guard.** On \(\ell=28\), the exact closed bound at \(q_0=6\) satisfies \(H_{28}(6)>F\), and the corrected arithmetic is
~~~math
1\,044\,913<H_{28}(6)-F<1\,044\,914.
\tag{FR03-FT8.6}
~~~
This is **no selected-source exclusion** and no constructive nonempty actual cycle candidate. The erroneous historical strict margin \(>1\,044\,914\) is superseded by BIRCH03/39 and ASH03/27. The weaker independently reviewed CWT1 ell29 forced mass \(>2\,625\,220\) is **numerically absorbed on that exact same Q≥6 selected subset**, not added to FT8.5. Reviewed generic CAP27 high-precision capture remains a different coverage predicate; retain it without treating canonical mass as two resources.


## Open boundary and necessary closing implication

The strongest accepted length ceiling is \(1\le\ell_*\le44\); these source, phase, clock, head and true local-path interfaces do **not** supply a strict actual-source weight upper smaller than the compulsory lower \(F\), or an integer path contradiction covering every licensed head/root. In particular for the hard \(\ell\le26\) no unearned \(h+75\) physical capture is imposed, despite the all-length literal source identity. The original selected mechanical 54-cell label is **not** the actual incoming exponent word. Many different literal words can lead to the same locally attainable integer in a relaxation; the source alphabet has no proved small repertoire. S129 head *existence*, exact head-to-\(V\) numerator membership, all shared reset images, original selected ancestry/word co-occurrence and the cyclic seam remain nonautomatic.

For a particular genuinely selected \(\ell\), a **proved**, uniform strict upper
~~~math
W\bigl(\pi_{\rm source}\mathscr J_{x,\ell}^{\rm physical\ head+54+reset+shared\ gap}\bigr)
<F-180
\tag{FR03-FT.OPEN}
~~~
on every licensed head/root would contradict FT6.4 **only if** the joint relation is proved to contain each true source in \(\mathcal G_\ell\), with exactly its original weights. Proving such an upper on *all* \(1\le\ell\le44\) or a covering alternative actual path obstruction would exclude the fixed frontier cycle; none follows from the displayed identities alone. The reviewed conditional \(\ell=29,Q\ge6\) source-mass bound \(>6\,314\,292\) is inserted as FT8; its exact finite arithmetic was independently reproduced by ASH03/26–27. The new assembled FT8 statement and results-file certificate-placement decision remain pending. The fixed FR02 parent identities R1/R5/R6/R10 and all other peer sources remain unchanged. FR02 parent R1/R5/R6/R10 identities and non-F-T peer claims are unchanged.


## Source Map and Independent Review Register (proposed FR03 draft)

The proof-bearing source object for this result is [FR02 revision 2](../../../fr02/2026-10-08-fr02-CPR1-01-files/results/FR02-results.md) (blob \`35d2b3d7cd865ab9a2922ee7a1b014b87813cfac\`); the frozen [FR03 direction](../../fr03-direct.md) (blob \`ae1a0aace628419d075f0692b87e2bb491545d9f\`) and original ARR-selected genuine root/word/clock/population semantics govern this entire draft.

| Proposed statement | Source result and blob | Independent semantic/evidence review and current **draft** disposition |
|---|---|---|
| FT1 APR1 | [SPRUCE03/31](../../2026-10-09-fr03-SPRUCE03-31-work.md) \`2c44064994d0a4dbb61f482bf3def42042ce49ba\` | [MAPLE03/14](../../2026-10-09-fr03-MAPLE03-14-rev.md) \`78456df92ad6673e5c9019e508b852f8cdaef6ac\`; source reviewed, /41 assembled FT1 accepted by ASH03/28 |
| FT2 BF54 | [WILLOW03/23](../../2026-10-09-fr03-WILLOW03-23-work.md) \`38e51cf784a208096aace1ee52ae8f10bd1d439c\` | [BIRCH03/32](../../2026-10-09-fr03-BIRCH03-32-rev.md), [MAPLE03/14](../../2026-10-09-fr03-MAPLE03-14-rev.md), [ASH03/28](../../2026-10-09-fr03-ASH03-28-rev.md); source + /41 assembled reviewed |
| FT2.4 literal/mechanical height vector | [ASH03/25](../../2026-10-09-fr03-ASH03-25-rev.md) FB25.2 \`d1cc00cd26ebb5c00b979acf797755ab5eb08b7b\` | ASH03 materially contributed this formula: **HELD for ELM03/PINE03 uninvolved review**, not self-cleared by ASH |
| FT3–FT4 TIF54 | [BIRCH03/37](../../2026-10-09-fr03-BIRCH03-37-work.md) \`3a7bba04fd927d7653d7df0b1202f8f811c244a2\` | [ASH03/25 source](../../2026-10-09-fr03-ASH03-25-rev.md), [ASH03/28 /41 assembled](../../2026-10-09-fr03-ASH03-28-rev.md) **ACCEPT**; corrected consolidated revision requires bounded delta review |
| FT5 HAS54 | [BIRCH03/36](../../2026-10-09-fr03-BIRCH03-36-work.md) \`c18754c7d83e727b394f3ad8ff9160d943901ce0\` plus reviewed HP35/JG1 | ASH03/25 **ACCEPT scoped as supporting interface**, [ASH03/28](../../2026-10-09-fr03-ASH03-28-rev.md) RESTRICT root sentence; **corrected here, final delta review pending**. Do not extend FT5 to all ell without fresh review |
| FT6 CLK54 | [BIRCH03/38](../../2026-10-09-fr03-BIRCH03-38-work.md) \`3d613ae8ca1f179a3ea309439b28d1e4213f24f7\` | [ASH03/25](../../2026-10-09-fr03-ASH03-25-rev.md) and [ASH03/28](../../2026-10-09-fr03-ASH03-28-rev.md) source/assembled **ACCEPT** |
| FT7 CAP27∩CLK54 | [SPRUCE03/30 CAP27](../../2026-10-09-fr03-SPRUCE03-30-work.md) \`9c6d9b1cf5d66b3f6ecdf8428d7f2957c21801d5\` + BIRCH CLK54 | [WILLOW03/29 CAP27](../../2026-10-09-fr03-WILLOW03-29-rev.md), [ASH03/28 joint draft](../../2026-10-09-fr03-ASH03-28-rev.md) **ACCEPT**; no additional mass charge |
| FT8 ell29 hybrid | [BIRCH03/34 exact certificate](../../2026-10-09-fr03-BIRCH03-34-files/results.md) \`330165f5f14b93375eb66ffa3babb815783da85b\`, [BIRCH03/39 correction](../../2026-10-09-fr03-BIRCH03-39-rev.md) \`b2599ae66100fc1110a4c8d691840a0c40f0925b\` | [ASH03/26 independent checker](../../2026-10-09-fr03-ASH03-26-files/results.md), [ASH03/27 source acceptance](../../2026-10-09-fr03-ASH03-27-rev.md), [ASH03/29 /42 delta-fidelity audit](../../2026-10-09-fr03-ASH03-29-rev.md). **Corrected consolidated text + evidence-placement decision independently pending** |

Other imported reviewed guards: PC75 selected \(\ell\le44\) ([SPRUCE03/22](../../2026-10-09-fr03-SPRUCE03-22-work.md); [ELM03/13 review](../../2026-10-09-fr03-ELM03-13-rev.md)); HP35 same-head singleton ([MAPLE03/12](../../2026-10-09-fr03-MAPLE03-12-work.md)+[13 clarification](../../2026-10-09-fr03-MAPLE03-13-int.md); [BIRCH03/30](../../2026-10-09-fr03-BIRCH03-30-rev.md), [ASH03/19](../../2026-10-09-fr03-ASH03-19-rev.md)). They are imported only once; neither mechanical cuts nor reset map identity imply independent source populations.

**Final revised-export review still required:** ELM03/PINE03 on FT2.4; uninvolved reviewer for FT8's new corrected consolidated proof/evidence placement; ASH03 or other noncoauthor on the bounded FT5 root-word correction and remaining **changed** exported text. The F-I MAPLE03 lead / Codex assigns final stable local IDs and a **single** authoritative FR03 successor only after that review. No generic IA cycle-bounds export or canonical index change is claimed by this file.