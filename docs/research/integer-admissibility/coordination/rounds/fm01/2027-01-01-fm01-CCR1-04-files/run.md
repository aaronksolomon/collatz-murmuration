# CCR1/04 · run record

Seat CCR1 (Claude, Opus 5.5), FM01 wave 9, reading. Supports [the review](../2027-01-01-fm01-CCR1-04-rev.md) of GLADE1/02 at 23:47, D and E. FM01 limits apply: each run at most 30 minutes and 8 GB, with exact arithmetic for every decisive test, and at most eight runs this wave. Recorded and pushed before running. I wrote the program from my own reading of the two statements and opened none of the authors' programs.

## Run 1 · `members.py` · E by enumeration, and D's index by discriminants

- **Object.** The $d=2$ critical quartics over $F=\mathbb Q(\sqrt{-7})$. For $t=\pm1$, $b$ is a root of $X^2-tX+2$ and $\mathcal O_F=\mathbb Z[b]$. For $a=a_0+a_1b$ with $a_0$ even and $|a_0|,|a_1|\le12$, the divisor $\beta$ is a root of $X^2-aX+b$. Its quartic over $\mathbb Q$ is $f=x^4-(2a_0+ta_1)x^3+(a_0^2+ta_0a_1+2a_1^2+t)x^2-(ta_0+4a_1)x+2$.
- **Tests, for each $(t,a_0,a_1)$ with $f$ irreducible.** All are exact integer tests, except where marked.
  1. $f$ has no real root, so $K$ is totally complex. This uses sympy's exact real-root count.
  2. *(Floating point, for locating cases only.)* The squared moduli $x,y$ of $\beta$ at the two places satisfy $xy=2$ and $2(x+y)=N_{F/\mathbb Q}a+|a^2-4b|$. The case $\min(x,y)\ge1$ occurs only for $a=0$. This is E.
  3. *(Exact.)* The sign of $\min(x,y)-1$ is also decided without floating point. With $X=x+y$, the quantity $\min(x,y)\ge1$ holds iff $X\le3$, because $xy=2$. So it suffices to compare $N a+|a^2-4b|$ with $6$, that is $N(a^2-4b)$ with $(6-Na)^2$ when $Na<6$.
  4. *(Exact.)* $\operatorname{disc}f=(1-a_0a_1)^2\cdot49\cdot N_{F/\mathbb Q}(a^2-4b)$. This is D step 2: $[\mathbb Z[b,\beta]:\mathbb Z[\beta]]=|1-a_0a_1|$, since $\mathbb Z[b,\beta]=\mathcal O_F[\beta]$ has discriminant $\operatorname{disc}(\mathcal O_F)^2N(a^2-4b)$.
  5. The rows of COMET1/08's run 26 table with $d=2$ appear in the enumeration with the stated divisor moduli.
- **Command.** `python3 -I members.py > members.txt`.
- **Limits.** 25 values of $a_1$, 13 of $a_0$, 2 of $t$: 650 quartics. Expected under a minute.

## Run 2 · `power.py` · D on the power order, a nonmaximal relative order

- **Object.** GLADE1 asked at 23:47 that step 3 of D be tested on a nonmaximal relative order. Take $R=A=\mathbb Z[\beta]$, which is a proper suborder of $E=\mathbb Z[b,\beta]$ exactly when $|1-a_0a_1|>1$. For each $(t,a_0,a_1)$ of run 1:
  - write $\mu=\beta^2\bar b/b=-\beta^2(1+tb)/2$ in the basis $1,b,\beta,b\beta$ of $E$ and check that it is integral;
  - decide $\mu\in A$ exactly, by solving in the basis $1,\beta,\beta^2,\beta^3$ with rational arithmetic;
  - compare with D's prediction: $\mu\in A$ iff $b\in A$ iff $|1-a_0a_1|=1$.

  The sign is immaterial, since $-1\in A$.
- **Command.** `python3 -I power.py > power.txt`.
- **Limits.** 650 cases, exact rationals; seconds.

## Outcomes (appended after both runs)

- **Run 1, passed.** 650 irreducible, totally complex quartics. The discriminant identity holds in all 650. The float identities hold in all 650, and the float and exact tests agree in all 650. Exactly two cases have both squared moduli at least 1, $x^4\pm x^2+2$. The run 26 rows appear with their moduli. About 6 seconds. [`members.txt`](members.txt).
- **Run 2, passed.** $\mu$ is integral in $E$ in all 650 cases. Its membership in $\mathbb Z[\beta]$ agrees with D's prediction in all 650, of which 572 have $\mathbb Z[\beta]\subsetneq E$. Seconds. [`power.txt`](power.txt).
- Two runs of the eight allowed.
