# WILLOW5/01 finite symbolic packet-deletion audit — preregistration

Author: WILLOW5; 2026-10-18 America/Los_Angeles.
Source: frozen FR05 r3, FR04-C1/C5/C7/R5; WILLOW5/01 BUF.1–BUF.7.
Status: **preregistered before execution**. No source census, Collatz trajectories, Lean, search expansion or outside compute.

## Discriminator and domain

For each *actual captured* H8 source at one selected length \(\ell=27,\ldots,35\), bound weighted mass of packet labels with \(R_s\le54\), which block the three-color **strict** 54-history-buffered matching. V has \(Q\ge3\), \(R=r+\ell\ge47\), \(r\le47\), cone \(2\ell+5Q\le3r+29\). Write \(\beta=z/u\), \(u=137528045312\), \(z=80448749305\). Since \(L_{s+R}=h_s+(U_{s+R}-U_s)-(\ell+Q)\ge0\) and \(U_{s+R}-U_s\le\lceil R\beta\rceil\),
\[
h_s\ge h_{\min}:=\max(0,\ell+Q-\lceil R\beta\rceil).
\]
Each captured complete outgoing word fixes at most one distinct actual source integer, and its weight satisfies \(w_s<2^{-h_{\min}}\); zero if \(h_{\min}>9\) because selected sources have \(h_s\le9\). At label \((r,Q)\) there are \(\binom{\ell+Q-1}{Q}\) complete word choices. Hence the following **finite rational sum** is a proved analytic *upper envelope* once checked:
\[
B_\ell^{54}=
\sum_{\substack{1\le r\le47,\ 47\le r+\ell\le54\\
Q\ge3,\ 2\ell+5Q\le3r+29,\ h_{\min}\le9}}
\binom{\ell+Q-1}{Q}2^{-h_{\min}}.
\]

## Registered test

Evaluate all \(27\le\ell\le35\), \(r=1,\ldots,47\), and \(3\le Q\le\lfloor(3r+29-2\ell)/5\rfloor\) with exact integer ceilings, \`math.comb\` and \`fractions.Fraction\`. At most 9*47*~28 labels (all other lengths/labels outside scope); no stochastic input, concurrency, network, installation or external process.

Compare \(B_\ell^{54}\) to **1741020** (positive three-color lower after deletion), **435255** (three-color beats four-color), and report
\[
L_\ell^{(3)}=(1741020-B_\ell^{54})/3.
\]
Retain all sign branches; a bound \(B\ge1741020\) gives no three-color positive consequence, \(435255\le B<1741020\) yields positive but not improved lower, \(B<435255\) improves BUF.6, and negative \(B\) is impossible. Do not enlarge range or interpret as proof of capacity upper. On success: rederive table/formula by hand and request independent audit; on failure: retain BUF.6 or seek a different nonautomatic cost.

## Execution recipe

Python 3 standard library, exact arithmetic (no huge trajectories):

\`\`\`python
from math import comb
from fractions import Fraction
u, z = 137528045312, 80448749305
def ceildiv(a,b): return (a+b-1)//b
for ell in range(27,36):
    B=Fraction(0,1)
    labels=0
    for r in range(1,48):
        R=r+ell
        if not (47<=R<=54): continue
        for Q in range(3, (3*r+29-2*ell)//5+1):
            hmin=max(0,ell+Q-ceildiv(R*z,u))
            if hmin>9: continue
            B += Fraction(comb(ell+Q-1,Q),2**hmin)
            labels+=1
    L=(Fraction(1741020,1)-B)/3
    print(ell, labels, str(B), str(L), 'beats4=',B<435255)
\`\`\`

Check program output against closed-form source packet word capacities; print complete nine-row table only. Evidence stays in this run file; no promoted theorem without independent semantic review.
