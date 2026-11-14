# Independent review of JASPER3's SRBC rank refinement and attachment allowance

Reviewer: `/root/attachment_review`, independent noncoauthor semantic reviewer
for QUARTZ3, SR03 wave 2. Review date: **2026-11-13 America/Los_Angeles (2026-11-14 UTC)**. The inspected peer
work and its receipts are dated 2026-11-13 America/Los_Angeles.

**Verdict: ACCEPT** JASPER3/01 §§10.1–10.4 at the precise scopes below.
The bounds `L_5<=1262`, `h>=890`, `m<=c<=915203`, and the `h=890`
episode allowance follow on the same actual cycle and canonical slots.
The isolated-high connector is correct. Neither the scalar control nor the
episode alternatives constitute a connected native cycle or a complete row
exclusion. No mathematical repair to the inspected statements was found.

This review is not coauthorship, canonical adoption or an external novelty
certificate. It used source reads, document preservation and document hashes.
No trajectory, catalogue, numerical search, arithmetic program, independent
certificate replay, formal elaboration or remote edit was performed. The
small displayed arithmetic was checked algebraically. Prior QUARTZ3/01 work
and reviews remain frozen; this is a separate wave-2 receipt.

## 1. Exact source and review pins

The source files were fetched from the repository's current default branch.
Their reported Git blobs are below. The local snapshots under
`source2/attachment-review/` reproduce these exact blobs, as confirmed by a
document hash check.

| Inspected object | Remote Git blob | Local snapshot |
|---|---|---|
| JASPER3/01 work, especially §§10.1–10.4, with §§8–9 for the separate episode premise | `9250929f82fdb24d1c87c6e9d87d4ca0be3b52d3` | `JASPER3-01-9250929.md` |
| Authoritative SR02 shared band capacity, common context and SRBC-R1/R2/R3 | `9c3d650e8454f42145fe9bde22e4ec238c443243` | `SRBC-9c3d650.md` |
| Authoritative SR02 native avoidance, SRNA-R2 minimum floor | `35fee8b7249011453dd37b5c717707608383b22d` | `SRNA-35fee8b.md` |
| JASPER analytical contribution `structural_review.md` | `45276d8dba998fead76638184ad82372c0da9dd4` | `jasper-structural-review-45276d8.md` |
| JASPER independent analytical and assembly review `feedback_review.md` | `014bf8372140cd2fa2819e8eeeba87d97f93fe4c` | `jasper-feedback-review-014bf83.md` |
| JASPER independent fixed-certificate review `review.md`, especially §§9–10 | `dd1cf625ea0936bb4d1db0f1f6712b9cf748c61e` | `jasper-certificate-review-dd1cf62.md` |
| Preserved continuation review receipt | `e39408e500b97943340c69c88e18006fa16d4289` | `jasper-continuation-review-e39408e.json` |
| Preserved nine continuation records | `eaac1df2fc507d6acb08f82b002dd663189203a5` | `jasper-continuations-eaac1df.jsonl` |

Repository paths are:

- Main peer work: `docs/research/integer-admissibility/coordination/rounds/sr03/2026-11-13-sr03-JASPER3-01-work.md`.
- Peer attachments: the matching `2026-11-13-sr03-JASPER3-01-files/` directory.
- SRBC: `docs/research/integer-admissibility/direct-exclusion/actual-orbit-packing/results/SR02-band-capacity-results.md`.
- SRNA: the same results directory, `SR02-native-avoidance-results.md`.

The main peer snapshot has SHA256
`519f688a02acfa5966556981f5d9b1847fa04b762bfcf17fb177024b4c41c474`,
which is also the assembled-work hash accepted in the peer feedback receipt.
The SRBC snapshot has SHA256
`e992ffce17df6f4f9f060417d02e913db7ae3e5364730bc581d3a98598e57fb0`.
The feedback review snapshot has SHA256
`6e1f0eda4ba72e4868510598403e9b3b7bc77efb94409092d79dcd7ac75d8100`.

