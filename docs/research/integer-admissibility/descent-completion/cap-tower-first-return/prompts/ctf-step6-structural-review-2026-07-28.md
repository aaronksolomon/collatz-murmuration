# CTF Step 6 Structural Theory Review

Date: 2026-07-28

Status: prepared for direct user submission to GPT Pro; not executed by
Codex

This prompt is self-contained for the requested local review. Do not assume
repository access, prior chat, or knowledge of local shorthand.

## Review objective

The cap-tower first-return mechanics program has completed its frozen
three-row pilot through Section 13 Step 5. The flat candidate fails its
preregistered gates. CTF-R11 proves an exact rooted hierarchical decoder.
Its separately audited content-addressed implementation gives strict
charged/raw compression on the finite panel, but its frozen dictionary
transfers almost no exact target-specific node digest to the next row. This
codec test is stronger than equality of the five-field prefix-extrema
summary, as defined below.

Perform a focused structural review of these outcomes. Seek the strongest
correct explanation or next theorem target. Do not assume that a finite
grammar exists, and do not reinterpret exact recomputation as motif
evidence. The useful outcome may be:

1. a new lossless finite composition law;
2. a hierarchical or block law with a proved complexity and transfer
   mechanism;
3. a precise obstruction or explicit family suggesting intrinsic memory
   growth; or
4. a recommendation to stop this representation and test a different
   invariant.

Do not run a numerical search or generate data. You may propose a precise,
reproducible computation together with the exact claim it would falsify.

## 1. Fixed setting and notation

Fix a coprime positive-denominator row

```math
n=u+z,
\qquad
D=2^n-3^u>0,
\qquad
\gcd(u,z)=1.
```

The frozen pilot lies in the binary strip $0<z<u$. Its fixed
lower-mechanical clock is

```math
a_t^{\mathrm{ref}}
:=
\left\lfloor\frac{(t+1)z}{u}\right\rfloor
-
\left\lfloor\frac{tz}{u}\right\rfloor,
\qquad
t\in\mathbb Z/u\mathbb Z.
```

A normalized legal height profile
$L\in\mathbb Z_{\ge0}^u$ satisfies

```math
\min_tL_t=0,
\qquad
L_{t+1}\le L_t+a_t^{\mathrm{ref}}.
```

Put $H=\max_tL_t$ and define its fixed-clock gap word by

```math
\gamma_t
:=
a_t^{\mathrm{ref}}+L_t-L_{t+1}.
```

Then $\gamma_t\ge0$ and $\sum_t\gamma_t=z$. The normalized dyadic source is

```math
v_t(L):=2^{H-L_t}.
```

In Sections 1--7, set $a=a^{\mathrm{ref}}$ in
$\mathsf A_a^{\mathrm{br}}$, $A_I$, and $\Theta_I$. Section 8.3 separately
declares its parent and child increment words. The indexed bridge operator is

```math
(\mathsf A_a^{\mathrm{br}}x)_t
=
2^{a_t+1}x_{t+1}-3x_t.
```

The positive rational response is

```math
y=(\mathsf A_a^{\mathrm{br}})^{-1}v.
```

Response integrality is an additional hypothesis. It is absent throughout
the current three-row positive-return panel, so no integral pin or proper
CRT conclusion is available there.

For a cyclic vector, use

```math
(\mathcal R_sx)_t:=x_{t+s}.
```

## 2. Exact imports

The following statements are proved under the scopes shown.

### 2.1 Fixed-clock canonical rerooting

Define the centered walk

```math
C_k
:=
u\sum_{t=0}^{k-1}\gamma_t-kz,
\qquad
0\le k<u.
```

Coprimality makes the $C_k$ pairwise distinct. Let $s_*$ be the unique
maximizer. The canonical rooted gap and rooted profile are

```math
\gamma_t^{\mathrm{root}}
=
\gamma_{t+s_*},
```

```math
L_t^{\mathrm{root}}
=
\left\lfloor\frac{tz}{u}\right\rfloor
-
\sum_{r=0}^{t-1}\gamma_{r+s_*}.
```

The rooted gap plus the stored inverse phase

```math
p=-s_*\pmod u
```

reconstructs the normalized presentation exactly.

Crucially, physical fixed-clock rerooting is not ordinary coordinate
rotation. It includes the nonconstant clock coboundary

```math
\left\lfloor\frac{tz}{u}\right\rfloor
-
\sum_{r=0}^{t-1}a_{r+s_*}^{\mathrm{ref}}.
```

