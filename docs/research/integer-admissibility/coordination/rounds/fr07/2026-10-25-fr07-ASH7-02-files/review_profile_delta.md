# ASH7/02 — independent small-profile and matching delta review

Reviewer: **`/root/independent_review`**, noncoauthor. Date: **2026-10-25 UTC**.

**Source-level verdict: ACCEPT** the profile auxiliary at local Git blob
**54b3ebb77f670e55d5516eac343bf0d7cf2ecd28**, reviewed from
`/workspace/scratch/a8b230c23744/ash7-profile-capacity-aux.md`.
This receipt reviews the changed finite-profile specialization and its
conjunction with the existing matching. It does not claim a new generic
decoder mechanism. Exact fidelity to a subsequently published ASH7/02
append is a separate gate.

## 1. Relative profiles and global dictionary — ACCEPT

The profile requires all 54 predecessor heights to lie in $\{h,h+1\}$,
with at most two elevated predecessor sites and terminal height h fixed.
It counts height sites, not change edges. Thus the number of relative
binary lists is at most

```math
D_2=1+54+\binom{54}{2}=1486.
```

The literal incoming surplus is $g_i=\sigma_i+b_i-b_{i+1}$.
The absolute source height cancels. Across all phases there are at most
55 incoming mechanical54 factors. The right-continuous floor atoms include
cut phases without adding a second boundary inventory. The resulting
global dictionary has at most $55D_2=81730$ literal incoming words.
Illegal signs, failed reset conditions and duplicate descriptions only
decrease this upper.

The FR03-R4 proof uses the low source height and common numerical envelope
to decode every actual low source absolutely from its incoming54 word.
Least period gives injection across all such source indices. There is no
factor ten for the height choices: h has already canceled from the word,
and equal words cannot yield two different actual source integers below
$3^{54}$. Wrapped histories use the same periodic lift and terminal bit.

Therefore the global cardinality and original-weight caps apply to every
subset of actual low nonroot sources, including the original selected fiber
and the complete original preselection set:

```math
|\mathcal A_\ell\cap\mathcal P_2|\le81730,
\qquad W(\mathcal A_\ell\cap\mathcal P_2)<81730,
```

```math
W(\mathcal A_\ell\setminus\mathcal P_2)>c_0x-81730.
```

The fixed fallback is correctly $144504340/17>8500255$. Its F is the
original selected lower $145893750/17$, not the distinct trimmed lower.
The analogous preselection complement follows from its separately
reviewed lower and the same one dictionary cap, without adding budgets.

## 2. Same heavy group and preserved matching — ACCEPT

The accepted strict source-oriented cell fixes the entire incoming
mechanical54 factor. Its cut set includes all discontinuities of the
displayed floor differences. The inherited original trim excludes the
cut sources; no new loss or endpoint allowance is needed. Consequently
the existing actual G has at most 1486 profile vertices.

Retain the original matching $\mathscr M$, whose cardinality is **at least**
5778 and whose total original later-endpoint weight exceeds 5664. Do not
truncate it to exactly 5778 pairs. Endpoint disjointness makes the number
of removed pairs at most the number of profile vertices, even when a
removed pair has two such vertices.

Every removed later endpoint remains in the same height-h G and has
weight below $2^{-h}$, regardless of whether the profile violation was
at its earlier or later endpoint. Thus the unchanged submatching obeys

```math
|\mathscr M^*|\ge4292,\qquad
\sum_{(s,t)\in\mathscr M^*}w_t
>5664-1486\,2^{-h}\ge4178.
```

Both endpoints of every retained pair lie outside $\mathcal P_2$.
The original phase, duration, exponent-total and unobserved-middle
properties remain pointwise true. There is no new G, source selection,
pigeonhole or matching extraction. Chronological intervals may still
overlap; endpoint disjointness does not permit summing their middle costs.

## 3. Strongest prior and semantic limits

The exact MAPLE6/01 source at blob
f61848b563441bacd6cffbffda67a67dddfb74dc §4 already states relative-profile
injection and explicitly identifies it as a reformulation of FR03-R4.
Its §8 records independent acceptance of that section. The present delta
specializes its dictionary and safely deletes incident pairs from an
already compulsory matching. The auxiliary's bounded novelty wording
and attribution are appropriate.

**RESTRICT:** being outside this narrow incoming profile does not force a
nonflat outgoing packet or a prescribed number of incoming changes.
The profile can fail by visiting another height or by having more elevated
sites. OAK's marked native incoming windows already fail this narrow profile
while keeping flat outgoing packets. No root, selected length or cycle
is excluded; no image-capacity upper or additional mass resource follows.

## 4. Proposed application to the corrected pulse support — ACCEPT / RESTRICT

This is a separate dependent comparison requested by the parent, using
the corrected pulse support reviewed in [review_pulse_delta.md].

Away from a high gap's first 56 departures, each eligible plateau reset
has source height zero and an incoming54 trace consisting of zeros and
at most two isolated height-one sites. Pulse starts are at least 40 apart,
so a 54-site predecessor interval cannot contain three such elevated sites.
These resets lie in $\mathcal P_2$. The unchanged low gaps and final
ascents fail the short-run test. The head, fixed windows and high-gap
initial fringes therefore bound all eligible sources outside this profile
by $29N+62$, using the same half-open and seam conventions as the earlier
support proof.

If global native incoming-word injectivity is added, the profile portion
has weight below 81730. Hence on a compatible component, or in the same
mean representation retaining that necessary profile upper,

```math
W(\widetilde{\mathcal M}_+)<29N+81792<T/3,
```

with the corresponding expectation statement for a mixture.
The last comparison uses the actual $T>B_*$: the weaker $T>20000$ used
elsewhere would not suffice for this larger constant. This contradicts
the original preselection mean lower at the prescribed mean total.

**RESTRICT:** the unmodified formal pulse components are not asserted to
have native incoming-word injectivity or ordinary integer unobserved states.
The result rejects that support after the additional native dictionary
condition is retained. It does not reject all formal hull completions,
prove native attachment, or contradict the pulse repair's expressly formal
mean compatibility before this extra condition is added.

## 5. Exact premise pins and resources

| Source | Exact Git blob |
|---|---|
| Reviewed profile auxiliary | 54b3ebb77f670e55d5516eac343bf0d7cf2ecd28 |
| Corrected pulse auxiliary | 8779e1ac346c694763e9fa2e9d4f35abcde3b1cf |
| ASH7/02 recovered preselection destination | e58f74a4dc50e94236ccdc02d3377566d643342d |
| FR03 results | d8d37cefd34418db592c8c6b9101618cac0e3e46 |
| FR04 results | 7a71a7c90c2973d10769afacb71fe3ffbb05c642 |
| FR05 results | ea9a2907295bac758170fd6421dd9e4d02934bba |
| MAPLE6/01 relative-profile proof/review | f61848b563441bacd6cffbffda67a67dddfb74dc |
| PINE6/10 same-G matching | ef8f4ca6e112fbe5b7bca10fab401281495e4f55 |
| MAPLE6/02 same-group infrastructure | dff40502e70896a5b45342c70581aa6668edeca3 |
| MAPLE6/03 assembled review receipt | f1aad177e206cf9bb7412be1206c5259f4f83c23 |

The exact MAPLE6/01 and PINE6/10 remote sources were inspected for the
profile and matching clauses; local source-cache hashes were not substituted
for their remote pins. This review covers the new specialization and
conjunction, not a fresh independent proof of every imported theorem.

**Resources:** analytic source review only. No numerical execution, profile
enumeration, arithmetic script, word/trajectory scan, finite-certificate
replay, installation, formal check or remote write was performed.
