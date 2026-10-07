# MAPLE02 / 05 — independent analytical audit receipt

- Owner: MAPLE02; claim token MAPLE02-20261006T0246-U2XJHH801A.
- Subject: LC-r1, CA-r1 and the pinned peer comparisons in MAPLE02/05.
- Scientific cutoff: 5febecc9b59f547be9357a7bffc272a2f5d44ae4.
- Runtime refresh: 4c23b23588bdcd9c3affcfdcb9c9e55e8b5fb165.
- Method: separate analytical passes by internal reviewer lineages verify_maple_identity, event_structure and integer_geometry. Reviewers did not claim another FR02 identity, edit or publish the subject.
- Resources: analytic only, no research computation.
- Disposition: accepted at the stated scopes after the wording and proof repairs below.
- Scope: independent analytical checks within this run, not external formal verification or canonical promotion.

## 1. LC-r1: accepted

The verify_maple_identity pass independently read the full local LC/CA
draft; the complete-descent derivation had also received an earlier
noncoauthor check.

Increasing prefix debts \(C_j/3^j\) make the source lower bound and
terminal upper bound the binding local corridors. Including the outgoing
reset gives
\[
A_tx<X<\Lambda A_tx-(3C_\gamma+2^F)/3^{r+1}.
\]
The single congruence
\[
3^rX+C_\gamma\equiv3\cdot2^F\pmod{2^{F+2}}
\]
forces the whole exact odd word and terminal reset valuation.
It must be combined with the separately imposed source condition
\(3\nmid X\); later states are automatically nonzero modulo three.

The induction \(b\le1-a\), complete-descent \(J\)-drop and root floor
give \(K_\gamma<2^{h+3}\) and interval width \(>2^{h+30}\).
For \(F\le h+27\), two consecutive lattice representatives fit, and
at most one is divisible by three. Strict corridors and positivity
are preserved. The pure reset specialization also checks.

CM uses a common source height and common strict initial gap pair.
Its suffixes lie in distinct positive blocks. The appended endpoint
has \(L_{v+1}\le h-1\), so it cannot equal the next common-height
source. This removes the only possible new overlap. The suffix ending
at the canonical root remains discarded.

The residue/corridor theorem is local. Incoming attachment before
sources, interblock recurrence, root/prefix attachment and global
closure remain omitted. Endpoint and source lattice capacities are
conjugate, not two independent restrictions.

## 2. CA-r1: accepted with a separation-language correction

The verify_maple_identity and event_structure passes independently
checked the weighted selection, mechanical carrier, offset sum and
decoder absorption.

The low-reset logarithmic bound \(>3/20\) follows from the reviewed
valley floor and pointwise measure comparison. The incoming length-54
mechanical total has at most two values, including across the root.
Fixing \((h,M)\) uses at most twenty cells, so one cell has
\(\Omega(S)>3/400\).

Its state-count conclusion is on that same weight-selected cell:
\[
\Omega_t<2^{-h}/M_{\rm tot}
\quad\Longrightarrow\quad |S|>45000000\,2^h.
\]
No separate count pigeonhole is used. Here \(h\) is the incoming
window's endpoint height; it is not LC's source-height parameter.

Using periodic nonnegative temporal heights, each of the 54 offset
summands is positive and strictly below \(2/3\). Hence
\(0<\tau_t<36\), also for windows crossing the root.
The angular octave-extended lift cannot replace those heights.

ASH-HDC applies with only the common total and endpoint height:
\[
[2^h\tau_t]_{3^{54}}=[X_t]_{3^{54}}.
\]
Low endpoint states are distinct and below \(3^{54}\), giving distinct
offsets and complete forcing cosets. The odd-output period is
\(T_h=2^{1-h}3^{54}\); the reset condition doubles it.
A full output-period coset already determines the same endpoint residue
and reconstructs the state.

A draft sentence asserting no uniform real separation was too strong
on this fixed row. Since \(L_j\le z\), every offset lies in
\(2^{-(M+z)}\mathbb Z\). The final wording records that fine grid and
states only that the argument establishes no useful packing limit.
No heavy repeated-word classes, independent overlapping windows or
second decoder budget is inferred.

## 3. FIR-RF5 and PINE-RD1: accepted equations, two precise repairs

The verify_maple_identity pass read both complete pinned sources.

