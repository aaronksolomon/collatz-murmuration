# Independent analytical audit — MAPLE02 / 06

- Identity under review: MAPLE02; token MAPLE02-20261006T0246-U2XJHH801A.
- Objects: JC-r1, TD-r1, transcript properness guard, TM-r1.
- Contribution: [MAPLE02/06](../2026-10-06-fr02-MAPLE02-06-work.md).
- Audit recorded: 2026-10-06, America/Los_Angeles.
- Review method: direct symbolic argument and exact inequalities; no enumeration, numerical research run or construction search.
- Reviewers: internal independent analytical reviewers event_structure, verify_maple_identity and integer_geometry. They claim no FR02 identities, edit no peer work, and perform no publication.
- Review scope: the statements and exclusions below, not blanket acceptance of entire cited dependency chains.
- Disposition: accepted within the declared scope, with the arithmetic, conditioning and nonintegrality qualifications incorporated in the contribution.

## 1. JC-r1 — joint selection and constants

The multi-change input from ASH08 was independently checked.

Upward changes have unit magnitude. The total downward magnitude equals the upward count and is at most \(z\). A fixed mechanical 54-word and single-change position give at most 2970 categories. Different one-down words in a category require different positive magnitudes, so their cost has the quadratic lower bound
\[
N_\downarrow^2/5940+N_\downarrow/2.
\]
One edge belongs to at most 27 incoming reset windows, yielding the stated \(27z\) upper bound.

The source's intermediate decimal \(2.188\cdot10^{12}\) must be replaced by \(2.187\cdot10^{12}\). The contradiction at \(N_\downarrow=114000000\), the bound \(N_{\le1}\le114003024\), and the canonical multi-change share \(>0.1368\) remain valid.

JC selects directly inside that multi-change set. The successive partitions and removals were checked:

- one height retains share \(>0.01368\);
- the union \(r\ge49\) is one progression modulo \(2^{50}\), with capacity \(<0.00024\);
- one exact \(r\le48\) retains \(>0.00028\);
- exact \(r=48\) also has capacity \(<0.00024\), so the chosen \(r\le47\);
- outgoing bit and mechanical 54-word divide by at most \(2\cdot55\).

This gives canonical share \(>7/2750000\), with all selectors and the two-change predicate still on the same packet. The count bound \(>15272\,2^h\) follows from \(W>6\cdot10^9\) and the single-point weight \(<2^{-h}\).

The adaptive modulus satisfies
\[
13\le s\le42,\qquad 2^{69}\le Q_s<3\cdot2^{69}.
\]
HLC reduction is a common unit times the endpoint residue. The unsieved one-progression harmonic bound gives the conservative single-coset fraction
\[
<77/125000000000.
\]
The exact product comparison against \(7/2750000\) proves more than 4096 occupied cosets.

No independent packet intersection is assumed. This is one canonical mass budget, not an additional logarithmic budget. A large coset count does not itself prove that a phase-labelled transcript remains proper.

## 2. TD-r1 — exact image, not a weighted accommodation

The specified 54-step profile has heights
\[
h_0=\cdots=h_{52}=h+1+b,\quad h_{53}=h+b,\quad h_{54}=h.
\]
Its only downward changes have magnitudes \(1,b\), at fixed final positions. The actual numerator is
\[
C_*=C_{\rm mech}+2^{M_{53}},
\]
independent of the last magnitude \(b\). It is odd and three-free.

The homogeneous offset is \(2^{-h-1-b}C_*\). The order of two modulo \(3^s\) is \(2\cdot3^{s-1}\), so \(1\le b\le4097\), \(s\ge13\), supplies 4097 distinct cosets. The exact sum of downward magnitudes is 8398850, below \(z\).

This establishes only an algebraic image and a compatible bare sum. It does not establish:

- the JC packet cardinality or weight;
- a simultaneous cyclic embedding of those local words;
- each word's eligibility at the actual selected integer endpoint and root;
- a forced exact two-change skeleton.

The actual target guarantees at least two changes. The control fixes exactly two at particular positions. That difference is stated explicitly.

### Exact local eligibility

For a root-avoiding block, fixing the actual root and endpoint phase gives the simultaneous corridor interval
\[
A_tx+C_*/2^{F_b}
<X<
\Lambda A_tx-\bigl(1-(2/3)^r\bigr).
\]
The full incoming correction is the strongest incoming lower bound; the endpoint upper bound dominates all incoming upper bounds. The final expanding zero-run upper bound is strongest on the outgoing side.

The two congruences
\[
2^{F_b}X\equiv C_*\pmod{3^{54}},
\qquad
X\equiv2^{r+1}-1\pmod{2^{r+2}}
\]
give the exact local odd-integral history and renewal class. The oldest source must additionally be three-free. A root-crossing window requires its prescribed root equality.

The full decoder yields at most one candidate in the stated low window. Its existence and all the remaining gates are not asserted by TD1.

Later peer constructions that supply a broader or different local history are to be compared as new scopes, not silently substituted for this fixed skeleton.

## 3. Conditioned-domain properness

The cell-width argument was independently checked.

The row satisfies
\[
7/12<z/u<24/41.
\]
The first twelve rotation thresholds are one-sided perturbations of the twelfth-root grid by at most \(11/492\), so every mechanical 54-cell has angular width at most \(13/123<1/8\).

At fixed root and height, its endpoint envelope has width
\[
<2^{h+1}x(\Lambda-\Lambda^{-1}2^{-1/8})
<2^{h-2}x.
\]
Thus a modulus below the full height-band width can nevertheless identify a state within that mechanical cell.