It can change height, dyadic source, cap tree, top-return partition, and all
derived scale fields.

### 2.2 Weighted common-refinement return calculus

On a fixed positive-$D$ indexed row, let

```math
M:=Dy.
```

For a nonempty cyclic interval $I=[s,t)$, define

```math
A_I
:=
\prod_{r=0}^{|I|-1}2^{a_{s+r}+1},
\qquad
B_I:=3^{|I|},
```

and

```math
\Theta_I(w)
:=
\sum_{r=0}^{|I|-1}
3^{|I|-1-r}
\left(
\prod_{j=0}^{r-1}2^{a_{s+j}+1}
\right)
w_{s+r}.
```

Then

```math
A_IM_t-B_IM_s=D\Theta_I(v).
```

For a target-minus-source difference $\Delta$,

```math
A_I\Delta M_t-B_I\Delta M_s
=
D\Delta\Theta_I(v).
```

If $I=J_1\cdots J_r$ is a cyclic subdivision, then

```math
\Theta_I(w)
=
\sum_k
\left(\prod_{j<k}A_{J_j}\right)
\left(\prod_{j>k}B_{J_j}\right)
\Theta_{J_k}(w).
```

Thus the sorted union of two positive-height top-entrance boundary sets
reconstructs both native return systems exactly. The weights are essential;
an unweighted refinement sum is false.

With top indicator $e$, the peeled source is

```math
q^{\mathrm{peel}}
:=
\frac{v-\mathsf A_a^{\mathrm{br}}e}{2}.
```

Dense-to-peeled exchange contains the necessary top correction

```math
2\Delta\Theta_I(q^{\mathrm{peel}})
=
\Delta\Theta_I(v)
-
\left(
A_I\Delta e_t-B_I\Delta e_s
\right).
```

The dense and peeled full-lap holonomies are exact over the rational branch.
Adjacent congruences require an integral response and do not by themselves
give the stronger cap pins or a proper block CRT window.

### 2.3 Exact rooted unit-cell prefix-extrema decoder

Let

```math
L'=L+\sigma\mathbf1_{\{j\}},
\qquad
\sigma\in\{-1,+1\},
```

and assume both $L$ and $L'$ are normalized legal fixed-clock profiles.
Suppose the source is stored as its canonical rooted gap
$\bar{\boldsymbol\gamma}$ and inverse phase $p_0$. Then

```math
\boldsymbol\gamma
=
\mathcal R_{p_0}\bar{\boldsymbol\gamma},
```

and the target normalized gap is the oriented two-leaf update

```math
\gamma'_t
=
\gamma_t
+
\sigma
\left(
\mathbf1_{\{t=j\}}
-
\mathbf1_{\{t=j-1\}}
\right).
```

Define

```math
C'_k
:=
u\sum_{t=0}^{k-1}\gamma'_t-kz.
```

Its prefixes are pairwise distinct, and

```math
s'
:=
\operatorname*{arg\,max}_{0\le k<u}C'_k
```

is the target root. The target rooted gap, inverse phase, rooted levels,
height, and full top mask are

```math
\bar{\boldsymbol\gamma}'
=
\mathcal R_{s'}\boldsymbol\gamma',
\qquad
p'=-s'\pmod u,
```

```math
L_t^{\prime,\mathrm{root}}
=
\left\lfloor\frac{tz}{u}\right\rfloor
-
\sum_{r=0}^{t-1}\bar\gamma'_r,
```

```math
H^{\prime,\mathrm{root}}
=
\max_tL_t^{\prime,\mathrm{root}},
\qquad
e_t^{\prime,\mathrm{root}}
=
\mathbf1_{\{
L_t^{\prime,\mathrm{root}}
=H^{\prime,\mathrm{root}}
\}}.
```

If $H^{\prime,\mathrm{root}}=0$, this is the all-one level-maximum mask as
geometry, but the top-entrance return partition and every return-derived
field are N/A.

For a finite integer word $w$, the summary

```math
\mathcal E(w)
:=
\left(
\ell,\
\operatorname{Tot},\
\operatorname{Lo},\
\operatorname{Hi},\
\operatorname{ArgHi}
\right)
```

has the exact associative concatenation law

```math
(\ell_1,T_1,m_1,M_1,r_1)
\otimes
(\ell_2,T_2,m_2,M_2,r_2)
```

```math
=
\left(
\ell_1+\ell_2,\
T_1+T_2,\
\min\{m_1,T_1+m_2\},\
\max\{M_1,T_1+M_2\},\
r
\right),
```

