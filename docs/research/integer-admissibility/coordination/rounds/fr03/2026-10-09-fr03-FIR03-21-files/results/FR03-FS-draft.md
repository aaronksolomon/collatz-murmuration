# FR03 short-branch annex — PROPOSED statement text, not adopted

Date 2026-10-09 America/Los_Angeles. **Status: proposal only; no independent acceptance of FIR03-SC41-r3.** This is an owned working draft to support [FIR03/21 F-S proposal](../../2026-10-09-fr03-FIR03-21-prop.md). The frozen parent [FR02 revision-2 results](../../../fr02/2026-10-08-fr02-CPR1-01-files/results/FR02-results.md) remains authoritative for R1/R5/R6/R10; this draft does not overwrite it. All new labels below are **provisional** and subject to the MAPLE03 lead's nonduplicating FR-result assignment.

## Common Result Context

Fix the original fixed-frontier row
\[
(n,u,z)=(217976794617,137528045312,80448749305),\quad
\gcd(u,z)=1,\quad
D=2^n-3^u>0,\quad
\Lambda=2^n/3^u=1+\delta,\quad0<\delta<2^{-40}.
\tag{FR03-FS.C1}
\]
Condition on one **hypothetical genuine positive least-odd-period** accelerated odd-state integer cycle with one licensed canonical root \(x=X_0\), \(2^{71}+3\le x<2^{75}\), and all permitted S129 heads. Its actual parity/exponent word has \(2^{e_t}X_{t+1}=3X_t+1\), \(e_t\ge1\), mechanical count \(U_t=\lfloor tz/u\rfloor\), \(q_t=[tz]_u\), legal heights \(L_t\ge0\) with \(L_0=L_u=0\), and actual canonical weights
\[
w_t=2^{-L_t-q_t/u}\Lambda^{t/u-1}.
\tag{FR03-FS.C2}
\]
FR02-R6's **one original ARR10/ARR11-selected actual reset-source population** \(\mathcal A_{\ell_*}\) has one common genuine next positive-run length \(\ell_*\), each true source having height \(h\in[0,9]\), initial zero-gap run \(r\in[1,47]\), actual complete positive letters \(2+d_i\), \(d_i\ge0\), total \(Q=\sum d_i\ge0\), and
\[
W(\mathcal A_{\ell_*})>
F_*:=\frac{583575000}{68}=\frac{145893750}{17},
\qquad2\ell_*+5Q\le3r+29.
\tag{FR03-FS.C3}
\]
Independently accepted PC75 (SPRUCE03/22, ELM03/13) implies \(1\le\ell_*\le44\). **No** premise treats selected reset states, phases, heads, words, weights or paths as separately realizable samples.

### Reviewed interfaces to import once, with original scope

**Imported proved / independently reviewed.** On the original population and root/head domain, use only the particular reviewed statements:
1. PC75, selected length \(\ell_*\le44\), and one source-height/phase/first-stop code; ELM03/13.
2. APR1, genuine first physical capture at \(H(h,r,\ell)=\min(h+75,r+2\ell)\), with all-root candidate-lift upper \(2^{\max(1,h+76-r-2\ell)}\) per actual code; SPRUCE03/31, independently reviewed in MAPLE03/14.
3. CAP27, \(27\le\ell\le44\): \(W(\mathcal A_{\ell}^{cap})>919276179/136\), where captured means a *real* complete reset word reaches \(h+75\); SPRUCE03/30, independently reviewed in WILLOW03/29.
4. PINE03-M4, \(W(\mathcal A_{26}\cap\{Q\ge3\})>75553482/85\), and \(W(\mathcal A_{\ell}\cap\{Q\ge3\})>429024078/85\) for \(27\le\ell\le32\); independently reviewed ASH03/06.
5. BIRCH03-CWT1, the original selected \(29\le\ell\le34\) high-\(Q\) source/word/terminal-weight populations (detailed in the F-S proposal), independently reviewed ASH03/23; import its tighter bounds rather than adding PINE-M4.
6. ELM03 SX1/SX2/SX3 and PINE03 S4/S5/S6, independently reviewed MAPLE03/09; live-domain ND2/ND3 consequence independently reviewed OAK03/16: 33 actual nodes at selected \(33\le\ell\le44\), and 57 at \(42\le\ell\le44\). Do not add their overlapping masses.
7. HP35 (MAPLE03/12+13, ASH03/19 review) pins a common actual head/root where its hypotheses hold; BF54 (WILLOW03/23, MAPLE03/14 review) gives the necessary literal incoming-54 ternary source class. Neither creates another original selected population.

The source notices, exact domain, tags and proofs remain in those authoritative peer sources. They are **imported, not new FR03-FS identities**, and should each have one theorem authority in the final FR results object.

## FIR03-FS1 (provisional) — robust seven non-direct short-length inversion pairs

**Status: Proved conditional in the author's derivation; HOLD for independent noncoauthor semantic proof review.** This statement is scoped to the same **genuine original selected \(\ell_*=1\) population**, all licensed canonical roots/heads, and the full positive exponent alphabet. It does not establish that a cycle or the selected population exists.

