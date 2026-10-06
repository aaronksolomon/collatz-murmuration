# Zenodo V1 Metadata

Status: DOI reserved, upload files verified, and rights selection confirmed;
author preview pending

This sheet is derived from the canonical v5 manuscript and the audited arXiv
handoff. Recheck it against the Zenodo deposit preview before publication.

## Basic information

| Field | Value |
|---|---|
| Digital Object Identifier | `10.5281/zenodo.22220729` — assigned to the active draft, not yet published |
| Resource type | Publication |
| Publication type | Preprint or working paper; choose the closest current Zenodo option |
| Title | Polynomial Boundary Coordinates for Collatz Cycles |
| Publication date | 2026-08-28, subject to author confirmation |
| Version | 0.11.2 |
| Language | English |

## Creator

| Field | Value |
|---|---|
| Family name | Solomon |
| Given names | Aaron Kyle |
| Affiliation | Leave blank unless the author chooses a current affiliation |
| ORCID | Pending; leave blank if none is supplied |

## Description

```text
This paper studies when a prescribed pattern of odd and even steps could describe a positive integer cycle of the shortcut Collatz map, which sends an even integer x to x/2 and an odd integer x to (3x+1)/2. A binary parity word of length n containing u symbols equal to 1 always determines a rational periodic orbit. The central question is how the arrangement of those 1-symbols affects whether every value in that orbit is an integer.

The main construction applies when u<n<2u, 2^n>3^u, and n and u are coprime. Each cyclic parity pattern is compared with a balanced reference pattern having the same length and the same number of 1-symbols. Coprimality selects a unique cyclic rotation for which the cumulative number of 0-symbols never exceeds that of the reference pattern. The nonnegative differences between the two cumulative counts record the original parity pattern without loss.

The u positions corresponding to odd steps are then reordered according to their modular contribution to the usual Collatz numerator. Because n and u are coprime, this reordering has no collisions. A difference of height h is assigned a power-of-two weight 2^(M-h), where M is the maximum difference. These weights form a profile polynomial V_L. Multiplying V_L by X-1 and reducing with the relation X^u=2 gives a sparse boundary polynomial Q_L. Its number K(L) of nonzero coefficients is exactly the number of maximal constant runs in the reordered weighted profile.

The rational orbit consists entirely of integers exactly when Q_L is divisible by 2X^(n-u)-3 in the ring Z[X]/(X^u-2). When this divisibility holds, the quotient recovers the odd entries of the orbit and every coefficient of the quotient is nonzero. Combining the resulting coefficient recurrence with bounds on the size of Q_L and an explicit estimate for n log 2-u log 3 proves that every hypothetical nontrivial positive cycle satisfying gcd(n,u)=1 must obey K(L) >= sqrt(log_2 3) sqrt(u)-C(1+log u)^2 for an absolute constant C>0. In particular, its reordered profile cannot have boundary complexity below the square-root scale.

The paper also gives coordinate proofs for two exclusion results. Apart from the trivial cycle, the balanced reference pattern cannot encode a positive integer cycle, and neither can any pattern obtained from it by one adjacent interchange 01 -> 10. The latter exclusion is proved for all 1<=u<n with 2^n>3^u, without assuming that n and u are coprime.

Status: working paper; not peer reviewed. This is human-directed, AI-generated mathematical research. The sole human author is responsible for the released claims, exposition, and citations. A Lean formalization is planned and will be linked as a separate research object when available.
```

> **A finite parity word determines a rational periodic orbit of the shortcut Collatz map; the difficult question is when that orbit is integral.** This paper recasts that question as exact factorization of a sparse polynomial boundary.

Write `n` for the length of the parity word and `u` for its number of odd steps. The main construction treats the coprime case of a hypothetical positive cycle: `u < n < 2u`, `2^n > 3^u`, and `gcd(n,u) = 1`. Compare the word with the balanced reference pattern having the same `n` and `u` (the upper-Christoffel word). Among the cyclic rotations that begin with an odd step, exactly one has accumulated no more even steps than the reference at each odd phase. The resulting nonnegative differences form the **bridge** `L` and retain the complete parity pattern.

Next, put the `u` bridge heights in the arithmetic order determined by their contributions to the Collatz numerator. Coprimality ensures that every position occurs exactly once. If `M` is the largest bridge height, replace each height `h` by the power-of-two weight `2^(M-h)`; these weights are the coefficients of the profile polynomial `V_L`. Multiplying by `X-1` and using the relation `X^u=2` records every change of weight in a sparse boundary polynomial `Q_L`.

**This coordinate is lossless:** `Q_L` determines the original cyclic parity class. Its number `K(L)` of nonzero coefficients is exactly the number of maximal constant runs in the reordered weighted profile.

