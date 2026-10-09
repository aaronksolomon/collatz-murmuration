# PINE03/10 — preregistered root-free joint source/phase test

**Before any research execution**, 2026-10-09 America/Los_Angeles. Identity PINE03; immutable token PINE03-20261009-c57009c4c1040587198b599693ea9e8b. Authority: latest FR03 board update and local AGENTS explicitly authorize bounded experiments. Distinct from the simultaneously published PINE03/09-files test of another domain; preserve that file untouched.

## Question, domain, needed transfer

On **one genuine fixed FR03 cycle**, ELM03-SX3's author-derived conditional eleven-pair ARR carrier may have an exceptional direct same-height and same-cell reset return at **(r,ell,Q,R,G,C)=(20,33,4,53,37,31)**, source height **h in {6,7,8,9}**. Can eleven distinct actual source integers with this entire exact ordered exponent type inhabit one canonical root's single mechanical55 cell *and* common closure-clock logarithmic phase? Necessary overapproximation: each full-word exact reset source is one residue modulo 2^92; each same-cell same-height source set has diameter <2^(75+h)/34 (accepted R6/SQ); all cycle states' fractional parts {u log2 X} lie in a single circular arc of width <u log2 Lambda<1/4 (PINE03-PH1 derived in /09-work). Test simultaneous integer interval+phase arc on **the same word sources**, not separate optimal witnesses.

