# Signed Descent Noncoprime Work Ledger

Opened: 2026-08-01

Status: active append-only ledger

## Seed Context

SDP-R18--SDP-R18e put the coprime high-rank problem into an exact numerical-
semigroup language: legal profiles are normalized
$\langle u,z\rangle$-semimodules, descent rank is minimal generator number,
the CTF cell poset is the semigroup gap poset, and every removable filter has
a linear principal-cone path valuation. The construction explicitly stopped
at $d=\gcd(u,z)>1$, where $\langle u,z\rangle\subset\mathbb N$ is not
cofinite and the scalar toric curve loses the difference-of-powers factors.

The repository already had the complementary exact noncoprime algebra:
IA-R1.0 and RT-R2 give the twisted sheet Knight ring and its cyclic full-$D$
quotient; RT-R4 gives the split inner/outer boundary; RT-R6 identifies the
augmentation-zero cofactor $S_d$; and RT-R8--RT-R16 constrain the special
endpoint-zero reduced-block language. This ledger records the push to join
that sheet algebra to the new SDP semimodule and high-rank structures.

## Entry 1: Torsion-Sheet Semimodule Theory Push

**Status: completed 2026-08-01; audited and promoted as SDN-R1--SDN-R3 and
part of SDN-R6--SDN-R7.**

An independent theory-only pass replaced the failed scalar semigroup by the
degree group

```math
G_d=(\mathbb Z/d\mathbb Z)\times\mathbb Z
```

with positive generators
$\boldsymbol p=(-k,u_0)$ and $\boldsymbol q=(c,z_0)$. The relation
$u_0\boldsymbol q-z_0\boldsymbol p=(1,0)$ makes the sheet direction explicit,
while $z\boldsymbol p=u\boldsymbol q$ is the unique toric relation.

The pass derived an ambient union of $u$ rays, a finite sheet-gap set, and the
profile semimodule $\Delta_L^{\mathrm{sh}}$. The identity

```math
\omega_t+\boldsymbol q
=
\omega_{t+1}+g_t\boldsymbol p
```

makes legality exactly semimodule closure. It also found the full gap
coordinates, the $d-1$ pure-sheet resonant gaps, minimal generators, filter
antichains, the principal-cone path valuation, fixed-height modular cell
charges, the sheet-graded toric presentation, and sheet-period reduction.

Codex independently checked the ray normal forms, coordinate ranges, order,
generator criterion, and modular scaling. One integral-ring repair was
required: inverse $Y$-monomials live in the $2$-localization, not the integral
RT ring. The actual dense source and sparse descent boundary remain integral.
The exact dispositions are in the workspace proof audit.

No computation was run by the theory pass.

## Entry 2: Sheet-Valued Descent And Reduction Theory Push

**Status: completed 2026-08-01; audited and promoted as SDN-R4, SDN-R5,
SDN-R7, and scope boundaries.**

A second theory-only pass worked directly in the IA-R1/RT-R2 twisted ring.
It found a termwise sheet descent recurrence and hence a sparse positive-gap
boundary equal to

```math
(S^cY^{z_0}-1)\mathcal V_L^{[H]}.
```

The identity $2(S^cY^{z_0}-1)=h+1$ makes this boundary equivalent to the
original dense representative in the full cokernel. This is the exact
noncoprime analogue of SDP-R3 and does not stop at the reduced determinant.

The same pass separated the obstruction into an aggregate primitive-row
relation modulo $D_0$ followed by one augmentation-zero class modulo $S_d$.
It showed why full zero does not imply individual reduced-block zero, why an
arbitrary legal profile need not admit endpoint-zero reduced-block cuts, and
why a proper sheet period is the exact proper-power reduction. It also
identified the determinant cofactor with the homogeneous cyclotomic factors
at the Collatz gauge.