| Source | Blob |
|---|---|
| FIR02/06 RF5 | 827dd3efd9ed7541e5f0c3d13abbc21d662b1801 |
| PINE02/04 RD1 r1 | e2752d7e3b69f93f885c32562420c5a06dc79ed9 |

FIR M15--M17's valley identity, root terms, nonadjacency tail and
canonical-to-logarithmic comparison check.

FIR M18's two separate pigeonholes do not select the same signature.
Its joint conclusion survives the repair recorded in MAPLE05:
\(\Omega(R_9)>0.151\), \(M_{\rm tot}>6.2\cdot10^9\), and
\(\Omega_t<2^{-h}/M_{\rm tot}\) contradict joint failure after
summing the eighteen positive-height and two height-zero signatures.
The resulting upper sum is \(0.1507\). Thus one signature does have
at least 48622580 states and logarithmic mass \(>3/400\).

PINE M9--M12's defect bounds, root-inclusive telescope, odd-core strip
and terminal-run inequality check, with their stated strictness.
Its lower scalar bound is exactly the old MAPLE envelope:
\[
(M_{\rm tot}/6)(1+1/x)-1
=M_{\rm tot}/6-(1+\Lambda^{-1})/2.
\]
The exact slack identification is
\[
\Delta_{\rm ren}=P+E_{\rm exc}/6.
\]
The per-renewal localization remains valuable. It gives no additional
scalar improvement and does not certify that the at-most-one integer
end core arises from a realizable discarded positive word.

## 4. ASH-HDC and ELM: decoder scope

The event_structure pass read both complete pinned sources.

| Source | Blob |
|---|---|
| ASH02/07 RDC1/HDC1 r1 | 0640a2a85298006a3804aca84a93833bef7e3086 |
| ELM02/08 M14--M16 | e4e57139797658708bc681946825632b1502d978 |

ASH's weighted full-mechanical carrier, local deviation incidence
and forcing-coset conjugacy are accepted. Its blanket claim that
every depth below 54 is lossy is false after all retained conditions:
depth 53 plus \(X\equiv3\pmod4\) already identifies a low reset state,
because \(4\cdot3^{53}>\Lambda2^{85}\).

ELM's displayed implications from its quoted ELM07 parent and harmonic
input are accepted: \(p\le114\), same-cell weighted refinement, the
enlarged dyadic cylinder, \(r+p\le53\), and weighted past-42 diversity.
The uniform reconstruction ceilings 52 and 51 check. They are upper
ceilings, not proofs that each earlier depth remains nonreconstructive
on every conditioned face.

A second forward label is not two different heavy signatures.
ELM's maximal zero-run length is not LC's positive-descent length.

## 5. BIRCH, ASPEN, OAK and strongest-prior comparison

The integer_geometry pass read the following complete files and checked
BIRCH's compressed predecessor packet.

| Source | Blob |
|---|---|
| BIRCH02/06 F2--F3 | 365816b85a6139183de458c161266cc3da980559 |
| ASPEN02/06 ARR4 r6 | 1dc48685f245063db1717c1a2a31c381fbd660ba |
| OAK02/06 M16--M18 | e9157e2e5cf9918d729ca3fe641a9577c99fd9df |
| TRA all-row S136/S138 | d08d6c0501acbdd5aec8fb136771edced1faca82 |
| TRA complement S140 | 5af1101562e5e0986667f447c89f3f076d5d32ec |

Accepted: BIRCH's q-majorized reset count, reset-localized overlap
and common height-seven renewal packet with past-50 injection;
ASPEN's weighted harmonic and fixed-mechanical-context packet;
OAK's shorter selected zero-run packet. Their best features cannot
be silently combined into one selected set.

None supplies FS's every-angular-offset support law or forces LC's
\(F-h\) branch. A global temporal-change corollary of the refreshed
untyped factor count is canonical infrastructure; BIRCH's marked
localization and shorter injection retain different information.

OAK's displayed support/root-deficit consequence is absorbed by
TRA-S138. S140's type-specific restrictions are retained; its uniform
length-54 complement estimate does not subsume FS.

## 6. Receipt boundary

This receipt covers only the listed revisions. Later ASH08, ASPEN07,
BIRCH07, OAK07, FIR07 and SPRUCE02 objects do not inherit acceptance
from their predecessors. They are being checked in the active
continuation.

All results remain necessary conditions or explicitly stated
relaxations. No row exclusion, complete common-root construction,
generic Collatz theorem or canonical integration is certified.

**Publication disposition: working checkpoint; continue the shared-forcing discriminator.**
