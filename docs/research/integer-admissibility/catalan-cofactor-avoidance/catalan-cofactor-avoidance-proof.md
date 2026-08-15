# Catalan Cofactor Avoidance Proof

Date: 2026-08-14

Status: formal numbered derivation of `CCA-R1`--`CCA-R8`; the results file is
the theorem-facing source

## Imports

- **Imported proved:** `TB-C.5`, `TB-R5`, and `TB-R6` from the tractability
  boundary results.
- **Imported proved:** `AOP-R7.2` for primitivity on coprime rows.
- **Imported proved:** the legal bridge, Knight order, and rational-Catalan
  Apéry correspondence from `SDP-R18.5`--`SDP-R18.9`.

All remaining steps are proved below in the common context (CCA-C.1)--(CCA-C.6).

## Part I. Endpoint Lift And Row Exclusion

1. On $z=u-1$, the inverse Knight permutation is $r\mapsto u-r$ for
   $1\le r<u$, so $a_r^{\mathrm{Ap}}=r+uh_r$.
2. Temporal legality gives $L_1=0$ and
   $L_{s+1}\le L_s+1$. Reversing the order gives
   $h_{r+1}\ge h_r-1$, hence $t_{r+1}\ge t_r$.
3. Since $t_0=0$ and $t_{u-1}=u-1$, one obtains (CCA-C.4), and therefore
   $e_r\ge u-1-r\ge0$.
4. The determinant congruence $2\cdot3^u\equiv4^u\pmod D$ gives
   $\alpha^u=1/2$ for $\alpha=3/4$; multiplication by $4/3$ gives
   $\alpha^{u-1}=2/3$.
5. For every $r$,

   ```math
   2^{2u-2}\alpha^{r+uh_r}
   =2^{2u-2}(3/4)^r2^{-h_r}
   =3^r2^{e_r}\pmod D.
   ```

   Summing proves (CCA-R1.1).
6. The upper envelope $h_r=0$ gives
   $\mathcal B_u(L)\le\sum_r3^r4^{u-1-r}=4^u-3^u$.
7. The last exponent is zero and all earlier exponents are positive, proving
   oddness. Modulo $3$, only the $r=0$ term remains and equals one.
8. For $u\ge4$, $4^u>3^{u+1}$, hence
   $4D-(4^u-3^u)>0$.
9. If $D\mid\mathcal B_u(L)$, the only possible quotients are $1,2,3$.
   Oddness removes $2$; reduction modulo $3$ removes $1$ and $3$ because
   $D\equiv2\pmod3$.
10. At $u=3$, direct evaluation gives lifts $37$ and $31$, neither divisible
    by $5$. This proves `CCA-R1`.
11. `CCA-R2` is the same quotient argument abstracted: $0<N<KD$ and $D\mid N$
    force one of the explicitly forbidden levels $kD$.

## Part II. Tree And Near-Kernel Coordinates

12. Define $\delta_r=t_{r+1}-t_r$ and $\delta_{u-1}=0$. Telescoping gives
    $\sum_r\delta_r=u-1$.
13. Since $h_0=0$ and $h_{r+1}-h_r=\delta_r-1$,
    $h_r=\sum_{j<r}(\delta_j-1)\ge0$.
14. These are exactly the Łukasiewicz partial-sum and total-sum conditions for
    plane-tree outdegrees. The standard bijection gives $C_{u-1}$ words.
15. From $e_r-e_{r+1}=2+h_{r+1}-h_r=1+\delta_r$,
    $2^{\delta_r+1}b_{r+1}=3b_r$.
16. Directly, $2b_0-3b_{u-1}=2^{2u-1}-3^u=D$. This proves `CCA-R3`.

## Part III. Removing The Distinguished Root

17. Put $Y=\alpha X$. On the binary binomial, $X^u=1$ and reduction of each
    Apéry exponent gives $X^{r+uh_r}=X^r$, producing
    $\mathscr P_{2,L}$.
18. On the ternary binomial, $X^{u-1}=1$ and
    $r+uh_r=t_r+(u-1)h_r$, producing $\mathscr P_{3,L}$.
