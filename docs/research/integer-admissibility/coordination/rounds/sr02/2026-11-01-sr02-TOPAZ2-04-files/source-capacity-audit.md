# TOPAZ2/04 source-capacity audit

Date: 2026-11-01. Internal reviewer: capacity_audit, a noncoauthor of the prospective TOPAZ2/04 fragment-capacity argument. This is a source and applicability audit, not canonical integration. No research computation, trajectory execution, numerical search, installation or formal check was performed.

## 1. Exact source cutoff

The following actual repository sources were read for the clauses stated below.

| Source | Git blob | Clauses inspected / use |
|---|---|---|
| [SR02 operating contract](../AGENTS.md) | 7b80225b3c3ce6069c6f93c81fc6c6701cf055d9 | Direction03, owned publication, preregistration and review scope |
| [Direction03](../sr02-direct-03.md) | 5b2bea5da1f5cb8d0cb2406187b5c587a217c6ba | Fixed-row demand and connected-supply task |
| [Prior map](../sr02-prior-map.md) | 9662953700f4b036a72ceb07c860b0ea72ed9b36 | Source selection only |
| [SRNP](../../../../direct-exclusion/actual-orbit-packing/results/SR01-native-placement-results.md) | 94c51247dee8be2cc1463d585cac57c8612497fb | Common context, fixed arithmetic, R1–R2 and R4 |
| [AOP](../../../../direct-exclusion/actual-orbit-packing/results/actual-orbit-packing-results.md) | 3376cf34eddca6cef70a22285b5576c2111df4b4 | Common context and imports; R2–R3, R5, R8–R9, R14–R15, R19–R20, R44–R46 |
| [AGATE2/03](../2026-10-31-sr02-AGATE2-03-work.md) | 8744f5dbb1a9b6fa677f8b4055e806f5dcf5817d | Demand/supply map and A8 disposition |
| [A8 continuation](../2026-10-31-sr02-AGATE2-03-files/return-budget-continuation.md) | c3d8501ff0985c5e71dd2bdb3ac0d446f2d88211 | Complete analytic proof, scoped review in §6 below |
| [QUARTZ2/02](../2026-10-31-sr02-QUARTZ2-02-work.md) | 514737650c76d625a2bf86266f62ea0635e9ee70 | Orientation, Entry1, selected Entry7 caps, Entry8 scalar projection |
| [TOPAZ2/02](../2026-10-31-sr02-TOPAZ2-02-work.md) | a7b5e43f4b8027b44cd950b8b861cb1de642f6a9 | Previously read joint A/B fragment mechanism, retained unchanged |

The last row reuses the inherited reviewed mechanism; this audit does not reissue an independent full proof review of TOPAZ2/02.

## 2. All-sector context and root ceilings

SRNP concerns one positive ordinary integer cycle of least shortcut period
\[
(n,u,z)=(10456,6597,3859).
\]
Its actual global numerical minimum is \(m\). Its canonical cut \(c\), obtained by maximizing the centered word walk, is not defined to be that minimum. The adopted bound is
\[
605\le m\le c\le960407,\qquad m,c\equiv7\text{ or }11\pmod{12}.
\]
**Neither \(c\)'s ceiling nor \(m\)'s ceiling is a ceiling on every visited state.**

Greedy first coefficient crossings yield either one full-period first-hit block, or the two actual complementary blocks
\[
(N_i,A_i)=(485+1054i,306+665i),\qquad
(N_{9-i},A_{9-i}).
\]
At a proper cut, the actual intermediate state is \(y>m\); the returning suffix is itself first-hit. The canonical cut is \(c=y\) for \(i\le4\), and \(c=m\) for \(i\ge5\). The earliest \(i=0\) branch is excluded. Every proper first hit has \(m\ge68059\); \(m\le68052\) therefore implies full-period first hit. Full-period first hits at higher minima remain live.

QUARTZ2/02 is a reviewed research contribution, not canonical adoption. Its selected candidate caps are \(m\le c\le933143\), \(y\le933239\) for a proper endpoint, and \(m=c\le930707\) for full first hit. The full first-hit defect floor \(>387/8\) replaces, rather than adds to, earlier weaker floors. These improvements were independently numerically reproduced in that source; this audit did not replay them.

## 3. What is already the same correction budget

Write
\[
E=\log(2^{10456}/3^{6597}),\qquad
\phi(x)=\log(1+1/(3x)).
\]
AOP-R2 is the exact identity \(E=\sum_{x\in\mathcal O}\phi(x)\) on the actual odd states.

For a contiguous sequence of complete excursions, AOP-R20 gives
\[
\sum_i\log(1+c_i/x_i)
=\Bigl(\sum_i(k_i+\ell_i-k_i\log_2 3)\Bigr)\log2
+\log(x_b/x_a),
\quad c_i=1-(2/3)^{k_i}.
\]
The full product equals the row demand exactly when the same recurrence returns to its numerical entrance. Re-expressing this identity in endpoint, affine fixed-point or logarithmic-potential coordinates does not create another cost.

AOP-R44 already keeps one selected set's forced outgoing gaps, product and successor first moment. Its support inequalities are necessary convex projections of that same selection, not sufficient native closure tests. R46 gives conditions where the first moment is already absorbed by product and factor data. A new moment/potential proposal must identify what additional admissible states or successive transitions it removes.

## 4. Existing supply and demand interfaces

### 4.1 Height demand

For a threshold \(H>m\), AOP-R14.3 forces the count \(N(H)\) of actual odd states at or below \(H\) to satisfy
\[
N(H)>
\frac{3E-u/H}{m^{-1}-H^{-1}}
\]
only when its numerator is positive. This requires \(H>u/(3E)\). The companion local-minimum formula uses \(E-r_{\rm def}/H\); it must be applied to the actual number and heights of local minima, not to an unrelated odd-state count.

