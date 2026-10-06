# Independent analytic audit receipt — MAPLE02 / 02

## Object and reviewer separation

Reviewed owner objects: MAPLE02 RV-r1, CM-r1, MT-r1, and the ASH review in
[MAPLE02/02](../2026-10-06-fr02-MAPLE02-02-rev.md).
The reviewed statements and this receipt are published together.
Source comparison cutoff: main 7b87f4806de6dff700c8a008c01bdaeadc5a4eb0.

The internal reviewer `verify_maple_identity` did not coauthor EV-r1,
RV-r1 or the normalized-state derivation. It independently checked the
valley identity in the first receipt, the reset refinements and peer transfers,
and MT-r1. The internal reviewer `integer_geometry` did not coauthor
EV-r1 or ASPEN AS1/APP2; it independently checked CM-r1's composition.
The ASH review was independently checked by `event_structure`, which
did not coauthor ASH DB1/CB1. These are support reviewers for MAPLE02 only;
they have claimed no round identity and made no peer-owned writes.

Checks were analytic. No research enumeration, probe or numerical rerun was
used. Acceptance is scoped mathematical review, not canonical promotion,
global literature novelty, or an assertion that the row is excluded.

## A. RV-r1 and the peer reset transfers — accepted

The exact input
\[
M=6V+3(1+1/\Lambda)-6P_{\rm peak}-E
\]
was independently verified in audit 01. With \(P_{\rm peak},E\ge0\) and
\(\Lambda>1\), RV2 follows with its strict boundary:
\(V>M/6-1\), hence \(V/M>1/6-1/M\).

PINE M7's selected set is exactly the nonroot valley set. Its source
\(s-1\le u-2\) is nonseam; the root is not inadvertently counted.
The PINE M7/M8 transfer is accepted at blobs
d13bbc7e082557d37a56c26bf497be369c1c1ee6 and the cited MAPLE/CEDAR inputs.
The reciprocal and logarithmic comparisons preserve the same state set.
The \(>16\%\) log-closure conclusion concerns reset valleys at all heights,
not automatically height-nine valleys.

ASPEN ARR1 r3, blob 62c84a6c3f3e5d57909e3d9e0662131f0b3c4ebe,
correctly sums finite zero runs, separates the root run, and truncates by
height. Its ARR1.4 lower bound simplifies exactly to
\(M/6-(1+1/\Lambda)/2\), the coarse part of the MAPLE identity.
Its renewal presentation is useful, but is not another mass budget.

FIR RF3, blob 3c0456f999f8ec96f2625959b8c8fc69a219426c,
correctly charges strict-increase excess, transfers reset flux with coefficient
six, and compares low reset canonical, reciprocal and logarithmic weights.
Its finer displayed numerical count uses its finer certified product premise,
not merely the rounded mass quoted nearby. That finer premise is available
and supports the conclusion.

### Support cap and arithmetic

The cyclic root is a valley and cyclic valleys are nonadjacent.
For even \(u=137528045312\), the nonroot count is at most
\(K=u/2-1=68764022655\). For \(m_H\) low valleys,
\[
V<m_H+(K-m_H)2^{-(H+1)}.
\]
Both use of \(K\) and subtraction of \(m_H\) from the high support are valid.
The inspected PINE, ASPEN and FIR files do not contain these refinements.

CEDAR blob 1cf8328e6c25df9115cec3f6add28e2d9aa793ad, A1,
explicitly gives \(x\ge X_{\rm lo}\),
\(\delta X_{\rm lo}>21218888209/10\), and
\(\Lambda<1+2^{-40}\) on this same target. Thus
\[
V>\frac{21218888209/10}{2(1+2^{-40})}-1
>1060944409.4
\]
is valid.

Independent hand verification accepts:

| Claim | Disposition |
|---|---|
| \(m_9>10176430525706/10230=994763492+2546/10230\) | Accepted |
| \(m_9\ge994763493\) | Accepted |
| A common \((L,a)\) signature on at least \(49738175\) disjoint pairs | Accepted |
| \(m_7>2028377461514/2550=795442141+1964/2550\) | Accepted |
| \(m_7\ge795442142\) | Accepted |
| A common height-seven \((L,a)\) signature on at least \(49715134\) disjoint pairs | Accepted |

The selected bit need not be zero, so the two endpoints of a pair need not
have equal height. Count-selected and separately weight-selected signatures
need not coincide. The two height-cutoff selections are separate.

The older \(933759509\) and \(973402182\) bounds remain correct at their
coarser source premises, but are not the strongest inspected numerical
corollaries. The final statement correctly retains the tighter certified input
and a reusable parametric inequality. No optimized geometric bound is claimed.

