# Independent review — native phase, unused starts, and the clock

Date: 2026-11-14 UTC.
Reviewer: `/root/certificate_review`, independent noncoauthor helper under
JASPER3; no separate SR03 identity.

**Verdict: ACCEPT the inspected double-high classification, two-level
unused-predecessor occupancy inequality, first-entry lemma, joint-pool
extension, conditional clock inequalities and fixed table, shortcut-sum
identity, and stated finite controls. ACCEPT their assembly at the revision
pinned below.** The scientific consequence is an evaluated restriction on
the same native inventory and on adjacent numerical placement. It is not a
new canonical correction resource, a native attainment claim, an automatic
length cap, or a further unconditional high-count floor.

No mathematical repair is required at the inspected scope. In particular,
the questioned extension to the /02 joint pool is valid: the old ten-cell
proof counts the full eligible native-start population, not just the subset
occupied by cycle starts.

## 1. Actual revisions, evidence, and review method

I read the actual contribution, the new main §§4–9, the registered checker,
its saved exact outputs, and the completed run record. The inspected bytes
are pinned here; hashes were computed locally.

| Object | SHA-256 |
|---|---|
| [JASPER3/03 work](../2026-11-13-sr03-JASPER3-03-work.md), assembled through §9 | `602382b5ec9be3f51ab706efe17d40a3f6a0292791121c5c47709164bb8c0256` |
| [Unused-predecessor contribution](unused_predecessor_challenge.md), initial §§1–5 revision; completed §6 revision accepted in §11 below | `500db2aeef33869b84085571cfadc4b27a0cb49892110468dee9de94e53d575a` |
| [Run record](run.md), including execution receipt | `a46ef6f02e729874c60090d6f22d281451f337ee77b1afb0cdcb79e98528ab45` |
| [Checker source](phase_clock_check.py) | `4ebbc1153bd869537b2d2f3edbd581c3ff24f5a890138744a87f7cab828d24a9` |
| [Saved results](phase_clock_results.json) | `3fde76adbaac873a578e5ad0cf0291a9a52eadcbb31e47d6aad20a6940c049a0` |
| [Streamed rows](phase_clock_progress.jsonl) and [run log](phase_clock_run.log), identical bytes | `d0531290f7530e18cabf68beac957c0542620993f7d2e3acd44533c458c75f20` |
| [Prior comparison](prior_comparison.md), refreshed §§7–8 | `d9ede4ddf72e48c8ad748213535772d970f1f8cc62f051305894fe4ad0785a4f` |

The first contribution inspection was at SHA-256
`6f90c6393dec99a0d9580422a68b29f6a00e02bcae9b76ca3fe5b216e4b08c95`;
the subsequent inspected copy uses fenced math displays. The completed run record supersedes
the earlier inspected preregistration-only copy at
`3b1903459010819c3685127a4b3e427b4b181e969719c8903bfb2740f2d25e02`.

The frozen /02 work remains
`4f646d157879f781938ed40e0b3ec8b4bd4812fdc6b21560677444d1d63920bc`.
For the joint-pool question I reread the actual geometric prefix of
[shared_image_challenge.md](../2026-11-13-sr03-JASPER3-02-files/shared_image_challenge.md),
whole-file SHA-256
`bb344eaecf130e97cc6cf80e740caea644e2f894a67a2caa2a62e3ec7fe7b806`,
against its earlier independent image receipt. The terminal interval lemma
and its accepted strict errors are unchanged.

I directly fetched and read adopted SRBC blob
`9c3d650e8454f42145fe9bde22e4ec238c443243` again. Its Common Result
Context expressly imports $m\ge605$ from SRNP-R1/R2/R8. Thus the clock
table's minimum guard is an adopted target hypothesis, not an added external
cycle bound. SRBC-R1.2 also explicitly counts eligible integer candidates
before passing to their actual-cycle subset.

This review used source inspection, independent algebra, hand exact
arithmetic, and administrative file hashing. I did not execute or import the
checker, run a new research program, repeat the registered calculation,
extend any fixed path, or enlarge the parameter domain. The compact hand
certificate in §7 checks the published finite table without a rerun. I did
not author or modify the parent proof, primary evidence, or run record, and
made no remote write. Later appended material is not implicitly reviewed.

## 2. Exact double-high classification and native ancestors

