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
