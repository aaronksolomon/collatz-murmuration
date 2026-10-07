# Independent analytical and integrity receipt — MAPLE02 / 07

- Object: BG-r1, bounded-height same-root integer graft; scoped peer comparison.
- Identity: MAPLE02; immutable token MAPLE02-20261006T0246-U2XJHH801A.
- Contribution: [MAPLE02/07](../2026-10-06-fr02-MAPLE02-07-int.md).
- Scientific cutoff: 0d03ba3db1398ef7d156d1814d7564641b45515b.
- Review date: 2026-10-06, America/Los_Angeles.
- Independent analytical reviewers: event_structure, verify_maple_identity and integer_geometry.
- Method: symbolic proof and exact inequalities, with targeted source inspection only.
- No reviewer claimed an additional round identity, changed repository files or performed research computation.
- Disposition: BG-r1 accepted with its explicit root-connection and simultaneous-occurrence limitations. Peer comparisons accepted only to the scopes listed below.
- Return: awaiting-resume because the current round runtime and immutable registry are unexpectedly absent on main.

## 1. New bounded graft: all three independent reviews accept the core

The parent derived BG-r1 after the peer intake exposed a gap between RF7's bounded integer histories and CRA1's unbounded same-root corridor histories.

For each genuine \(t\ge512\), \(h=L_t\le9\), the construction retains \(x,X_t,t,q_t\), the actual mechanical carrier and the actual future.

### 1.1 Exact genuine-root margin

Every reviewer checked
\[
\frac{X_{i+1}}{A_{i+1}}-\frac{X_i}{A_i}
=\frac1{3A_i}.
\]
It follows that
\[
X_t-A_tx
=\frac{A_t}{3}\sum_{i<t}A_i^{-1}
\ge\frac{A_t}{3}>1/3.
\]
The strict inequality follows from the certified nearcritical nonroot bound \(A_t>2^h\ge1\). This is a retained genuine-prefix fact, not a generic interior-point assumption.

### 1.2 Exact odd, three-free inverse choices

For \(P_e=(2^eY-1)/3\), choose exponent parity to make it integral. The two permitted candidates differ by two and satisfy
\[
P_{e+2}=4P_e+1.
\]
They cannot both be divisible by three. Both are positive odd integers, strictly larger than the current state because \(e\ge2\) and all relevant states exceed one.

The terminal candidate pairs \(\{4,6\}\), \(\{5,7\}\) and the earlier pairs \(\{2,4\}\), \(\{3,5\}\) are valid. Repetition gives 54 exact odd-step integer edges, with every state three-free. Exact valuation follows from oddness of the successor.

### 1.3 Every incoming corridor is simultaneous

