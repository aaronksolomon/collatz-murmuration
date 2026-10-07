# MAPLE02 / 18 — FC2 saturated-prefix fractional control

- Owning identity: MAPLE02; immutable token MAPLE02-20261006T0246-U2XJHH801A.
- Author: internal MAPLE02 integer-geometry helper, coauthor of this construction; no separate identity or reservation.
- Object/revision: FC2 r1, an explicit feasible point of the saturated-prefix capacity and ordered-excess charge relaxation.
- Status: author proof, submitted for non-coauthor independent audit.
- Resources: analytic identities, specified symbolic families and source inspection only. No enumeration or numerical research run.
- Scope: the nonempty lower-octave scalar root slice; no actual integer orbit, pair family or global height field is constructed.

## 1. Sources and exact delta

All FR02 paths below are under docs/research/integer-admissibility/coordination/rounds/fr02/.

| Source | Exact blob | Inspected commit | Material used |
| --- | --- | --- | --- |
| 2026-10-06-fr02-FIR02-20-work.md | e91723db503ead2f6ebd66521f751bcc2e7b08f2 | 4204453b5a000bece8599a60ba2b33d7968ef44a | PC2.1--2: first-entry saturation quotient, including merger of the stopping entry and all tails |
| 2026-10-06-fr02-MAPLE02-15-work.md | e428f4955327ef3273a21e20c98b273daee03f0f | d40009004213f0fa4220f8ebe309c058a87bd9c6 | PE capacity/OE dual and selected mass lower bound |
| 2026-10-06-fr02-MAPLE02-15-files/independent-audit-15.md | e2af4d54e6b30e51636f4171defc2cca1704c6a7 | d40009004213f0fa4220f8ebe309c058a87bd9c6 | Independently checked original capacity and positional-excess statements |
| 2026-10-06-fr02-MAPLE02-12-work.md | 743cd044e94b14abcd50c8ad0423ae8f82b722b1 | 51f19bd13b8ba8a9f53fff36addfc4770d23264c | Exact OE identity and the single renewal-slack resource |
| 2026-10-06-fr02-ELM02-14-work.md | 32f10dcd19d3cd452528639f4d9a232a01839969 | 38ed6542d920da5cf3491934abb97353c07161bc | M32.11--12: scalar slack floors |

The additionally inspected CR12 source is
docs/research/integer-admissibility/coordination/rounds/cr12/2026-10-05-cr12-CEDAR12-01-rev.md,
blob 1cf8328e6c25df9115cec3f6add28e2d9aa793ad at
a4886433f530608560f10a9c507459b65c24efd4. Its A1 supplies
\(X_{\rm lo}=2^{71}+3\) and \(\delta X_{\rm lo}>21218888209/10\), with the exact fixed-row \(\delta=\Lambda-1\).

FIR20's first-entry quotient is stronger than charging every full stopping prefix separately. The former FC1 face does not establish feasibility after this quotient. FC2 uses a different face and pays once per distinct saturated residue class. Basic parity capture and the saturated quotient are prior results; the new statement is the explicit feasible allocation after retaining that quotient together with the OE cost and scalar root normalization.

## 2. The precise relaxation

Retain the exact fixed row
\[
(n,u,z)=(217976794617,137528045312,80448749305),\qquad
\Lambda=2^n/3^u=1+\delta,\qquad 0<\delta<2^{-40}.
\]
Retain a scalar root in
\[
X_{\rm lo}=2^{71}+3\le x<2^{72},\qquad
W=\frac{3\delta x}{\Lambda}.
\tag{FC2.1}
\]
The selected formal mass is distributed among saturated parity classes in the 56 mechanical55 cells. A class at height \(h\) has capacity \(2^{-h}\). It carries one explicitly chosen full first-renewal word, not additional capacity for its other possible completions.

Retain the bulk width threshold
\[
H=h+70.
\]
For a renewal with \(r\) initial exponent-one edges and positive exponents \(2+d_i\), write
\[
K_i=\sum_{a=1}^i d_a,\qquad Q=K_\ell.
\]
The saturation code keeps the exact \(d_i\) only while \(2i+K_i<H-r\), then keeps one terminal saturation symbol. Every stopping entry at or above its threshold, and every tail, is merged.

Retain the actual formal block's height legality, cone, scale, total excess, late-excess property and full ordered-excess charge. The relaxation's mass and resource requirements are
\[
M>\frac{7781}{5440000}W,\qquad
\sum_\gamma \eta_\gamma m_\gamma\le\Delta_{\rm formal},
\qquad 0\le m_\gamma<2^{-h(\gamma)},
\tag{FC2.2}
\]
where the chosen full representative has
\[
\eta_\gamma=
\frac12\left(\frac23\right)^r
\left[2+\sum_{i=1}^{\ell}
\left(\frac43\right)^i(2^{K_i}-2^{K_{i-1}})\right].
\tag{FC2.3}
\]
This charges the one existing slack resource. It creates no second budget.