**ACCEPT main §5.** For an actual low departure followed by exactly two
high states, the first exponent must be one. With
$a=(4m-1)/3$, this requires $v\in[a,2m)$. A second exponent at least three
returns below the high region, so the second exponent is one or two.

If it is one, the second high state is $(9v+5)/4$ and lies in
$[3m+1/2,(18m+5)/4)$. Exponent two at that high state still leaves a value
above $2m$; exponent four or larger falls below $m$ for $m\ge3$.
Exponent three is therefore forced. If the second exponent is two,
the high condition is exactly $v\ge b=(16m-5)/9$; its value lies in
$[2m,(18m+5)/8)$. Its exit exponent must be two by the same endpoint
comparisons. These give precisely the stated $113$ and $122$ domains.

Their affine numerators and complete native classes are correct:

| Word | Affine endpoint | Full odd-terminal source class | Endpoint progression |
|---|---|---|---|
| $113$ | $(27v+19)/32$ | $55+64t$ | $47+54t$ |
| $122$ | $(27v+23)/32$ | $43+64t$ | $37+54t$ |

Both have odd depth three and shortcut duration five. The extra last-oddness
bit is retained in modulus 64. The endpoint phases differ even modulo 27,
so the overlapping real images cannot be treated as one native progression.
The ordinary source-three-unit condition remains an additional condition
on the actual $v$; it is not supplied merely by endpoint three-freeness.

**ACCEPT the upper-$113$ ancestor construction.** From $v=55+64t$,

```math
x=\frac{9v+1}{16}=31+36t,\qquad
z=\frac{3v-1}{4}=41+48t.
```

Both are odd and prime to three. The identities $3x+1=2y$ and
$3z+1=4x$, with odd $x,y$, prove the exact exponents one and two.
The condition $v\ge(16m-1)/9$ is precisely $x\ge m$. It also gives
$z\ge m$, because $(16m-1)/9\ge(4m+1)/3$ for $m\ge1$.
The displayed upper bounds put both below $2m$ for the stated $m\ge3$.
The threshold and its inclusive endpoint are correct.

## 3. Off-cycle status, all collisions, and length indexing

**ACCEPT the disjointness argument.** The actual predecessor of $y$ in
the least cycle is its second high state $H_2$. If $x$ were on the cycle,
the successor map's permutation of the distinct cycle states would force
$x=H_2$, impossible because $x<2m\le H_2$. If $z$ were on the cycle,
then its successor $x$ would be too. This only uses uniqueness of the
predecessor within the cycle, not uniqueness among all integers.

Distinct selected returns have distinct last-low sources and distinct low
entries. The affine formulas make all $x_i$ distinct and all $z_i$ distinct.
If $x_i=z_j$, their forced successors give $y_i=x_j$, contradicting the
on-cycle/off-cycle distinction. Thus all added starts are mutually distinct
and disjoint from every actual cycle start, including both families in the
joint count. The equality $x=m$ cannot occur in an actual selected return;
the weak threshold causes no false positive in the proof.

If the following low episode has length $\ell$, the $x$ start supplies an
all-low $r$-transition window exactly for $\ell\ge r$. For $r\ge2$ the
$z$ start supplies one exactly for $\ell\ge r-1$. For $r=1$, $z\to x$
already qualifies and its following state is $y\ge m$. Therefore the
convention $B_0=B_1$ is necessary and correct. A terminal on the cycle
automatically has its next odd state at least $m$, even when that successor
is high. These facts prove the exact population inclusion

```math
L_r+B_r+B_{r-1}\le N_r^+(m),\qquad 1\le r<u.
```

Here $B_r$ is the explicitly selected upper-$113$ population, not the total
number of double-high blocks. The old terminal proof bounds all members of
$N_r^+(m)$, so its strict upper bound $T_r(m)$ applies unchanged.

The abstract first-entry version (UP.4) is also valid. A supplied off-cycle
node at depth $j$ first reaches the cycle after exactly $j$ odd steps at its
specified entry. Different first-entry-time/entry pairs cannot describe
the same deterministic state. For $r<j$, the terminal and next state remain
in the supplied band chain; for $r\ge j$, the condition is exactly
$\ell\ge r-j+1$. This proves the stated $\max\{1,r-j+1\}$ indexing.
The warning to deduplicate shared nodes of multiple chains into one entry
is essential and correctly retained.