Put
\[
F_{41}:=\{s\in\mathcal A_1:r_s=40,\ Q_s=23\}.
\]
Let \(K\subseteq\mathcal A_1\setminus F_{41}\) be **any subset of actual selected source occurrences on that same cycle**, with canonical mass \(W(K)\). Define the two exact constants
\[
N_*=535914,\qquad
C_{\rm mono}=\frac{29582091}{16},\qquad
\Delta_*=
F_*-4480-C_{\rm mono}-12N_*
=\frac{80962597}{272}>297656.
\tag{FR03-FS1.1}
\]

**Bound Result.** For every genuine selected \(\ell_*=1\) cycle,
\[
\boxed{W(F_{41})<4480.}
\tag{FR03-FS1.2}
\]
If \(W(K)\le\Delta_*\), then \(\mathcal A_1\setminus(F_{41}\cup K)\) contains **seven pairwise endpoint-disjoint** chronological/fine-\(q\) inversion pairs \((s_i,t_i)\), \(s_i<t_i\), whose earlier actual starts all share one true label
\[
(h,\chi_{55},r,\ell=1,Q,C),\qquad
(r,Q)\ne(40,23).
\tag{FR03-FS1.3}
\]
All fourteen pair endpoints are genuine original-selected reset sources in the **same height and exact source-oriented length-55 mechanical cell**, and all seven earlier sources realize the **same actual** FR02-R5 reset map \(F_{r+1,\,1+Q}\). Their seven actual next resets \(v_i=s_i+r+1\) are pairwise distinct from one another and from all fourteen matched sources:
\[
\boxed{\#\{s_i,t_i,v_i:1\le i\le7\}=21,\qquad s_i<v_i<t_i.}
\tag{FR03-FS1.4}
\]

**Proof — actual direct-face source capacity.**
Every selected source in \(F_{41}\) realizes the identical complete exponent word
\(\mathbf e=(1^{40},25)\) of total exponent \(E=65\) with an **actual** outgoing next-reset exponent \(1\), hence terminal odd state \(Y\equiv3\pmod4\). Subtracting the complete affine integer-word equations for any two such starts forces
\(2^{E+2}=2^{67}\mid(X_s-X_{s'})\). This is the independently reviewed ELM-RD1 source lattice, not a second independent resource. Fixing one height \(h\in\{0,\ldots,9\}\) and one source \(\chi_{55}\) cell, the already accepted physical source interval from FR02-R6 (SQ2.19) has diameter **strictly below** \(2^{h+70}=2^{h+3}\cdot2^{67}\). Therefore it can contain at most \(2^{h+3}\) distinct actual integer starts for that word. The very same canonical source weight is \(w_s<2^{-h}\), making the corresponding true weight **less than 8 per cell/height**. Sum over the 56 genuine source cells and ten heights to obtain
\(W(F_{41})<56\cdot10\cdot8=4480\), proving FS1.2. This does not assume root intervals, full words or phases are independently occupied.

**Proof — one mechanical count cut and four impossible zero-height excess labels.**
For a fixed renewal \(1\le r\le47\), \(R=r+1\), the genuine mechanical-one count is the step function
\[
C(q_s)=\left\lfloor\frac{(q_s+Rz)}u\right\rfloor
=\left\lfloor\frac{Rz}u\right\rfloor
+\mathbf1_{\{q_s\ge[-Rz]_u\}}.
\tag{FR03-FS1.5}
\]
There is only **one** jump on ordinary \(q\in[0,u)\). The 56 source-oriented half-open \(\chi_{55}\) cells partition that interval, so at most one cell is split; the number of possible \((\chi_{55},C)\) labels per r is at most **57**, not 112 independently assigned pairs. This geometric observation also occurs in WILLOW03-SC3; it is imported here as one physical phase condition, not claimed as new.

The true ARR cone at \(\ell=1\) gives
\(0\le Q\le q_r:=\lfloor(3r+27)/5\rfloor\).
An actual zero-height (\(h=0\)) reset source also needs its **same** nonnegative next-reset height:
\[
L_{s+R}=C(q_s)-(1+Q)\ge0
\quad\Longrightarrow\quad
Q\le\left\lceil\frac{(r+1)z}u\right\rceil-1.
\]
Since \(z/u<3/5\), \(q_r>(3r+22)/5\) and
\(\lceil(r+1)z/u\rceil-1<3(r+1)/5\), their integer difference is at least 4. Thus **at least four** of the cone-permitted Q labels are impossible at height zero for every r. The full cone count is the closed five-residue identity
\[
\sum_{r=1}^{47}(q_r+1)=959.
\tag{FR03-FS1.6}
\]
For other heights use the favorable full 959 per-height budget. The actual same-source label inventory is therefore bounded by
\[
N_{\rm labels}\le57\,[10\cdot959-4\cdot47]
=\boxed{535914}=N_*.
\tag{FR03-FS1.7}
\]

**Proof — weighted matching after actual deletion.**
Remove \(F_{41}\cup K\) from the **one original selected population**, obtaining
\(B_K=\mathcal A_1\setminus(F_{41}\cup K)\).
Build one genuine chronological/\(q\) inversion graph on each true height/\(\chi_{55}\) cell of \(B_K\), and select a maximal matching (existence only, no algorithmic claim). The unmatched vertices are increasing chronological/\(q\), so ARR10's proved maximum of 16524 per cell gives **one** unmatched canonical-weight upper
\[
C_{\rm mono}=56\cdot16524\sum_{h=0}^{9}2^{-h}
=\frac{29582091}{16}.
\]
If the matchings have \(\nu\) endpoint-disjoint edges, their \(2\nu\) genuine selected sources contribute weight \(<2\nu\), and
\(W(B_K)<C_{\rm mono}+2\nu\).
If no earlier-source label occurred on seven such edges, then
\(\nu\le6N_*\) and
\(W(B_K)<C_{\rm mono}+12N_*\).
But the compulsory original selected mass and FS1.2 force
\[
W(B_K)>F_*-4480-W(K)
\ge F_*-4480-\Delta_*
=C_{\rm mono}+12N_*,
\]
a contradiction. The same seven earlier starts thus have an identical **real** \((h,\chi_{55},r,Q,C)\) label and common realized first-reset aggregate, not a freely shared formal word or image.

**Proof — three nodes per inversion pair.**
Put \(v_i=s_i+R\) for the genuine next reset after each earlier start. All seven \(v_i\) are distinct because R is common and the earlier phases are distinct; no wrapping issue changes equality on the lifted actual trajectory. ARR10's exact length-55 same-cell return theorem says that with \(2\le R\le48\), a next reset can be in the earlier source cell only at \(R=41\). In that case the compatible mechanical count is \(C=24\) and its exact endpoint height is \(h+24-(1+Q)=h+23-Q\). Matching the height h of **any** of the fourteen selected inversion endpoints would require \(Q=23\), the deleted first-reset face \((r,Q)=(40,23)\). Thus no \(v_i\) can coincide with any of the fourteen actual source phases, and the seven images are mutually distinct. Each later inversion partner \(t_i\) is an actual reset, so the first next reset satisfies \(s_i<v_i\le t_i\); equality is excluded. This proves FS1.4.

**Discussion.** The deletion \(K\) is quantified over **actual genuine selected sources**, and its bound \(W(K)\le\Delta_*\) is a *hypothesis*, not a separately proved path incompatibility. The theorem does not assert seven reset images collide, that they occupy independently realizable words or positions, or that global root/head/period closure fails. Even at \(K=\varnothing\), 21 distinct nodes may fit a genuine hypothetical orbit. A row exclusion needs a new bound on their **simultaneously compatible actual integer words, exact phases, realized R5 images, anchored head and intervening integral paths**, uniformly for all licensed roots/heads, plus coverage of all other selected \(\ell=2,\ldots,44\).

**Sources and independent-review debt:** FIR03/20 SC41-r3, blob `48d3ee49928da79e40210e01fb18299f1e606fba`; FIR03/18 SC41-r2, blob `b6aab65b0ef0e0960d52d6c7363cd8c1d4fd5c76`; FIR03/17 SC41-r1, blob `c39e0ac69835de72e4aa13d64516dfff16e08b8d`; accepted FR02-results r2, blob `35d2b3d7cd865ab9a2922ee7a1b014b87813cfac`, and original ARR10. No noncoauthor semantic acceptance of SC41-r3 is known in the currently inspected record; peer audit is required before a status upgrade or FR result adoption.

## Open boundary, nonpromotion and source map

- \(1\le\ell_*\le44\) remains a necessary **selected-length range**, not an excluded row. FS1 addresses only the \(\ell_*=1\) branch under an additional optional genuine-source deletion K.
- The locally nonempty S41/S41-P2/S41-P3 constructions [FIR03/13, /15, /16] realize one scalar root in the **public numerical interval**, 98 consecutive integer/fine-phase/height edges, two actually attached complete reset blocks and the ASH-MCR1 54-incoming-change condition at their two starts. They do **not** certify an S129 head, the global original ARR-selected compulsory population/weight, all shared interpacket paths or cyclic closure. **Retain supporting/method-limit only**, not an FR-cycle feasibility theorem.
- For \(2\le\ell\le26\), use the reviewed target-including APR1 adaptive source precision (not fictitious H=h+75 capture), independently reviewed PINE-M4 only at \(\ell=26\), BF54 actual literal past, HP35 head and the original ARR inputs. EX26/TCH26 captured-mass candidate at \(\ell=26\) is held for its own noncoauthor audit.
- For \(27\le\ell\le44\), use reviewed CAP27 and reviewed CWT1 where applicable. Do not add CAP27 captured mass to CWT1 high-Q mass or count one source twice. ELM/PINE/ND synchronization is conditional on its original \(\ell\ge33\) or \(\ell\ge42\) branch and does not erase the shorter alternatives.
- This draft supplies **no** generic determinant/prime-\(D\) or all-row theorem and is not suitable for a separate canonical IA result index identity as written.
