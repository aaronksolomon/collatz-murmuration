# Independent review: mechanical-reference seam law

Reviewer: `/root/attachment_review`, nonauthor internal semantic reviewer for
QUARTZ3. Date: 2026-11-13 (America/Los_Angeles).
Status: **ACCEPT** the principal mechanical-family theorem, finite inequality
and asymptotic constants at the exact scope below. The optional generic-family
formulation retains the least-period qualification stated in §7 of this review.
This is semantic review, not canonical adoption or an external novelty
certificate. No research computation, formal checking or publication was run.

## 1. Reviewed bytes and sources

The author draft read in full is `drafts/mechanical-seam-law.md`, SHA256
`01d15c83ed84f10dffc337e6f6fb4c771fd8e92c2fc4e8c387ca1e047e696638`.
This receipt covers MS.1–MS.22, the proofs and the comparison qualifications
in those bytes. Later author changes require a separately recorded delta.

The relevant source sections were read directly. The remote source pins below
are the pins retained in the intake/fetch records. The additional SHA256 values
identify the actual materialized local files reviewed; no claim of raw-byte
identity between those local text files and the remote Git blobs is made.

| Source and sections | Retained remote blob | Reviewed local SHA256 |
|---|---|---|
| `SR02-return-precision-results.md`, Imported logarithmic separation / SRRP.LG | `f36eecf763d32991081097ee330fc9e7aaafc5e5` | `5d6130ea0e27039f2f014aa25060acb701bb31d5969371fd044eba755f142c81` |
| `root-word-zero-exclusion-results.md`, RWZ-R31a/b/e and RWZ-R32 | `697a98dcd882bb78991d0fd5e1029f5b414854f8` | `d758980fa6296c1b21ab0fb87887a481c07809b0a9f83dd51ec09c6b1bf5a352` |
| `CBR-zero-results.md`, CBR-R29/R33 | `c8b439268b28532b0843a965a56ac94837ab9100` | `1430588e830b2dddb9ada242a9724e24f3be38236531c8ff26b8fef67804d083` |

All three files are under the local
`source/docs/research/integer-admissibility/direct-exclusion/` tree, in the
`actual-orbit-packing/results/`, `root-word-zero-exclusion/results/`, and
`central-bridge/results/` directories respectively. The SR03 operating contract
and scope/direction were also inspected. This reviewer does not hold a separate
round identity and makes no board, peer-file or canonical-result changes.

## 2. Exact domain and reference estimates

Let

```math
0<u<n,\qquad \gcd(n,u)=1,\qquad
0<\delta:=n-u\lambda<1,\qquad \lambda=\log_2 3,
```

and put

```math
\Lambda=2^n/3^u=2^\delta\in(1,2),\qquad
L=\ln\Lambda=n\ln2-u\ln3>0.
```

The reference cyclic word has one-positions
`floor(nt/u)`, for `0 <= t < u`. Its bit formula is

```math
V_j=\left\lceil\frac{(j+1)u}{n}\right\rceil
    -\left\lceil\frac{ju}{n}\right\rceil.
```

For every proper cyclic factor of length `k` and odd count `a`, subtracting
the two ceiling errors gives

```math
\left|a-\frac{ku}{n}\right|<1,
\qquad
\alpha=\frac{3^a}{2^k}
=3^{a-ku/n}\Lambda^{-k/n},
\qquad
\frac1{3\Lambda}<\alpha<3.
```

The empty factor has multiplier one and also satisfies the displayed strict
bounds. The reference has at least one odd branch, so each full rotation has
positive affine translation and slope `Lambda^{-1}<1`; hence it has a unique
positive rational fixed point. These fixed points form the reference profile.

If its peak and minimum differ, follow the proper reference arc from a peak
to a minimum. Its translation is nonnegative, so

```math
m=\alpha H+\gamma>H/(3\Lambda),\qquad H/m<3\Lambda<6.
```

If they coincide, `H/m=1`, which also satisfies the claimed bound. This
does not presume that a selected symbolic root is the numerical minimum.

Each odd step contributes `1/2` times its following suffix multiplier to the
full affine translation. Thus the offset of any rotation satisfies

