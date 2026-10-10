# FR03 — formal-method nonfiring statements (proposal draft, NOT adopted)

2026-10-09 America/Los_Angeles. Proposed result text for F-M, WILLOW03.
**Document status: UNPROMOTED REVISED DRAFT r2.** All result IDs are provisional. [ASPEN03/19](../../2026-10-09-fr03-ASPEN03-19-rev.md), Git blob 98318c516ec1f97512bcb8f1c43b9f4a5e8ee85e, independently ACCEPTED the source GLB44 construction/arithmetic and GLBS452 formal corollary on their original narrow domains. It did **not** inspect this newly assembled proposed result text. The cyclic outer model, shared-marker/root exceptions and exact exported statement still require independent proposal-text review. No genuine-row/canonical promotion. This text is prepared according to the Research Results File Standard, conditional on its review gate. It does not claim a positive Collatz cycle or a fixed-row exclusion. The authoritative parent is unchanged FR02-results revision 2 (blob 35d2b3d7cd865ab9a2922ee7a1b014b87813cfac).

## Common Result Context

Fix the FR03 frontier row and a *hypothetical* genuine cycle only when importing necessary observations:

~~~math
(n,u,z)=(217976794617,137528045312,80448749305),\quad
\gcd(u,z)=1,\quad \Lambda=2^n/3^u=1+\delta,\quad
0<\delta<2^{-40}.
\tag{FM-C1}
~~~

For the mechanical bridge write

~~~math
U_t=\lfloor tz/u\rfloor,\quad q_t=[tz]_u,\quad
e_t=1+(U_{t+1}-U_t)+(L_t-L_{t+1})\ge1,\quad
w_t=2^{-L_t-q_t/u}\Lambda^{t/u-1}.
\tag{FM-C2}
~~~

FR02-R6 (imported proved, original actual ARR-selected population) supplies one common selected complete following positive-run length and the strict mass requirement

~~~math
W(\mathcal A_{\ell_*})>
F:=\frac{583575000}{68}=\frac{145893750}{17}.
\tag{FM-C3}
~~~

The independently reviewed PC75 result (SPRUCE03/22, reviewed ELM03/13) implies \(\ell_*\le44\) for any such genuine cycle. The statements below test the remaining *formal* \(\ell=44\) observation model. Unlike the actual cycle, that model is not assumed to satisfy odd-integer successor equations, canonical integer source/phase congruences, real reset images, exact cyclic endpoint closure, or compulsory original ARR-selection ancestry.

For a genuine nonroot source at height \(0\le h\le9\), renewal \(r\), \(\ell=44\), and actual excess \(Q\), accepted PC75 and R6 provide a stopped-code inventory at \(H_h=h+75\), \(L=H_h-r\):

~~~math
N(L,q)=\sum_{j=\lceil(L-q)/2\rceil}^{\lfloor(L+1)/2\rfloor}
\binom{\min(q,L-2j+1)+j-1}{j-1},\qquad
N(L,q):=0\quad(q<0).
\tag{FM-C4}
~~~

It applies on the \(\ell=44\) cone below, where the genuine positive word crosses this precision. Each nonroot physical source at fixed \(r,h\) determines one code; on a fixed actual canonical root, no two different nonroot selected phases share an H-code at that \(r,h\). The exceptional selected canonical root \(s=0\), if any, is a separate possible single source; it is **not** silently included in nonroot PC75 source-code injections.

## FR03-FM1 (provisional) — the formal phase/height source model admits all 903,697,215 stopped-code labels

**Status:** Original GLB44 formal mathematics and exact evidence independently ACCEPTED (ASPEN03/19) in their source domain; this changed r2 **exported theorem text** is PROPOSED and independently unreviewed, not promoted.

### Model and necessary-relaxation boundary

Define \(\mathscr R_{44}^{\rm form}\) as an **outer observation class** of finite marked subsets of nonroot phases on one periodic legal height bridge \(L_0=L_u=0,\ L_t\ge0,\ e_t\ge1\), with the following necessary observations inherited from a hypothetical genuine cycle with selected common \(\ell_*=44\):

1. Each marked nonroot source \(s\) has actual mechanical index \(q_s=[sz]_u\ne0\), source height \(0\le h\le9\), a complete formal exponent-one renewal \(r\le47\), a following 44-letter formal positive-gap run \(2+d_i\) of total \(Q=\sum_i d_i\ge0\), and next-reset exponent-one marker. The cone is \(88+5Q\le3r+29\). All prescribed letters must agree with the **one** formal legal bridge wherever they overlap.
2. For each \((r,h)\), assign at most one marked nonroot source to each physical first-saturation H-code from FM-C4. It is an **at-most-one** assignment, not a requirement that all codes occur. Source indices and their true \(q_s\)'s are distinct. The weight of each marked source is the exact formal phase expression \(w_s\) from FM-C2.
3. On each actual selected formal complete block, the terminal height obeys \(L_{s+r+44}\ge0\). The local selected mass exceeds \(F\) from FM-C3. An optional root source, if marked, is treated separately without a nonroot H-code.
4. Adjacent selected blocks and shared marker edges are allowed **if their single global formal letters agree**. Their source indices need not be separated by any fixed spacing in the outer model. This is essential for *genuine-target projection*: the stronger spacing imposed on the explicit witness below is **not** a necessary property of all genuine selected blocks.

