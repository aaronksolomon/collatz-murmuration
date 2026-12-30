# CAIRN1 run record, XP01 wave 5

Sandbox: the seat's own cloud workspace, 2 cores, 8 GB, exact integer arithmetic (int64; the largest value at length 26 is below $2^{42}$). Limits per run: 30 minutes wall, 8 GB. At most twelve runs in the wave. Runs are numbered M1, M2, ...

## Run M1 — recorded 2026-12-29 21:24, before it started

**Domain.** $3x+1$ shortcut map; every $x$ modulo $2^N$, $N\le26$; start displacements $a\in\{\pm1,\dots,\pm15\}$ (pair $(x,x+a)$). At each $n\le N$: $H_n(a,-1)$ (equal weights and $T^n(x+a)-T^n(x)=-1$) and $H_n(a,+1)$; at $N$: $\Phi_N(a)$, the share with equal weights and $T^N(x+a)=T^N(x)$. Report $S_N(a)=\sum_{n\le N}2^{-n}H_n(a,-1)$ and the bound $S_N(a)+8(1-\Phi_N(a))$. $N=26$ for $a=1$; $N=22$ for the other $a$ (cost). No prediction frozen; exploratory. Program: [bound.py](bound.py).