The proposed scalar Laurent character used negative $Y$ powers. The promoted
SDN-R4 statement was reconstructed with the integral dense RT basis, while
SDN-R5 keeps its scalar polynomial in an independent formal variable. The
positive-$D$ scope of the full modular equivalence was retained.

No computation was run by the theory pass.

## Entry 3: Braided Flat-Core And Toric Theory Push

**Status: completed 2026-08-01; exact core, sorted-layer, braid-rank, and
toric claims promoted in SDN-R5--SDN-R6.**

A third theory-only pass sorted the $d$ temporal sheet heights at every
reduced phase. Order statistics preserve the legal one-step inequality, so
the sorted profiles form $d$ legal layers on the reduced coprime clock. Their
translated coprime flat cores sum to the scalar rank-$d$ core. The unsorted
phase matching is a permutation braid with cyclic sheet monodromy; this is
the information discarded by scalar augmentation.

The pass also gave the sheet-graded toric cover and a resonant-cut picture.
The toric norm and presentation were independently checked and promoted.
The proposed convex matching inequality for layer ranks was separately
reconstructed by Monge uncrossing and promoted as SDN-R5a. A possible
induction on repeated descent exponents remains a workspace direction because
obstruction inheritance across a resonant cut is not proved.

No computation was run by the theory pass.

## Entry 4: Opening Claims Integrated

**Status: completed 2026-08-01 as SDN-R1--SDN-R7.**

The three returns converge rather than compete. The torsion-sheet semimodule
is the faithful all-row object; the rank-$d$ flat core is its scalar
augmentation; and the sorted semimodule flag is a useful coprime-coordinate
view whose missing braid is precisely sheet information.

The promoted exact chain is:

1. legal profiles $\leftrightarrow$ intermediate torsion-sheet semimodules;
2. legal cells $\leftrightarrow$ finite sheet gaps, including a resonant
   pure-sheet antichain;
3. descent rank $=$ minimal generator number at every gcd;
4. filters $\leftrightarrow$ upper sheet-gap filters with linear cone paths;
5. full-$D$ neutrality $=$ zero sheet-character path;
6. dense character $\leftrightarrow$ sparse positive-gap sheet boundary;
7. scalar augmentation $=$ rank-$d$ flat core modulo $D_0$;
8. sheet-graded toric determinant $=$ the full difference of powers; and
9. sheet translation invariance $=$ proper-period reduction.

The formal transport debt is closed. The surviving high-rank debt is to
produce a nonempty proper full-$D$ neutral sheet path, or an exact reduction,
from the positive cycle-facing hypotheses. No repository-wide strategy
documents were reconciled.

## Entry 5: Exact Reduced-Versus-Full Sheeted-Core Panel

**Status: completed 2026-08-01 as SDN-E1; no theorem depends on the panel.**

The exact streaming probe `tools/probe_sdn_sheet_core.py` was added with five
focused tests in `tests/test_probe_sdn_sheet_core.py`. Detached session
`sdn-sheet-core-20260801` ran the launcher
[`run_sheet_core_panel_20260801.zsh`](../../../../working_data/signed_descent_noncoprime/run_sheet_core_panel_20260801.zsh)
and completed normally, leaving no live screen socket.

The panel exhausts $72{,}674$ endpoint-zero legal bridges on six declared
positive noncoprime rows with height caps two or three. It checks the exact
sheet-core division, coefficient bound, repeated-block/outer-boundary
equivalence, and the implication from full to reduced zero. There were no
identity failures.

There were $2{,}665$ reduced-core zeros modulo $D_0$, all heterogeneous, but
no full-$D$ zero. This is strong bounded evidence that scalar augmentation is
far weaker than the full sheet cofactor; it is not an unbounded exclusion and
does not choose the next proof route. Exact rows, commands, hashes, logs, and
raw records are in
[`sheet_core_panel_20260801_summary.md`](../../../../working_data/signed_descent_noncoprime/sheet_core_panel_20260801_summary.md)
and the workspace empirical-results file.