**Cyclic lift / overlapping-marker scope (truth-critical).** Read any marked source block with a periodic legal-height lift:
\[
L_{t+u}=L_t,\quad U_{t+u}=U_t+z,\quad
B_{t+u}=B_t+n,\quad e_{t+u}=e_t .
\tag{FM-C5}
\]
A genuine source at \(s<u\) can satisfy \(s+r+44+1>u\): the **outer** formal model allows such seam-crossing selected words with shared cyclic letters required to agree. No genuine selected mass is trimmed for being too close to phase \(u\). The **constructed** stronger 112-grid witness has no such seam crossing or shared marker: its last marked source is at most \(u-112\) and \(R+1\le92<112\). These are construction choices, not universally necessary conditions. The exceptional root \(s=0\), if marked, is allowed separately from the nonroot stopped-code injection.

A genuine cycle whose original ARR-selected length is 44 projects into this outer observation class by forgetting its integer source residues, full integer paths, selected-ancestry/matching conditions, global canonical normalization and root/head/cyclic endpoint constraints (but retaining its existing legal \(L\) and formal selected source observations). The model is deliberately weaker than the genuine target. The precise source exception and possible shared marker have been stated rather than silently excluding a genuine case.

The particular witness constructed below belongs to a **stronger nonoverlapping subclass** \(\mathscr S_{44}^{\rm gap}\subset\mathscr R_{44}^{\rm form}\): its selected blocks plus the outgoing exponent-one marker are pairwise edge-disjoint, and their indices are multiples of 112. We do **not** assert that every genuine selected population projects into this more restrictive subclass. A witness in \(\mathscr S_{44}^{\rm gap}\) nonetheless proves the larger target-facing relaxation \(\mathscr R_{44}^{\rm form}\) nonempty and defeats any inference of contradiction from its observation predicates alone.

### Bound Result

Let \(q_r=\lfloor(3r+29-88)/5\rfloor\), \(R=r+44\),
\(k=\lfloor Rz/u\rfloor\), \(\tau=u-[Rz]_u\). For every \(r=20,\ldots,47\) and \(h=0,\ldots,9\), define

~~~math
q_{\rm lo}=\min(q_r,h+k-44),\quad
q_{\rm hi}=\min(q_r,h+k+1-44),\quad
N_{\rm lo}=N(h+75-r,q_{\rm lo}),\quad
D=N(h+75-r,q_{\rm hi})-N_{\rm lo}.
\tag{FM1.1}
~~~

There exists a member of \(\mathscr S_{44}^{\rm gap}\), hence of \(\mathscr R_{44}^{\rm form}\), realizing **every** one of the \(N_{\rm lo}\) low-eligible and \(D\) high-only formal code labels per \((r,h)\) on separate mechanical/chronological source phases, with one globally nonnegative legal height word, such that

~~~math
M=\sum_{r,h}(N_{\rm lo}+D)
=903697215,\quad
W_{\rm form}>
\frac{801600653479439999878658286804186547395179718499233}
{83383384254776613213107387915120956890152960}
>F.
\tag{FM1.2}
~~~

This is nonemptiness of a specified **formal observation class**, not realized odd-integer states or closure.

### Proof outline (requires independent arithmetic/semantic certificate audit)

The mechanical source indices satisfy \(112\mid u,\ \gcd(u,z)=1\). Restrict to \(s\equiv0\pmod{112}\), \(0<s<u\), equivalently \(q_s=112j\) with
\(1\le j\le K=(u-1)/112\) rounded down, namely \(K=1227928975\).
The true chronological source phases corresponding to different \(j\)'s are distinct multiples of 112, so their mutual **cyclic** chronological gaps are at least 112. Every formal selected complete reset word and the following marker takes at most \(R+1\le92\) edges, leaving at least 20 unassigned edges between marked blocks, including the root seam.

For any fixed \((r,h)\), a code with \(Q_{\min}\le q_{\rm lo}\) is low-compatible at any nonroot q; a high-only code can occur only in \(q\ge\tau\), where the mechanical terminal count increases by one. This is the actual same-source terminal-height inequality, used as a **formal necessary observation** without asserting an actual source integer. Each code admits a complete formal 44-letter positive run by retaining the recorded prefix and taking a minimal-excess completion, because the stopping crossing occurs no later than the 44th actual positive-letter position on these \(r,h\) ranges.