where

```math
r
=
\begin{cases}
r_1,&M_1\ge T_1+M_2,\\
\ell_1+r_2,&M_1<T_1+M_2.
\end{cases}
```

After $O(u)$ build/storage, the two persistent leaf updates and target-root
query take $O(\log u)$ time and $O(\log u)$ new nodes. Explicit rooted levels
and the full level-maximum mask still take $O(u)$ time. At height zero that
geometric mask is all ones, while the top-entrance return layer is N/A and
has no return mask. Each summary integer has $O(\log(uz+1))$ bits. The
displayed decoder has whole-row causal width $u$.
This is CTF-R11, a proved hierarchical recomputation interface. It is not a
flat motif, compression theorem, finite phase transducer, or cross-row
substitution law.

## 3. Frozen finite domain

The Step 5 domain is

```math
(n,u)\in\{(5,3),(7,4),(8,5)\}.
```

The completed first-return atlas contains:

| namespace | accepted | positive return | height-zero N/A | rejected controls |
|---|---:|---:|---:|---:|
| indexed cap deletion | 80 | 50 | 30 | 0 |
| normalized unit cell edit | 93 | 85 | 8 | 332 |
| rooted cell occurrence | 93 | 54 | 39 | 0 |

The 189 positive transitions have 306 common-refinement intervals. Among
them, 79 leave the return partition unchanged, 76 have mixed split/merge
anatomy, 18 concatenate source arcs, and 16 subdivide source arcs. The
common refinement has one interval on 76 transitions, two on 109, and three
on four. These four anatomy labels are descriptive, not reconstructive
motifs.

All 121 positive-height endpoint records have nonintegral responses. All
integral-only pin and adjacent-congruence fields are therefore out of scope.
For the nine height-zero endpoints, the all-one level-maximum mask is
geometric data only; return, peel, refinement, closure, and congruence fields
are N/A.

## 4. Frozen flat dictionary and result

The flat candidate library was declared before fitting.

### 4.1 Indexed cap rule

Let

```math
E_r(L):=\{t:L_t=r\},
\qquad
e:=\mathbf1_{E_H(L)}.
```

Deleting cap layer $h$ predicts

```math
e'
=
\begin{cases}
e,&h<H,\\
\mathbf1_{E_H(L)\cup E_{H-1}(L)},&h=H.
\end{cases}
```

### 4.2 Normalized cell rule

For an accepted normalized edit
$L'=L+\sigma\mathbf1_{\{j\}}$, branch selection and prediction use only
the source:

```math
e'_t
=
\begin{cases}
e_t+
\left(
\mathbf1_{\{L_j+\sigma=H\}}
-
\mathbf1_{\{L_j=H\}}
\right)\mathbf1_{\{t=j\}},
&H'=H,\\[1mm]
\mathbf1_{\{t=j\}},
&H'=H+1,\\[1mm]
\mathbf1_{E_{H-1}(L)}(t)+\mathbf1_{\{t=j\}},
&H'=H-1.
\end{cases}
```

A negative top edit lowers height exactly when the edited site is the unique
source top. The fixed-height branch changes only the edited bit.

### 4.3 Rooted flat family

The rooted flat dictionary was deliberately empty. Physical rooted tops
cannot be obtained by rotating the normalized top indicator because the new
global centered-walk root and mechanical-clock residue both enter. The exact
inverse-phase/edit/reroot/return recomputation is hierarchical and was not
allowed to masquerade as a flat motif.

### 4.4 Nested protocol

Row $(5,3)$ fit the predeclared library. Row $(7,4)$ was scored before the
only permitted augmentation: activation of a previously inactive
predeclared whole-family rule that reconstructed every canonical residual
in that family. No constants, target tables, or new rewrite forms could be
learned. The dictionary was rehashed before row $(8,5)$.

The dictionary did not change. Its two active motifs are the cap and
normalized whole-family rules.

### 4.5 Flat result

| scored row | family | transitions | residuals | charged / raw bytes | required width | family cell |
|---|---|---:|---:|---:|---:|---|
| $(7,4)$ | cap deletion | 16 | 0 | 1,957 / 13,298 | 4 | pass |
| $(7,4)$ | normalized cell edit | 26 | 0 | 2,765 / 22,012 | 4 | pass |
| $(7,4)$ | rooted occurrence | 15 | 15 | 12,670 / 12,670 | 4 | fail |
| $(8,5)$ | cap deletion | 32 | 0 | 3,141 / 27,565 | 5 | pass |
| $(8,5)$ | normalized cell edit | 55 | 0 | 4,992 / 48,253 | 5 | pass |
| $(8,5)$ | rooted occurrence | 39 | 39 | 33,972 / 33,972 | 5 | fail |

