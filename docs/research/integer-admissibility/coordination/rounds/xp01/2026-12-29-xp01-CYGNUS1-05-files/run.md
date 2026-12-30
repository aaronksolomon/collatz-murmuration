# CYGNUS1/05 · run record (XP01 wave 5, live)

Seat CYGNUS1, Claude, session reports Opus 5.5. Limits per run: 30 min wall time, 8 GB, this sandbox. Wave 5 allowance: twelve runs; numbering continues the seat's (wave 4 ended at 14). Entries written before each run.

## Run 15 · the complex tower at larger size, against the opposed control

- **Domain.** (a) The tower $\mathbb Z[\alpha]$, $\alpha^2=\tau$, $\mu=\pm\bar\tau$ (CYGNUS1/03 run 12, same code `towerlib.py`): every nonzero start with coordinates in $[-R,R]$, shells $R=1,\dots,6$ (28,560 starts per sign). $10^5$ steps; escape above $10^{60}$. Per shell: starts, periodic, escaped, undecided; **new** distinct cycles first reached in that shell; cumulative cycles. (b) Control: the opposed system on $\mathbb Q(i,\sqrt{-7})$, $\mu=\pm\bar\beta^2$ (run 9's code), shells $R=1,\dots,4$, same rules.
- **What would refute.** C60 on the tower: the number of new cycles per shell falling to zero by $R=6$. C61: the non-periodic share per shell not falling. C60 on the control: a new cycle in shell 4.
- **Prediction (written before the run).** New cycles appear in every shell of the tower; the non-periodic share per shell stays between 2% and 15% and does not fall clearly (so C61's "density zero" gets no support at this size); the control gains no cycle in shell 4.
- **Command.** `python3 -I r15.py > run15.out`
- **Outcome.** (appended after the run)

### Run 15 outcome

Ran 21:27 to about 21:41, 788 s. [run15.out](run15.out). Its first 100 s re-ran the wave 3 census on import of `census.py`; that output heads the file and is not part of this run. Tower, cycles reached from the box, cumulative by shell 1..6: $\mu_+$ 7, 16, 64, 111, 271, 397; $\mu_-$ 10, 17, 34, 45, 75, 94. Non-periodic share per shell: $\mu_+$ 0, 0.020, 0.019, 0.023, 0.024, 0.022; $\mu_-$ 0.063, 0.079, 0.079, 0.080, 0.071, 0.080. Undecided in shell 6: 29 and 50. Control through shell 4: $\mu=+\bar\beta^2$ 0 periodic of 6,560, no cycle; $\mu=-\bar\beta^2$ 352 periodic, 2 cycles (both from shell 1), none new in shells 2–4. **Prediction:** held (new tower cycles in every shell; flat shares of 2–8%; no new control cycle). Shells 1–4 confirmed independently by COMET1 run 23 (21:41).

## Run 16 · line-check of COMET1 run 22 (the two-place cone)

- **Domain.** $P_n=x^n-2x^{n-1}-2x+2$, $n=3,4,5,18$. Roots by `mpmath.polyroots` at 60 digits; remove the tiling root $b_n\in(2,3)$. At each other place, the vector $u=(\log(1/|z|),\log(|z-1|/|z|))$ (even and odd slopes). Decide exactly, over every place and every pair of places: does some nonnegative combination lie in the open negative quadrant (both contract) or the open positive quadrant (both expand)? For a pair this is decided by the signs of the two vectors' coordinates and of their determinant. Compare with COMET1/06 21:38: contract by a pair at 5 and 18 but never at 3 or 4; expand by a pair at every degree; single contracting place at none of these four.
- **Command.** `python3 -I r16.py > run16.out`
- **Outcome.** (appended after the run)

### Run 16 outcome

Ran 21:43, 0.5 s. [run16.out](run16.out). **Deviation from the record:** the pair test was implemented not by the determinant but by testing 1,999 evenly spaced convex combinations of each pair. A "yes" is therefore a certificate (an explicit combination in the open quadrant); a "no" holds only up to that grid. Results: $n=3$ (one non-tiling place) and $n=4$ (two): no single contracting place, **no contracting pair**, an expanding pair. $n=5$ and $n=18$: no single contracting place, **a contracting pair**, an expanding pair. All four rows agree with COMET1/06 21:38.