## 4. Independent challenge of the joint-pool extension

**ACCEPT (J33.8), with its stated $m>319/13$ domain.** The old SI proof
first describes four exact two-step prefix families, then their full
four-step low continuations. Its native/terminal count is an upper bound
for every ordinary odd three-unit start in those families whose next state
after the low terminal is at least $m$. It does not impose cycle membership
on all counted candidates.

In particular the two underlying start populations are: all-low six-step
windows, and paths with an immediate singleton high followed by five low
states. These populations are disjoint as actual-start predicates, because
the first successor is low in one and high in the other. The adjacent
$(1,2)$ prefix pieces merge using the same affine map, native source class,
and source-three-unit condition. Other overlapping real images retain their
separate native phases and multiplicity.

The unused $x$ starts counted by $B_6$ and $z$ starts counted by $B_5$
belong to the first population, including the terminal gate. Section 3
proves they are disjoint from the actual starts counted by both $L_6$ and
$E_5$, and from one another. No new image family, word cell, or independent
rounding allowance is introduced. The existing ten-cell count therefore
proves

```math
L_6+E_5+B_6+B_5
<\frac{6005m-8507}{18432\cdot3^6}+18.
```

This argument retains the old image multiplicities; it neither assumes
global image disjointness nor counts a physical overlap only once.
At the stated cap and within this domain, the old integer upper bound 416
applies to the enlarged count. Thus a hypothetical old saturation
$L_6+E_5=416$ forces $B_5=B_6=0$. This is correctly presented as a
calibration on the already rejected stratum. No new small-$m$ extension of
this ten-cell formula is claimed or accepted here.

## 5. Sharp chain limit and the unpaid alternatives

**ACCEPT the limit of this explicit chain.** Since $z\equiv2\pmod3$,
its odd predecessors require odd exponents. The first two are

```math
\frac{2z-1}{3}=\frac{v-1}{2}<m,\qquad
\frac{8z-1}{3}=2v-1>2m.
```

The second strict inequality follows from the selected threshold and
$m\ge3$. Larger admissible exponents give larger predecessors. There is
therefore no third band predecessor of this $z$.

If the selection threshold fails, $x<m$; an $r\ge1$ all-low path from
$z$ through that $x$ fails as well. This does not contradict the actual
cycle minimum because these ancestors are off-cycle. For a $122$ return,
$y\equiv1\pmod3$, so the smallest odd predecessor uses exponent two and
is already $(4y-1)/3=H_2\ge2m$. All larger admissible predecessors are
higher. That return supplies no low predecessor by this construction.
These conclusions do not establish a limit on all possible inverse-tree
or capacity arguments.

## 6. Conditional interval clock and its minimum guard

**ACCEPT (J33.9).** For consecutive departures $v,v'\in[b,2m)$ with
exactly two high states after the first, the connector has three odd
transitions and shortcut cost five. The following low episode contributes
$\ell-1$ internal transitions with exponents one or two. Thus
$d=\ell+2$ and $\ell+4\le A\le2\ell+3$ exactly.

Along that same actual path, composition gives

```math
\frac{v'}v=\lambda\prod_{j=0}^{d-1}
\left(1+\frac1{3X_j}\right),\qquad
\lambda=\frac{3^d}{2^A}.
```

All its states are at least $m$, so the product lies in
$(1,(1+1/(3m))^d]$. The half-open departure interval gives strictly
$1/U(m)<v'/v<U(m)$, with $U(m)=18m/(16m-5)$. The two necessary strict
inequalities follow in their displayed directions.

$U(m)$ and the correction factor decrease with $m$, while $1/U(m)$
increases. Therefore passing at an actual $m\ge605$ implies passing the
weaker test at 605. The adopted SRBC source supplies this lower guard, as
recorded in §1. The test is necessary only; it does not solve the native
congruences, select the individual low exponents, or construct a path.

The exclusion of $\ell=6$ within this placement is correct. In particular,
a six-state low episode cannot lie between two $122$ blocks in the adopted
target, since both associated departures then belong to this upper strip.
No conclusion for untested lengths above 12 follows from the finite table.
The separate /01 cap keeps its own $4255\le m\le915263$ hypotheses.