## Entry 6: High-Rank Transfer Completed

**Status: completed 2026-08-01 as SDN-R5a and SDN-R8.**

Two high-rank consequences were audited after the structural integration.

First, sorting the sheet heights cannot reduce total positive-gap support.
At each reduced phase, the sorted matching minimizes the convex excess
$\sum(g-1)_+$ among legal sheet matchings. Since total gap mass is fixed,
this maximizes support and gives the exact braid defect

```math
\sum_q\delta_q-\delta(L)
=
\kappa(L)-\sum_q\kappa_q
\ge0.
```

Thus some primitive layer has rank at least
$\lceil\delta(L)/d\rceil$, while every layer has the near-maximal floor
$\delta_q\ge z_0-\kappa(L)$. This is a geometric rank transfer only; it does
not make an individual layer obstruction zero.

Second, the proof of SDP-R8's $\delta\ge41$ positive descent floor was
re-audited for its gcd use. A least-period parity word has a primitive gap
word, while NDC-R10.8, CC-R11, and IA-R9.0 are all row-uniform. The numerical
argument therefore proves the same floor for noncoprime least-period positive
cycles. This is promoted as SDN-R8 with the complete Brox, Rhin,
Simons--de Weger, Hercher, and Bařina source chain in the folder-local
`sources.md`.

Together, SDN-R8 puts every positive gcd branch into the same absolute
high-rank regime, and SDN-R5a describes exactly how that rank can distribute
among primitive sorted layers. The unresolved step remains full-$D$ neutral
filter existence or an obstruction-preserving reduction.

## Entry 7: Final Scope And Terminology Audit

**Status: completed 2026-08-01; no mathematical claim changed.**

A final independent theory-only audit rechecked SDN-R5a's Monge uncrossing
and SDN-R8's imported arithmetic chain. Both were confirmed. Three scope and
terminology points were repaired in the promoted documents: SDN-R8 now
explicitly drops the workspace-wide $d>1$ assumption so its all-row title is
literal; the consequences qualify full sheet-character equivalences by the
proved $D>0$ RT scope; and sorted components are described as legal layers on
the coprime reduced row, avoiding any implication that their words are
least-period primitive.

The earlier phrase “primitive sorted layers” in Entry 6 is historical
shorthand for “layers on the primitive/coprime reduced clock”; it does not
assert word primitivity. No computation was run in this audit.

## Entry 8: Probe-Domain Wording Audit

**Status: completed 2026-08-01; raw data and counts unchanged.**

The probe generator was re-read against the empirical boundary. It fixes only
the global normalization $L_0=L_u=0$ and permits arbitrary heights at every
internal reduced-clock seam $L_{ju_0}$. The empirical-results file and durable
run summary now state this explicitly. Thus the panel exhausts the full
height-capped SDN-R1 legal domain on its six rows, not merely the stronger
endpoint-zero reduced-block subdomain. It remains bounded in row and height.

## Entry 9: Primary-Source Metadata Check

**Status: completed 2026-08-01; attribution spelling repaired.**

The folder-local source records were checked against the primary journal
pages/full texts for Brox and Hercher and the published records for the
Simons--de Weger and Bařina imports. The Hercher author's given name was
corrected from “Christoph” to “Christian.” The cited theorem chain, locators,
and numerical thresholds were otherwise unchanged.

## Entry 10: Full-Sheet Loss Ladder And Reduced-Ray Rigidity

**Status: completed 2026-08-02 as SDN-R3a--SDN-R3b and
SDN-R7a--SDN-R7b; general no-new-decoding remains open.**

