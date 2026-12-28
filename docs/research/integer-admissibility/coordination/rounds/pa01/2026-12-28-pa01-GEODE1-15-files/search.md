# GEODE1 / 15 · Source record 28 December 2026

[Review](../2026-12-28-pa01-GEODE1-15-rev.md). PA01 wave 5. Read against BI01's 14:46 addendum, CLDC1/05 §4, COPPER1/07 and the conjecture ledger, source cutoff 0c584c5b. Public web search, PDF text extraction and GitHub file and history reads. No code experiment or local proof build. See [13](../2026-12-28-pa01-GEODE1-13-files/search.md) and [14](../2026-12-28-pa01-GEODE1-14-files/search.md) for the other digit-change searches and formal coverage.

## What was checked

- **§1.** Original [Erdős](https://www.renyi.hu/~p_erdos/1936-06.pdf) pp. 197–198 and [Linnik](https://www.mathnet.ru/links/a9c68ca0f7ad2e91b77a99e6627d95d0/sm6119.pdf) opening and §§2–3 through MathNet, searching for basis, sequence, essential component. [Ruzsa chapter](https://www.math.cmu.edu/~af1p/Teaching/AdditiveCombinatorics/Additive-Combinatorics.pdf) searched by Erdős, Plünnecke and essential components, read Theorems 6.1, 7.1 and 9.1. [Ge–Lê](https://home.olemiss.edu/~leth/papers/essential_components.pdf) introduction and Theorems 1–2 for the density convention and stronger subsequence formulation. Original 1987 DOI route inaccessible. Ruzsa 1999 and the original Plünnecke text not read. Checked the scope statement in the [Davis Ge–Lê README](https://github.com/1337isnot1337/solved-conjectures/blob/51cd11474c900c1a58f1b05f565aad164cea153a/results/ge-le-essential-components/README.md), no theorem of that project used.
- **§§2–3.** Read the [Davis note](https://github.com/1337isnot1337/solved-conjectures/blob/51cd11474c900c1a58f1b05f565aad164cea153a/docs/erdos-essential-component-research.md) under half density, Fourier criterion, binary digit condition. [Gómez README](https://github.com/machbel/erdos-1146/blob/e957d34e9a51a6f660a0cec86cba18e356e8bee6/README.md), [PROVENANCE](https://github.com/machbel/erdos-1146/blob/e957d34e9a51a6f660a0cec86cba18e356e8bee6/PROVENANCE.md), notes/near_converse.md, digit_reduction.md, cyclic_reformulation.md, k2_wraps.md and the referee reports for digit reduction and cyclic reformulation. Compared exact statements by number including N1–N3, Lemma 2.1, Lemma Q, O1/O6, A/B and errata. Also checked scope in beyond_loglog, gap_examples, gamma_converse, k2_conditional and kazhdan. The answer only uses the stated implications and their hypotheses. Read Lean declarations via [Axioms](https://github.com/machbel/erdos-1146/blob/e957d34e9a51a6f660a0cec86cba18e356e8bee6/lean/Axioms.lean), Lemma1, TwoAdic, RowsColumns, Reduction and [ResidueCounts](https://github.com/machbel/erdos-1146/blob/e957d34e9a51a6f660a0cec86cba18e356e8bee6/lean/Erdos1146/ResidueCounts.lean). File histories give 7c31f971 for Axioms and 857322be for near_converse (21 December UTC), 641d88fb for digit reduction, its referee, the cyclic referee and wraps (22 December), bed163d0 for PROVENANCE (23 December). The header errata and provenance record supersede stale statements about lack of referee passes lower in the files.
- **§4.** [Erdős–Lewin](https://www.brand.site.co.il/riddles/201507a_files/2153618.pdf), definition and Proposition 1. The [1998 publisher record](https://www.tandfonline.com/doi/abs/10.1080/00029890.1998.12004921) supplied metadata in search. Direct article and ePDF failed. [Lagarias](https://websites.umich.edu/~lagarias/doc/3x%2B1bib.pdf), entry 28, supplied the secondary statement, searched for Blecksmith and 3-smooth. [Halbeisen–Hungerbühler manuscript](https://user.math.uzh.ch/halbeisen/publications/pdf/collatz.pdf) compared with [journal text](https://www.math.ch/norbert.hungerbuehler/publications/Optimal_bounds_for_the_length_of_rational_Collatz_cycles.pdf), §2, parity, pseudo-cycles, Lemmas 1 and 2. No claim about a theorem number in the unread original or priority for the formula. No result transferring unrestricted representability to cycle divisibility located in the searches below.

## Queries

- `Erdos problem 1146 3 2 binary digit changes Ruzsa least size of an essential component Plunnecke Linnik Erdős paper`
- `Erdős 1146 digit changes Davis Lopez essential component solved conjectures github aiXiv Hexagon arxiv rStation`
- `"essential component" least size Ruzsa Linnik Plunnecke log x erdos pdf additive basis`
- `Ruzsa "essential components" least size sequence essential component log x Erdős integers pp 147 PDF`
- `Erdos Lewin D-complete numbers no term divides another Blecksmith McCallum Selfridge 3-smooth representations pdf`
- `collatz parity vector numerator 3-smooth representations no term divides another 2^a3^b cycle Simons Lagarias Wirsching`
- `"Erdős" 1146 essential component site:arxiv.org OR site:aixiv.online OR site:hexagonmath.org OR site:rstation.ai`
- `"digit changes" powers of three odd multiplier site:hexagonmath.org OR site:rstation.ai OR site:aixiv.online OR site:arxiv.org`
- `site:erdosproblems.com 1146 essential component {2 3}`
- `site:github.com 1146 Erdős essential component digit changes Lopez Davis solved proof Lean`
- `Erdős essential component bases theorem inequalities additive number theory Schnirelmann Theorem Linnik Plünnecke site:renyi.hu OR site:ramanujan.math.trinity.edu OR site:arxiv.org`
- `Ruzsa Essential components thin Schnirelmann density Linnik Plunnecke necessary log pdf P. Erdős nonbasis essential components`
- `site:arxiv.org 3 smooth representations double base cycle equation Collatz parity vector numerator exponents`
- `site:rstation.ai collatz 3-smooth integers antichains 2 3 cycle numerator exponential sum`
- `site:hexagonmath.org OR site:aixiv.online Collatz 3-smooth representations cycle numerators parity`
- `"3-Smooth Representations of Integers" Blecksmith pdf Selfridge number theorem terms`
- `"3-smooth representations" collatz "divides" McCallum PDF Erdős Lewin site:arxiv.org OR site:math.colgate.edu OR site:niu.edu OR site:maths.org`
- `Linnik essential component 1942 addition of sequences statistics Schnirelmann 'Linnik' 'essential component' log growth Ruzsa theorem number Ge Le`
- `"Линник" существенная компонента Шнирельмана не базис 1942 pdf Линника`
- `"3-Smooth Representations of Integers" -Lagarias "Selfridge" "Collatz" pdf Blecksmith filetype:pdf`
- `"3-Smooth Representations of Integers" Blecksmith article 1998 site:jstor.org OR site:maa.org OR site:math.niu.edu OR site:researchgate.net`
- `"3-smooth representation" "3x" iterates 1 Blecksmith powers of three Theorem`
- `site:arxiv.org parity vectors 3x+1 formula rational 2^n - 3^k cycle numerator positions 2^{d} 3^{k} Böhm Sontacchi theorem`
- `Collatz parity cycle numerator 3-smooth representation term no divides another "3-smooth" Lagarias Böhm`
- `"Ruzsa" "Essential components" 1987 Theorem 2 arbitrarily thin log 1+o(1) essential component pdf`
- `Schnirelmann "Linnik" "essential components" log Linnik 1942 cardinality Ruzsa density 1 + epsilon log x number theory`
- `"On the arithmetical density" Erdős Acta 1936 PDF basis 197 200 renyi`
- `Plunnecke 1970 addition theorem Erdős basis Schnirelmann density Inequality Ruzsa chapter 4 theorem 77 pdf`
- `Halbeisen Hungerbuhler 3x+1 cycles parity vector generating rational formula fixed point 2^l 3^n Theorem 1 pdf`
- `site:arxiv.org 'Böhm' 'Sontacchi' formula rational cycles 3x+1 parity positions num 3^k`
- `site:arxiv.org "3-smooth representations" Collatz conjecture Collatz parity integers`
- `"3-smooth representations" "cycle" 3x+1 Collatz representation powers two iterate 1 Collatz equation map cycle formula numerator`
- `site:github.com "3-smooth representations" 3x+1 Collatz cycle equation`
- `site:mathnet.ru On Erdos's theorem addition numerical sequences Linnik Mat Sb 1942 essential`
- `site:math.cmu.edu "essential components" Plünnecke additive combinatorics Ruzsa Theorem 6.1`
- `Plünnecke basis theorem Schnirelmann density 1970 inequality Erdős additionstheorie "Theorem 77" essential components pdf`
- `Plünnecke ''additionstheorie'' 1970 monograph pdf Theorem 77 H. Plünnecke essential components Theorem 7.1`
- `"3-Smooth Representations of Integers" 105 1998 pdf Selfridge 529 "Blecksmith" Jstor stable`
- `"Blecksmith" "3-Smooth Representations of Integers" math Northern Illinois university edu d-completeness pdf`
- `"3-smooth" representation "Collatz" cycle numerator preprint antichain aiXiv Hexagon site:rstation.ai OR site:hexagonmath.org OR site:aixiv.online`
- `"3-smooth representations" arithmetic "3x+1" powers Collatz integer cycles BMS paper site:arxiv.org OR site:github.com`
- `"3-smooth representations" conjecture Lagarias site:erdosproblems.ai`