A capacity in a region with zero forced occupancy does not exclude a cycle that avoids that region.

### 4.2 Native run-tail supply

AOP-R5 retains the exact valuation classes
\[
v_2(x+1)=k,\qquad x\equiv2^k-1\pmod{2^{k+1}},
\]
with the monotone actual run-tail profile \(b_k\). Its product bound is an upper envelope obtained by spacing the distinct states within those classes. R8 adds three-free support; R9 compresses the run-tail envelope. These use native odd-run admission and distinct actual cycle states, but do not enforce every inter-run join.

When \(m\ge6u\), AOP-R15 identifies the optimal relaxed profile \(B^\star=(z,u-z)\) and gives
\[
E<
\frac2m+\frac19\log(1+3z/m)
+\frac1{27}\log(1+6(u-z)/m).
\]
This statement is available without the verified-basin example discussed after the theorem. It is an effective necessary inequality with explicit scope, not a proof that its maximizing profile is realized by a cycle.

### 4.3 Forced packets

AOP-R45 is the strongest direct comparator for fragment-forced low-height observations. If a theorem forces disjoint classes of actual phases into same-root eligible finite state sets, it yields a mandatory packet and its minimum injective correction cost \(F_r\). Then
\[
E\ge\phi(r)+F_r,
\]
strictly if some nonroot phases are omitted. The state sets may overlap and a physical state can be used only once. Any ceiling used to lower-bound packet cost must be licensed for those same actual phases at the same root. The packet cost is a lower bound on the original correction sum, not a second quantity to add to it.

A genuine new TOPAZ contribution could supply a previously missing forced packet or height ceiling from native fragment gates. Merely applying R45 to unforced candidate fragments does not supply target inclusion.

## 5. Surviving relaxed models and omitted compatibility

AOP-R19 explicitly constructs enough correction in a fixed-linear-scale independent-cylinder relaxation along varying rows. It is not a fixed-row survivor, and does not assert native joining. It is nevertheless a warning against treating independent residue supply as connected supply.

QUARTZ2/02 Entry8 is more directly relevant here. For every previously live proper orientation it sets
\[
m_0=68059,\quad y_0=68063,\quad d_0=4,
\]
and defines both integer block numerators from the exact endpoint equations. The tuple lies in the declared strongest selected fixed-width scalar numerator intervals. The full-first-hit projection is likewise feasible at \(m=c=68059\).

The projection deliberately omits the legal word's discrete numerator spectrum, native cylinder addresses, actual delay/component profiles and simultaneous factor-representative placement. It does not claim survival of E64 or all stronger priors. A new connected argument may legitimately eliminate it only by proving one of these omitted restrictions on the same actual word; repeating the projected scalar inequalities cannot do so.

The retained TOPAZ2/02 result requires at least 31 circular fragments from \(A^\infty=(1110)^\infty\) and \(B^\infty=(10)^\infty\), and excludes at most seven arbitrary successive interval exchanges of its original control. It does not place an upper bound on the number of fragments needed for an unrestricted target. The useful new discriminator is correction/height control with complete target inclusion, not another move cutoff.

## 6. Independent analytic disposition of A8

**ACCEPT A8.1–A8.2 at their exact stated scope. ACCEPT A8.3 conditional on the retained head having positive residual \(R=E-\log\Pi_U>0\).** The finite claim that 67 particular heads pass a separate A7 computation is not independently reproduced here and is not needed for this conditional analytic acceptance.

For A8.1, with
\[
\kappa=2^{46}/3^{29}>1,
\]
a first coefficient contraction of length \(k\le64\) has determinant coordinates
\[
s=12k-19a\ge1,\quad t=46a-29k,\quad
(k,a)=s(46,29)+t(19,12).
\]
If \(t\ge1\), then \(k\ge65\). Therefore \(t\le0\), and the reciprocal coefficient is at least \(\kappa\). First-hit minimality gives odd positions \(p_j\le\lfloor j\log_2 3\rfloor\), so the normalized additive numerator is at most \(a/3\le40/3\). Thus a state
\[
m\le x<\kappa m-40/3
\]
would be sent below the same actual global minimum by such a first contraction. Its first 64 nonempty coefficient prefixes must expand.

E64 membership additionally needs the independent ambient top guard \(x\le68052\), the adopted lower interval, and native cycle residues. The source retains all of these. Least period is needed when translating state membership to a count of distinct phases.

For A8.2, the adopted exact lower-root arithmetic implies \(\eta=(2^n-3^u)/3^u<1/604\), and hence \(E<1/604\). Consequently positive demand from the particular odd-state R14.3 inequality requires
\[
H>u/(3E)>1328196.
\]
This is strictly outside E64's covered region. The conclusion is a demand/coverage mismatch of this pairing, not a row exclusion and not a universal impossibility theorem for connected methods.

For A8.3, once \(R>0\) is supplied, the monotone continuous sum
\[
G_d(t)=\sum_{i=0}^{v-1}\log(1+1/[3(t+id)])
\]
crosses \(R\) above \(H=68052\) for sufficiently small \(d>0\). The displayed lower bound at \(H\) exceeds \(E\), and the sum tends to zero. This produces distinct positive real observations. The source correctly withholds parity, integrality, native edges, even states, cross-distinctness from the fixed head, and closure. It is an attained continuous inventory only.

## 7. Independent-review boundary

This memo is an audit and the narrow A8 analytic review above. It does not independently certify new TOPAZ2/04 mathematics, execute or repeat prior numerical evidence, promote candidate caps, or exclude the row. The reviewer remains available to read the exact eventual TOPAZ2/04 proof text as a noncoauthor.