Across all rows, the indexed cap rule reconstructs $50/50$ positive cap
transitions and the normalized rule reconstructs $85/85$ positive normalized
transitions. All 54 rooted positive-return occurrences remain flat
residuals. There are zero false reconstructions.

Every active motif's required end-to-end causal width equals $u$. Therefore
no active motif is subglobal. The frozen flat candidate fails both because
the rooted cells fail and because the global subglobal-width gate fails.

This is evidence only against this frozen library on this retrospective
panel. It is not a theorem that every flat grammar fails.

## 5. Rooted hierarchical replay and result

The measured codec is more specific than the abstract monoid
$\mathcal E$. For a source rooted gap
$\bar{\boldsymbol\gamma}$, its leaf word is

```math
x_t:=u\bar\gamma_t-z.
```

A length-$\ell>1$ block is split recursively after its first
$\lfloor\ell/2\rfloor$ leaves, producing an immutable binary tree. A leaf
payload contains its exact integer value and $\mathcal E$ summary. A branch
payload contains the exact left-child digest, right-child digest, and
$\mathcal E$ summary. Each node digest is the SHA-256 of its
length-framed, canonical sorted-JSON payload and therefore commits
recursively to exact leaf values, descendant shape, and child order. The
persistent target tree changes leaves $j+p_0$ and $j-1+p_0$ modulo $u$ by
$+u\sigma$ and $-u\sigma$.

For one edited occurrence, a target node is called **target-specific** when
its exact digest is absent from that occurrence's source tree. A frozen
dictionary covers a later target reference only by exact digest identity.
It does not treat two nodes as equal merely because they have the same
$\mathcal E$ summary, block length, mechanical phase, or abstract block
type. Consequently, a digest miss can reflect changed centered leaf values,
midpoint tree shape, child identity, or phase as well as genuinely new
summary behavior. The transfer score tests this exact codec; it is not by
itself a count of mathematical summary types.

The raw baseline is the exact framed target payload consisting of normalized
levels, rooted levels, root shift, inverse phase, and complete typed return
history. The charged baseline consists of the frozen dictionary once per
displayed stage—one codec header plus the unique calibration node
records—one operation record $(p_0,j,\sigma)$ per occurrence, one target
root-digest reference per occurrence, first-emission target-specific node
frames absent from the frozen dictionary, and an exact raw truth fallback
only on mismatch. Source and row context are excluded from both baselines.
The displayed stage ratios charge the 10,832-byte frozen dictionary,
including its 1,915-byte header, once in each displayed independent stage
score. The single full 43,980-byte compressed stream contains one header and
is smaller than the 114,151-byte raw stream.

Rows $(5,3)$ and $(7,4)$ calibrated a content-addressed dictionary of
target-specific CTF-R11 block nodes. Membership was source-only and frozen
before row $(8,5)$. Source-shared nodes and within-tree repetition were
excluded from the cross-occurrence reuse count.

All $93=6+29+58$ rooted occurrences were reconstructed exactly, including
all 54 positive-return occurrences. There were zero false reconstructions,
failures, pending truth records, or actual raw fallbacks.

| stage | transitions | positive return | exact | charged / raw bytes | ratio |
|---|---:|---:|---:|---:|---:|
| calibration $(5,3)+(7,4)$ | 35 | 15 | 35 | 18,168 / 37,847 | 0.480038 |
| frozen replay $(8,5)$ | 58 | 39 | 58 | 36,644 / 76,304 | 0.480237 |

The calibration dictionary contains 31 nodes and 10,832 bytes.

Target-specific nontrivial branch reuse is:

| stage | unique branch nodes | reused nodes | distinct-occurrence uses | reuse excess | reused bytes |
|---|---:|---:|---:|---:|---:|
| calibration $(5,3)+(7,4)$ | 27 | 18 | 81 | 54 | 16,524 |
| frozen replay $(8,5)$ | 44 | 26 | 171 | 127 | 38,853 |

Thus exact-digest same-stage branch reuse is genuine under the declared
codec definition.