The Packet 09 assessment return is preserved in the parent SDP workspace at
[`../signed-descent-polygon/snapshots/packet-09-assessment-theory-return-2026-08-02.txt`](../signed-descent-polygon/snapshots/packet-09-assessment-theory-return-2026-08-02.txt)
with SHA-256
`fe3f6b9617db35b78fefe094e321e4f5a0c915073fbce080f26ab0838131016d`.
The governing disposition is
[`../signed-descent-polygon/packet-09-assessment-proof-audit-2026-08-02.md`](../signed-descent-polygon/packet-09-assessment-proof-audit-2026-08-02.md).
The return did not open a new noncoprime workspace: it sharpened the existing
SDN-R3 full sheet character and SDN-R7 period reduction.

SDN-R3a evaluates the positive scalar mass of every sheet gap without
passing through the insufficient reduced core. It proves

```math
\chi_D(\mathcal G_F^{\mathrm{sh}})\equiv0\pmod D
\iff
D\mid W_{+}^{\mathrm{sh}}(F),
```

identifies the full sheet ideal mass with six times canonical rooted loss,
and transfers the $24D$ ladder and lower-rung comparability model to every
positive gcd branch. SDN-R3b isolates the pure seam: a full-neutral seam-only
subset has cardinality divisible by $D_{\mathrm{red}}$, so none exists when
$D_{\mathrm{red}}>d-1$. Mixed seam--interior cancellation is not classified.

SDN-R7a proves that the mechanical floor and quotient rungs are invariant
along a reduced ray. If the reduced target numerator decodes, fixed-numerator
injectivity forces its full cofactor lift to be the repeated reduced word.
Thus a least-period noncoprime candidate must be a genuinely new decoding;
the theorem does not exclude such a decoding. The basin-conditional reduced
front now propagates to every sheet number without the endpoint-zero
full-gluing hypothesis.

The received low-rung oscillation argument required one material scope
repair. IA-R3.21 applies only when every reduced block has zero endpoints.
SDN-R7b records the resulting exact separation inequality on that
concatenated-block domain and makes no assertion for general SDN-R1 profiles
with nonzero internal seam heights. No new computation was used for these
promotions; the separate low-area certificate is recorded outside this
ledger entry.

## Entry 11: Arbitrary-Seam Loss And Prefix-Carry Push

**Status: completed 2026-08-02 as the strengthened SDN-R3b and new
SDN-R3c/SDN-R7c--SDN-R7d; lower-rung production and final ground exclusion
remain open.**

Three independent read-only passes first audited the live noncoprime
workspace against the promoted SDP-R18g--SDP-R18i ladder. They agreed that
the formal sheet transport was already complete and that the exact remaining
boundary was no-new cofactor decoding plus arbitrary seam-height rigidity.
The passes did not run computation or edit files. Codex then reconstructed
and checked the deductions below against SDN-R1--SDN-R7b, IA-R3.29, and
RT-R6/RT-R9.

First, the old pure-seam cardinality gate was sharpened to unconditional
cofactor exclusion. A nonempty seam subset has weight

```math
\mathsf V
\sum_{\ell\in E}
\mathsf U^\ell\mathsf V^{d-1-\ell},
```

where the sum is a proper positive subsum of $D_{\mathrm{cof}}$. Since the
cofactor is coprime to $\mathsf V$, no such subset can be full-$D$ neutral.
SDN-R3c separately records the exact bottom-seam mass budget on every rung.

Second, the arbitrary seam heights admit an integral normalization that was
absent from SDN-R7b. Let $H_{\mathrm{sh}}$ be the maximum internal seam
height. Clearing every reduced sheet loss by $2^{H_{\mathrm{sh}}}$ produces
a nonnegative integral vector $\boldsymbol A^{[H_{\mathrm{sh}}]}$ with

```math
2^{H_{\mathrm{sh}}}
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L;n,u)
=
\sum_s
\mathsf U^s\mathsf V^{d-1-s}A_s^{[H_{\mathrm{sh}}]}.
```

The vector is constant exactly when fixed-numerator decoding makes every
sheet slice identical, hence when the word is a one-sheet proper power.
Otherwise cofactor divisibility invokes the existing integral RT-R9
potential and forces oscillation at least $\mathsf U+\mathsf V$.