The explicit *deterministic* allocation has batches \((r,h,\mathrm{low/high})\) of sizes \(N_{\rm lo}\) or \(D\), released at grid index 1 or \(\lceil\tau/112\rceil\). From each occupied grid slot it assigns the available batch of smallest h, tie-breaking by release, r and kind. It processes consecutive ranges as batches and never assigns the same index twice. The published executable records:

~~~math
\begin{array}{c|c}
\text{label count }M&903697215\\
\text{available q slots }K&1227928975\\
\text{compressed assigned batches}&417\\
\text{last used grid index}&1200223771\\
\text{remaining slots after last assignment}&27705204
\end{array}
\tag{FM1.3}
~~~

Each assigned source's formal local heights are legal. In its exponent-one prefix height does not decrease; in its positive-gap run height does not increase; the terminal height is nonnegative by the release condition. Between two assigned blocks at gap \([a,b]\), the left/right heights are \(H_a\ge0,\ 0\le H_b\le9\) (the final seam has \(H_b=0\)), and gap length \(d\ge20\). Put \(c_j=U_{j+1}-U_j\). Since \(z/u>1/2\), the gap has at least 11 mechanical rises and its first \(d-2\) positions at least 10. Set \(g_j=e_j-1=0\) on the first \(d-2\) gap edges, \(g_{b-2}=1\), and

~~~math
g_{b-1}=H_a+(U_b-U_a)-1-H_b\ge1 .
\tag{FM1.4}
~~~

These two final positive-gap letters connect the prescribed endpoint heights and preserve nonnegativity, including first/root and final/root gaps. Concatenating all local blocks and these connectors gives one **integral legal global height word** \(L\), not one independent formal height field per source. It still does not give any integral odd-integer trajectory.

To certify the selected **formal** source weights, use \(\ln 2<7/10\), \(\Lambda^{-1}>1-2^{-40}\), and \(P_3(v)=1-v+v^2/2-v^3/6\). For \(q=112j\),

~~~math
w_s=2^{-h-q/u}\Lambda^{s/u-1}
>2^{-h}(1-2^{-40})
P_3\!\left(\frac{7\cdot112j}{10u}\right).
\tag{FM1.5}
~~~

The polynomial is positive on the displayed index range. Sum the right side exactly over each of the 417 **actually assigned contiguous** integer-index batches using the closed sums of \(j,j^2,j^3\); the resulting exact rational lower is FM1.2. It exceeds \(F\). This computation has a finite, committed, independently rerunnable checker and certificate below; it is not a Monte Carlo estimate or a set of independent source/phase mass choices. \(\square\) subject to review of the certificate.

**Compute Support.** Independent source review: [ASPEN03/19](../../2026-10-09-fr03-ASPEN03-19-rev.md), Git blob 98318c516ec1f97512bcb8f1c43b9f4a5e8ee85e, including a separately preregistered dynamic-programme recount and exact batch/rational certificate reproduction with [independent checker](../../2026-10-09-fr03-ASPEN03-19-files/verify_glb.py), Git blob 4dc6419e47d0c25b338bafa9de558fe7ba263f76, and [exact independent output](../../2026-10-09-fr03-ASPEN03-19-files/glb_check.json). That review did **not** inspect the proposed r2 cyclic projection. Original pre-run specification: WILLOW03/30-files/run.md, Git blob 1c7b3a6d2151a93de7ad3b4bc68a485f903f908f. Deterministic Python 3 standard-library checker: WILLOW03/30-files/chronology_grid.py, blob f8891964d4e6bb7b901d4336a6b2c5f8924d935f. From the FR03 round directory run: python3 2026-10-09-fr03-WILLOW03-30-files/chronology_grid.py. Committed output WILLOW03/30-files/result.json, blob fd377362f490f476cdcd1fe6726fb73e72bb3c15. Exact run output includes the rational FM1.2, all 417 compressed-batch SHA256 digest 5dc3c30193bb1288f4a88dd80e90b1ec9eb68a323af2c19352b3d7ba23c0e029, counts, first/last batches and phase-weight checks. An independent reviewer should rerun and inspect the 417-batch generator, not treat this digest alone as a certificate. Source text gives the elementary analytic reduction from the computation to nonemptiness.

**Discussion.** The formal target projection retains true mechanical q, chronological phase uniqueness, completed formal local exponent words, terminal height legality and the exact phase *formula* for each selected weight. It intentionally omits actual integer sources in the required two-adic code class, actual next-reset images, all integer paths in the gaps, original ARR incoming genealogy/selection/matching, licensed S129 root/head admission and the genuine equality \(W(L)=3\delta x/\Lambda\) for the **one** integral legal bridge. There is no claim that the chosen stronger block spacing or code-total multiplicity is forced in a genuine cycle. Thus a nonfiring witness in this relaxation neither disproves an integer-attachment theorem nor estimates the likelihood of genuine cycles.

