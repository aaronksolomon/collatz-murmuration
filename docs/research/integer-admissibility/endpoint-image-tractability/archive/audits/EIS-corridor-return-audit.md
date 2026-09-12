# EIS Rooted-Circuit / Pascal-Corridor Return Audit

Date: 2026-08-21

Status: completed claim-level audit; rooted cyclic and ambient-rectangle
theorems promoted as `EIS-R24`--`EIS-R25`; legal-corridor architecture not
promoted; prior `RWZ-R29e` promotion withdrawn

## Intake And Placement

The byte-exact return is preserved as
[`EIS-corridor-return-20260821.txt`](./snapshots/EIS-corridor-return-20260821.txt),
SHA-256
`30657d7cf47b3564a5dcf0b864df4bd904ddd34a02539e78c68196dcfa155c5d`.
Its rooted-code and ambient Pascal content extends this workspace. No new
workspace is warranted. Its correction of `RWZ-R29e` is recorded in the RWZ
results, proof, index, and ledger. Strategy proposals remain in the active
work ledger pending the separately requested reconciliation pass.

## Claim Disposition

| Received claim | Audit disposition | Repository location |
|---|---|---|
| Direct rooted cyclic critical autocorrelation and orbit count | Verified, with canonical rotation notation | `EIS-R24a` |
| Zero-fiber detection under the `EIS-R22b` type bound | Verified; exact reformulation, not estimate | `EIS-R24a` |
| Intrinsic cyclic-arc synchronization formalism | Verified after replacing the undefined decoder name by the established critical split and matching equations | `EIS-R24b` |
| $d_2(D)\le n/3-2$ gives a closest pair with $d+k<n$ | Verified | `EIS-R24b` |
| Two-sided congruences and exact absolute state pinning | Exact duplicate of `EIS-R23b` and `EIS-R23d` | no new result |
| Rooted inversion-rectangle numerator and polynomial identities | Verified | `EIS-R25a` |
| Pair rectangle wrap and primitive three-state evaluation alias | Verified in the ambient Pascal rectangle | `EIS-R25b` |
| Claimed legal Pascal image/corridor | Not compatible with the canonical Frobenius coordinate and weight | rejected; issue below |
| Pair corridor criterion | Algebraically valid only for the return's misidentified reflected cell region; not a criterion for canonical $P_{u,z}$ | not promoted |
| Conditional triple map and trichotomy | Depends on the invalid legal-image identification; its stated canonical selector also need not attain a minimum | not promoted |
| Anchored-polynomial difference identity | Existing algebra, with endpoint equality understood in $\mathbb Z/D\mathbb Z$ | work ledger only |
| Canonical-root collapse | Verified consequence of `EIS-R1`; does not itself construct a marked-root legal object | `EIS-R25` scope and ledger |
| Full-rotation kernel rank | Correct for the displayed integer matrix, but no canonical legal Frobenius conclusion follows from the misidentified corridor | not promoted |
| Fixed-order impossibility and first forced order $q_{\mathrm{Pas}}$ | Overstated: row count guarantees a kernel at that order but does not prove absence of structurally forced relations at smaller fixed order | not promoted |

## Principal Coordinate Failure

The return uses $au-bz>0$ as its legal-cell region while retaining

```math
\operatorname{Pas}_u(\mathbf e_{a,b})
=X^{u+a-b}(X+1)^b
```

and the corresponding positive-mass weight. The canonical source
`SDP-R18e.1`, imported by `EIS-R6` and `EIS-R18`, instead uses the
reverse-product Frobenius coordinate

```math
\Phi(a,b)=uz-au-bz.
```

The two cell descriptions are related by the reflection
$\widehat a=z-a$, but the Pascal image is not invariant:

```math
X^{u+\widehat a-b}(X+1)^b
=X^{n-a-b}(X+1)^b
\ne X^{u+a-b}(X+1)^b
```