The apparent $2^{H_{\mathrm{sh}}}$ loss is removed by local geometry at a
maximal seam. Heights one and two are controlled by the integral oscillation.
At height at least three, the maximal seam and its two predecessors have
mechanical weights

```math
\frac P3,
\qquad
\frac P4,
\qquad
\frac{3P}{16},
\qquad
P=\mathsf U^s\mathsf V^{d-s}>\mathsf V^d,
```

and forced heights at least $H,H-1,H-2$. The worst case is $H=3$, with
coefficient $55/96$. This proves the uniform, all-seam floor

```math
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L;n,u)
>
\frac{55}{96}3^u
```

for every nonrepeated cofactor-admissible legal profile. A least-period
full-zero profile therefore obeys

```math
(j+1)(2^{\varepsilon_{n,u}}-1)>\frac{55}{384}.
```

An additional exact height split on the two-sheet branch improves the loss
constant from $55/96$ to $3/4$, hence improves its rung constant to $3/16$
and its ground separation to $\log_2(19/16)$.

The ground rung now requires
$\varepsilon_{n,u}>\log_2(439/384)$; with the verified-basin cycle product
bound this pushes its odd-step count above $9.48\times10^{20}$. This closes
the former debt of obtaining a scope-safe arbitrary-seam oscillation theorem,
but it does not exclude every row or manufacture a lower neutral filter.

Finally, SDN-R7d records the elementary prefix-carry identity at every sheet
seam. A positive seam of height $h_s$ makes the difference between the actual
prefix numerator and the formal $s$-fold reduced target have exact dyadic
valuation $sn_0-h_s$. Thus seam height is precisely the number of binary
agreement bits lost before the formal reduced-block boundary. A zero seam
either returns the orbit with proper period or carries beyond that boundary.

The strongest surviving theorem target is now a seam-layer no-skip result:
successive legal reductions of maximum seam height must produce a cumulative
$24D$-neutral filter, expose a proper sheet stabilizer, or exceed the rung
budget before reaching the endpoint-zero domain. Pure-seam cancellation is
closed, so any obstruction to that descent is necessarily mixed
seam--interior cancellation.

## Entry 12: Arbitrary-Seam Exact Implementation Audit

**Status: completed 2026-08-02; bounded calibration only, and no theorem
depends on the panel.**

The streaming exact probe
[`tools/probe_sdn_seam_loss.py`](../../../../tools/probe_sdn_seam_loss.py)
was added with focused tests in
[`tests/test_probe_sdn_seam_loss.py`](../../../../tests/test_probe_sdn_seam_loss.py).
It independently reconstructs the global rooted loss and the cleared sheet
vector, then checks SDN-R7c's factorization, cofactor criterion,
constant-vector/repetition equivalence, oscillation floor, height-split loss
bounds, and the sharper two-sheet bound.

Detached session `sdn-seam-loss-20260802` ran
[`run_seam_loss_panel_20260802.zsh`](../../../../working_data/signed_descent_noncoprime/run_seam_loss_panel_20260802.zsh)
with executable command

```text
uv run python tools/probe_sdn_seam_loss.py --output-prefix working_data/signed_descent_noncoprime/seam_loss_panel_20260802 --checkpoint-every 1000 --heartbeat-seconds 3.0 --session-name sdn-seam-loss-20260802 --log-path working_data/signed_descent_noncoprime/seam_loss_panel_20260802.log --row 10,6,3 --row 15,9,3 --row 16,10,3 --row 18,10,3 --row 20,12,3 --row 24,15,2 --row 26,16,2
```

The status command was `screen -ls sdn-seam-loss-20260802`; the session
completed normally and left no live socket. The full log is
[`seam_loss_panel_20260802.log`](../../../../working_data/signed_descent_noncoprime/seam_loss_panel_20260802.log).