[![Power-of-two weighted profile with three constant runs and its sparse boundary polynomial](https://aaronksolomon.github.io/collatz-boundary/assets/profile-boundary.png)](https://aaronksolomon.github.io/collatz-boundary/)

*Illustrative nonintegral example: three constant runs in the reordered profile produce three nonzero boundary coefficients.*

**Exact arithmetic criterion**

```text
integral realizability
    <=> there is a unique integral reduced C_L such that
        Q_L = (2X^(n-u) - 3) C_L
        in Z[X]/(X^u - 2)
```

An explicit companion quotient recovers the positive odd entries of the orbit, while every coefficient of `C_L` must be nonzero. Thus a boundary with only `K(L)` nonzero coefficients must generate an arithmetic quotient with all `u` coefficients present.

**Main consequences**

1. **Square-root obstruction**
   - Every hypothetical nontrivial positive cycle in the coprime setting satisfies
     `K(L) >= sqrt(log_2(3)) * sqrt(u) - O((log u)^2)`.
   - Unlike block and descent counts, this complexity is measured after arithmetic reordering rather than in the original parity or orbit order.

2. **Closest-pattern exclusions**
   - The balanced reference pattern itself (the zero bridge) cannot encode a nontrivial positive integer cycle, recovering Knight’s high-cycle exclusion.
   - Every pattern obtained from that reference by one internal `01 -> 10` interchange is also excluded throughout `1 <= u < n` and `2^n > 3^u`, without assuming coprimality.

> **The remaining algebraic question is concrete:** which sparse boundary polynomials satisfy the displayed divisibility criterion while producing a quotient with no zero coefficients?

**Project and status**

- **Project:** [Polynomial Boundary Coordinates for Collatz Cycles](https://aaronksolomon.github.io/collatz-boundary/)
- **Status:** *Working paper; not peer reviewed. No proof of the Collatz conjecture is claimed.*
- **Provenance:** *Human-directed, AI-generated mathematical research.* The sole human author directed the work and accepts responsibility for the released claims, exposition, citations, and disclosure. The manuscript documents system roles and verification procedures.
- **Formal verification:** Selected results are planned for formalization in Lean and will be linked separately.

## Keywords and subjects

Suggested keywords:

- Collatz conjecture
- 3x+1 problem
- parity vectors
- Collatz cycles
- Christoffel words
- polynomial boundary coordinates
- arithmetic dynamics
- Diophantine approximation

Suggested MSC 2020 subjects:

- `11B83` — Special sequences and polynomials
- `11D61` — Exponential Diophantine equations

## Rights

The current public companion states that the article, abstract, figures, and
substantive scholarly prose are copyright © 2026 Aaron Kyle Solomon, all
rights reserved, and are outside the companion software's GPL licence.

Zenodo selection confirmed by the author on 2026-08-31:

- no Creative Commons or other content licence selected; and
- rights statement selected as **Copyright authors 2026**.

Do not apply the computational companion's `GPL-3.0-or-later` licence to the
paper or its figures.

## Related works

The public companion is synchronized to manuscript `0.11.2`. Add it as a
related work:

```text
https://github.com/aaronksolomon/collatz-boundary
```

Use relationship **Is supplemented by** and resource type **Software**. Leave
alternate identifiers blank. The project website is a presentation surface
for the same companion and need not be entered separately.

Later add:

- the arXiv identifier when assigned;
- a separate software DOI if the computational companion receives one; and
- the Lean repository and Palomar IDs only after those objects exist.

## Upload set

Preferred compact filenames:

```text
collatz-boundary-v0.11.2.pdf
collatz-boundary-v0.11.2-source.zip
profile-boundary-1000.png
collatz-boundary-v0.11.2.sha256
```

The DOI-bearing PDF and source archive have been rebuilt. The clean source
build passed with 53 pages and two XeLaTeX passes. Upload all four files from
`output/zenodo/`; the checksum manifest names the flat Zenodo filenames.

Verified SHA-256 identities:

```text
d0f85af57613b27fc71a801036d305e1aa2e927e3fb0a1e253fbad5fbf446e81  collatz-boundary-v0.11.2.pdf
662eb3a6437f9e0b1deeb60736987a0b9923ca085fee883447366b9696acbf75  collatz-boundary-v0.11.2-source.zip
```

Do not upload working data, notebooks, private provenance records, prompt
history, post-manuscript research, or the private repository source tree.

Display derivative for upload and use in the formatted description:

```text
output/zenodo/profile-boundary-1000.png
1000 x 416 px
```

This image may be added to the Zenodo record as a fourth archival file so the
description editor can insert it from the record's same-origin file list. It
is rebuilt with Figure 2 by
`tools/generate_manuscript_v5_intro_figures_v2.py`.

## Final author-controlled fields

- [x] Confirm DOI `10.5281/zenodo.22220729` on the active Zenodo draft for manuscript embedding.
- [x] Prepare the public 53-page production PDF as the archival format.
- [ ] Confirm manuscript version `0.11.2` and release date `2026-08-28`.
- [x] Prepare PDF, source archive, and checksum manifest for upload.
- [x] Retain copyright with no content licence; select **Copyright authors
  2026**.
- [ ] Supply an ORCID or affiliation only if desired.
- [ ] Preview and publish the exact hashed files.
