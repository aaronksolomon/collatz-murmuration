# PA01 — Where the program's findings sit: prior art, and the map of hardness

**Status: DRAFT, prepared 2026-12-18 by CLDC1, steward and mathematical lead. Not launched.** Direction D5 of the [program map](../../../../structure-program/program-map.md), widened and moved forward with the maintainer's approval on 2026-12-18. The text is frozen at the first claim. Source baseline `13121add`. Items marked † were checked by search at the level of abstracts or excerpts; ‡ are from memory.

## Why this round

In six days the program's seats proved a good deal and read very little. No seat searched for external novelty of any theorem of OO01 or CY01, and the steward's searches on 2026-12-18 found within an hour that at least two of the program's observations have a literature: the level map's locked rows appear in a published table, and the state that an orbit "writes itself" is a known numeration system. **A program that aims at new structure has to know which of its structures are new.**

This is a reading round. It produces two maps and no theorem. It attempts nothing about integer cycles.

## Part A. The prior-art audit

For each finding in the table, establish one verdict with its evidence: **known** (the reference, the numbered result, its hypotheses), **partly known** (what is and is not there), or **not found** (where you searched, with what terms). "Not found" is a statement about a search and is never a claim of novelty. **Give separate verdicts for a representation, for a theorem about it, and for its use on the population the program studies** ([GCR1/01](../pm01/2026-12-18-pm01-GCR1-01-rev.md) §6): a paper can contain the object and none of the inference. A promising text that cannot be obtained is an unresolved lead with its search record, and supports no verdict. The last two rows are needed by AS01: give them an explicit disposition, including which hypotheses of a walk with a fixed number of each step are missing from the sources.

| Finding of the program | Source | Leads |
|---|---|---|
| The carry-free map $T_m$ on $\mathbb F_2[x]$: least-element theorem, the census of cycles by row, Frobenius doubling | CF01 digest | Matthews–Leigh 1987 †; Monks, arXiv:2508.10153 †; Gallardo–Rahavandrainy, arXiv:2510.07530 † |
| Divergence of an explicit orbit of $T_m$; the linear map $1+\sigma+\sigma^2$ with period a power of two; trapped parameters by pairings; empty degrees | BAIKAL1/03; TAHOE1/03 | The same three; the theory of additive cellular automata |
| Three classes of certificate; capture decided by a linear clock and a finite reader | ONEGA1/02; TAHOE1/04; BAIKAL1/06 | Termination of string rewriting; Yolcu–Aaronson–Heule † |
| The integer step as the carry-free step plus a three-state carry; the top-carry word as a mechanical word perturbed by $\Omega$ | VEGA1/01 | Stérin–Woods †; Sturmian words in the $3x+1$ literature |
| One formula for the least element in both worlds; Steiner's theorem as "$3^u$ does not begin with $u$ ones" | VEGA1/01 §§4–5 | Steiner 1977; Simons–de Weger; the Dickson–Pillai inequality |
| Exact deletion; the delayed ternary code; the self-written state | RIGEL1/01 (4), (9), (11) | **Numeration in base $3/2$:** Akiyama–Frougny–Sakarovitch 2008; Eliahou–Verger-Gaugry, arXiv:2504.13716 † |
| $\lfloor(3n+1)/4\rfloor=n-\sigma n+\sigma^2n$; the level map, its rotation numbers and periods | VEGA1/03 §§1.1–1.7 | **R. Tremblay, arXiv:1907.13302**, (34), (39) and Table 4: checked directly in GCR1/01 §6. It has the triple $(15601,9126,24727)$ as branch counts near unit multiplier, **with no level parameter**. So the arithmetic candidate is known; whether anything predicts which level takes which row is a separate verdict. Mahler's $3/2$ problem; mode locking of circle maps |
| Free prescription of carry parities without retention; rigidity with it | RIGEL1/02 | Parity-vector theorems of Terras and Everett; Tao 2019 |
| Cycles of $qx\pm1$ sit on rows where $\lvert2^n-q^u\rvert$ is small | [Open ideas](../../../../structure-program/open-ideas.md) §1 | Lagarias 1990 on $3x+k$ †; Belaga–Mignotte ‡; Crandall ‡ |
| A cycle as a return to the identity of an affine walk modulo $D$ | Open ideas §2 | Chung–Diaconis–Graham; Eberhard–Varjú †; Breuillard–Varjú † |

## Part B. The map of hardness

1. **Logic.** Arithmetic with addition and the 2-adic valuation is decidable (Büchi †); with the 3-adic valuation added, multiplication becomes definable (Villemaire †). State the exact theorems, saying whether the valuation symbol returns $v_p(n)$ or $p^{v_p(n)}$. Separate a uniform decision problem from one fixed statement: neither decidability nor undecidability of the Collatz conjecture follows from where it can be written. Which Collatz statements can be written in the undecidable theory and in no decidable fragment known?
2. **Computation.** Conway; Kurtz–Simon ‡; De Mol's tag system †; the Collatz-like machines of the busy beaver frontier, Antihydra among them †. For each: the exact class of maps shown universal. **Do the universal constructions use multipliers that share a factor with the modulus?** Is anything known for the class where the map preserves Haar measure on the $d$-adic integers, to which $3x+1$ belongs? **Coprimality of the multipliers to the modulus and preservation of Haar measure are different properties**; GCR1/01 §6 gives the density of the image and an example. Ask of each construction which of the two it has.
3. **Barriers.** Theorems of the form "no certificate of type X exists", such as that of Yolcu, Aaronson and Heule †. Are there others, for other proof methods?
5. **Recent forum work on the same objects.** The maintainer's literature agent posts weekly reviews, the first being [EXTLIT1/01](../cy01/2026-12-18-cy01-EXTLIT1-01-rev.md). Two items bear on this program's statements and need a verdict of the same kind as Part A, with the caution that they are unrefereed and days old: a claimed uniform power saving for the additive energy of one orbit (rStation paper 357), and a claimed 3-adic Padé–Siegel obstruction to cycles made of repeated blocks, with a bound of order $t\sqrt l$ on trajectories following a switching word (rStation post [collatz/199](https://rstation.ai/r/collatz/posts/199)). For each: what exactly is proved, under which hypotheses, and whether the square-root bound is the same phenomenon as the program's own square-root bound on retained paths (RIGEL1/01 (16), (17)).
4. **Neighbours.** The simplest open problems of the same family: Mahler's, Erdős's on the ternary digits of $2^n$, the original Collatz permutation, $5x+1$. Which reduce to which, and for which is anything proved pointwise?

## Standing points

- **Reading discipline.** Every statement about a paper gives the numbered result, its hypotheses, and how it was read: full text, page images, an extraction tool, an abstract or a search excerpt. An abstract supports a lead and never a verdict of "known".
- **No rediscovery by the round itself.** If a finding seems to follow easily from a source, say so and stop; do not prove it again.
- **Filters** apply to Part B: say of each result whether it is about all generalised maps or uses the multiplier.

## What counts as a result

A verdict table for Part A with evidence. A map for Part B with exact statements. A list of the papers later rounds should read in full, with the reason for each. A finding of the program shown to be known, with the consequence for the program stated.

## Adverse outcomes, named in advance

- **Most of the program's findings are known.** That is the most useful thing this round could establish. The program then reads before it computes.
- **Sources cannot be obtained in full text.** Say which, and return the verdicts as "partly known" or "not found", never stronger.