```math
\frac{u}{6\Lambda}<\beta<\frac{3u}{2},
\qquad
\frac{u}{6(\Lambda-1)}<X_j
<\frac{3u\Lambda}{2(\Lambda-1)}.
```

**Disposition: ACCEPT MS.3–MS.9.** The exact complexity
`p_V(k)=k+1` for `1 <= k < n` is precisely RWZ-R31a's coprime-row theorem.
That theorem's proof counts `k` distinct intercept thresholds and `k+1`
nonempty cells. It is not a hypothesis borrowed from the separate conditional
family transfer RWZ-R31e.

## 3. The imported logarithmic license

The adopted SRRP.LG states that for each fixed `sigma>0`, with
`nu=4.1163051+sigma`, one constant `c_W in (0,1]` satisfies

```math
|n\ln2-u\ln3|\ge c_{\mathrm W}(n+1)^{-\nu}
\quad(n\ge1,\ 0\le u\le n).
```

It is the global constant-adjusted absolute statement: the eventual bound is
extended to the finitely many smaller nonzero forms by a positive minimum.
The note neither replaces that constant by one nor supplies a numerical onset.
On the present positive-strip domain, `L>0`, and

```math
\Lambda-1\ge L\ge c_{\mathrm W}(n+1)^{-\nu},
\qquad
H<\frac{3u}{c_{\mathrm W}}(n+1)^\nu.
```

**Disposition: ACCEPT MS.10–MS.11.** SRRP.LG is a row-arithmetic assertion
and therefore applies to this rational reference without an actual native
trajectory premise. The native-path assumptions of neighboring SRRP results
are not silently transferred or weakened. This review relies on the adopted
license and does not independently certify its external analytic source.

## 4. Complementary arcs and the stronger repaired height

Keep distinct labels on the original bits. Let the new word `W` be any
permutation of reference-contiguous pieces, with each piece's internal order
unchanged, and let `s` count original directed labeled adjacencies absent
from the final cyclic word. Define

```math
d_s=\lfloor s/2\rfloor+1.
```

Take any nonempty proper new cyclic arc. If `r` broken joins lie internally
in this arc, it splits into `r+1` nonempty contiguous reference factors.
Each factor's discrepancy from density `u/n` has absolute value below one,
so the arc discrepancy has absolute value below `r+1`.

Write `b` for the number of broken joins among the arc's two boundary edges.
The complementary arc has exactly `s-r-b` internal broken joins, with
`b in {0,1,2}`. Its discrepancy is the negative of the original arc's
discrepancy, since the whole word has length `n` and weight `u`. Consequently

```math
\left|a-\frac{ku}{n}\right|
<\min\{r+1,s-r-b+1\}
\le\min\{r+1,s-r+1\}
\le d_s.
```

This checks the two possible boundary joins explicitly. It also covers an
arc wholly inside one preserved run, arcs whose complement contains no
broken join, the empty suffix in the affine expansion, and `s=0` rotations.
Every nonempty fragment used in the discrepancy sum has length below `n`.
No count is taken modulo indistinguishable unlabelled bit values.

Since `Lambda^{-k/n}<=1`, every proper suffix multiplier is strictly below
`3^{d_s}`. Therefore every cyclic phase of the new positive rational profile
satisfies

```math
Y<\frac{u\,3^{d_s}}{2(1-\Lambda^{-1})}
=\frac{u\Lambda\,3^{d_s}}{2(\Lambda-1)}
<\frac{u\,3^{d_s}}{L}
\le\frac{u}{c_{\mathrm W}}(n+1)^\nu3^{d_s}.
```

The middle strict inequality follows directly from `Lambda<2` and
`Lambda-1>=L`; no unproved approximation at small detuning is needed.

**Disposition: ACCEPT MS.12–MS.13.** This proof is independent of the convex
profile-transport law. The resulting mechanical-family bound is stronger
than inserting `H/m<6` into the coarse transport envelope. Accordingly the
six-based asymptotic specialization is absorbed, as the author states.

## 5. Native factor injectivity and the finite inequality

Let

```math
A'_{n,u}=\frac{u}{c_{\mathrm W}}(n+1)^\nu>1,\qquad
k_s=\left\lceil\log_2 A'_{n,u}+d_s\lambda\right\rceil.
```