The current SR03 operating contract was read at blob
`1ee141cb5cd0d6e185223399d87386331dded412`. This internal reviewer claims no
separate round identity and makes no board or peer-file mutation.

## 2. Same-witness domain and the adopted dependency

The domain is one hypothetical positive ordinary-integer cycle of least
shortcut period `n=10456`, with `u=6597` odd sources. Its actual minimum is
`m`; its canonical root is `c`, at the specified maximum of `u*j-n*a_j`.
These roots need not coincide. The low band is the half-open interval
`I=[m,2m)`, and `h` counts the odd cycle sources at least `2m`.
The count `L_b` concerns cyclic windows of `b` odd-to-odd transitions,
therefore `b+1` odd states, all lying in this same band.

SRBC already supplies, on all retained orientations,

```math
m\le c\le915263,\qquad h\ge889,\qquad
u-(b+1)h\le L_b<\frac{m}{3^{b+1}}+\frac{4(b+1)}3.
```

For the same ordered canonical word, its ranks `s(j)` permute `1,...,u`,
its advances `d_j` are nonnegative integers, and

```math
\Delta_C=\sum_jq_j(1-2^{-d_j}),\qquad
c=C/D-\Delta_C/\eta,\qquad
C/D<960484,\quad 0<\eta<1/604.
```

The clean-slot estimate and advanced-slot charge are identities/inequalities
at those same canonical slots. Counts of low/high states and cyclic windows
are unchanged by rotation to the canonical cut. Thus their use does not
identify `c` with `m`, move the band minimum to another witness, or assign
ranks independently to a different state inventory.

The all-sector floor `m>=4255` comes separately from adopted SRNA-R2.
It is relevant to the imported finite episode certificate. The proof of
J3.22 below uses only the SRBC dependency and does not require that stronger
floor, J3-L1/L2, the finite catalogue or the episode cap.

## 3. JASPER §10.1: the declared scalar relaxation survives

**ACCEPT.** The cyclic low/high word consisting of 515 blocks `HL^6` and
374 blocks `HL^7` has 889 high states and 5708 low states, hence 6597
odd-state positions. Its maximum low-episode length is seven. Its exact
window counts are

```math
(L_1,L_2,L_3,L_4,L_5,L_6)
=(4819,3930,3041,2152,1263,374),\qquad L_b=0\quad(b\ge7).
```

For `1<=b<=6`, they equal `6597-(b+1)*889`; for `b>=7`, that lower
bound is negative. All lower capacities hold. At `m=915263`, the strict
upper capacities hold as well:

- For `b=1,2,3`, even `915263/81` exceeds the largest of these counts,
  since `81*4819=390339<915263`.
- For `b=4`, `243*2152=522936<915263`.
- For `b=5`, the strict margin is `368/729`.
- For `b=6`, it is `117737/2187`.
- For every `7<=b<u`, zero is strictly below the positive upper bound.

This is a complete all-`b` check without a sweep. It establishes a logical
limitation of precisely the declared scalar window-capacity relaxation,
even after adding a seven-state or twelve-state episode cap. The model
omits native integer values, common endpoints, shortcut timing, canonical
ranks and their numerator coupling. Its stated minimum parameter need not
survive the later rank-coupled cap; that is not claimed. The subsequent
rank contradiction therefore does not contradict this relaxed control.

**Restriction:** the control is not a surviving native path, a cycle, or a
proof that all strengthened placement methods stop at 889.

## 4. JASPER §10.2: the same canonical charge removes L5 = 1263

### 4.1 The actual minimum forced by one window count

The old upper cap gives

```math
L_5<\frac{915263}{729}+8
=1263+\frac{368}{729},
```

so the integer count obeys `L_5<=1263`. Suppose directly that `L_5=1263`.
The strict capacity then gives