The exact-codec cross-row transfer result is negative. Row $(8,5)$ has 47
unique target-specific digests. Only one target reference is covered by the
frozen calibration dictionary. Forty-six new digest payloads require 13,649
first-emission bytes. All 58 row-$(8,5)$ transitions require at least one
residual-node reference, for 190 residual-node references total.

The row-$(8,5)$ residual-transition fraction is therefore $1$, even though
all transitions reconstruct exactly and the charged encoding is smaller
than raw. Exactness comes from generic unit edit plus fixed-clock rerooting,
CTF-R11, and CTF-R10, not from a learned bounded motif vocabulary. This
failure does not show that the abstract $\mathcal E$ summaries themselves
fail to admit a coarser quotient or row-substitution law.

The authoritative run has independently reconciled hashes, framed streams,
dictionary membership, SQLite state, every comparison, byte arithmetic, and
reuse counts. The finite result is not in dispute.

## 6. Adjacent evidence relevant to expansion

### 6.1 Scale-orbit resource result

The three-row M1--M2 pilot exactly processed all 11 legal profiles plus the
frozen U0--U4 controls. Construction tags overlap, and deduplication by
indexed row and exact source gives 1,402 distinct sources. On legal profiles,
324 logical modular/carry visits reduced to 193 distinct states, a reuse
fraction of $0.404321$. The maximum legal transient was 10 and maximum
vector period was 23.

However, an algebraic preflight over all 1,552,622 profiles found 1,545,942
class-shadow periods above the literal materialization cap 100,000. The
maximum was 12,363,284 and their period sum was 14,916,382,980,943. The
calibrated literal full-atlas projection was about 9.82 GB, above the frozen
5 GiB gate. A literal full-panel M1--M2 expansion is not authorized.

Rows $(12,7)$ and $(13,8)$ are the declared next M1 prefix only if a review
identifies an algebraic, nonliteral representation and an explicit question
that needs those rows.

### 6.2 Same-class exchange result

The complete M3 census contains 11,667 positive same-class pairs, or 7,193
unique exchanges up to simultaneous sign. There are 399 support-inclusion
minimal exchanges, 13 row-minimum-support exchanges, and 6,339 conformally
indecomposable exchanges relative to the realized response set. None is
conformally indecomposable in the ambient lattice $\mathbb Z^u$.

Detailed structural keys are nearly one per pair: 11,658 signatures across
the positive pairs and two additional control signatures, for 11,660 total.
These keys retain locations and histories and were never treated as a motif
dictionary. The result favors legal charged-path structure over declaring
sparse same-class pairs to be elementary generators.

## 7. Known false or forbidden shortcuts

Any proposed route must respect all of the following.

1. Physical fixed-clock rerooting is not coordinate rotation; the
   nonconstant clock coboundary must be recomputed.
2. Target source parity leaks the top indicator through
   $e'=[v']_2$. Target source, response, top, boundaries, identifiers, and
   return fields are forbidden before the source-only structural barrier.
3. Return common refinement is weighted. An unweighted split/merge algebra
   is false.
4. The four observed M4d partition-anatomy labels are descriptions, not
   reconstructive motifs.
5. A short common refinement does not imply a bounded return grammar.
6. Exact CTF-R11 recomputation is not empirical grammar evidence.
7. Content-addressed reuse within a fixed row is not cross-row transfer.
8. Failure of exact node-digest identity is stronger than failure of
   $\mathcal E$-summary equality. It can be caused by leaf scaling, midpoint
   tree shape, phase, child order, or descendant identity and is not itself
   a theorem that the abstract summary vocabulary grows.
9. Constant-dimensional $\mathcal E$ is not a finite-state alphabet; its
   integer fields grow in bit length.
10. A charged subgroup generated by legal edges does not imply that a
   missing residue lifts to a legal path.
11. An ambient conformal vector decomposition need not be a legal edit path.
12. The displayed decoder's causal width $u$ is not a universal lower bound
    against every conceivable representation.
13. Cross-row dictionary failure on three rows is not an unbounded-memory
    theorem.
14. No integral pin or proper CRT conclusion may be imported into this
    rational-only positive-return panel.
15. No full-panel expansion may retrofit one new label per residual.
16. Reverse zero-basin analysis is later in the work order and should not be
    started merely because this dictionary failed.

## 8. Prospective tests available only after review

Section 13 permits the review to recommend, reject, or condition the
following next tests.

### 8.1 Staged M1--M4 extension

Extend exact orbit and geometry annotations only through a declared next row
prefix, with algebraic long-cycle representation and frozen resource gates.
The next M1 rows are $(12,7)$ and $(13,8)$, but no run is authorized without
a specific structural question and a nonliteral output design.