The exact omissions, including discrete phase weights, are listed in Section 8. In particular, the model does not require a fractional slot mass to equal the weight of an actual phase.

## 3. A nonempty normalized scalar slice

Let \(B=21218888209/10\). CEDAR12 A1 implies, already at \(x=X_{\rm lo}\),
\[
W>\frac{3B}{1+2^{-40}}>
3B-2^{-7}>6365666462,
\]
because \(3B=6365666462.7<2^{33}\). Thus the retained normalized scalar slice is nonempty, using the actual fixed-row value of \(\delta\). This is not a realization of a head or cycle at \(X_{\rm lo}\).

For every scalar root in FC2.1,
\[
W<3\cdot2^{32}.
\tag{FC2.4}
\]
Set
\[
M=\frac W{600},\qquad
\Delta_{\rm formal}=\frac W{10}.
\tag{FC2.5}
\]
The required mass inequality holds because \(7781\cdot600=4668600<5440000\).

## 4. Three symbolic prefix families and their exact merged counts

In each of the 56 mechanical55 cells, fix
\[
r=34,\qquad \ell=33,\qquad Q=12.
\tag{FC2.6}
\]
Use only heights \(h=6,7\). For each family below choose the indicated prior entries, let \(s\) be their sum, set the stopping entry \(d_j=12-s\), and set all entries after \(j\) to zero.

| Height \(h\) | \(L=H-r\) | Stop \(j\) | Exact prior entries | Prior-sum bound | Number before late-excess deletion |
| --- | --- | --- | --- | --- | --- |
| 6 | 42 | 15 | \(d_1,\ldots,d_{14}\) | \(s\le12\) | \(\binom{26}{14}\) |
| 6 | 42 | 16 | \(d_1,\ldots,d_{15}\) | \(s\le11\) | \(\binom{26}{15}\) |
| 7 | 43 | 16 | \(d_1,\ldots,d_{15}\) | \(s\le12\) | \(\binom{27}{15}\) |

The stars-and-bars identity counts all nonnegative prior vectors with the displayed sum bound; it does not enumerate words.

These are first captures. Before \(j\),
\[
2i+K_i\le2(j-1)+s<L,
\]
whereas at \(j\),
\[
2j+K_j=2j+12\ge L.
\]
Thus raising the last entry to \(12-s\) does not create another slot: it remains inside the same terminal saturation class. Every representative has full total excess exactly 12 and a zero-excess tail through positive position 33.

Distinct displayed codes are distinct residue classes modulo \(2^H\). Indeed, at the first difference between two codes, at least one entry is exact and below its saturation threshold. FIR20's valuation law then gives
\[
v_2(\rho-\rho')=r+2i+K_{i-1}+\min(d_i,d_i')<H.
\]
The same argument covers two different stopping positions. Conversely, completions of a single displayed code have first-difference valuation at least \(H\), so they are merged.

This valuation law is not specific to FIR20's \(T=94\) application: after a common prefix of exponent sum \(E\), two exact next exponents \(a<b\) give start-residue difference valuation \(E+a\). Taking \(E=r+2(i-1)+K_{i-1}\) and \(a=2+\min(d_i,d_i')\) yields the displayed formula.

Delete representatives with no excess after positive position 3. In the first and third rows this occurs exactly when all 12 excess units lie in the first three positions; there are
\[
\binom{14}{2}=91
\]
such codes in each row. The second row always has \(d_{16}\ge1\), so none is deleted. Pascal's identity gives the same surviving number at each height:
\[
N=\binom{26}{14}+\binom{26}{15}-91
=\binom{27}{15}-91
=17,383,769.
\tag{FC2.7}
\]
Every retained representative has \(Q\ge3\) and a positive excess unit at a position from 4 through its own capture position.

## 5. Formal first-block height and scale

The first renewal has length 67, gap sum 45 and exponent sum 112. Put \(\beta=z/u\), so the fixed row satisfies \(7/12<\beta<24/41\). Consequently
\[
39<67\beta<40.
\]
For every start phase \(q\), its actual mechanical carry over 67 steps is
\[
C(q)=\left\lfloor\frac{q+67z}{u}\right\rfloor\in\{39,40\}.
\]
The endpoint height is therefore
\[
h'=h+C(q)-45=
\begin{cases}
0\text{ or }1,&h=6,\\
1\text{ or }2,&h=7.
\end{cases}
\tag{FC2.8}
\]
The initial exponent-one run only increases or preserves height. Every positive edge \(2+d_i\) only decreases or preserves height. Since the endpoint is nonnegative, every intermediate height is nonnegative. This verifies local height legality for every chosen word and every phase in each mechanical cell. The value \(C(q)\) is determined by that phase; it supplies no additional slot.