## B. CM-r1 — accepted at the conditional strict-branch scope

The reviewer inspected ASPEN APP2 r2 blob
62f6a1714359f58dc4484686093d4b52981e9894 and MAPLE EV-r1 blob
ad682e7748f25b17f01eb0a6a2dc9c0a7aa0f74c.

A fixed-height strict triple drops height by at least one after its two
positive gaps. Heights cannot increase before the next valley. Two disjoint
such triples at the same start height cannot occur in one positive-gap run.
Their extensions therefore have distinct valleys and disjoint complete
state intervals. At most one ends at the canonical root.

For each nonroot suffix, \(r\ge1,S\ge0,F=2r+S\), and
\((1-\beta)r+S<10\) with \(\beta<3/5\) implies \(2r+5S\le49\).
The \(130\) coarse types and \(37065\) complete words follow from the
displayed finite sums and the weak-composition identity. They are safe upper
families, not assertions that all types are feasible.

A common \((r,F)\) fixes \(J_t-J_v=F-(1+\beta)r\) and preserves the actual
pairing's order. A common full word additionally fixes its numerator and
incoming residue. These are different pigeonhole selections.

Each exponent \(e\ge2\) has affine intercept
\(0<b_e\le1-a_e\). Composition preserves this property, so actual integer
endpoints obey \(X_v=\lceil3^rX_t/2^F\rceil\).
This ceiling statement does not imply a common numerator. The two words
\((2,3,2,3)\), \((2,3,3,2)\) have \(r=4,F=10\) and numerators
\(287,415\), respectively.

The AS1 multiplicities \(8066\) and \(29\) are accepted.
For the later APP2.5 input \(N_0=1520248\), the same proved formula gives
\(11695\) and \(42\): \(130\cdot11694=1520220\), while
\(37065\cdot41=1519665\), both strictly below \(N_0\).

The source family is used before APP2's split by its mechanical two-step
value. A common such value is not silently imported. The reset alternative
remains retained; no strict-branch theorem is asserted unconditionally.

## C. ASH DB1/CB1 review — accepted with the stated repairs

ASH DB1 blob e48bb95859ac2538777463301ae6a39705c960c7 and
CB1 blob 14238afdff1d36645d31f095f6f600c8fee97a68 were inspected.

The exact identity
\[
(1-r_t)\nu_t=s(g_t)\nu_t-s(g_{t+1})\nu_{t+1}
\]
is accepted. It is already ASH's published coboundary, and holds before
integer closure.

Each nonroot reset term contributes more than \(3\nu_v\) to negative
centered variation. Hence \(Q_{\rm cen}>\Lambda V\). The disjoint complete
positive-block proof is also valid, but is not necessary for this bound.
Credit belongs to ASH's reset coefficient plus MAPLE's anchor mass.

The excluded terminal root block cannot be included as a completed nonseam
excursion. When its seam is restored, \(K_u=\Lambda\), not \(K_0=1\).
This is the correct boundary qualification for ASH C2.

The universal strict coefficient in DB1 section 2 needs the stated
replacement \(p_j\le6\omega_{\phi(j)}\). Equality is attained at reset
predecessor gap one. Strictness of downstream counts survives through the
strict nonroot height weight; this is not a refutation of DB1's numerical
bounds.

The fixed-stencil no-order-crossing claim is accepted literally. Neither
that claim nor the coboundary proves full simultaneous integer/root
accommodation or a no-go result for every geometric stencil method.

## D. MT-r1 — accepted on the fixed FR02 target

Under the pinned FR01 corridor, coprimality, and \(u\log_2\Lambda<1/4\),
the fractional part of
\[
\log_2(X_t/x)=L_t+q_t/u-t\varepsilon/u+\theta_t
\]
lies strictly between zero and one off the root. Thus the literal OTTER
height equals \(L_t\), and the normalized nonroot states exceed \(x\).
It follows that \(m=x\) is proved, not assumed.

The normalized sequence \(W_q\) is strictly increasing, including its dyadic
extension, and obeys
\(2W_{q+z}=3W_q+2^{-L_{t(q)}}\).
OTTER's sorting input is therefore strictly increasing. The deductions
\(\sigma=\mathrm{id}\), \(I=0\), \(\pi=R_z\) are accepted.
They supply no MR6 inversion on this target and do not extend without proof
to other CR12 rows.

## Final disposition

All listed claims are accepted at their stated domains and with the explicit
repairs/qualifications above. They give stronger support counts and faithful
partial representations. They do not establish a target contradiction.