```math
1263<m/729+8,\qquad m>729\cdot1255=914895.
```

The actual minimum is odd: an even minimum would have its next shortcut
iterate equal to half itself. Consequently

```math
914897\le m\le c\le915263.
```

This contradiction hypothesis is only `L_5=1263`. In particular it does
not assume `h=889`, and it does not depend on an episode-length conclusion.

### 4.2 Clean high ranks and the generalized charge

At a clean high slot, SRBC gives

```math
2m\le X_j<2^{r_j/u}(c+2203),\qquad s(j)=u-r_j.
```

Rearranging yields exactly

```math
s(j)<u\log_2\frac{c+2203}{m}.
```

This is the source estimate before the optional weakening of `m` to
`c-g`. Retaining the actual minimum is legitimate and stronger.

Suppose all clean high ranks are at most `R`. There are at most `R` slots
of any kind with ranks at most `R`. Thus at least `h-R` actual high slots
have rank above `R`, and each of those is advanced. Selecting any `k` of
them gives a distinct-rank sum at least `k(k+2R+1)/2`. The source's charge
and `ln(2)>56/81` consequently imply

```math
\Delta_C>A_R(k)
:=\frac{k}{12}+\frac{7k(k+2R+1)}{243u},\qquad
c<960484-604A_R(k).
```

Every omitted contribution is nonnegative. The strict direction after division
by `eta` is correct because `Delta_C>0` and `eta<1/604`. These are the
same numerator terms, not an independently priced second resource.

### 4.3 The two successive bounds

In the first pass, `c+2203-m<=2569`. The inequalities `ln(1+x)<x` and
`ln(2)>56/81` give a clean-rank cutoff below 27, because

```math
27\cdot56\cdot914897-6597\cdot81\cdot2569
=10561131>0.
```

Thus use `R=26`. The old floor `h>=889` licenses selecting `k=863` high
advanced slots; any additional high slots are omitted. With `243u=1603071`,

```math
604A_{26}(863)-45521=\frac{7609722}{4809213}>0.
```

Therefore `c<914963`, hence `c<=914962` by integrality. This makes
`c+2203-m<=2268`. The second clean-rank cutoff is below 24, since

```math
24\cdot56\cdot914897-6597\cdot81\cdot2268
=17699892>0.
```

Use `R=23`, selecting `k=866` slots, still using only the old floor
`h>=889`. The exact second charge margin is

```math
604A_{23}(866)-45587=\frac{418295427}{4809213}>0.
```

It follows that `c<914897<=m`, a contradiction. The displayed margins agree
with direct algebraic substitution in `A_R(k)`; for example a common
denominator for either first-two charge margins is `3*(243u)=4809213`.

The second bound replaces the first bound in the same numerator identity.
They are not summed, and their selected sets of slots need not be disjoint.
There is no circular use of the improved high-count floor.

**Disposition: ACCEPT** the stronger window bound throughout the full target
domain:

```math
L_5\le1262.
```

The old lower capacity `6597-6h<=L_5` then gives `6h>=5335`, so

```math
h\ge890.
```

## 5. JASPER §10.3: canonical-root cap and orientation scope

**ACCEPT.** The adopted all-orientation estimate `m>=c-952` remains valid.
For `c>=914000`, SRBC's existing logarithmic cutoff confines clean high
ranks to at most 32. With the newly proved `h>=890`, select
`k=890-32=858` advanced high slots. The exact margin is

```math
604A_{32}(858)-45274=\frac{1084704}{1603071}>0.
```

For an explicit algebra check, `7*858*923=5543538` and
`604*858/12=43186`; subtracting the integer 45274 gives the stated
numerator over `1603071`. Consequently

```math
c<960484-45274=915210.
```

The adopted native canonical residue is `c=7` or `11 (mod 12)`. The largest
such integer strictly below 915210 is 915203, so `c<=915203`. The other
case `c<914000` already satisfies this cap.

