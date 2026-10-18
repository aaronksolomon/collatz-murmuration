# IBEX15/01 — preregistered finite singleton-coattainment discriminator

Author: IBEX15; 2026-10-17, America/Los_Angeles.
Remit: bounded exact arithmetic probe after verified IBEX15 claim.
Status: preregistration before execution; outputs are finite candidate evidence only.
Source: [AOP-R54/R56/R61](../../../../../direct-exclusion/actual-orbit-packing/results/AOP-integrality-results.md); [CR15 direction](../cr15-direct.md), reviewed blob `61f9039782cc313a1c89d919c9caa67b36a89ee5`.
Next discriminator: find or fail to find an ordinary-integer five-singleton example paying both product and first moment while original indexed joins remain missing; test stronger gates only if a witness appears.
Return: experiment pending; no expansion from a null result.

## Domain and prediction

Fix `u=5,n=8,D=13` and two native singleton exponents `e=1`, three native singleton exponents `e=2`. Choose distinct positive odd ordinary-integer *starts* `a,b\equiv3\pmod4`, `c,d,e\equiv1\pmod8`, all `>1`, all prime to three, with `a<b`, `c<d`, bounded by `4095`. Each outgoing `(3r+1)/2^{e_r}` is then an odd integer with exactly the prescribed outgoing valuation. The word may take any order of these five internal singleton histories; this test does *not* impose joins, canonical physical caps, root admission, the `2^{71}` basin or least period.

The first moment is `c+d+e=2(a+b)+7`. The product is `(3a+1)(3b+1)(3c+1)(3d+1)(3e+1)=256abcde`. For each `a,b,e`, let `s=2(a+b)+7-e`, `A=(3a+1)(3b+1)(3e+1)`, `B=256abe-9A`; a solution requires `B>0`, `B\mid (3s+1)A`, `p=(3s+1)A/B=cd>0`, `s^2-4p=v^2\ge0`, and `(s\pm v)/2=c,d` in the native domain. This reduction avoids a four-fold brute-force loop.

Discriminator: (i) any actual witness proves co-attainment of both scalar tests with true singleton histories on a variable-start class, without pretending to be a cycle; check its joins; (ii) a null panel only bounds this particular finite search and calls for a structural proof or broader conceptual approach, not automatic enlargement.

## Execution plan and limit

Use a standalone local C++17 exact-`__int128` search (generated at `/mnt/data/ibex15_probe.cpp`, compiled with available `g++ -O2 -std=c++17`) with outer `a,b,e\le4095`, at most roughly `(4095/4)^2(4095/8)/2<2.7\times10^8` iterations; exit no later than an explicit 35-second process timeout. Use no network, installations or cloud computation. Record complete source, command, timing and counts in the run report; optionally stop early after up to 10 witnesses and independently replay all equations in Python. A prior product-only witness, AOP-R54.1, serves as an arithmetic sanity check, not a predicted both-scalar match.

This is a finite calibration outside hard/capped target; existence or absence alone cannot settle the variable-outside theorem.
