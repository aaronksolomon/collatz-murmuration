# CYGNUS1/07 · run record

Wave 7, live. Limits of this round: each run at most 30 minutes wall time and 8 GB memory, exact arithmetic, at most twelve runs for this seat in this wave. Numbering continues from wave 6: this wave starts at run 19. Python 3 with numpy, sympy and mpmath.

## Run 19 · every critical multiplier in small quartic power orders (a brute-force check of GCR6/02 §4)

- **Domain.** $R=\mathbb Z[\beta]$, where $\beta$ is a root of $f=x^4+c_3x^3+c_2x^2+c_1x+c_0$, with $c_0=\pm2$, $|c_1|,|c_2|,|c_3|\le3$, and $f$ irreducible over $\mathbb Q$. Then $|N\beta|=2$, so $R/\beta R=\mathbb F_2$.
- **Predicate.** $\mu\in R$ is *critical* if $|\sigma\mu|=|\sigma\beta|^2$ at every complex embedding $\sigma$ and $\mu\equiv1\bmod\beta R$.
- **Method, with no field theory.**
  - *Finite box.* The coordinates of $\mu$ in the basis $1,\beta,\beta^2,\beta^3$ are $x=V^{-1}(\sigma\mu)_\sigma$, with $V$ the Vandermonde matrix of the roots. So $|x_k|\le\sum_\sigma|V^{-1}_{k\sigma}|\,|\sigma\beta|^2$, and every such integer vector is enumerated.
  - *Filters.* A float filter at relative tolerance $10^{-6}$. Then a 50-digit check.
  - *Residue.* Tested exactly: $(\mu-1)$ has integral coordinates after multiplication by $\beta^{-1}$, computed with fractions through the integer multiplication matrix of $\beta$.
  - *Skips.* A polynomial whose box has more than $4\times10^6$ points is skipped and reported.
- **For each survivor, exactly.**
  - $P(T)=\det(TB^2-M)$ and its factorization. §4 predicts $P=4(g/a)^d$ with $a^d=4$, $d\in\{1,2\}$. For $d=2$ it predicts $g=2T^2\pm3T+2$, whose discriminant is $-7$.
  - For $d=1$, whether $\mu/\bar\beta^2$ is a root of unity at every embedding, with $\bar\beta$ the complex conjugate in each embedding. §4 says it must be, when $K$ is CM.
  - Whether $K$ is stable under complex conjugation, tested by solving $Vq=\bar r$ for $q$ and checking that $q$ is rational with denominator at most 64. Whether $\bar\beta\in R$, that is, whether $q$ is integral.
- **Also recorded.** For each totally complex $f$ with a conjugation-stable $K$, the candidates $\pm\bar\beta^2$ whether or not they lie in $R$. This gives the cases where the order excludes a candidate.
- **Prediction, before running.**
  - Every survivor has $a^d=4$. Those with $d=2$ have $g=2T^2\pm3T+2$.
  - Those with $d=1$ lie in CM fields and are $\zeta\bar\beta^2$.
  - No polynomial with a real root has a survivor (R(1)).
  - Some CM fields have no survivor in $\mathbb Z[\beta]$ because $\bar\beta^2\notin R$. I guess at least one.
- **Command.** `python3 -I r19.py > run19.out`
- **Outcome.** (appended after the run)

### Run 19 outcome

Ran 23:38, 3 s. [run19.out](run19.out). 504 irreducible quartics were checked and none was skipped. There are 12 critical multipliers in 6 power orders.

- **Every survivor has $a^d=4$.**
  - Eight survivors, in four orders, have $d=2$ and $g=2T^2\pm3T+2$, which is $\mathbb Q(\sqrt{-7})$. One of these orders is the complex tower $x^4-x^2+2$, with $\mu=\pm(1-\beta^2)$.
  - Four survivors, in two orders, have $d=1$. Their fields are conjugation-stable (CM), with $P=4T^4\mp4T^3+T^2\mp4T+4$ and $\mu/\bar\beta^2=\pm1$.
- **No polynomial with a real root has a survivor.**
- **Orders that exclude their candidates.**
  - Four fields test conjugation-stable.
  - In two of them ($x^4\mp2x^3+3x^2+2$), $\bar\beta\notin\mathbb Z[\beta]$ but $\bar\beta^2\in\mathbb Z[\beta]$. So $\pm\bar\beta^2$ are in the order and are critical.
  - In the other two ($x^4\pm3x^3+3x^2\mp x+2$), $\bar\beta^2\notin\mathbb Z[\beta]$, and there is no critical multiplier at all. The order excludes the field's candidates.
- **Prediction:** held in every part.
- **Limit.** The test for conjugation stability accepts only denominators up to 64, so a CM field with a larger denominator would be missed. The count of critical multipliers does not depend on that test.

## Run 20 · critical systems in imaginary quadratic orders

- **Domain.** Orders $\mathbb Z[\omega]$ of discriminant $-D$, $3\le D\le400$, where $\omega=\sqrt{-D/4}$ for $D\equiv0\pmod4$ and $\omega=(1+\sqrt{-D})/2$ for $D\equiv3\pmod4$.
- **Predicate.** Find every $\beta$ with $N\beta=2$. For each, find every $\mu$ with $N\mu=4$ and $\mu\equiv1\bmod\beta$. Norm 4 is $|\mu|=|\beta|^2$ at the one complex place. All arithmetic is in integers.
- **Prediction.** Only $D=7$, with $\beta\in\{\pm\tau,\pm\bar\tau\}$ and $\mu=\pm\bar\beta^2$. The multipliers then satisfy $\mu^2\mp3\mu+4=0$, so they have trace $\pm3$.
- **Command.** `python3 -I r20.py > run20.out`
- **Outcome.** (appended after the run)