Early proper orientations use their allowed positive gap between `c` and
`m`; late proper and full orientations have `c=m`. The proof does not
replace those distinctions with an unsupported identity. The later adopted
proper-split estimate `d<=936` is stronger than the 952 bound used in this
step and remains valid.

Thus the complete accepted conclusion is

```math
L_5\le1262,\qquad h\ge890,\qquad m\le c\le915203.
```

**Restriction:** this bounds the canonical root and actual minimum. It is not
a bound on every state or the cycle's peak, and it does not exclude the row.

## 6. JASPER §10.4: exact allowance when h = 890

Assume `h=890`. There are `6597-890=5707` low odd states, and both high and
low states occur. Let `q` count maximal cyclic low episodes of positive
lengths `ell_i`. It also counts maximal high blocks, so `q<=890`. The exact
cyclic window identity gives

```math
L_5=\sum_i(\ell_i-5)_+
=5707-5q+\sum_i(5-\ell_i)_+.
```

Writing `D_5^ep=sum_i(5-ell_i)_+`, one obtains

```math
L_5=1257+5(890-q)+D_5^{\rm ep}\le1262,
```

and therefore

```math
5(890-q)+D_5^{\rm ep}\le5.
```

Both terms are nonnegative integers, so exactly these alternatives survive:

| Episode count | Low-episode condition | High-block condition |
|---|---|---|
| `q=890` | `D_5^ep<=5` | Every high state is isolated. |
| `q=889` | `D_5^ep=0`, equivalently every low episode has at least five states | Exactly one high block has length two, and all others are singletons. |

In the second case `L_5=1262`. No case with `q<=888` fits the allowance.
The statement counts odd states, not shortcut steps, and is valid for episodes
crossing the canonical cut because the coding is cyclic.

**Disposition: ACCEPT** the allowance and the two structural cases. They do
not use the separate upper episode cap of 12, and they do not assert that a
native realization exists.

### The separate upper episode cap

J3-C4's domain is `4255<=m<=915263`, with the actual odd path's starting
state prime to three. SRNA-R2 and SRBC cover this interval for the target;
the new upper cap only shrinks it. Actual cycle odd states are prime to three.
Thus the certificate can be applied at every prospective 13-state low window
on that same cycle, not only at its numerical minimum.

I inspected the preserved nine continuation records, the PASS receipt and
the independent semantic/assembly review. They record complete coverage of
the nine eligible catalogue entrances and a strict below-band-lower-endpoint
value after one through five additional odd transitions, 21 in total. The
primary records and independent receipt preserve the common compatible
minimum interval for each original window. A descent below that interval's
lower endpoint is therefore below every actual minimum compatible with the
window. This supports the stated import `L_12=0` and hence `ell_i<=12`.

**Scope of this acceptance:** the use of that separately reviewed finite
certificate is semantically valid. This wave-2 review did not replay its
catalogue, continuations or independent verifier, and does not replace its
existing numerical acceptance. Nothing from that finite certificate enters
the prior-only proof in §§4–5 above.

## 7. The isolated-high connector is native at the stated endpoints

**ACCEPT J3.26** for each singleton high block. Let `v` be the last low
odd state of one episode, `z` the single high odd state, and `a` the next
low odd state. A low-to-high transition cannot have valuation at least two,
because then

```math
z<(6m+1)/4<2m.
```

Hence its valuation is one and

```math
z=(3v+1)/2,\qquad (4m-1)/3\le v<2m,
\qquad 2m\le z<3m+1/2.
```

On the return from `z`, valuation one leaves the next odd state above `2m`;
valuation at least four puts it below `m`. Thus the return valuation is two
or three, giving respectively

```math
a=(9v+5)/8\quad\hbox{or}\quad a=(9v+5)/16.
```