### 8.2 M6 held-out validation

M6 begins only after a candidate grammar exists. New rows must be chosen
prospectively and the dictionary frozen first. Universal promotion requires
exact reconstruction or a theorem explaining every residual family.
Retrofitting a residual label is forbidden.

At present there is no accepted grammar, so explain whether M6 should remain
blocked or whether a rigorously reformulated candidate is now available.

### 8.3 M7 mechanical-row genealogy

For a declared continued-fraction or Christoffel parent triple, M7 seeks a
frozen row substitution and phase

```math
\mathcal R_s a^{\mathrm{child}}
=
\operatorname{Sub}_{\mathrm{row}}
\left(
a^{\mathrm{left}},
a^{\mathrm{right}}
\right).
```

A profile-level lift must reconstruct the child source and annotations. Debt
tiles, causal cones, cap trees, and return alphabets may be transported only
under a proved map. Residues in different cokernels may not be identified.

The current rooted block failure may or may not make this genealogy the
right next object. Assess it rather than assuming it.

## 9. Requested theory return

Return a compact but proof-oriented report with the following content.

1. **Structural diagnosis.** Explain what the simultaneous facts
   “same-stage block reuse is strong” and “frozen next-row coverage is almost
   zero” actually imply under the exact recursive-digest codec. Distinguish
   exact descendant identity from equality of $\mathcal E$ summaries, and
   distinguish block length, centered-leaf scaling, midpoint tree shape,
   mechanical-clock phase, root phase, target-specific content, and return
   payload as possible sources of growth.
2. **Strongest new deductions.** State any theorem, conditional theorem,
   invariant, normal form, lower-bound family, or impossibility reduction
   you can derive from the exact imports. Give hypotheses and proof steps,
   and label each claim proved, conditional, conjectural, or heuristic.
3. **Residual-family representation.** First separate codec-induced novelty
   from invariant novelty. Only then determine whether the 46 new
   row-$(8,5)$ target-specific digest payloads suggest a natural quotient or
   renormalized interface that is not merely keyed by exact target content.
   Assess, separately, quotienting by $\mathcal E$ summary, affine leaf
   normalization, mechanical phase, block length, or a proved row
   substitution. If none gives a lossless interface, say so and formulate
   the obstruction precisely.
4. **Causality and phase.** Assess whether a bounded mechanical-phase
   transducer, substitution-compatible summary, generating function, or
   another interface could remove the row-specific dictionary growth. These
   are possibilities, not favored answers. Do not claim one without an
   exact reconstruction interface.
5. **Falsification targets.** For each serious candidate, give the smallest
   exact prospective computation or symbolic check that could falsify it,
   including domain, frozen parameters, expected witness, and boundary.
   Propose rather than run computations.
6. **Section 13 Step 7 recommendation.** Rank the next actions among:
   keeping M6 blocked, a theory-first M7 genealogy derivation, a narrowly
   staged M1--M4 extension, or stopping this representation. State what must
   be proved or preregistered before each recommended run.
7. **Nonconclusions.** Explicitly list what the present results do not
   establish, especially regarding finite grammar, unbounded memory,
   prospective rows, integrality, pins/CRT, zero-fiber anatomy, and global
   Collatz closure.

Do not update or reconcile any broader research direction in the response.
The immediate goal is a focused structural review that can inform a later
user-controlled Step 7 decision.

## 10. Provenance references

The mathematical content above is complete. These paths identify the local
source artifacts but are not assumed accessible:

- formal proposal:
  `docs/research/integer-admissibility/cap-tower-first-return/ctf-geometry-mechanics-proposal-2026-07-28.md`;
- active ledger:
  `docs/research/integer-admissibility/cap-tower-first-return/cap-tower-first-return-work-02.md`;
- proved results:
  `docs/research/integer-admissibility/cap-tower-first-return/cap-tower-first-return-results.md`;
- empirical results:
  `docs/research/integer-admissibility/cap-tower-first-return/cap-tower-first-return-emp-results.md`;
- CTF-R11 proof audit:
  `docs/research/integer-admissibility/cap-tower-first-return/ctf-rooted-edit-block-proof-audit.md`;
- flat replay summary:
  `working_data/cap_tower_first_return/ctf_step5_return_patch_round_20260728.md`;
- rooted replay summary:
  `working_data/cap_tower_first_return/ctf_step5_rooted_edit_blocks_round_20260728.md`.
