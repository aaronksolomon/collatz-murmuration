# PINE6/05 preregistration — compulsory phase-density and first ultraclose modular return

Author: **PINE6**. Date: **2026-10-21 (America/Los_Angeles)**.
Status: **PRE-REGISTERED, before bounded arithmetic**. Subsequent outcome will be appended, never retroactively substituted.
Sources: FR05-R2.6 source trim, FR04-C1–C7 fixed-root/phase/cell data, FR05-R2.3 eight-source phase-gap geometry, PINE6/01 exact temporal gap method.
Domain: one genuine FR fixed-row cycle, its one original actually selected length, its one actual $P_s>1054$ trim, at most $10\times56=560$ source height/cell groups. No roots/heads/actual trajectories are enumerated.

## Fixed mathematical questions
1. Infer a **compulsory** group cardinality $N_0$ from $W(S)>F-(3\cdot1054+1)$, $F=145893750/17$, and each selected nonroot $w_s<1$, by the pigeonhole principle across at most 560 groups.
2. Bound the phase-nearest pair by $B_*=\lfloor(d_{\max}-2)/(N_0-1)\rfloor$, $d_{\max}=2688674476$ (strict integer cells).
3. Compute the **earliest positive chronological gap** $d$ with $1\le d\le 2,000,000$ and $\min([dz]_u,u-[dz]_u)\le B_*$, for $u=137528045312$, $z=80448749305$. If no such gap exists, report only $d>2,000,000$ within this fixed test (no automatic expansion).
4. If found, verify the displayed $d,G,\Delta=dz-uG$, the nearest-bound $|\Delta|\le B_*$, and that every tested smaller $d$ fails, via a second equivalent exact arithmetic check; compute the consequent minimum unknown middle duration $d-(47+\ell)-54$ for selected $1\le\ell\le40$.
5. Report success and negative/invalid outcomes explicitly. The local phase arithmetic gives a **necessary time-separation lower**, not a physical source or complete matching construction.

## Execution limits
- One finite Python process using only built-in exact integers/fractions.
- At most **2,000,000** sequential modular residue steps and a few hundred scalar integer comparisons, plus at most a second pass over the same bounded range for audit.
- No network, root/head search, trajectory simulation, source word enumeration, external jobs, or Lean/Lake check.
- Frozen constants exactly as above; no greater search without new authorization.

## Outcome
Pending execution under the recorded scope.

## Completed exact-integer outcome — 2026-10-21

The preregistered bounded scan completed and stopped at its first satisfying gap, well inside the fixed two-million limit. An independent direct-remainder pass over every smaller gap found **no hit**. Executed Python used exact integers and fractions, with no trajectories or roots examined. The standalone [reproducer](phase_gap_check.py) records both passes and a shorter arithmetic certificate.

- $F-(3\cdot1054+1)=145839979/17$; dividing among at most 560 height/cell groups gives some actual group original weight strictly greater than $145839979/9520=15319+3099/9520$, hence at least **15320 distinct nonroot selected sources**, since every one has $w_s<1$.
- Within a strict integer cell of width at most $d_{\max}=2688674476$, a nearest adjacent *phase*-sorted pair has $|\Delta|\le\lfloor(2688674476-2)/(15320-1)\rfloor=\boxed{175512}$.
- The **first** positive integer duration with $\min([dz]_u,u-[dz]_u)\le175512$ is $\boxed{d=190537}$, with
  $G=111457$ and $\Delta=190537z-111457u=-12799$; no $1\le d<190537$ passes the declared threshold.
- An independent tiny lattice certificate establishes the stronger arithmetic assertion without iterating: $(d_1,G_1)=(111202,65049)$ and $(d_2,G_2)=(79335,46408)$ have determinant $d_1G_2-d_2G_1=1$ and residues $d_1z-G_1u=714322$, $d_2z-G_2u=-727121$. Every integer pair $(d,G)$ has unique coefficients $(m,n)\in\mathbb Z^2$ in this basis. If $0<d<d_1+d_2=190537$, then either $m,n$ have opposite signs (giving $|dz-Gu|\ge714322$), one vanishes (same lower bound), or both are positive (contradicting $d<d_1+d_2$). Both negative give $d<0$. At $m=n=1$, $d=d_1+d_2=190537$ and residue is $714322-727121=-12799$. Hence the first short-residue duration is exactly $190537$ for any threshold $12799\le B<714322$.
- For an actual same-height selected pair with duration $d\ge190537$ and $|\Delta|\le175512$, the exponent surplus $G=U_t-U_s=(dz-\Delta)/u$ satisfies $G\ge111457$ (as $190537z=111457u-12799$), so the **attained** full-bridge exponent sum is $E=d+G\ge\boxed{301994}$. The earlier selected packet's true $R_s\le47+\ell\le87$ and the later literal incoming54 starts at $t-54$, giving an **uncovered** interval length at least $d-R_s-54\ge190436-\ell\ge\boxed{190396}$ for surviving $\ell\le40$.

This is an **all-length necessary single pair**, not a matching of hundreds of such pairs and not a capacity upper. The compulsory mass/height/strict-cell population is one actually selected $\mathcal A_\ell$ on one licensed root/head (FR05-R2.6); the arithmetic does not assert that the earliest phase-only duration $d=190537$ is attained by a selected-source pair. A genuine pair may have much greater chronological span.

Resource account: first sequential modular loop stopped after **190537** iterations; a second direct integer-modulus check covered **190536** smaller durations; the Euclidean two-vector certificate used fixed scalar arithmetic only. No automatic expansion, extra experiments, external jobs, or formal checks. Exact proof obligations remain source inclusion and independent semantic review of the combined structural statement.