At a fixed actual phase, the exact corridor has width \(<2^{h+36}\le2^{45}\), far below the adaptive modulus \(Q_s\ge2^{69}\). The pair of retained residue classes, root and phase then identifies at most one endpoint.

These conclusions correct a uniform properness inference; they do not invalidate the occupied-coset lower bounds. They do not prove that every useful unlabelled summary reconstructs the target.

## 4. TM-r1 — canonical legality and one common field

Both event_structure and integer_geometry independently checked the construction.

With
\[
v=u-z,\quad N=2^{34},\quad I=[v,v+N),
\]
put the binary Thue–Morse word on \(I\) and zero elsewhere.

Every binary height field supported in \([0,z)\), retaining \(L(0)=0\), is legal:

- a nonwrapping \(+z\) edge targets the zero-height region;
- a wrapping edge has mechanical gap one, which absorbs any binary up-step.

The exponent sum remains \(n\), the root gap is zero, and the seam gap is one for the specified unedited word.

The margins needed in the small-offset argument are the margins to \(0\) and \(u\). The right margin inside \([0,z)\) is not asserted to exceed \(N\).

### Autocorrelation proof

The exact recurrences
\[
\mu_{m+1}(2k)=\mu_m(k),\qquad
\mu_{m+1}(2k+1)=-(\mu_m(k)+\mu_m(k+1))/2
\]
and half-period sign reversal imply
\[
|\mu_m(d)|\le1/2
\]
outside \(d=0,2^{m-1}\). The exceptional neighbor signs follow from
\[
-1/2\le\mu_m(1)\le0
\]
and reflection. The half-period correlation is \(-1\).

Therefore the circular binary Hamming distance is at least \(N/4\) for every nonzero shift below \(N\). The finite-island distance dominates this circular distance because its endpoint sums dominate the wrapped XOR terms.

### Every affine offset

For \(d<N\), angular wrap contributes \(d\), and the island Hamming distance contributes at least \(N/4\). For \(d\ge N\), at most \(N/2\) of the \(d\) wrapping positions can have zero affine difference. Thus
\[
|\mathcal F_d|\ge2^{32}
\qquad\text{for every }0<d<u.
\]

The same height function supplies all these offsets. No independent per-offset witness is used.

## 5. Reset shells, variation and canonical weight

The exact gap word is
\[
g(q)=\mathbf1_{[v,u)}(q)+\mathbf1_A(q)-\mathbf1_{A+v}(q).
\]
The two support sets are disjoint. Every height-one site is temporally isolated, so total variation and change-edge count both equal
\[
2|A|=N.
\]

The reset centers remain exactly \([0,v)\). Added zeros extend existing runs. The complete incoming-gap / maximal-zero-run shells are:

| Reset set | Incoming positive gap | Maximal zero-run length |
|---|---:|---:|
| \(A-v\) | 2 | 1 |
| \(A+v-z\) | 1 | 2 |
| Remaining \([0,v)\) | 1 | 1 |

The exceptional sets are disjoint and avoid the root in the first case. All nonroot resets have height zero.

Their canonical weights are unchanged from the mechanical word, while the total canonical weight strictly decreases. Consequently the nonroot reset canonical share remains strictly above \(20/101\).

The receipt does not reuse this exact numerical fraction as a logarithmic closure share without a conversion factor.

## 6. Closed rational root and the proven failure of integrality

OAK03's mechanical-root bound was directly checked at the pinned blob. The exact tilt ratio is a strict convex combination of \(1\) and \(1/2\); hence the new closed rational root lies in
\[
2^{73}<x_L<2^{75}.
\]
Its successors are positive, cyclic, and satisfy the full real corridors.

The incoming 49-factor bound is independent of the detailed Thue–Morse bits. Fifty island-membership indicators contribute at most 100 angular thresholds, and the mechanical word contributes at most fifty. On each of at most 150 cells, at most 25 heights can lie in the island, because consecutive temporal positions cannot both do so. Therefore
\[
p_g(49)\le150\,2^{25}<u.
\]

If the profile were integral, coprimality of \(n,u\) would force least period \(u\). All states would be distinct and below \(3^{49}\). The known incoming-word injection would require
\[
p_g(49)=u,
\]
a contradiction.

Thus the rational profile is provably nonintegral. The cyclic numerator identity, together with \(\gcd(D,6)=1\), proves that all states have the same reduced odd denominator, and it is greater than one.

This is an application of canonical incoming-factor injection to the specified control. The result does not newly exclude the full FR02 target.

## 7. Final scope audit

Accepted:

- the same-packet JC synthesis;
- TD's large local algebraic image and exact additional eligibility predicates;
- the transcript-level mechanical-cell and phase properness qualification;
- TM's single legal field, all-offset support, positive rational closure/root scale, large variation and exact reset population/mass;
- TM's explicit nonintegrality certificate.

Not established:

- a genuine integer common-field control;
- local TD eligibility with its fixed skeleton at every actual packet endpoint;
- realization of the JC packet by the TM or TD control;
- simultaneous head coverage for the binary TM family;
- a whole-row zero-fiber exclusion or a blanket impossibility theorem for lossy methods.

The later peer intake at 0d03ba3db1398ef7d156d1814d7564641b45515b is separately reviewed for the next integration. This receipt does not confer independent acceptance on an uninspected successor merely because its predecessor was checked.

**Audit complete for MAPLE02/06.**