## 7. Compact exact hand certificate for all 78 comparisons

At 605,

```math
U=\frac{242}{215},\qquad
\left(1+\frac1{3m}\right)^d
=\left(\frac{1816}{1815}\right)^d.
```

For each fixed $\ell$, increasing $A$ halves $\lambda$. The first
allowed $A$ in the registered range with $\lambda<U$ is as follows.
Every smaller registered $A$ fails the upper inequality.

| $\ell$ | First $A$ with $\lambda<U$ | That multiplier | Full clock verdict |
|---:|---:|---:|---|
| 1 | 5 | $27/32$ | Fail |
| 2 | 7 | $81/128$ | Fail |
| 3 | 8 | $243/256$ | Pass |
| 4 | 10 | $729/1024$ | Fail |
| 5 | 11 | $2187/2048$ | Pass |
| 6 | 13 | $6561/8192$ | Fail |
| 7 | 15 | $19683/32768$ | Fail |
| 8 | 16 | $59049/65536$ | Pass |
| 9 | 18 | $177147/262144$ | Fail |
| 10 | 19 | $531441/524288$ | Pass |
| 11 | 21 | $1594323/2097152$ | Fail |
| 12 | 23 | $4782969/8388608$ | Fail |

Each of the four passing multipliers is already greater than $215/242$,
so its positive correction factor makes the lower inequality strict. The
other first multipliers are at most $27/32$. For all registered depths
$d\le14$, Bernoulli's inequality gives

```math
\left(\frac{1816}{1815}\right)^d
\le\left(\frac{1816}{1815}\right)^{14}
<\frac{908}{901}.
```

Indeed $(1-1/1816)^{14}>1-14/1816=901/908$.
Consequently every such rejected multiplier obeys

```math
\lambda\left(\frac{1816}{1815}\right)^d
<\frac{27}{32}\frac{908}{901}
=\frac{6129}{7208}<\frac{215}{242},
```

where the last cross-product gap is
$215\cdot7208-242\cdot6129=66502>0$.
Every later $A$ in the failed rows decreases the multiplier. The next
$A$ in any passing row also makes it less than $27/32$, so fails by the
same comparison. This verifies the complete registered selection
$(3,8),(5,11),(8,16),(10,19)$ by hand. No floating-point tolerance or
claim of native attainment is involved.

## 8. Checker semantics and saved computational evidence

**ACCEPT the implementation as a faithful evaluator of the declared test.**
The loops use $1\le\ell\le12$ and all integers from $\ell+4$ through
$2\ell+3$, giving $1+\cdots+12=78$ rows. `Fraction` computes both margins
exactly; `possible` requires both to be strictly positive. The expected four
pairs are not used as the selection rule. No extra minimum, start, word,
or horizon is searched.

The affine routine updates the translation by $3\rho+2^A$ using the
previous accumulated exponent sum. It returns $(27,19,5)$ and $(27,23,5)$
for the two fixed connector words. The modulus test includes the final
oddness bit, and the independent direct valuation loop checks each fixed
representative. On each fixed path, the literal shortcut steps and odd-step
recurrence reach the same endpoint; the source rejects mismatched prescribed
valuations or invalid intermediate even steps.

The saved evidence contains the stated connector fixtures, fixed paths, 78
exact comparison rows, and terminal four-pair result. I inspected the
streamed exact rows and the result schema/values; the hand certificate above
independently verifies their complete classification rather than treating
the script's completion message as mathematical proof.

The completed run receipt identifies preregistration commit
`a0e8473297beb928d44635b5f2a3954141fe6c15` and source publication commit
`441a24265668c31b070d82302deb5572083e2639`. Its checker hash matches the
actual inspected source. It reports one execution, no corrective rerun,
Python 3.12.14, and elapsed time about 0.008204 seconds. The retained stream
has start, two connector records, three path records, 78 clock rows, and
completion, consistent with 85 events. Those execution-history statements
are the owner's recorded provenance; I did not independently rerun or time
the program. The source uses the standard library with no solver, workers,
network, or external model. The receipt correctly makes no measured-memory
claim.

## 9. Conditional shortcut identity and finite controls