For the first branch, the upper low-band condition is exactly
`v<(16m-5)/9`; its lower condition follows from `z>=2m`. For the second,
the lower condition is exactly `v>=(16m-5)/9`; its upper condition follows
from `v<2m`. Therefore the half-open numerical ranges in J3.26 are correct.

The exact native residue conditions also hold:

```math
\nu_2(9v+5)=3\iff v\equiv11\pmod{16},
\qquad
\nu_2(9v+5)=4\iff v\equiv19\pmod{32}.
```

Both classes have `v=3 (mod 4)`, forcing the preceding valuation to be
one. Since `3z+1=(9v+5)/2`, they then force the correct return valuation
and odd next entrance. They are exact native connector conditions within
the displayed numerical ranges, not merely an integrality test at an
independently chosen endpoint.

**Restriction:** these equations apply to singleton high blocks only. They
do not cover the one possible double-high block in the `q=889` case, and
they do not by themselves certify three-unit cycle membership, distinctness
or attachment to a whole sequence of low episodes.

## 8. Remaining attachment freedom

The surviving problem is more constrained than a histogram but is not settled
by the reviewed statements. In particular:

- The low episodes must share one actual minimum `m`. A native word admitted
  in one auxiliary band cannot be combined with an episode whose allowable
  minimum interval is incompatible with it.
- The end `v` of each selected episode has a forced high successor and forced
  return `a`. That `a` must be the actual entrance of the next selected
  episode. Compatible marginal entrance and exit sets do not establish this
  same-value join.
- At `q=889`, the one double-high block still needs its actual connected
  dynamics and return to the same low band; J3.26 supplies no substitute for it.
- The episode ordering and all internal and excursion valuations must produce
  the one required total of `n=10456` shortcut steps and `u=6597` odd states.
  The scalar low/high control did not impose that timing condition.
- All states must be the distinct native states of the same least-period
  cycle and obey the cycle's three-unit condition. Independent finite windows
  do not establish that global inventory.
- Canonical ranks are attached to the actual ordered odd positions and their
  advances. They cannot be freely permuted to fit a chosen height histogram.
  The pointwise identities involving `c`, the prefix sums and `Delta_C` must
  hold for that same connected word, with the relevant proper/full orientation.

The allowance `5(890-q)+D_5^ep<=5` and the canonical-root cap are necessary
constraints on this joint problem. They do not prove feasibility, an
unavoidable additional deficit, a peak bound, or `h>=891`.

## 9. Strongest-prior comparison and final disposition

The closest prior is exactly **adopted SRBC-R1/R2 and its proof**. The new
scalar constants retain the actual minimum in the clean-rank estimate and
feed the resulting improved canonical-root bound back into that same estimate.
They use the existing shared-image capacity and canonical numerator charge.
They are not a new Diophantine theorem or a second correction budget, and
they should not be attributed to JASPER's finite episode cap. The peer's
own attribution makes this dependency explicit.

The native connector is an elementary same-value consequence of the two
forced odd-to-odd valuations. Its role is to state the unresolved interface,
not to solve the global joining problem. The scalar histogram is a valid
control for the exact relaxation named in §3, and does not establish a
limitation of all stronger rank or attachment arguments.

The peer identifies external papers 112/113 as leads for the broader
band/defect-to-numerator mechanism. Their exact priority relation to the
specific constants is not resolved by this review. No new external search or
priority certificate is claimed; the reviewed proof requires no new external
result beyond its adopted repository dependency.

**Final verdict: ACCEPT** the pinned §§10.1–10.4, including all displayed
scalar bounds, all-orientation use of the same minimum and canonical root,
the nonadditive two-step rank argument, the exact five-unit episode allowance,
and the singleton native connector. **RESTRICT** the conclusion to these
necessary conditions and the accurately declared scalar relaxation. The
remaining connected attachment and rank problem is still open within this
work. Publication, adoption and any additional preregistered computation
remain outside this review.