The scale and cone are
\[
c=\frac{3^{67}}{2^{112}}>\frac1{64},
\qquad 2\ell+5Q=126\le3r+29=131.
\tag{FC2.9}
\]
For the scale inequality, \(3^{12}>2^{19}\) and \(3^7>2^{11}\) imply \(3^{67}>2^{106}\).

## 6. Strict capacity and full OE charge

Across the 56 cells the total capacity is
\[
\mathcal C=56N(2^{-6}+2^{-7})
=\frac{21N}{16}
=22,816,196.8125.
\tag{FC2.10}
\]
In particular \(N>2^{24}\) and \(21>512/25\), whence
\[
\mathcal C>\frac{2^{29}}{25}
=\frac{3\cdot2^{32}}{600}>M.
\]
Set \(\theta=M/\mathcal C<1\), and assign each slot at height \(h\) the fractional mass
\[
m_\gamma=\theta\,2^{-h}.
\]
Every slot satisfies its strict capacity and the total mass is exactly \(M\).

All excess in every representative occurs by position 16. The exact telescoping sum
\[
\sum_i(2^{K_i}-2^{K_{i-1}})=2^{12}-1
\]
and FC2.3 therefore give
\[
\eta_\gamma\le
\frac12\left(\frac23\right)^{34}
\left[2+\left(\frac43\right)^{16}(2^{12}-1)\right]
<\frac12.
\tag{FC2.11}
\]
For the strict bound, \(3^{34}>2^{53}\) follows from two factors \(3^{12}>2^{19}\) and \(3^{10}>2^{15}\). Also \(3^{16}>2^{25}\), so
\[
\left(\frac23\right)^{34}<2^{-19},\qquad
\left(\frac43\right)^{16}<2^7,\qquad
2+2^7(2^{12}-1)<2^{19}.
\]
Thus the full representative charge, rather than just the unsaturated-prefix lower charge, satisfies
\[
\sum_\gamma\eta_\gamma m_\gamma
<\frac M2=\frac W{1200}<\Delta_{\rm formal}.
\tag{FC2.12}
\]
If a quotient LP assigns each merged slot the minimum attainable charge of its completions, that charge is no larger than the charge of our explicit representative. Hence the same allocation also satisfies that version of the strengthened LP and every corresponding capacity/OE dual inequality.

## 7. Retained scalar renewal identity and floors

Define the formal scalar
\[
V=\Delta_{\rm formal}+\frac W6(1+1/x)-1.
\]
Then
\[
\Delta_{\rm formal}=V+1-\frac W6(1+1/x)
\]
holds exactly. Since \(W>6365666462\) and \(x>1\),
\[
0<V<\frac W2,\qquad
\frac{\Delta_{\rm formal}}W=\frac1{10}>
\frac1{4190000000},\qquad
\Delta_{\rm formal}>\frac{600}{419}.
\]
These are only the stated scalar identity and floors. The actual orbit slack is not asserted to equal \(W/10\); the rest of the orbit and any stronger undisplayed resource bounds have not been constructed.

## 8. Exact conclusion and omitted constraints

FC2 is a feasible control for the declared saturated-prefix fractional capacity/OE relaxation on a nonempty lower-octave scalar root slice. It retains:

- the exact fixed-row value of \(\Lambda\), the root floor and the identity \(W=3\delta x/\Lambda\);
- one slot per saturated residue class, merging both stopping-entry overshoot and all tails;
- the selected mass requirement, strict per-slot capacity and the full OE representative charge;
- formal first-renewal height legality, scale, cone, \(Q=12\), and excess after position 3;
- the displayed scalar renewal relation and slack floors.

It omits:

- discrete occupation by an actual state, the allowed phase-dependent weight interval, and the requirement that an occupied slot has an actual phase weight;
- fitting its parity class into the precise numerical corridor, exact integer word images, incoming ancestry and ordinary successor realization;
- the actual matched inversion graph, common earlier labels and every four-pair or other paired-carrier requirement;
- common-phase genealogy, overlap consistency, renewal interleaving and one global height field;
- all 16 head attachments, an actual root word, and full integer-cycle closure.

The root choice establishing scalar nonvacuity does not establish any of those omitted items. FC2 gives no all-root-window accommodation claim. Its consequence is narrower: saturated capacity and this one OE resource, with the displayed scalar constraints, do not themselves exclude the target, because their projection admits this explicit lower-octave control. An integer-image, phase, genealogy or paired-carrier restriction may still exclude it.

No published artifact is amended by this receipt. Independent audit and any publication remain with the owning MAPLE02 lineage.