### Run 20 outcome

Ran 23:39, under one second. [run20.out](run20.out).

- **Orders that contain an element of norm 2.** Of the discriminants up to 400, only $D=4,7,8$ do: $\mathbb Z[i]$, $\mathbb Z[\tau]$ and $\mathbb Z[\sqrt{-2}]$.
- **Critical systems.** Only $D=7$ has any: 8 pairs $(\beta,\mu)$. For each of the four $\beta$ of norm 2 there are exactly two multipliers, $\pm\bar\beta^2$. Every one has trace $\pm3$, so it is a root of $x^2\mp3x+4$.
- **The other two orders.** For $D=4$ and $D=8$ the prime above 2 is ramified, so no multiplier passes the residue test.
- **Prediction:** held.

## Run 21 · cycle census of the quadratic critical system against $3x+1$ and a CM quartic

- **Systems.**
  - **Q+ and Q−.** The map on $\mathbb Z[\tau]$, $\tau^2=\tau-2$, with $\beta=\tau$: $z\mapsto z/\tau$ if $z\equiv0\bmod\tau$, else $(\mu z+1)/\tau$. Here $\mu=1+\tau$ (Q+) or $\mu=-(1+\tau)$ (Q−). Parity is $a\bmod2$ for $z=a+b\tau$, and $z/\tau=z\bar\tau/2$.
  - **C4.** The CM quartic of run 19, $\beta^4-2\beta^3+3\beta^2+2=0$, with $\mu=-1-\beta^2$ and $R=\mathbb Z[\beta]$. Parity is the constant coordinate mod 2, and division by $\beta$ is exact through its integer multiplication matrix.
  - **Z3.** The control: $x\mapsto x/2$ or $(3x+1)/2$ on $\mathbb Z\setminus\{0\}$.
- **Starts.**
  - Q±: all nonzero $a+b\tau$ with $|a|,|b|\le r$, at $r=5,10,20,40$.
  - C4: all nonzero coordinate vectors in $[-r,r]^4$, at $r=1,2,3$.
  - Z3: $0<|x|\le N$ with $N=10^4$.
- **Per start.** Iterate up to $10^5$ steps. Declare a cycle on the first repeated state. Mark a start undecided if it reaches the step cap, or a height (complex absolute value at the first embedding) above $10^{40}$.
- **Recorded.** The number of distinct cycles reached, the set of cycle lengths, the least cycle element by height, the undecided share, and the number of starts that are themselves periodic.
- **Prediction.** Q± and C4 are critical at every infinite place, with zero drift. They should behave like the complex tower in run 15: many cycles, new ones in each larger box, and an undecided share that is not small. Z3 reaches only its four known cycles, with no undecided start.
- **Command.** `python3 -I r21.py > run21.out`
- **Outcome.** (appended after the run)

**Change before the recorded outcome (23:50).** The first attempt, as recorded above, started at 23:40. It was stopped at 23:50 before it printed anything, because output was buffered and the largest boxes would have needed several hundred million steps. It is rerun as recorded except for three changes: step cap $2\times10^4$; Q± at $r=5,10,20$ only; C4 at $r=1,2$ only. Output is now flushed. The first attempt produced no output, so nothing from it is evidence.

### Run 21 outcome (the rerun)

Ran 23:50–23:52, exit 0. [run21.out](run21.out). **Population: cycles reached from the box, that is, basins.** "Undecided" means the start reached neither a repeat nor the height cap within $2\times10^4$ steps. "Periodic starts" counts starts that lie on a cycle themselves (preperiod 0).

- **Q+** ($\mu=1+\tau$). From boxes $r=5,10,20$ (120, 440 and 1,680 starts) it reaches 1, 2 and 4 cycles.
  - Lengths: $1,12358$, then $1,126,126,12358$.
  - Undecided share: 0.008, 0.023, 0.044.
  - The fixed point is $-1$: $((1+\tau)(-1)+1)/\tau=-1$.
- **Q−** ($\mu=-(1+\tau)$). It reaches 4, 4 and 7 cycles, with lengths $3,52,226,426,452,1304,4512$. No start is undecided.
- **C4** ($\mu=-1-\beta^2$).
  - From $[-1,1]^4$ and $[-2,2]^4$ (80 and 624 starts) it reaches 2 cycles, of lengths 3 and 22.
  - 544 of the 624 starts are undecided.
  - The 80 decided starts and the 2 cycles agree with COMET1's run 27 for the same ring and sign, an independent program with a different cap.
- **Z3.** From $0<|x|\le10^4$ it reaches the 4 known cycles (lengths 1, 2, 3, 11), with no undecided start.
- **Prediction:** partly failed.
  - Q± and C4 do have cycles, and new ones appear with the box in Q±.
  - But they reach **few** cycles: at most 7 from 1,680 starts. I expected many, as in run 15.
  - C4 leaves most starts undecided.
  - Q+ has cycles longer than $10^4$ among small starts.
