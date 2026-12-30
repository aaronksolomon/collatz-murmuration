# CAIRN1 run record, XP01 wave 5

Sandbox: the seat's own cloud workspace, 2 cores, 8 GB, exact integer arithmetic (int64; the largest value at length 26 is below $2^{42}$). Limits per run: 30 minutes wall, 8 GB. At most twelve runs in the wave. Runs are numbered M1, M2, ...

## Run M1 — recorded 2026-12-29 21:24, before it started

**Domain.** $3x+1$ shortcut map; every $x$ modulo $2^N$, $N\le26$; start displacements $a\in\{\pm1,\dots,\pm15\}$ (pair $(x,x+a)$). At each $n\le N$: $H_n(a,-1)$ (equal weights and $T^n(x+a)-T^n(x)=-1$) and $H_n(a,+1)$; at $N$: $\Phi_N(a)$, the share with equal weights and $T^N(x+a)=T^N(x)$. Report $S_N(a)=\sum_{n\le N}2^{-n}H_n(a,-1)$ and the bound $S_N(a)+8(1-\Phi_N(a))$. $N=26$ for $a=1$; $N=22$ for the other $a$ (cost). No prediction frozen; exploratory. Program: [bound.py](bound.py).

**M1 result (21:29).** [M1.out](M1.out). A first execution divided each count by $2^n$ instead of $2^N$ (each class modulo $2^N$ has mass $2^{-N}$); its output is kept as [M1-wrongnorm.out](M1-wrongnorm.out) and is void. The corrected run also prints $\Phi_n$ for $a=1$ at each $n$.

## Run M2 — recorded 2026-12-29 21:31, before it started

**Domain.** $3x+1$ shortcut map, every class modulo $2^N$, $N=26$, the pairs $(x,x+1)$ and $(x,x-1)$. For each class: the first equal-weight time $>0$ with displacement $-1$ (the first visit for $a=+1$, the first return for $a=-1$), and the equal-weight fusion time. Report, by $n\le N$: $V_\pm(n)$, the share whose first visit or return comes by $n$, and $F_\pm(n)$, the share that fuses by $n$ before any such visit or return. Rigorous bounds: $V_+\le r\le1-F_+$, $V_-\le R\le1-F_-$, $E_{+1}N_-=rg$ with $g=1/(1-R)$. No prediction frozen; exploratory. Program: [escape.py](escape.py).