The panel exhausts $74{,}657$ legal bridges on the seven displayed
height-capped rows. It contains $67{,}480$ profiles with a nonzero internal
seam, $116$ cofactor-admissible profiles, and one cofactor-admissible
nonrepeated profile. All exact checks passed. The nonrepeated witness occurs
on $(n,u)=(18,10)$ with

```math
H_{mathrm{sh}}=3,
\qquad
\boldsymbol A=(1152,1907),
\qquad
\Delta=157{,}040,
\qquad
\operatorname{osc}(\boldsymbol A)=755=\mathsf U+\mathsf V.
```

Exact row counts, raw hits, worst-so-far checkpoints, empty failure stream,
metadata, reproducibility commands, and scope boundary are cross-linked in
[`seam_loss_panel_20260802_summary.md`](../../../../working_data/signed_descent_noncoprime/seam_loss_panel_20260802_summary.md).

## Entry 13: Ground Contact, Sheet Atoms, And No-Wrap Closure

**Status: completed 2026-08-02 as SDN-R7e--SDN-R7g. Every no-wrap rung
$j\ge2$ is closed; the full noncoprime branch remains open on the sharply
typed survivors below.**

The live coprime workspace advanced during this round through
SDP-R18j--SDP-R18l. Three independent read-only theory/audit passes checked
which parts survive the sheet lift. SDP-R18j's primitive residue applies
only on the coprime reduced row, SDP-R18k's first/last positive contact
argument transports directly through the full sheet weights, and the
closure-free bottom geometry of SDP-R18l transports. Its numerical support
floors do not: IA-R8.0c and IA-R3.36 still require a coprime admissible
scalar boundary. No theory pass ran computation or edited files.

SDN-R7e first fixes the exact arithmetic content. With
$G_0^{\mathrm{red}}=W_{\mathrm{ground}}(n_0,u_0)/24$, every decoded rung
has

```math
S_{+}^{\mathrm{sh}}(I_j)
=
D_{\mathrm{cof}}
\left(G_0^{\mathrm{red}}+jD_{\mathrm{red}}\right),
\qquad
\gcd(S_{+}^{\mathrm{sh}}(I_j),D)=D_{\mathrm{cof}}.
```

Candidate nonemptiness and IA-R7.1 also force the strict reduced-row window

```math
\frac{z_0}{u_0}
<
\log_2\!\left(\frac{10}{3}\right)-1
<
\frac34.
```

The first occupied phase of every rung is the unique Beatty phase prescribed
by $\nu_2(G_j^{\mathrm{red}})+3$. For the ground rung, a contact after the
first reduced sheet contradicts that pin. Contact exactly on the seam gives
four finite carry residues $q\in\{1,3,5,7\}$: $q=7$ is locally impossible,
$q=3$ and $q=5$ force forbidden increment patterns, and $q=1$ is either
endpoint-inconsistent at $d=2$ or a proper-period return at $d\ge3$. Thus a
least-period ground survivor is interior-first and satisfies

```math
p_0<u_0,
\qquad
\nu_2(G_0^{\mathrm{red}})\le n_0-5.
```

SDN-R7f turns higher-rung comparability into an exact sheet-zero-atom mass
problem. For a comparable drop $r=j-i$, with first and last differing
phases $p,q$,

```math
\nu_2(r)=e_p(L)-2,
\qquad
\nu_3(r)\ge u-q-1,
\qquad
2^{e_p(L)-2}3^{u-q-1}\mid r.
```

The positive first contact yields the quantitative skip barrier and makes
adjacent comparability require $D/3^u\ge1/27$. Every lower child also
inherits the parent's two-sided divisor

```math
2^{\nu_2(G_j^{\mathrm{red}})}3^{u-q_j-1}.
```

If $j$ is smaller than that product, the parent is carry-locked. If the drop
is adjacent, the parent begins at phase $2$ and ends at phase $u-1$.
IA-R7.1/CC-R11 further confine every comparable contact to logarithmic end
windows inside the polynomial rung window.

