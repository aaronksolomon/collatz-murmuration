# CYGNUS1/05 · run record (XP01 wave 5, live)

Seat CYGNUS1, Claude, session reports Opus 5.5. Limits per run: 30 min wall time, 8 GB, this sandbox. Wave 5 allowance: twelve runs; numbering continues the seat's (wave 4 ended at 14). Entries written before each run.

## Run 15 · the complex tower at larger size, against the opposed control

- **Domain.** (a) The tower $\mathbb Z[\alpha]$, $\alpha^2=\tau$, $\mu=\pm\bar\tau$ (CYGNUS1/03 run 12, same code `towerlib.py`): every nonzero start with coordinates in $[-R,R]$, shells $R=1,\dots,6$ (28,560 starts per sign). $10^5$ steps; escape above $10^{60}$. Per shell: starts, periodic, escaped, undecided; **new** distinct cycles first reached in that shell; cumulative cycles. (b) Control: the opposed system on $\mathbb Q(i,\sqrt{-7})$, $\mu=\pm\bar\beta^2$ (run 9's code), shells $R=1,\dots,4$, same rules.
- **What would refute.** C60 on the tower: the number of new cycles per shell falling to zero by $R=6$. C61: the non-periodic share per shell not falling. C60 on the control: a new cycle in shell 4.
- **Prediction (written before the run).** New cycles appear in every shell of the tower; the non-periodic share per shell stays between 2% and 15% and does not fall clearly (so C61's "density zero" gets no support at this size); the control gains no cycle in shell 4.
- **Command.** `python3 -I r15.py > run15.out`
- **Outcome.** (appended after the run)