in general. Thus the return's theorem about the image of the reflected
region is not a theorem about the canonical legal $S_+$ cells. Its
$\operatorname{CorrRect}_{u,z}$ does not currently land in
$\mathbb Z[P_{u,z}]$ with the required mass.

This same mismatch was present in Packet 13/13.1 and in the former proof of
`RWZ-R29e`. With the correct coordinate and $b_1=u-t_1$,

```math
\Phi(a_1,u-t_1)>0
\iff
a_1<\frac{t_1z}{u},
```

not $a_1>z-t_1z/u$. Hence the proved entrance bounds do not yield the
claimed contradiction. `RWZ-R29a`--`RWZ-R29d` survive; the all-rank
displayed-row exclusion, determinant-thin necessity, and antichain corollary
are withdrawn. Packet 13.1 is marked withdrawn rather than silently reused.

## Additional Scope Repairs

1. The return's factor $4$ is arithmetically correct **if** a legal
   configuration with Pascal image $4Q$ exists: the rooted rectangle gives
   $Q(2)=6(x_v-x_w)D$, while `EIS-R18.4` divides evaluation by $24$. The
   missing step is legal-coordinate representability, not normalization.
2. The three-branch kernel split is exhaustive for the stated lattice
   homomorphism, but $K=0$ excludes only a nonzero integral linear
   combination of the three supplied rectangle diagrams satisfying those
   jets. It does not exclude every conceivable nonlinear rooted-to-cell map.
3. The proposed lexicographic selector begins with $m_c>0$ and then $m_c$.
   With ordinary Boolean ordering it prefers nonpositive values, and on a
   higher-rank lattice the signed values of $m_c$ need not have a least
   element. Existence does not supply the asserted canonical representative.
4. The endpoint difference
   $E_D(J)-E_D(I)=\kappa_DS_+(\mathbf1_J-\mathbf1_I)$ is an identity in
   $\mathbb Z/D\mathbb Z$, not an integer equality.
5. A corridor basis with linearly many available cells does not make every
   individual corridor vector row-scale. Support or coefficient lower bounds
   would be separate obligations.
6. Dimension counting shows that more than $d+1$ columns force a kernel; it
   does not prove that every smaller fixed replica order lacks a kernel or a
   structurally forced legal relation.

## Symbol Reconciliation

| Received notation | Canonical notation or disposition |
|---|---|
| $R^jw$ | $w^{(j)}$ for cyclic rotation, matching `EIS-R1` |
| $\vartheta(w)$ | $\operatorname{ctype}_D(w)$ |
| $\operatorname{RotCritCol}^{\ne}_3(0;D)$ | retained and added to the canonical glossary |
| $\mathscr I(w)$ | $\operatorname{RectInv}(w)$; avoids confusion with the legal ideal $I(w)$ |
| $\mathscr R_{u,z}$ | $\mathscr R_{u,z}^{\square}$; explicitly the full rooted rectangle |
| $\widetilde\Xi^\square$ | theorem-local $\xi^\square$; no $\Xi$ notation before a legal map exists |
| $\Theta_D$ | $\operatorname{CritDepth}(D)$; already reconciled in `EIS-R22` |
| $\operatorname{Dec}_{\vartheta}$ | not retained; the established prefix/suffix matching equation is used directly |
| $\operatorname{CorrRect}_{u,z}$, $K_{\mathrm{Pas}}$, $\Xi_c$ | not admitted as canonical legal objects because their cell image is unverified |

## Exact Boundary After Intake

The repository now has a direct rooted same-necklace triple detector, a
wrap-safe cyclic cut formalism, and a canonical ambient inversion-rectangle
circuit. The circuit gives exact pair determinant wraps and a primitive
three-state evaluation alias at $X=2$. It does not yet give a signed
configuration on the canonical Frobenius gap poset. A coordinate-correct
legal Pascal image and any subsequent ideal/filter realization remain open.