## FR03-FM2 (provisional) — 452 repeated aggregate labels inside the same formal witness

**Status:** Original GLBS452 formal corollary independently ACCEPTED (ASPEN03/19); combined FM1/FM2 exported r2 text is independently unreviewed and unpromoted. FM2 is not a second authority.

**Bound Result.** Within the **specific FM1 witness**, at least 452 marked sources share one complete formal reset label

~~~math
(h,\chi_{55},r,\ell=44,Q,C_s),\quad
C_s=U_{s+r+44}-U_s.
\tag{FM2.1}
~~~

Those 452 source indices are distinct and chronologically separated by at least 112, on one global formal legal height word and one set of phase-formula canonical weights. This does **not** assert 452 integer source states, real R5 maps/images, a licensed common head/root or original compulsory selected ARR membership.

**Proof.** The source-oriented 56 half-open mechanical cell partition has cuts
\(\{[-z]_u,0,[jz]_u:1\le j\le54\}\), and a reset block of length \(R=r+44\in[64,91]\) changes its mechanical endpoint count only at \(q=[-Rz]_u\). This cut is not any partition cut (the congruence \(u\mid R+j\) would have \(64\le R+j\le145<u\), or \(u\mid R-1\) with \(R>1\)). Thus exactly one cell is split for fixed r, while each other cell has one \(C_s\). If \(a_C\) is the ordinary lower endpoint of a cell and \(S_{55}=\sum_C2^{-a_C/u}<1046/25\) (FR02-R6), then

~~~math
\sum_{C}\#\{\text{available }C_s\text{ in }C\}\,
 2^{-a_C/u}<S_{55}+1<1071/25.
\tag{FM2.2}
~~~

For \(\ell=44\) the original cone has precisely

~~~math
P(44)=\sum_{r=20}^{47}
 \left(1+\left\lfloor\frac{3r+29-88}{5}\right\rfloor\right)=249
\tag{FM2.3}
~~~

possible \((r,Q)\) pairs. If every full \((h,\chi_{55},r,Q,C_s)\) label occurred on at most 451 marked formal sources, its total formal phase-formula weight would be strictly less than

~~~math
451\left(\sum_{h=0}^{9}2^{-h}\right)(1071/25)\,249
=451\,\frac{272812617}{12800}.
\tag{FM2.4}
~~~

But the exact FM1 attained lower minus this bound is positive:

~~~math
\frac{801600653479439999878658286804186547395179718499233}
{83383384254776613213107387915120956890152960}
-
451\,\frac{272812617}{12800}
>0.
\tag{FM2.5}
~~~

Contradiction; at least 452 sources share one formal label. \(\square\)

**Discussion.** WILLOW03/32 SC3-r1 (independent audit pending) uses the *same one-cell split* in a different, **genuine-cycle conditional** theorem. Under its original actual ARR selection, SC3 claims at least 403 **physical** reset starts with a common label at \(\ell_*=44\). FM2 proves that merely adding that numerical aggregate-label multiplicity to FM1's already relaxed formal model still nonfires: its explicit formal witness has at least 452. It does **not** refute SC3 together with the same-source integer/code/root/word/image/path predicates or transfer FM1's 452 formal starts to the actual cycle.

## Open boundary and source map

The required closing implication remains a weighted *actual* source/phase/full-word/physical R5 image/shared-reset-path upper on **one licensed root/head** for every live common length \(1\le\ell_*\le44\), especially \(1\le\ell_*\le32\). FM1–FM2 do not close any selected length.

Primary proof sources: [WILLOW03/30 GLB44-r1](../../2026-10-09-fr03-WILLOW03-30-work.md), blob bf2dde8b1674a0ca17f355cc818f559c0e4c82bc, and [WILLOW03/34 GLBS452-r1](../../2026-10-09-fr03-WILLOW03-34-work.md), blob bd9145669e3a4ca8ab984b8e514f780ad9675496. Earlier weaker formal observation: WILLOW03/27 GPO44-r1, blob 8a62718b97ff26973d3a7027281d463b934168c9, is absorbed as a nonfiring strength comparison, not another theorem budget. Accepted upstream theorem receipts: FR02-results revision 2, ELM03/13 PC75 review blob fb156049b32d620258624ea9294ade4dae9f29f4. Other local actual-integer/control families have separate dispositions in the owning F-M proposal; no additional theorem is silently imported here. None of these draft statements is canonical result authority pending independent review and Codex integration.