**ACCEPT (J33.10) under its stated $R=0$ condition.** There are $q-B$
singleton-high blocks, $B$ double-high blocks, and $h=q+B$. Low interiors
have $u-h-q$ transitions, with one extra shortcut step for each internal
exponent two. Singleton connectors cost three plus one for type $13$;
double connectors cost five. Their total is

```math
(u-h-q)+N_{\mathrm{low},2}
 +3(q-B)+N_{\mathrm{single},3}+5B
=u+h+N_{\mathrm{low},2}+N_{\mathrm{single},3}.
```

This is the full shortcut period $n$. Since $10456-6597=3859$, the
moderate-row specialization is correct. Its scalar sum does not distinguish
$113$ from $122$, although their native phases and unused-start consequences
differ. The identity is not asserted for arbitrary longer high blocks.

The three native fixture paths, all actual valuations, and their shortcut
words check by direct arithmetic. In particular the $247$ path reaches 209
in five shortcut steps, whereas the $185$ path reaches it in three. Their
merger is not an equal-time merger. The comparison $235$ path has the stated
$122$ connector and endpoint 299. The observed endpoint differences are
$59-247=-188$, $59-185=-126$, and $299-235=64$, giving the displayed
absolute errors and endpoint $P,Q$ expressions.

These controls are explicitly open paths at the illustrative band parameter
131, below the timing table's target minimum guard. The first two end at 59,
below that illustrative band. They prove neither a target survivor nor a
cycle with minimum 131, and no continuation beyond their supplied horizons
is inspected. The displayed quantities are endpoint qualities, not an
all-time optimized quality statistic. This scope is correctly preserved in
the main assembly.

## 10. Scientific consequence and final assembly disposition

The principal retained information is a concrete set of off-cycle native
starts forced by specified actual high returns. They compete with actual
cycle starts for the same finite native inventory. This applies the known
cycle-permutation and inverse-native mechanisms to an evaluated selected
population; it does not assign the unused states' logarithmic corrections
or canonical ranks to the cycle.

The joint-pool extension strengthens the count condition whenever its
selected $B_5,B_6$ are positive. Neither that positivity nor a uniform lower
bound on the relevant $B_r$ is proved here. The lower-$113$ and $122$
alternatives are expressly retained. Accordingly the new claims do not
yield a further unconditional scalar floor by themselves.

The timing result is a genuine conditional placement restriction on one
actual segment. Its necessary passing pairs are neither native witnesses
nor a replacement for all-length compatibility. The $113/122$ numerator
difference is correctly credited to the existing exchange framework; no
new exchange resource is asserted. The targeted prior-comparison file
supplies separate source comparison, not external novelty certification by
this receipt. External 112 and any peer candidate are not needed as premises
of these delta proofs.

Main §4 accurately reports the earlier chronology receipt and its strictness
qualification. Main §§5–9 preserve the minimum/domain guards, selected-count
definition, unequal fixture clocks, missing native/global attachment, and
conditional status of the shortcut identity. The already rejected 1313
boundary is used only for calibration. The remaining question is correctly
whether an actual cycle must supply enough qualifying returns or must fail
their coupled location/timing conditions; that question remains open here.

**Final disposition: ACCEPT the inspected mathematics, fixed-domain
semantic certificate, and assembled scopes. RETAIN the selected unused-start
occupancy relation and conditional timing restriction. RESTRICT their
scientific consequence as above.** No expanded research calculation,
canonical adoption, or full-row exclusion is implied.

## 11. Completed authored full-pool clarification

Before issuing this receipt I read the contribution's subsequently appended
§6 at whole-file SHA-256
`617eb892e403cfa786835f71cb17672b634aa2e2a3ff618f594b1298ca068bfb`.
The main work remains at the §1 hash. **ACCEPT (UP.5)–(UP.7).** The two
ordinary-start sets explicitly impose the same complete paths and terminal
gate examined in this receipt's §4. Their first successors separate them;
the second set has exactly the inherited singleton connector branches, with
no cycle-membership assumption used in its capacity count. The stated
inclusions of the actual and unused sources and the retained multiplicity
are correct. This completes independent acceptance of the author's explicit
full-pool clarification; it does not enlarge the theorem's minimum guard
or add a lower bound on the selected return count.

The newly supplied external finite-comparison receipt is outside this
review's mathematical scope and is not a premise of these proofs. Its
separate existence does not silently expand this receipt's prior or novelty
certification.