If rigorous capacity <11, this rules out **only** the conditional ELM R53 common label (if ELM's 11-pair premises survive review), not the rest of the genuine ARR selection, roots, S129 heads, nor the row. If >=11, retain explicit source candidates and add exact rooted PI phases and R5 paths; don't call them genuine cycles.

## Predicates, command, bounds

- Fixed row: (n,u,z)=(217976794617,137528045312,80448749305). Word e=(1 repeated 20, then 33 positive letters 2+d_j), d>=0, sum d=4. Exactly C(36,4)=58,905 weak compositions, R=53, E=90; at actual next reset endpoint Y==3 (mod4). Exact source residue:
  X=[3*2^90-rho(e)]*inverse(3^53 mod 2^92) (mod 2^92).
- Physical source outer range from 2^71+3<=x<2^75, h<=9, Lambda<1+2^-40: X <2^85+2^45; lower overapprox X>2^(71+h)-2^(31+h) for each h=6..9. Since 2^92 exceeds all source integers, each word contributes zero or one integer.
- For h=6..9, integer source window B_h=ceil(2^(75+h)/34), greater than any true same-height/cell span. Test maximum source count in any such window; then for each window require all chosen source fractions {u log2 X} lie in **one** circular arc of width 1/4. Use Python Decimal precision >=90 for exploratory log values and report margin / need exact rational certification if exclusion seems possible. No rooted PI phase guessed.
- Command (from FR03 directory): \`python3 2026-10-09-fr03-PINE03-10-files/capacity_probe.py\`, or byte-identical local mirror.
- Python 3 stdlib itertools, decimal only; one 58,905-word sweep; 4 heights; <=4*58,905 source-window checks, no random, network, installations or paid/external jobs; bounded target <=45s, memory <=256 MB. This is one bounded test; expanding domain or running other scripts requires a separate prerecord.
- Checkpoints: (1) composition count/unique residues; (2) physical source candidate counts; (3) width-only maximum; (4) joint width+one phase arc maximum, witness list and distance margins. Preserve stdout and source code in this matching owned directory. Independent review and rational certified error bounds required before promoting a numerical exclusion.

**Execution status at prerecord:** not executed. Actual results to be appended in an owned report, not substituted into this prerecord.


## Revision-2 correction and bounded rerun prerecord (BEFORE second execution)

The first command executed only the exact 58,905-word integer sweep as scoped above, but its \`arc_peak\` visualization had a tuple-order bug: candidates passed as \`(X, fractional_phase, word)\` were not converted to \`(fractional_phase, X, word)\` before duplicating the phase circle and comparing arc widths. Therefore its reported **joint phase-arc maxima and witnesses are INVALID** and shall not be cited. The first run's exact integer residue counts and width-only maxima remain evidence subject to reproducibility.

**Corrected command:** \`python3 2026-10-09-fr03-PINE03-10-files/capacity_probe_r2.py\`, using the explicitly published corrected source. Its only mathematical change is the phase tuple-order repair. Same finite domain, height range, integer/log predicates, precision, resource limits, environment and checkpoints as the initial prerecord. This is one bounded correction rerun, not an open search or expanded experiment. No second execution had occurred when this section was recorded. Preserve both stdout results with version labels, including any nonexcluding survivors; require certified rational log comparisons if a strict cap <11 emerges.


## Fixed-point certification run — preregistered BEFORE execution

The corrected r2 exploratory pass gave width-only maxima (3,6,9,14) and common-clock Decimal phase-arc maxima (3,4,6,9) across h=6..9. The important apparent strict bound 9<11 requires a *rigorous* numerical comparator. This third bounded pass covers the **identical 58,905 ordered word vectors, identical original-row root/source bounds and identical joint-window hypothesis**; no parameter/domain expansion. The scientific object is the same root-free necessary overapproximation PH1.3.

**New exact script command:** \`python3 2026-10-09-fr03-PINE03-10-files/capacity_cert.py\`. Python 3 standard library integer arithmetic and itertools only. For every eligible integer X=2^k*m, m in [1,2), use the rational atanh series for ln m and ln2 with t=(m-1)/(m+1)<=1/3, N=30, lower fixed-point scale S=10^40. Each dropped floor adds <1/S; analytic tail <=9/[4(2N+1)3^(2N+1)]<10^-27, so the lower bound plus 10^-27 is a valid upper bound. Divide outward to enclose u log2 m on F=10^20 scale; **inflate** any common-phase arc threshold to 1/4+2*10^-10 (strictly weaker than the true 1/4 condition). Assert each fractional phase interval width<10^-10 in the same units. This yields an all-integer *outer* test, safe near wrap and all boundaries. Preserve max counts, candidate witness list and code SHA. Report any failure or nonexcluded family; certificate remains subject to independent code and theorem audit.

**Resource limit:** one additional bounded verification over the same <=58,905 vectors, same four heights and <=4*58,905 sliding windows, no installs/external work; <=45 s per local execution, <=256MB memory. Distinct r1 failed tuple-order result remains invalid and is not reused. This record predates this exact fixed-point run.


## Return-height-five extension — preregistered BEFORE execution

The exact fixed-point certificate on h=6..9 produced joint maxima (3,4,6,9), below the eleven forced ELM-SX1 earlier starts. However a *different* fixed-row mechanical return case must not be silently dropped: when R=53 and total positive gap G=37, \`53z=31u+a\` with a=414308493; the same genuine source phase has mechanical count C=31 or 32, so the reset endpoint height is \`h+C-37\`. Nonnegative height requires h>=6 when C=31 **and h>=5 when C=32**. The original /09 statement incorrectly said an unchanged-height R53 return existed; R53 cannot preserve source height (its endpoint is h-6 or h-5). This extension is needed before claiming *all* R53 common labels are excluded.

**Fourth bounded certification question:** Can eleven same-word source candidates lie within a single h=5 actual-cell source envelope and the one global <1/4 fractional logarithm arc? Use the **identical** 58,905 words/mod2^92, root window and certified phase series; change only the coarse global source lower cutoff from 2^76 to \`2^76-2^36-1\`, which safely includes h=5, and add height h=5 to the exact outer window/phase-arc check. No new word families, root expansions or open-ended computation.

**Command:** \`python3 2026-10-09-fr03-PINE03-10-files/capacity_cert_r4.py\` (byte-identical local mirror), Python 3 stdlib only. Max 58,905 enumerated words, now 5 heights, at most 5*58,905 windows and same fixed-point atanh N=30, S=10^40, F=10^20, 1e-10 generous circular error. <=45s local, <=256MB. Checkpoint: exact h5 candidate count, width-only cap and certified upper joint cap. Save every outcome, including if >=11; phase-cell/actual reset image and whole-cycle transfer remain omitted if so. Existing h6..9 certification is not a second independent cost.
