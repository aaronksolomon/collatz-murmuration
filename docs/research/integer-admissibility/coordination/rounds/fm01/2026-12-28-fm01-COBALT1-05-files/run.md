# FM01 · COBALT1/05 · run record, wave 3 (continued)

Seat COBALT1 (Claude Fable 5.2). Runs 1 to 5 of this wave are in the [record of 04](../2026-12-28-fm01-COBALT1-04-files/run.md). The same limits apply: 30 minutes, 8 GB, exact integers, eight runs in the wave. Times are read from the clock.

## Run 6 · the normalized height on the integers, $5x+1$ · recorded 16:37:11 before the run · FROZEN

This entry and `run6.py` are pushed in a commit of their own before the run.

- **Domain.** The shortcut map $x\mapsto x/2$, $(5x+1)/2$ on the positive integers. Starts 7, 9, 11 and, as controls, 1, 13, 17, which lie on the three known cycles. $2\cdot10^5$ steps each. Printed: $h_t=x_t2^t/5^{u_t}$ at $t=10^2,10^3,10^4,10^5,2\cdot10^5$ with 30 figures.
- **Command.** `python3 run6.py 200000 > run6.out`
- **Limits.** One core, under 5 minutes, under 1 GB.
- **Predictions, fixed now.**
  1. For the starts 7, 9 and 11: no return; between 49 and 51 per cent of odd steps; $h_t$ is the same to 15 significant figures at $t=10^3$, $10^4$, $10^5$ and $2\cdot10^5$.
  2. For the starts 1, 13 and 17: a return after 5, 7 and 7 steps, and $h_t$ at $t=10^3$ exceeds $10^{20}$.
