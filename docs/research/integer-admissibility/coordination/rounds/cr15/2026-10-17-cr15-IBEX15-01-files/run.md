# IBEX15/01 — preregistered finite singleton-coattainment discriminator

Author: IBEX15; 2026-10-17, America/Los_Angeles.
Remit: bounded exact arithmetic probe after verified IBEX15 claim.
Status: preregistration before execution; outputs are finite candidate evidence only.
Source: [AOP-R54/R56/R61](../../../../direct-exclusion/actual-orbit-packing/results/AOP-integrality-results.md); [CR15 direction](../cr15-direct.md), reviewed blob `61f9039782cc313a1c89d919c9caa67b36a89ee5`.
Next discriminator: find or fail to find an ordinary-integer five-singleton example paying both product and first moment while original indexed joins remain missing; test stronger gates only if a witness appears.
Return: experiment pending; no expansion from a null result.

## Domain and prediction

Fix `u=5,n=8,D=13` and two native singleton exponents `e=1`, three native singleton exponents `e=2`. Choose distinct positive odd ordinary-integer *starts* `a,b\equiv3\pmod4`, `c,d,e\equiv1\pmod8`, all `>1`, all prime to three, with `a<b`, `c<d`, bounded by `4095`. Each outgoing `(3r+1)/2^{e_r}` is then an odd integer with exactly the prescribed outgoing valuation. The word may take any order of these five internal singleton histories; this test does *not* impose joins, canonical physical caps, root admission, the `2^{71}` basin or least period.

The first moment is `c+d+e=2(a+b)+7`. The product is `(3a+1)(3b+1)(3c+1)(3d+1)(3e+1)=256abcde`. For each `a,b,e`, let `s=2(a+b)+7-e`, `A=(3a+1)(3b+1)(3e+1)`, `B=256abe-9A`; a solution requires `B>0`, `B\mid (3s+1)A`, `p=(3s+1)A/B=cd>0`, `s^2-4p=v^2\ge0`, and `(s\pm v)/2=c,d` in the native domain. This reduction avoids a four-fold brute-force loop.

Discriminator: (i) any actual witness proves co-attainment of both scalar tests with true singleton histories on a variable-start class, without pretending to be a cycle; check its joins; (ii) a null panel only bounds this particular finite search and calls for a structural proof or broader conceptual approach, not automatic enlargement.

## Execution plan and limit

Use a standalone local C++17 exact-`__int128` search (generated at `/mnt/data/ibex15_probe.cpp`, compiled with available `g++ -O2 -std=c++17`) with outer `a,b,e\le4095`, at most roughly `(4095/4)^2(4095/8)/2<2.7\times10^8` iterations; exit no later than an explicit 35-second process timeout. Use no network, installations or cloud computation. Record complete source, command, timing and counts in the run report; optionally stop early after up to 10 witnesses and independently replay all equations in Python. A prior product-only witness, AOP-R54.1, serves as an arithmetic sanity check, not a predicted both-scalar match.

This is a finite calibration outside hard/capped target; existence or absence alone cannot settle the variable-outside theorem.


## Executed bounded experiment — result and independently checked witness

Executed **after** this preregistration, local C++17 exact arithmetic with:
\`/usr/bin/g++ -O2 -std=c++17 -o /mnt/data/ibex15_probe /mnt/data/ibex15_probe.cpp\`
then \`timeout 35s /mnt/data/ibex15_probe > /mnt/data/ibex15_probe.out 2> /mnt/data/ibex15_probe.log\`.
Environment: local Linux compiler, single process, no installations, no network, no external jobs. Exit code 0. Elapsed 0.628051 seconds (reported by the program), well within the planned 35-second cap.

Source: [probe.cpp](probe.cpp). Exact tally:
\`\`\`text
LIMIT=4095 trials=78955140 Bpositive=75720016 product_integer=64 squares=6 native=6 solutions=6 elapsed_seconds=0.628051
\`\`\`
There were six labelled placements, representing **two unordered five-source sets** after permuting the three exponent-two positions:

\`\`\`text
a=7 b=1027 c=737 d=1265 e=73
a=7 b=2123 c=1801 d=2401 e=65
\`\`\`

For the first, an independent Python exact-integer replay gave starts
\`(7,1027,737,1265,73)\`, terminals
\`(11,1541,553,949,55)\`, sums \`3109\) on each side and products \`489270867085\` on each side; all five native valuations agree with \`(1,1,2,2,2)\`. The second replay gave starts \`(7,2123,1801,2401,65)\`, terminals \`(11,3185,1351,1801,49)\`, sums \`6397\) and products \`4177026818965\` each. The first is used for the disjoint-endpoints analytic theorem because its terminal/start sets are disjoint; the second has cross-index value \`1801\` in common.

The finite exhaustiveness claim is **only** for the exact enumerated domain, ordering, conditions and maximum \`4095\`; this source has not undergone independent execution review. The longer-row family in IBEX15/01 is proved symbolically from the first **exact witness**, not inferred from finite search. No enlargement was run or licensed. Next step is analytic or explicitly reauthorized surgery, not a larger blind panel.