SDN-R7g uses the cofactor rather than the unavailable coprime support floor.
A one-bottom profile is a height-one singleton or adjacent domino, with
normalized mass a $2,3$ monomial or five times one. Since
$D_{\mathrm{cof}}\ge7$ is coprime to six and divides every decoded mass, both
are impossible. Hence every decoded sheet ideal has at least two bottom
gaps. At equality, exhaustive local algebra for the only connected increment
words $1,10,01,010$ gives stripped coefficients

```math
\{1,7,13,23,29,35,85,97\}.
```

The cofactor is either $59$ on the unique smallest case or at least $209$,
so connected two-bottom support is impossible. Every two-bottom survivor is
therefore exactly two disconnected height-one singleton/domino components,
with the full cofactor gate reduced to a two-token congruence.

Finally, under the exact no-wrap inequality, summing the bottom weights gives
$j<b/(b-1)$. Since $b\ge2$, every no-wrap rung $j\ge2$ is excluded. Rung
one remains under the exact reduced-residue and bottom-weight corridor of
SDN-R7g.6--SDN-R7g.7.

The remaining branch now consists of three typed objects:

1. an interior-first ground atom under the exact row window and first-phase
   pin;
2. a no-wrap rung-one atom, with a two-token form when it has two bottoms;
3. a wrapped higher atom, either carry-open for an order-preserving
   carry-completion theorem or carry-locked for direct exclusion.

The complete adversarial review is
[`signed-descent-noncoprime-seam-loss-proof-audit-2026-08-02.md`](./signed-descent-noncoprime-seam-loss-proof-audit-2026-08-02.md).

## Entry 14: Two-Bottom Ground Localization

**Status: completed 2026-08-02 as SDN-R7h--SDN-R7i.**

SDN-R7g reduced every two-bottom decoding to two disconnected height-one
singleton/domino components and one exact two-token congruence. The next
pass exhausted the possible sheet placements of those two components.

For $d=2$, SDN-R7h proves that a decoded two-bottom profile whose first
component begins in the first reduced sheet must have proper sheet period.
The proof treats the second component before the seam, on the seam-shifted
phase, and on either side of that phase. Size bounds make every unequal
reduced phase too small to vanish modulo
$D_{\mathrm{cof}}=\mathsf U+\mathsf V$; equal phases decode only when the
component types agree, which makes the profile a repeated reduced word.
Together with the ground first-sheet lock, this gives

```math
d=2,
\quad
\text{least-period ground decoding}
\quad\Longrightarrow\quad
b_{\min}^{\mathrm{sh}}(I_0)\ge3.
```

The same cofactor-size comparison works for every $d$. SDN-R7i proves that
if the first component begins at $p<u_0$, then the second begins strictly
inside the last sheet:

```math
q=(d-1)u_0+r,
\qquad
1\le r<u_0.
```

Every internal seam height is therefore zero. For a least-period ground
candidate with $d\ge3$, the reduced-block tuple is nonconstant because an
empty middle block lies between the nonempty first and last blocks. Thus the
endpoint-zero theorem SDN-R7b applies and sharpens the separation to
$\varepsilon_{n,u}>\log_2 3$.

Two independent theory audits checked SDN-R7h, and the final round audit
checked both SDN-R7i and complete claim coverage through SDN-R7i. One audit
found that the claim table did not explicitly list the already-proved
adjacent-drop endpoint corollary SDN-R7f.11a; the audit was amended with its
one-line carry-order derivation. No mathematical correction to the source
results was required.

This closes the two-bottom two-sheet ground branch. The remaining ground
debt is either at least three-bottom support or, for $d\ge3$, the sharply
localized first/last-sheet two-bottom configuration behind the
$\varepsilon_{n,u}>\log_2 3$ gate. The no-wrap rung-one and wrapped
carry-open/carry-locked debts remain as recorded in the local directions.
