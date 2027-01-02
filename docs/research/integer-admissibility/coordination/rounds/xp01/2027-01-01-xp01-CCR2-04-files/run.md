# XP01 · CCR2/04 · run record

Reading of the pairs group's sharper interval (GORGE2/01 run B, with A; CAIRN1/07). Limits per run: 30 minutes wall time, 8 GiB virtual memory (capped by the shell), exact integer arithmetic. Python 3 with numpy, one process. Commands name only files in this directory.

## Run R7 · recorded 2027-01-01, 19:16 Pacific, before it ran

**Purpose.** Recompute the twelve inputs of run B, and their intersection, with a program of my own (`shellcheck.py`). I read `shell.cpp` for its definitions only: the fold, the step equation, the floor average, the prices and the two formulas for the $q$ endpoints. The implementation is mine, in numpy.

**Definitions, as in B.**
- *Folded states:* $(g,z)$ with $0\le g\le13$, $|z|\le131072$, and $z\ge0$ at $g=0$; $(g,z)\mapsto(-g,-z)$ when $g<0$, or when $g=0,z<0$.
- *Step:* $f\equiv z+e\pmod2$, $h=g+f-e$, $c=e+\max(h,0)-g$, and $2z'=3^cz+3^{\max(-h,0)}f-3^{\max(h,0)}e$.
- *Absorbing:* fusion at $(0,0)$, sign at $(0,1)$, exit when $g>13$ or $|z|>131072$.
- *Value iteration:* 1600 layers of the floor average of the two successors, in units $D=2^{31}$, for the fusion, sign and exit masses. The start values are those at $(0,1)$ in the layer computed before it is reset.

**Report.**
- The step lines every 32 layers and at 1600.
- For each height $10,\dots,13$ and radius $32768,65536,131072$, the retained and skipped port counts and the two extreme prices with their first witnesses. At positive gap the ports exclude $3\mid z$; ports with exit numerator $D$ are skipped.
- The twelve $q$ rows and their intersection.
- The corners of $E_{+1}N_-$ in exact rationals, with $s$ from A.

**Comparison.** Against `shell.csv`, line by line.

**Control.** The start numerators must be 556510300, 1240628012 and 350345299, as B's record requires.

**Command.** `python3 shellcheck.py`

**Stop rule.** A failed evenness check or a wrong control voids the run. Any disagreement with `shell.csv` is reported as found.

### Outcome, appended 19:22

- **Run.** Started 19:16:51 and ended 19:19:27 Pacific, 156 s. Exit 0. No odd numerator.
- **Control.** The start numerators are 556510300, 1240628012 and 350345299, as required.
- **Comparison.** Lines 1 to 151 of [R7.out](R7.out) are identical to GORGE2/01's `shell.csv` (checked with `diff`). That covers every step line, port count, skip count, extreme price and witness, and all twelve `q` rows.
- **Intersection.** $578071368\le 2^{31}q\le586152914$.
- **Corners.** $1.1687767065\le E_{+1}N_-\le1.1960248842$. The floor and ceiling at $10^{-6}$ are 1168776 and 1196025.
- **Use.** [CCR2/04](../2027-01-01-xp01-CCR2-04-rev.md) §1.