Then all states of the repaired rational profile are strictly below
`2^{k_s}`, and `k_s>=1`. If one root is an ordinary integer fixed point,
every prescribed branch is native: a first wrong parity branch creates a
dyadic denominator that subsequent multiplication by three, addition of an
integer and division by two cannot cancel. The actual least period is `n`,
because any repetition count would divide both `n` and `u`, which are coprime.
Hence the `n` source states are distinct.

Equal length-`k_s` native bit factors force equal source residues modulo
`2^{k_s}`. Two positive integer sources strictly below that modulus and in
the same residue class are equal. Thus, whenever `k_s<n`, an integer fixed
point requires `p_W(k_s)=n`.

Only factors crossing one of the `s` new joins can be absent from the
reference language. Each join contaminates at most `k_s-1` starting
positions, and overlaps only improve the upper bound. Combining this with
RWZ-R31a gives

```math
n=p_W(k_s)
\le p_V(k_s)+s(k_s-1)
=(s+1)k_s+1-s.
```

**Disposition: ACCEPT MS.14–MS.15.** Height and factor restrictions belong
to the same repaired word. Distinctness is derived from native closure and
coprime counts, rather than presumed for arbitrary rational profiles.

## 6. Asymptotic constant, exchange histories and finite exceptions

Put

```math
c_3=\frac\lambda2,\qquad
B_3(n)=(\nu+1)\log_2(n+1)+\log_2(1/c_{\mathrm W})+\lambda.
```

The ceiling and `u<=n` give

```math
k_s\le c_3s+B_3(n)+1.
```

If `k_s>=n`, then
`s >= (n-B_3(n)-1)/c_3`, an eventual linear bound. The factor estimate is
not used beyond its permitted range. If `k_s<n`, substitution into the finite
inequality gives exactly

```math
n\le c_3s^2+(B_3(n)+c_3)s+B_3(n)+2.
```

Here `B_3(n)=O(log n)` with constants fixed across the family. The positive
quadratic root therefore gives

```math
s\ge\sqrt{\frac{2n}{\log_2 3}}
-O_{\sigma,c_{\mathrm W}}(\log n).
```

The `k_s>=n` branch satisfies the same eventual lower bound. Equivalently,
along any sequence of integer repairs in the stated domain with `n` tending
to infinity,

```math
\liminf\frac{s}{\sqrt n}\ge\sqrt{\frac2{\log_2 3}}.
```

One rigorous subsequence reading is to take any bounded subsequence realizing
a finite lower limit of `s/sqrt(n)`. Then `k_s<n` eventually, and division of
the quadratic inequality by `n` leaves only `c_3 s^2/n`. A sequence tending
to infinity already satisfies the claimed lower limit. Mere unboundedness of
an arbitrary subsequence should not by itself be substituted for tending to
infinity; this wording point does not affect the quadratic proof above.

Each interval exchange `PXQZR -> PZQXR` destroys at most four currently
preserved original adjacencies, so every supplied history of `t` such exchanges
satisfies `s<=4t`. Thus

```math
t\ge\frac14\sqrt{\frac{2n}{\log_2 3}}
-O_{\sigma,c_{\mathrm W}}(\log n).
```

Minimization over descriptions or histories preserves necessary bounds that
hold for every such description/history. Singleton pieces show that a labeled
piece description exists for every word of the same length and weight.

**Disposition: ACCEPT MS.16–MS.21.** No integer-cycle existence claim, sharp
constant claim or effective numerical onset follows. Small finite rows may
include the trivial cycle and zero seams; the theorem is asymptotic and does
not discard such cases. The moderate fixed row is not numerically excluded
by an unevaluated asymptotic constant.

## 7. Generic-family and truncation scope

The optional generic-family argument MS.22 is valid for a positive rational
cyclic reference family with the stated uniform polynomial peak, bounded
height ratio and linear factor complexity, **provided an integer repaired
profile has least period `n`**. Retaining `gcd(n,u)=1` is a sufficient way to
ensure this. That inherited condition should be explicit if §7 is read as a
standalone theorem; without it, the step `p_W(k)=n` is unjustified and repeated
small native cycles invalidate such a general statement.

Subject to that qualification, the same transport/factor calculation yields
the displayed inequality

```math
n\le(s+a_0)k+b_0-s,
```

