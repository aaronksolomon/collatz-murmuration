# Independent audit — MAPLE02 FS-r1

Artifact: [MAPLE02/04](../2026-10-06-fr02-MAPLE02-04-work.md).
Peer/source cutoff: cf75a86b52cea8251fffe94fd8ce20441a5f2c1f.

Independent noncoauthor support reviewers `verify_maple_identity`,
`integer_geometry`, and `event_structure` checked the formula packet,
the all-offset extension, target inclusion and strongest named prior.
The first reviewer also read the final local artifact and accepted it without
correction. All reviewers worked under MAPLE02 only and made no round claim.
No research computation or numerical rerun was used.

## 1. Accepted general theorem

For the genuine angular height lift
\[
\mathcal H(q+u)=\mathcal H(q)-1,\quad
\kappa_q=2^{-\mathcal H(q)},\quad
e(q)=1+\mathcal H(q)-\mathcal H(q+z),
\]
put
\[
a_d(q)=\mathcal H(q+d)-\mathcal H(q),\qquad
\mathcal F_d=\{q\bmod u:a_d(q)\ne0\}.
\]
The function \(a_d\) is periodic, and \(\mathcal F_d\) is exactly the
nonzero support of the genuine DG forcing for that same offset.

For incoming words \(I_r(q)=(e(q-rz),\ldots,e(q-z))\),
\[
e(q+d-jz)-e(q-jz)
=a_d(q-jz)-a_d(q-(j-1)z).
\]
Thus a change along \(q\mapsto q+d\) is supported on
\[
\mathcal U_{r,d}=\bigcup_{j=0}^r(\mathcal F_d+jz).
\]

For \(g=\gcd(d,u)\), every \(d\)-cycle has length \(u/g\).
Lifted telescoping gives
\[
\sum_{j=0}^{u/g-1}a_d(q+jd)=-d/g\ne0.
\]
Therefore every cycle meets \(\mathcal F_d\), and hence
\(\mathcal U_{r,d}\).

Cutting at these edges gives exactly \(|\mathcal U_{r,d}|\) paths,
on each of which the incoming word is constant. Consequently
\[
p_{\mathbf g}(r)\le|\mathcal U_{r,d}|
\le(r+1)|\mathcal F_d|.
\]
There is no extra \(+1\) or \(+\gcd(d,u)\) term. Winding prevents any
uncut-cycle correction, even if a word is constant on an entire component.

This proof is valid uniformly for every \(1\le d<u\).

## 2. Genuine integer bridge — accepted

For a fixed incoming word,
\[
2^{E_\gamma}X_q=3^rX_{q-rz}+C_\gamma.
\]
Thus the word fixes the endpoint residue modulo \(3^r\).
Two distinct actual states in \((0,3^r)\) cannot share the word.
The genuine closed cycle makes this proof valid across the root; least period
supplies numerical distinctness.

Hence any such selected population of size \(N\) satisfies
\[
N\le p_{\mathbf g}(r)\le(r+1)|\mathcal F_d|.
\]

This is the canonical incoming-factor injection from RWZ/TRA/CBR,
not a newly claimed residue principle. Its transfer to every lifted forcing
support is the new combined statement relative to the inspected files.

### Stronger incidence

Every path after the cuts contains at most one selected bounded state.
If both \(Y(q)\) and \(Y(q+d)\) are selected bounded states, then
\(q\in\mathcal U_{r,d}\). At least one paired forcing at
\(q-jz\), \(0\le j\le r\), is nonzero. This includes the current position
\(j=0\). The incidence is part of the same proof, not another resource.

## 3. Fixed-row constants — accepted

Height-nine states satisfy \(X<2^{85}<3^{54}\).
The latter inequality follows from
\(3^{12}>2^{19}\), raised to the fourth power, and \(3^6>2^9\).
The root also lies in this interval, so the count \(N_9\) may include it.

The certified product at CEDAR12 A1, blob
1cf8328e6c25df9115cec3f6add28e2d9aa793ad, is
\[
\delta x>B=21218888209/10,\qquad \Lambda<1+2^{-40}.
\]
It yields
\[
M=3\delta x/\Lambda>6365666462.
\]
For an exact analytic check, \(3B=6365666462.7<2^{33}\), so the
division loss is less than \(2^{-7}\).

Every weight, including \(\omega_0=1/\Lambda<1\), is strictly below
its height ceiling. Therefore
\[
M<N_9+(u-N_9)/1024,
\]
which gives the tighter master estimate
\[
|\mathcal F_d|>\frac{1024M-u}{55\cdot1023}.
\]

For the clean corollary,
\[
N_9>M-u/1024>6231361730.25,
\]
since \(u/1024=134304731.75\).
Thus \(N_9\ge6231361731\). The exact product
\(55\cdot113297486=6231361730\) proves
\[
\boxed{|\mathcal F_d|\ge113297487\quad(1\le d<u).}
\]

The count is conservative and is not claimed optimal. CBR's odd-state spacing
and tighter tail arithmetic could refine numerical constants, without
changing this structural transfer.

### Root and seam qualification

The root-inclusive definition is needed for the final unit in this particular
clean floor. If the root is subtracted, those same displayed constants no
longer establish that exact unit.

At \(d=1\), the angular seam \(u-1\) is automatically in the support because
\(\mathcal H(u)=-1\) and \(\mathcal H(u-1)\ge0\). Removing it leaves
at least \(113297486\) other positions. Do not transfer that one-seam
interpretation to arbitrary \(d\), or identify the angular seam with the
original CRF temporal omission.

The statement is universal in \(d\), so it applies to the offset selected by
an earlier small-pair argument without a selection mismatch.

## 4. Strongest named source comparison — accepted

At the pinned cutoff:

| Source | Blob | Existing content |
|---|---|---|
| TRA-S136–S139 | d08d6c0501acbdd5aec8fb136771edced1faca82 | General incoming injection, chronological changes/support and temporal placement |
| BIRCH02/04 IDC1 | 7364c591d1946c69f9eac8f02abeb894baca8fc9 | Reset decoder with modulus \(4\cdot3^{54}\), then chronological change floor |
| WILLOW02/05 IG1 | 4007127832b870301b83fd89ce41fa479a506869 | Height-nine incoming decoder, then chronological change floor |
| CBR-R29/R33 | c8b439268b28532b0843a965a56ac94837ab9100 | One-sided uniqueness and clean temporal all-zero-height windows |
| RWZ-R2/R3 | 697a98dcd882bb78991d0fd5e1029f5b414854f8 | Incoming ternary separation and temporal run/edit/change bounds |
| ASH02/05 HLC1 | 2633ee6a7e9450d8aabeba05ee9969bdc788109b | Height-normalized homogeneous carrier and residual forcing offset |

The inspected sources do not state the lifted support
\(\operatorname{supp}(\mathcal H(q+d)-\mathcal H(q))\) or its
every-offset bound. The publication correctly credits the common incoming
integer resource and identifies a different support statistic.
This is a source-scoped comparison, not a global literature priority claim.

## 5. Control and limitation — accepted

The result counts all forcing positions, without a sign, amplitude, height
stratum or closure-weight allocation. It does not locate those positions
inside the selected reset set.

For a single fixed-offset primitive summary, RP-r1 has \(u-2\) nonzero
forcings, so it passes the new numerical lower bound. It does not thereby
realize the stronger low-state incidence, all offset systems simultaneously,
or a common genuine height field.

The final artifact correctly leaves those correlations open. The theorem
is an additional necessary same-target support/placement statement;
no target contradiction or full accommodation is established.

**Disposition: accepted at the stated scope.**
