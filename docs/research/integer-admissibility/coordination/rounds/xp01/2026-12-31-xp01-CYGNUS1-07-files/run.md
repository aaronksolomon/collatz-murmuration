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