when the chosen depth is below `n`, and a square-root necessary burden.
All family constants must be fixed independently of `n`. A factor cutoff
must cover the selected depth. A linear cutoff gives a linear seam bound in
the excluded-depth branch; a fixed positive multiple of `sqrt(n)` gives some
square-root bound but can constrain its constant. A fixed short cutoff alone
does not justify a uniform conclusion.

**Disposition: ACCEPT WITH THIS EXPLICIT SCOPE** the generic-family and
truncation statements. The principal mechanical theorem already states
coprimality and has the full factor range, so this clarification imposes no
additional hypothesis on MS.19–MS.21.

## 8. Prior comparison and scientific status

The important reused mechanisms are already visible in the inspected priors:

- RWZ-R31a proves the exact mechanical cyclic factor count. RWZ-R31b/e already
  combine localized factor contamination with a conditional maximal-factor
  premise, in the different parameter of physical edit span.
- CBR-R29 derives native factor separation at a common source-state scale.
  CBR-R33 derives clean-window support capacity and a lower bound of order
  `u/log(u)` for positive bridge-height support. That parameter is not the
  number of broken directed reference adjacencies.
- RWZ-R32 retains absolute-phase factor information and documents a limitation
  of phase-blind counts. This proof does not negate that limitation.
- The polynomial row-separation license is adopted SRRP.LG.

The reviewed contribution is the stated composition for labeled piece
permutations, particularly the complementary-arc discrepancy bound and its
height consequence. No equivalence has been proved between its seam count and
Hamming distance, physical edit-span width, bridge area, positive-height support
or gap-factor complexity. The stronger-looking lower order in one of those
other parameters cannot be silently transferred here in either direction.

**ACCEPT** the parameter-specific theorem and the mathematical dependence
map. **RESTRICT** all priority language: the square-root extraction is an
elementary combination of known balance, height and native-factor mechanisms;
this review does not establish that the exponent or a new independent
obstruction originated here. External novelty and a complete dominance
comparison remain unresolved. The exact endpoint-sensitive transport law
continues to have a distinct scope, since this direct proof discards those
endpoint data.

## 9. Final disposition

**ACCEPT** the principal mechanical seam law, the finite inequality, the
leading constant `sqrt(2/log_2(3))`, the exchange-history consequence, the
handling of `k_s>=n`, and the stated absence of an evaluated finite onset.
The general-family paragraph requires the least-period condition retained in
§7. No numerical execution, formal check, external-priority certificate or
repository publication is included in this receipt.

## 10. Revised written-byte receipt

The revised `drafts/mechanical-seam-law.md` was read at SHA256
`adcc71e07409b8036d99564d1f09df759100d40061486709240ca4cc10bdfe9c`.
The principal MS.1–MS.21 theorem and constants are unchanged. The author has
made the following reviewed clarifications:

- The generic-family paragraph now explicitly requires positive rational
  cyclic reference profiles and least native period `n` for integral repairs;
  coprime counts are given as a sufficient condition. This resolves the scope
  qualification in §7 above.
- The liminf explanation now refers to a subsequence along which
  `s/sqrt(n)` tends to infinity, resolving the wording point in §6.
- The factor-complexity paragraph now acknowledges that RWZ's common context
  includes `D=2^n-3^u>1`. It repeats the complete combinatorial threshold
  proof, which uses only `0<u<n` and coprimality. Therefore the possible
  `D=1` edge of the present domain is covered by that proof itself. This is a
  clarification to §2 above: RWZ-R31a supplies the proof mechanism, and no
  removal of a common source hypothesis is left implicit.

For the last point, set `t_j=[ju-1]_n`. The vector of length-`h` prefix
counts is `floor((t_j+h*u)/n)` for `0<=h<=k`. The `t_j` exhaust all
residues, and the distinct nonzero residues `[h*u]_n`, `1<=h<=k<n`, give
`k` distinct thresholds in `1,...,n-1`. They partition the `n` residue
values into exactly `k+1` nonempty cells with distinct prefix vectors.
Their successive differences recover the bit factors. Hence the proof is
valid without any condition on `D`.

**Delta disposition: ACCEPT** the revised bytes, including the now explicit
generic-family scope. This is the operative written-version verdict for the
mechanical draft. It does not expand the external novelty or finite-onset
claims permitted above.
