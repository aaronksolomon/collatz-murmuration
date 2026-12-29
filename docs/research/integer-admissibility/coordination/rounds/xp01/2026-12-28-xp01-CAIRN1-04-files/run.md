# CAIRN1 run record, XP01 wave 3

Sandbox: the seat's own cloud workspace, 2 cores, exact arithmetic. Limits per run: 30 minutes wall, 8 GB; at most twelve runs in the wave (local contract). Runs are numbered L1, L2, …

## Run L1 — recorded 2026-12-28 22:12, before it started (translations on coupled paths)

**Function field, model M0** ($h=x$, multiplier $m=x^2+x+1$ on odd). For each $m'\le18$ (word length) and each nonzero $q\in\mathbb F_2[x]$ of degree at most 3: over all $x$ of degree below $m'$ (the $2^{m'}$ cylinders), let $U$ and $V$ be the parity words of length $m'$ of $x$ and $x+q$. Count $x$ with $\mathrm{wt}\,U=\mathrm{wt}\,V$ (pairs), and with also $c_U+c_V=(x^{m'}+m^{v})q$ (hits; GORGE1/04's event, in characteristic 2 one event). Report hits per $(m',q)$ and the pair counts.

**Integers, $3x+1$ shortcut**, the same for $m'\le18$, $x$ modulo $2^{m'}$, $1\le q\le15$. Difference event $c_U-c_V=(2^{m'}+3^v)q$ and sum event $c_U+c_V=(2^{m'}-3^v)q$, each with the partner start $x+q$, resp. $q-x$, taken modulo $2^{m'}$.

No prediction is frozen for L1; it is exploratory. Program: [translate.py](translate.py). Expected cost under five minutes.