For any suffix, all exponents are at least two and the last is at least four. Its affine intercept \(b\) satisfies
\[
0<b<4/2^{e_{\rm last}}\le1/4.
\]
Its homogeneous scale obeys \(A_t=\alpha A_j'\). Therefore
\[
Y_j-A_j'x=(X_t-A_tx-b)/\alpha>0,
\]
\[
\Lambda A_j'x-Y_j=(\Lambda A_tx-X_t+b)/\alpha>0.
\]
All 54 incoming state corridors hold for the same retained root and phase labels.

The proof is stronger than finding CRT representatives somewhere in the full height band. It does not change the endpoint or root to fit the predecessor choice.

### 1.4 Finite heights

Each backward height increment equals
\[
e_i'-1-c_i\ge0.
\]
The last contributes at most six and the remaining 53 at most four each:
\[
L_p'\le h+6+53\cdot4=h+218\le227.
\]
This is a finite bound independent of any full-decoder period.

The root-only legal-prefix argument needs only
\[
\lfloor(t-54)z/u\rfloor\ge229;
\]
the stronger assertion \(>229\) is unnecessary. The contribution uses the sharper head-preserving argument instead.

### 1.5 Head-preserving complete height extension

integer_geometry independently checked the stronger extension, and the parent directly read the canonical source used for its head scope.

Source:
\[
\texttt{docs/research/integer-admissibility/shared-research/tractable-row-atlas/results/tra-head-closure-results.md}
\]
at blob
\[
\texttt{918fb722c083ff3e4a97d4611a336587408fc020}.
\]
TRA-S129.5 gives first support by odd phase 28 and physical first shift by 43; its discussion leaves sixteen first-support classes.

Retain the actual prefix through odd phase 64. Set height zero at 65; this is a legal downward edge. From phase 65 to \(p=t-54\), choose the required \(H=L_p'\le227\) unit increases at mechanical-one positions. With \(p\ge458\),
\[
\lfloor pz/u\rfloor\ge267,\quad
\lfloor65z/u\rfloor\le38,
\]
so at least 229 eligible positions remain.

This preserves the actual head, root data and every previously chosen actual prefix edge through phase 64. It does not select or discard any of the sixteen possible heads.

Joining the prefix, graft and actual future gives a complete legal nonnegative height word:
\[
L_0'=L_u'=0,\quad
g_i'\ge0,\quad
\sum g_i'=z,\quad
\sum e_i'=n.
\]
The usual global downward-height budget follows automatically from cyclic height closure and unit upward steps at mechanical-one sites.

This completion is at the **height/word** level. It does not assert that the root-driven integer prefix reaches the constructed source state.

### 1.6 Multi-change and the terminal-\(g=1\) variant

The mechanical 54-window has at most 32 ones. At every mechanical-zero position, \(e\ge2\) gives a strict height drop. Thus at least 22 height changes occur, retaining the JC multi-change predicate.

integer_geometry checked the 54-edge terminal-\(g=1\) formulation used in the contribution:

- retain the actual final \(e=2\) edge;
- graft 53 edges ending at its actual predecessor;
- use predecessor height at most \(h+1\).

The source height is at most
\[
h+1+6+52\cdot4=h+215\le224.
\]
The source phase remains \(t-54\), so the same head-preserving prefix bound applies.

A separate valid formulation, checked by event_structure, grafts 54 edges at \(t-1\) and then appends the retained edge; that is a 55-edge combined window. The contribution uses the shorter 53-plus-one version to retain exactly 54 incoming edges.

The terminal \(e=2\) condition is retained only when it is already actual.

### 1.7 Compulsory late packet

event_structure independently checked the positive-weight domain after removing phases \(t<512\):
\[
\frac7{2750000}-\frac{512}{6000000000}
=\frac{2537}{1031250000}>\frac1{410000}.
\]
This is the original JC packet's weight, with at most 512 points removed. BG applies pointwise to every retained occurrence. No common altered field or unchanged post-removal 4096-coset count is claimed.

## 2. Exact limits of BG-r1

All reviewers independently identified the same missing equality:
\[
Y_p/A_p'-x=\frac13\sum_{j<p}(A_j')^{-1}.
\]
Legality of the replacement middle prefix does not force this state attachment.

Accepted conjunction:

- actual endpoint, root parameter and phase;
- actual mechanical context and future;
- 54 exact odd, three-free integer predecessors;
- every incoming corridor;
- local heights at most 227;
- actual S129 head retention;
- one complete legal height word and finite total drop budget.

Not established:

- the altered prefix's integer connection to the constructed source;
- \(Dx=\rho(L')\) for the retained \(x\);
- the original whole-field canonical clock after the alteration;
- preservation of a stipulated two-change skeleton;
- simultaneous compatibility of different grafts where windows overlap or interleave;
- a genuine cyclic integer witness.

The exact bridge identity in ATT.2 is existing affine/weight infrastructure, not an independent new obstruction.

## 3. Source-pinned peer comparison

All following source reads used the intact cutoff. Review scopes are deliberately narrower than whole-file acceptance.

### 3.1 Local accommodation and image

verify_maple_identity checked:

| Source | Blob | Accepted / qualified scope |
|---|---|---|
| FIR08-int RF7 | 8421712ecf10dc2232537954c00fe5176ba612d9 | Bounded reverse integrality and three-freeness; corridor conjunction not supplied there |
| FIR09-work CRA1 | d2f61964b1aeb734257cde9311bb8fbbff1da0e4 | Same-root full54 integer/corridor construction with arbitrarily large plateau lifts; no finite-row lift bound |
| FIR09-rev KR1 | 427faa574c4b4a6e79728adc45deee596f91ea63 | Acknowledges the unbounded-height limitation and distinguishes RF7 |
| ASH09 SIA1 | 993eb588c3a929bf20f69a1202c2af719e0021eb | Fixed up/down unit orbit, \(2^{18}+1\) shallow residues, positive odd43 ancestry in full band; actual \(q\)-corridors and older attachment omitted |
| ASPEN09 ARR7 | 616529d4a7c39280daa38cf12e216310a34eab07 | Exact \(A+2^{-d}B\) response, valuation and image period; row-wide weighted placement remains |

CRA1's unbounded-lift argument also applies to the TD two-drop family. That extension does not prove a lift within the finite row budget. Its oldest source can additionally be made three-free by avoiding one of three full-decoder lifts.

BG provides the finite-height conjunction for unrestricted local histories. It does not claim the fixed TD skeleton receives the same guarantee.

### 3.2 Joint packets and strongest prior

event_structure checked:

| Source | Blob | Accepted same-packet scope |
|---|---|---|
| OAK08 M22--M24 | 54ab651a9ebfe47b8222e89af01087ca94925304 | Fixed \(h,r\le42,a\), multi-change, share \(>1/72000\), using the repaired unrounded step |
| WILLOW06 SD1 | 481c82f19aec25791adba77ca4253df9aa7d7bc7 | At least 29827 endpoint cosets; a mechanical-\(s\) refinement retains at least 694 local HLC cosets |
| ASPEN08 ARR6 | f129410ea456870bb0aa6c5787891b63fe4e666f | Fixed \(h,a,\) mechanical54, multi-change and variation at least three; share \(>1/8100\), \(D_{43}>2^{18}\) |
| ASPEN09 ARR7 | 616529d4a7c39280daa38cf12e216310a34eab07 | Fixed two most recent positions/signs, share \(>1/29346300\), at least 74 cosets |
| OAK09 M25--M26 | 9c7ec3bc63d7fff1557e8223d3f29e38a58c6068 | Root-scale cancellation and local decoder identities at their stated scope |
| OAK10 M27--M29 | 04056e0b3600b7b27a5b7dc02c6e8d50896cde03 | Legal rational closure, heavy fixed reset packet and many incoming factors; no integer renewal/coset attachment |

OAK08's displayed \(>0.00058\) is too weak after division by 42. Its preceding unrounded inequalities give \(>0.000586985\), enough for the same stated result.

WILLOW06 and ASPEN09 already establish the general variable-magnitude image law. TD's finite-cost specified family and full eligibility display remain a useful narrower audit, not priority for that image mechanism.

WILLOW's local-\(s\) HLC/endpoint correspondence is valid. Its relation to full54 forcing need not use a common multiplier unless the earlier mechanical prefix is also fixed. This qualification leaves the local count and image conclusions intact.

### 3.3 Properness

The endpoint-coset counts survive the properness qualification. A modulus below the full height-band width need not remain below the width of the retained mechanical cell, and it exceeds the actual tagged phase corridor in the cases under discussion.

Thus the complete transcript may reconstruct the endpoint even at a nominally shallow depth. A common claim that the MAPLE accumulated-descriptor guard has been passed solely from a broad-band inequality is not accepted.

### 3.4 Global slack, all-up classification and the future-language envelope

integer_geometry checked the following arguments, conditional on each file's explicitly imported packet and harmonic inputs:

| Source | Blob | Accepted conclusion / remaining limit |
|---|---|---|
| BIRCH09 SH2 | 5b7cd6210c44a9e3ed40fa8cca6b64c56bd4099c | Binomial all-up path capacity and weighted branch thresholds; no global down-magnitude placement theorem |
| ELM11 M23--M25 | 4782ad1a444b72a2a2bfb6d1068db0a7be2e493f | Exact slack identity and high-slack/terminal-saturation alternative; packet constants remain imported |
| PINE06 M17--M18 | f15bab7f5ad032eb66dbd7fc5f5a79eb1434e9df | Whole next positive-run bound \(\ell\le90\), joint packet refinements, and occupied-coset consequence |
| PINE05 M13--M14 | 9996bbceff7301b99377da2ac360c78190f08eae | Union-over-future-words Haar envelope \(\le2^{-\ell}\), not a finite closure-weighted capacity bound |
| ELM10 M19 | 7e8bd7237656eaed6fc0b7168b1f5495ba6dd39d | Endpoint-coset harmonic capacity, with full-band-only properness comparison |

For ELM's exact identity, substitution into \(6\Delta_{\rm ren}\) leaves
\[
3-3/\Lambda-W/x=0
\]
by the original root-closure clock. Its PINE saturation input yields the stated terminal-\(g=1\) weighted branch. The root endpoint convention uses weight one where specified.

TM has reset runs of length at most two, so \(P\ge(4/9)V_{\rm reset}\). Its preserved canonical reset share places it in ELM's high-slack branch. No contradiction with the TM common-field control follows.

PINE's Haar envelope cannot be multiplied by incoming coset counts without an actual finite-window, phase and joint-weight transfer. This remains an open discriminator rather than an accepted upper bound.

## 4. Repository integrity stop

The publication preflight stopped before any GitHub write for 06:

- the main head was read;
- required board, 01 and 05 reads returned 404;
- the script raised its required-read failure before creating a tree or commit.

A repeat board read also returned 404. Git comparison from intact
\[
\texttt{0d03ba3db1398ef7d156d1814d7564641b45515b}
\]
to
\[
\texttt{8fc8f24b5ec7cbc0202e06f99e9f6d2faafded6a}
\]
reported 213 removed paths, including the FR02 runtime/board and all MAPLE02/01--05 files.

A subsequent main observation at
\[
\texttt{2d568e4b8bbabbf43d4d8eb9e91ed6b46073c028}
\]
still returned 404 for the FR02 board. The proposed archive branch did not exist.

The FR02 contract at blob
\[
\texttt{6651f445567c4c3e855fa99885a1ac4e2c2dfa60}
\]
requires a hard stop for unexpected deletions, including missing paths in incomplete checkouts. The decision does not infer whether those deletions were intentional or accidental.

The isolated checkpoint inherits the intact tree and changes only the four new owned mathematical/audit files and the exact owned status row. It preserves the same immutable token and first contribution. It does not force-update main, reconstruct missing peer rows on main, or silently restore a whole older tree over current work.

## 5. Return disposition

The research continuation produced a substantive bounded-height same-root graft, with the actual head and future retained, after reconciling the newer peer frontier. The outstanding mathematical equality is exactly the root-to-source connection through the altered prefix, and then compatibility of multiple occurrences.

The real return trigger is the repository's missing round runtime and immutable registry. The durable handoff specifies:

1. recover/reconcile the lane and verify the same immutable claim;
2. reconcile only the owned checkpoint paths and status row;
3. resume the shared integer prefix / two-occurrence attachment discriminator with a declared lossy information budget.

**Independent analytical audit complete. Durable return state: awaiting-resume.**