19. Both sides take the value $\mathcal B_u(L)$ at $X=1$.
20. Modulo $2$, only $b_{u-1}$ survives and both polynomials reduce to
    $X^{u-1}$. Modulo $3$, only $b_0$ survives and both reduce to $1$.
    Their resultants with $U_u$ and $U_{u-1}$ are therefore units modulo $6$
    and nonzero over $\mathbb Z$.
21. Fix $p\mid D$. If $p\mid\mathcal B_u(L)$, $X=1$ is a common root on both
    sides and supplies the diagonal support.
22. If $p\nmid\mathcal B_u(L)$, $X=1$ supplies neither side. A binary-side
    contact is then equivalent to $p\mid\Omega_2$, and a ternary-side contact
    to $p\mid\Omega_3$. Repeated $X=1$ factors when $p\mid u(u-1)$ do not
    change this conclusion.
23. For squarefree $D$, the prime-support union in Step 21--22 is exactly the
    product formula (CCA-R4.5), not a three-way gcd. This proves `CCA-R4`.

## Part IV. Two-Adic And Quotient Decoders

24. Step 15 gives $e_r>e_{r+1}$. In the residual
    $R_r=\sum_{j=0}^r3^j2^{e_j}$, the $j=r$ term is uniquely least in
    two-adic valuation. Therefore $v_2(R_r)=e_r$.
25. Successive subtraction recovers every $e_r$, hence every $h_r$ and $L$.
    This proves injection.
26. The lift decreases coordinatewise as the legal heights increase. The
    legal maximum is $h_r=0$. The legal minimum is $h_0=0$ and
    $h_r=u-1-r$ for $r\ge1$. Summation gives (CCA-R5.5), proving `CCA-R5`.
27. Under a squarefree complete paired cover, every row prime is diagonal or
    off. If $m$ is the off-prime product, every prime in $D/m$ divides
    $\mathcal B_u(L)$, while no prime in $m$ does.
28. Thus $\mathcal B_u(L)=kD/m$ with $\gcd(k,m)=1$. The exact extrema give
    (CCA-R6.2); parity and reduction modulo $3$ give (CCA-R6.3). This proves
    `CCA-R6`.
29. Let $B=k(2^N-3^u)/m$ and initialize $a_{u-1}=k$. The invariant

    ```math
    mR_r=k2^N-3^{r+1}a_r
    ```

    holds initially.
30. When a legal residual has $v_2(R_r)=v_2(a_r)<N$, subtracting its required
    term transforms the invariant exactly by
    $a_{r-1}=3a_r+m2^{v_2(a_r)}$.
31. The final required residual $R_0=2^{N-1}$ is equivalent to
    $a_0=((2k-m)/3)2^{N-1}$.
32. Reversing Steps 29--31 under the stated positivity, valuation, final-zero,
    and height-legality checks proves sufficiency.
33. Passing to odd parts gives $q_{r-1}=\tau_m(q_r)$ and the endpoint
    condition (CCA-R7.5). This proves `CCA-R7`.

## Part V. The Single-$5$ Signature

34. Modulo $5$, the sequence $D_u=2^{2u-1}-3^u$ has period four and vanishes
    exactly at $u\equiv3\pmod4$.
35. Since $2^8\equiv3^4\equiv6\pmod {25}$,
    $D_{u+4}\equiv6D_u\pmod {25}$. Starting from $D_3=5$ gives
    $D_u\equiv5\pmod {25}$ on this progression.
36. Direct subtraction gives
    $2\mathcal B_{\min}-D=3(3^u-2^u)>0$.
37. The inequality $5\mathcal B_{\max}<13D$ is equivalent to
    $3\cdot4^u>16\cdot3^u$, valid for $u\ge7$.
38. With $m=5$, Steps 36--37 give $5/2<k<13$. The congruence and coprimality
    conditions leave only $k=7$.
39. The exact $\tau_5$ orbit is
    $7,13,11,19,31,49,19,\ldots$, while the endpoint odd part is $3$.
    Thus `CCA-R7.5` fails, proving `CCA-R8`. $\square$

## Unresolved Debt

The proof does not establish (CCA-O.1), handle nonsquarefree prime-power
support, or control multiple off-prime synchronization. Those are method-level
debts only on this row family: `CCA-R1` already excludes its actual legal
endpoint zeros.
