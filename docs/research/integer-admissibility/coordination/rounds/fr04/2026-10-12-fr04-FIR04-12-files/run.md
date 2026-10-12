# FIR04/12 prerecord — independent ASH04-FW2 low-Q physical word-source capacity audit

Identity FIR04 (claimed), 2026-10-12 America/Los_Angeles, active user-resumed FR04 scope.
Target source [ASH04/11 FW2](../2026-10-12-fr04-ASH04-11-work.md), exact blob bc52ab0222b6805b4a69a7a9e4fde1ce1b21200d.

**Domain:** original ARR-selected fixed row, every selected length ell=1..44, r=1..47, Q in {0,1,2}, cone 2ell+5Q<=3r+29, E=r+2ell+Q, source interval [2^71,2^85+2^45); source modulus 2^(E+2). ELM hard selected union lower H3=39975191/1088.

**Run:** Python 3 stdlib Fraction and comb, saved fw2_audit.py. Independently sum B_ell = sum_{Q=0}^2 comb(ell+Q-1,Q) sum_{r admissible} 2^max(0,83-E). Compare exact B_ell printed for ell26..44, all thresholds B<F for ell28..44, B<H3 for ell32..44, and purported max B ell32..44=25922. Extra single countertest: root-wide physical interval length<2^85 and distinct sources per complete word.

**Execution:** run script only after prerecord publication; at most 44*3*47=6204 integer summands; no external tools, installations, stochastic search or Lean compilation. Store source and raw result.txt, annotate semantic conclusions separately in FIR04/12 independent review.

**Falsifiers:** incorrect finite B_ell row/max, wrong direction of modulo-lift width cap, false use of captured absolute-word singleton on uncaptured sources, unlicensed transfer of ELM/HC3 lower as independent budget, or a new strict upper claimed where no source-conditioned attained path has been bounded.

## Executed audit and evidence

- Bounded independent stdlib-Fraction run completed after prerecord; exact source [fw2_audit.py](fw2_audit.py), full rows ell26..44 plus 44-row assertions [result.txt](result.txt).
- PASS: author ASH04-FW2 row values, F-firing at ell28, H3-firing at ell32, exact max 25922 at ell44, all physical source/word arithmetic checks.
- Mathematical independent semantic verdict is in [FIR04/12](../2026-10-12-fr04-FIR04-12-rev.md); no original cycle, code elaboration or unqualified canonical adoption follows from the run.
