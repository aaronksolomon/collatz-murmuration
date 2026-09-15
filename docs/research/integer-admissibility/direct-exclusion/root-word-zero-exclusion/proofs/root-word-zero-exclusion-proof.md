# Root-Word Zero-Exclusion Proof

Date: 2026-08-19

Status: formal derivation of `RWZ-R1`--`RWZ-R31`; every supplied nonempty
proper full-$D$ neutral upper-filter deletion between decoded positive zero
ideals on the displayed row has at least $23$ irredundant generators. Ranks
one through three are excluded state-free; ranks four through $22$ are
excluded by mechanical cap-run amplification. No row exclusion is claimed;
rank at least $23$ remains open.

The governing statements and common hypotheses are in
[root-word-zero-exclusion-results.md](../results/root-word-zero-exclusion-results.md).

## Imported Statements

- `CC-R7b`: a positive integral orbit has least physical period $n$ iff its
  odd states are pairwise distinct.
- `EIS-R1`: rotation coverage and the canonical legal necklace section.
- `EIS-R2`: induced-Hasse-component decomposition of legal-ideal intervals
  and the full component-assignment bijection onto each interval.
- `EIS-R6`: positive integral cell masses, endpoint equality in the
  positive-mass coordinate, the exact
  identity $\rho_{\mathrm{mech}}-\rho=4S_+$, and the fixed-row injective
  lift with its nonzero integral wrap.
- `EIS-R14c`: exact rooted-zero quantization.
- `XRS-R12`: strict scaled-state ordering on the determinant-one Farey child.
- `CCA-R9`: strict upper-record arithmetic and identification of the canonical
  bridge root with $x_{\min}$.
- `CCA-R10`--`CCA-R11`: mechanical ceiling, state window, and low-height
  lower bound on the displayed row; only the unconditional continued-fraction
  strict-record assertion immediately after `CCA-R11.1` is used by
  `RWZ-R26`.
- `OAC-R17`: support-to-rung inequality.
- `IA-R2.27`: $B(L)=2\operatorname{rise}(L)$.
- `SDP-R18e`--`SDP-R18f`: Frobenius order, positive weight, and ambient
  filter envelope.
- `OAC-R1`--`OAC-R2`: normalized mass and exact child-rung decoding.
- `OAC-R13`: exact-carry unit congruence obstruction.
- `OAC-R18`: ballot containment, exact common prefix, and first-difference
  orientation for comparable decoded rungs.
- `SDP-R8`: $r_{\mathrm{def}}(L)\ge41$ for a hypothetical coprime
  nontrivial positive cycle.

## Proof Of RWZ-R1

1. Write $w=b_0V$ and let $V$ have length $n-1$ and weight $u-b_0$.
2. If $b_0=0$, concatenation gives
   $\rho(0V)=2\rho(V)$ and $\rho(V0)=\rho(V)$.
3. If $b_0=1$, concatenation gives
   $\rho(1V)=3^{u-1}+2\rho(V)$ and
   $\rho(V1)=3\rho(V)+2^{n-1}$. Therefore

   ```math
   \rho(V1)
   =\frac{3\rho(1V)+2^n-3^u}{2}
   =\frac{3\rho(w)+D}{2}.
   ```

4. Subtraction in the two cases gives

   ```math
   \rho(\operatorname{rot}(w))-\rho(w)
   \equiv
   \frac{2b_0-1}{2}\rho(w)\pmod D.
   ```

5. Since $D$ is odd and $2b_0-1\in\{-1,1\}$, the multiplier is a unit.
   This proves `RWZ-R1.2`.
6. `EIS-R14c.2` identifies the rooted zero count with
   $n\operatorname{Hit}_{u,z}(D)$, proving `RWZ-R1.3`.

## Proof Of RWZ-R2

1. Fix a past block $(h_0,\ldots,h_{s-1})$ and compose

   ```math
   y_{i+1}=\frac{3y_i+1}{2^{h_i+1}}
   \qquad(0\le i<s).
   ```

2. Induction gives integers

   ```math
   N=\sum_{i=0}^{s-1}(h_i+1),
   \qquad C=C(h_0,\ldots,h_{s-1})
   ```

   such that

   ```math
   2^Ny_s=3^sy_0+C.
   ```

3. Equal past blocks at $t,t'$ have the same $N,C$. Subtraction yields

   ```math
   2^N(x_t-x_{t'})=3^s(x_{t-s}-x_{t'-s}).
   ```

4. Euclid's lemma and $\gcd(2,3)=1$ imply
   $3^s\mid x_t-x_{t'}$.
5. If the indexed states are distinct, then two of them in an interval of
   width below $3^s$ cannot have equal past blocks: their nonzero difference
   would be a multiple of $3^s$ with smaller absolute value. In a
   least-period positive cycle, `CC-R7b` supplies the distinctness premise.

## Proof Of RWZ-R3

1. Let $H=\operatorname{ht}(L)$ and use the Knight phase $r$ corresponding
   to temporal phase $t$. `XRS-R12` and `CCA-R9` give

   ```math
   2^Hx_{\min}
   \le 2^{H-L_t}x_t
   <2^{H+1}x_{\min}.
   ```

   Division by $2^{H-L_t}$ proves `RWZ-R3.3`.
2. If $L_t\le h$, then

   ```math
   x_{\min}\le x_t<2^{h+1}x_{\min}.
   ```

   The containing interval has width less than
   $(2^{h+1}-1)x_{\min}$.
3. Under `RWZ-R3.4`, `RWZ-R2.3` makes the past length-$s$ blocks at all
   low-height phases distinct. Thus
   $\operatorname{low}_h(L)\le p_{\mathbf g}(s)$.
4. If a cyclic length-$s$ block of $\mathbf g$ is not $0^s$, its start lies
   among the $s$ predecessors of some positive-gap site. There are
   $r_{\mathrm{def}}(L)$ such sites, giving

   ```math
   p_{\mathbf g}(s)\le1+s r_{\mathrm{def}}(L).
   ```

5. For $\alpha=z/u$, the mechanical word is

   ```math
   a_t=\lfloor(t+1)\alpha\rfloor-\lfloor t\alpha\rfloor.
   ```

   A length-$s$ factor at intercept $\theta$ changes only when $\theta$
   crosses one of the rotation thresholds determined by
   $0,\alpha,\ldots,s\alpha$. These cut the circle into at most $s+1$
   factor classes, so $p_{\mathbf a}(s)\le s+1$.
6. The identity $g_t-a_t=L_t-L_{t+1}$ shows that $\mathbf g$ and
   $\mathbf a$ differ at exactly $\operatorname{chg}(L)$ coordinates.
   Changing one cyclic coordinate changes at most $s$ factor starts. Hence

   ```math
   p_{\mathbf g}(s)\le s+1+s\operatorname{chg}(L).
   ```

7. Rearrangement and integral ceilings prove `RWZ-R3.7`--`RWZ-R3.8`.
8. Each changing edge contributes at least one to total variation, while
   cyclicity gives

   ```math
   \sum_t|L_{t+1}-L_t|=2\operatorname{rise}(L).
   ```

   Thus $\operatorname{chg}(L)\le2\operatorname{rise}(L)$.
9. A changing edge cannot have two zero endpoints. Counting edge incidences
   at positive vertices gives $\operatorname{chg}(L)\le2\sigma(L)$.
10. Combine these inequalities with `IA-R2.27` to prove `RWZ-R3.9`.

## Proof Of RWZ-R4

1. On the displayed row, evaluate the exact expression in `CCA-R11.6` at
   $h=8$ with outward rounding. The resulting interval is

   ```math
   6{,}183{,}983{,}785.6077326\ldots
   <Q_8<
   6{,}183{,}983{,}785.6077327\ldots.
   ```

   Therefore $\operatorname{low}_8(L)\ge\lceil Q_8\rceil
   =6{,}183{,}983{,}786$.
2. Exact integer exponentiation gives

   ```math
   3^{53}-511\cdot2^{75}
   =78{,}211{,}485{,}708{,}910{,}263{,}207{,}475>0.
   ```

3. Since `CCA-R11.3` gives $x_{\min}<2^{75}$,
   $3^{53}>511x_{\min}$. Apply `RWZ-R3.7`--`RWZ-R3.9` with
   $(h,s)=(8,53)$ to obtain `RWZ-R4.3`--`RWZ-R4.4`.
4. `OAC-R17.2` gives

   ```math
   j\ge
   \left\lfloor
   \frac{\sigma(L)}{48(\Lambda_{n,u}-1)}
   \right\rfloor.
   ```

   The directed interval for $\Lambda_{n,u}-1$ isolates the floor at
   $1{,}352{,}472{,}082{,}896{,}411{,}196$.
5. `CCA-R11.4` and `CCA-R10.2` give

   ```math
   x_{\min}
   <
   \frac{\Lambda_{n,u}}
   {6(1-2^{-1/u})(\Lambda_{n,u}-1)}
   -\frac{\sigma(L)}{12(\Lambda_{n,u}-1)}.
   ```

   Substitution of the support floor and directed rounding gives an upper
   endpoint below $3.679237078\times10^{22}$.
6. The verifier and focused test named in `RWZ-R4` reproduce all integer and
   interval endpoints.

## Proof Of RWZ-R5

1. At exact height $\ell$, `RWZ-R3.3` places all corresponding odd states in
   $[2^\ell x_{\min},2^{\ell+1}x_{\min})$, whose width is less than
   $2^\ell x_{\min}$.
2. By definition,
   $3^{s_\ell}>2^\ell x_{\min}$.
3. `RWZ-R2.3` makes all past length-$s_\ell$ blocks at height $\ell$
   distinct. `RWZ-R3.5` then gives

   ```math
   N_\ell\le1+s_\ell r_{\mathrm{def}}(L).
   ```

4. Sum over $0\le\ell\le H$ and use
   $\sum_{\ell=0}^{H}N_\ell=u$ to prove `RWZ-R5.3`.
5. Rearrangement and the integral ceiling prove `RWZ-R5.4`.

## Proof Of RWZ-R6

1. By `SDP-R18e.2`, $I(L)$ is an ordinary-coordinate up-set. On row $b$ it
   is therefore empty or has the form $a\ge\ell_L(b)$ inside the Frobenius
   triangle.
2. The ambient staircase generated by $(a_i,b_i)$ has row
   $1\le a\le r_F(b)$. Its intersection with $I(L)$ is consequently the
   interval $\ell_L(b)\le a\le r_F(b)$.
3. Sum its normalized cell weights:

   ```math
   \sum_{a=\ell_L(b)}^{r_F(b)}2^{u+a-b-3}3^{b-1}
   =2^{u+\ell_L(b)-b-3}3^{b-1}
   \left(2^{w_F(b)}-1\right).
   ```

   Summation over occupied rows proves `RWZ-R6.1`.
4. The top occupied row equals $b_1$ because the first generator itself lies
   in $F$, and the ambient staircase has no row above $b_1$.
5. If $b<b_1$, upward closure of $I(L)$ gives
   $\ell_L(b)\ge\ell_L(b_1)$. The dyadic row exponent therefore exceeds the
   top exponent by at least $b_1-b>0$.
6. Since every remaining factor in the top row is odd, the top row is the
   unique least dyadic term. This proves `RWZ-R6.2` without a cancellation
   assumption.
7. After division by that dyadic power, every row has factor
   $3^{b-1}$, hence the common factor
   $3^{b_{\mathrm{bot}}-1}$. This proves `RWZ-R6.3`.
8. If $S_+(F)=mD$, use $\gcd(D,6)=1$ to transfer the exact dyadic valuation
   and ternary divisor to $m$. This proves `RWZ-R6.4`.

## Proof Of RWZ-R7

1. Write $t_i=u-b_i$. Gap positivity of each generator gives

   ```math
   a_i u+b_i z<uz
   \quad\Longrightarrow\quad
   a_i<\frac zu t_i.
   ```

2. `SDP-R18f.14`, divided by $24$, bounds the actual filter by its ambient
   path mass. Each path summand is strictly below

   ```math
   \frac14,2^{t_i+a_i}3^{u-t_i}
   <\frac{\Lambda_{n,u}}4,3^u.
   ```

   There are $k$ positive path increments. This proves the first inequality
   in `RWZ-R7.1`; divide by
   $D=3^u(\Lambda_{n,u}-1)$ for the second.
3. `RWZ-R6.4` gives
   $m\ge2^{\operatorname{edge}_2-2}3^{\operatorname{edge}_3}$. Combine with
   Step 2 and take base-two logarithms to prove `RWZ-R7.2`.
4. On the top row, temporal conversion gives
   $b_{\mathrm{top}}=u-t_{\mathrm{first}}$ and
   $\ell_L(b_{\mathrm{top}})=\mathfrak p_{t_{\mathrm{first}}}(L)+1$.
   Thus `RWZ-R6.4` gives

   ```math
   \operatorname{edge}_2(F)
   =t_{\mathrm{first}}(F)+\mathfrak p_{t_{\mathrm{first}}(F)}(L)
   =j_{t_{\mathrm{first}}(F)}(L).
   ```

   Nonnegativity of $\mathfrak p_t(L)$ and the definition of the bottom row
   prove `RWZ-R7.3`.
5. A temporal cell $(t,h)$ has
   $a=U_t-h+1$, $b=u-t$. It lies below some generator precisely when
   $a\le\operatorname{cap}_F(t)$, or
   $h>U_t-\operatorname{cap}_F(t)$. Intersect with $h\le L_t$ to obtain
   `RWZ-R7.4`.
6. Substitution into $\mathfrak p_t=U_t-L_t$ and
   $j_t=t+\mathfrak p_t$ proves `RWZ-R7.5`.
7. The child numerator exceeds the parent numerator by

   ```math
   \sum_t
   \left(2^{j_t(L')}-2^{j_t(L)}\right)3^{u-1-t}
   =4S_+(F)=4mD,
   ```

   proving `RWZ-R7.7`. Since `OAC-R2.3` makes the child an exact decoded
   rung and `OAC-R18.5` gives lcp $=2+\nu_2(m)$, Step 4 proves `RWZ-R7.6`.
8. On the displayed row, the generator antichain has $k\le z-1$. The
   directed certificate gives
   $\mathfrak B_{z-1}<76.245$. Integrality in `RWZ-R7.2` gives
   $\operatorname{edge}_2\le76$ and, using
   $\operatorname{edge}_2\ge2$,
   $\operatorname{edge}_3\le46$.
9. Step 4 gives $t_{\mathrm{first}}\le76$ and
   $a_1<(z/u)t_{\mathrm{first}}<44.458$, hence $a_1\le44$.
   The identity
   $t_{\mathrm{last}}=u-1-\operatorname{edge}_3$ gives the remaining
   statements in `RWZ-R7.8`.

## Proof Of RWZ-R8

1. For a principal generator, $\operatorname{cap}_F(t)$ is zero before
   $t_0$ and equals $a$ afterward.
2. The identity
   $\mathfrak p_{t+1}(L)-\mathfrak p_t(L)=g_t\ge0$ makes
   $\mathfrak p_t(L)$ nondecreasing. Hence the affected condition
   $\mathfrak p_t(L)<a$ holds on one interval, proving `RWZ-R8.1`.
3. There are at most $a-1$ positive increments before the last affected
   phase, because the depth there is at most $a-1$. The remaining
   $\operatorname{edge}_3+1$ gap positions give
   $r_{\mathrm{def}}(L)\le(a-1)+(\operatorname{edge}_3+1)$, proving
   `RWZ-R8.2`.
4. Put $\ell=\operatorname{edge}_2(F)$. Generator positivity and
   `RWZ-R7.2` give

   ```math
   a<\frac zu\ell,
   \qquad
   \operatorname{edge}_3(F)
   <\frac{\mathfrak B_1(n,u)-\ell}{\lambda_3}.
   ```

5. Add these inequalities to `RWZ-R8.2`. If
   $z/u\le1/\lambda_3$, the coefficient of $\ell$ is nonpositive, while
   $\ell\ge2$. Evaluation at $\ell=2$ proves `RWZ-R8.3`.
6. The directed displayed-row evaluation is below $25.157$, so integrality
   gives $r_{\mathrm{def}}(L)\le25$. This contradicts `SDP-R8.1` and proves
   `RWZ-R8.4`--`RWZ-R8.5`.
7. For the independent low-height proof, if $t$ is no later than the last
   affected phase and $L_t\le h$, then
   $U_t=\mathfrak p_t(L)+L_t\le a+h-1$. The number of nonnegative $t$ with
   $\lfloor tz/u\rfloor\le a+h-1$ is at most
   $\lceil(a+h)u/z\rceil$.
8. Only $\operatorname{edge}_3$ phases follow the last affected one. This
   proves `RWZ-R8.6`. The $k=1$ edge budget separately gives
   $a,\operatorname{edge}_3\le23$, so substitution at $h=3,4$ proves
   `RWZ-R8.7` against `CCA-R11.7`.

## Proof Of RWZ-R9

1. Since $\mathfrak B_2=\mathfrak B_1+1<41.018$, the integer edge bounds
   in `RWZ-R9.1` follow exactly as in `RWZ-R7`, including
   $a_1<(z/u)t_1$.
2. The second generator is actually occupied, and
   $\mathfrak p_t(L)$ is nondecreasing. Therefore
   $\mathfrak p_t(L)<a_2$ for all $t\le t_{\mathrm{last}}$.
3. Every phase with $L_t\le4$ in this initial interval has
   $U_t\le a_2+3$. There are at most
   $\lceil(a_2+4)u/z\rceil$ such phases and at most $24$ later phases.
   Comparing with `CCA-R11.7` gives

   ```math
   \left\lceil\frac{(a_2+4)u}{z}\right\rceil+24
   \ge3{,}370{,}832{,}656.
   ```

   Exact integer inversion gives $a_2\ge1{,}971{,}810{,}682$.
4. Between $t_2$ and $t_{\mathrm{last}}$, the second cap is active and
   constant, so `RWZ-R7.5` proves `RWZ-R9.3`. The child has
   $R=t_{\mathrm{last}}-t_2$ consecutive odd transitions.
5. Iterating $T_1(x)=(3x+1)/2$ shows that such a run requires
   $x'_{t_2}\equiv-1\pmod{2^R}$, hence $x'_{t_2}\ge2^R-1$.
6. `XRS-R12.2` applied to the legal decoded child gives
   $x'_{t_2}<2^{U_{t_2}-a_2+1}x'_0$. The exact rung jump gives
   $x'_0=x_0+4m$. Since `RWZ-R7.1` and $\mathfrak B_2<41.018$ imply
   $m<2^{40}$, the parent bound $x_0<2^{75}$ gives $x'_0<2^{76}$.
7. Steps 5--6 imply
   $t_{\mathrm{last}}-t_2\le U_{t_2}-a_2+77$. Use
   $t_{\mathrm{last}}\ge u-25$ to obtain

   ```math
   \left\lfloor\frac{t_2n}{u}\right\rfloor
   =t_2+U_{t_2}
   \ge u+a_2-102.
   ```

8. Substitute the Step-3 floor and invert exactly to get
   $t_2\ge88{,}014{,}609{,}702$, completing `RWZ-R9.2`.

## Proof Of RWZ-R10

1. Divide `RWZ-R7.7` by $4$. At an affected phase $p_t<c_t$, its summand is

   ```math
   \kappa_t3^{u-1-t}
   =2^{t+p_t-2}(2^{c_t-p_t}-1)3^{u-1-t}.
   ```

   The first affected position has $t+p_t=\operatorname{edge}_2(F)\ge2$,
   and this quantity is nondecreasing thereafter. Thus every $\kappa_t$ is
   integral and the divided collision is exactly `RWZ-R10.2`.
2. For $t\ge42$, $t+p_t-2\ge40$, so the corresponding term vanishes modulo
   $2^{40}$. Since `RWZ-R7.1` gives
   $0<m<2^{39.018}<2^{40}$ and $D$ is odd, multiplication by $D^{-1}$ and
   selection of the least residue prove `RWZ-R10.4`.
3. For $t\le u-26$, the ternary exponent $u-1-t$ is at least $25$, so the
   term vanishes modulo $3^{25}$. Since $m<2^{39.018}<3^{25}$ and
   $3\nmid D$, the same least-residue argument proves `RWZ-R10.5`. Both
   reductions retain the actual $c_t$, including a second-cap switch in a
   retained window.
4. Suppose $r=\operatorname{edge}_3(F)=24$. The strict edge budget allows
   only $\operatorname{edge}_2(F)=2$. Divisibility gives $3^{24}\mid m$,
   while `RWZ-R7.1` gives $m<2\cdot3^{24}$; hence $m=3^{24}$.
5. The top-contact identity is $2=t_1+p_{t_1}$. Combining
   $p_{t_1}<a_1<(z/u)t_1$ with integrality leaves only
   $(t_1,p_{t_1},a_1)=(2,0,1)$.
6. The strict second-generator inequality excludes $t_2=3$. If $t_2=4$,
   it forces $a_2=2$; every later switch is invisible modulo $8$. In both
   the late and $t_2=4$ branches, monotonicity and bottom occupation leave
   exactly the three residue cases in `RWZ-R10.8`. Terms from $t\ge5$ have
   dyadic valuation at least three.
7. On the displayed row, $u$ is even. Hence
   $mD\equiv3^{24}(-3^u)\equiv7\pmod8$, whereas the three possible left
   residues are $1,3,5$. This contradiction proves `RWZ-R10.6`.

## Proof Of RWZ-R11

1. Generator membership gives $p_{t_i}<a_i$. Monotonicity of $p_t$ makes
   the phases affected by the two cap levels exactly the nonempty intervals
   $I_1=[t_1,q_1]$ and $I_2=[t_2,q]$ in `RWZ-R11.1`. Since
   $p_u=z>a_2$, one has $q\le u-1$. Equations `RWZ-R7.3` and `RWZ-R7.6`
   identify $\ell=j_{t_1}$ and $r=u-1-q$ with the two filter edges.
2. Split `RWZ-R10.2` over $I_1$ and $I_2$. In the first block,

   ```math
   u-1-t=r+(q-q_1)+(q_1-t),
   ```

   while in the second block

   ```math
   u-1-t=r+(q-t),
   \qquad
   j_t-2=(\ell-2)+d+(j_t-j_{t_2}).
   ```

   Factoring $2^{\ell-2}3^r$ gives `RWZ-R11.3`. The divisor in
   `RWZ-R6.4` makes $\mu$ integral, while the exact valuation in
   `RWZ-R6.2` gives $\nu_2(m)=\ell-2$ and hence makes $\mu$ odd.
3. At $t=t_i+k$, expand one primitive summand as

   ```math
   2^{j_t-j_{t_i}}(2^{a_i-p_t}-1)
   =2^k(2^{\delta_i}-2^{e_{i,k}}).
   ```

   Since every phase in $I_i$ is affected,
   $0=e_{i,0}\le e_{i,k}\le\delta_i-1$. This proves `RWZ-R11.4`.
   Its first summand is odd and all later summands are even, so both
   $\mathcal P_i$ are positive odd integers.
4. The first summand alone gives the lower inequality in `RWZ-R11.5`.
   Replacing every $2^{\delta_i}-2^{e_{i,k}}$ by $2^{\delta_i}$ and summing
   the finite geometric series gives the strict upper inequality. Modulo
   $3$, only the final summand remains; because $2$ has order $2$ modulo
   $3$, this proves `RWZ-R11.6`.
5. Subtraction in `RWZ-R11.3`, together with oddness of the opposite block,
   gives the two valuations in `RWZ-R11.7`. Reduction modulo $2^d$ and
   $3^s$ gives the two modular gates. If the corresponding upper bound from
   `RWZ-R11.5` does not exceed the modulus, positivity makes the least
   residue equal to the block itself, proving `RWZ-R11.8`.
6. The join of the two principal cones is
   $c_1\vee c_2=\Phi(a_1,b_2)$. Row $b_2$ begins at $p_{t_2}+1$, so this
   join belongs to $I(L)$ exactly when $p_{t_2}<a_1$. If it does, then
   $q_1=t_2-1$. If it does not, monotonicity leaves either the seam crossing
   $p_{t_2-1}<a_1\le p_{t_2}$ or a genuine inactive gap. This proves the
   trichotomy `RWZ-R11.9`. The identity
   $s=h_2+g_{\mathrm{sep}}$ and `RWZ-R11.5` prove `RWZ-R11.10`.
7. The $k=2$ case of `RWZ-R7.1` gives

   ```math
   1\le\mu<2^{\mathfrak B_2-\ell-\lambda_3r}.
   ```

   The first-block contribution to `RWZ-R11.3` gives

   ```math
   2^{\delta_1}-1
   <\mu(\Lambda_{n,u}-1)3^{r+t_1+1}.
   ```

   Substitution of the multiplier ceiling cancels $r$ and proves
   `RWZ-R11.11`.
8. Divide `RWZ-R11.3` by $3^{h_2-1}$. Since
   $s-h_2+1=g_{\mathrm{sep}}+1$, multiplication of the two bounds in
   `RWZ-R11.5` gives exactly the lower and upper expressions in
   `RWZ-R11.12`.
9. For the displayed-row tail assume $t_2\le u-25$ and substitute
   $t=u-1-j$ in `RWZ-R10.5`. The retained cap is then $a_2$, and its summand
   is

   ```math
   2^{u-3-j+a_2}(1-2^{-w_j})3^j.
   ```

   Because $D\equiv2^n\pmod{3^{25}}$ and $n=u+z$, multiplication by
   $D^{-1}$ leaves $2^{-\bar a_2-3}$ and proves `RWZ-R11.14`.
10. Every retained tail term contains $3^r$. Divide the congruence by that
    power and by $2^{\ell-2}$. This yields `RWZ-R11.15` modulo
    $3^{25-r}$. Since $0<\mu<3^{25-r}$, its least residue is exact.
    Monotonicity gives $w_r\le\cdots\le w_{24}$ and the crossing at
    $r-1,r$; $p_t\le U_t$ gives the ceiling in `RWZ-R11.13`.
11. Reduce `RWZ-R11.3` modulo $3$. Since $D$ and $2$ are units,
    $3\mid\mu$ exactly when $3\mid\mathcal P_2$. Apply `RWZ-R11.6` to the
    bottom endpoint to prove `RWZ-R11.16` and the exact-versus-extra ternary
    valuation dichotomy.

## Proof Of RWZ-R12

1. Suppose $r=23$. The strict edge budget permits only $e=2,3,4$.
   Combining $e=t_1+p_{t_1}$ with
   $p_{t_1}<a_1<(z/u)t_1$ gives the six cells in `RWZ-R12.2`. Division of
   the exact multiplier ceiling by $2^{e-2}3^{23}$ gives respectively
   $\mu\in\{1,3,5\}$, $\mu=1$, and $\mu=1$.
2. Since $u\equiv0\pmod{64}$, $D\equiv-1\pmod{256}$ and
   $3^{23}\equiv75\pmod{256}$. For

   ```math
   b_t:=2^{t-2}3^{u-1-t},
   ```

   the only nonzero values modulo $256$ are

   ```math
   (b_2,\ldots,b_9)=(19,98,236,72,48,32,192,128).
   ```

   Monotone first-cap thresholds give exactly the residue sets in
   `RWZ-R12.3`; none meets its direct target.
3. At every $t\ge t_2$, the difference between the actual cap and the
   first-cap reference is divisible by $2^{t+a_1-2}$. The full correction is
   therefore divisible by $2^{t_2+a_1-2}$. It cannot vanish modulo $256$,
   so $t_2\le9-a_1$. Gap positivity then gives $a_2\le4$, proving
   `RWZ-R12.4` without assuming a late second cap.
4. Divide the exact mass by $2^{e-2}3^{u-1-t_1}$. Termwise geometric
   domination gives `RWZ-R12.5`. The coupled admissible schedules are

   ```math
   \begin{array}{c|c}
   (e,a_1,A)&s_2\\ \hline
   (2,1,2)&2,3,4,5,6\\
   (2,1,3)&4,5,6\\
   (2,1,4)&5,6\\
   (3,1,2)&1,2,3,4,5\\
   (3,1,3)&3,4,5\\
   (3,1,4)&4,5\\
   (4,1,2)&1,2,3,4\\
   (4,1,3)&2,3,4\\
   (4,1,4)&3,4\\
   (4,2,3)&2,3\\
   (4,2,4)&3.
   \end{array}
   ```

   These are exhaustive consequences of `RWZ-R12.4` and
   $A<(z/u)(e+s_2)$.
5. From
   $M<\Lambda/[2(\Lambda-1)]\le M+1$ one gets `RWZ-R12.6`. The two real
   comparisons in `RWZ-R12.7` are certified by the positive integer
   cross-products

   ```math
   3\cdot3^{28}=68{,}630{,}377{,}364{,}883
   >59(2M+1)=65{,}653{,}680{,}754{,}543,
   ```

   ```math
   5\cdot3^{30}=1{,}029{,}455{,}660{,}473{,}245
   >691(2M+1)=768{,}927{,}006{,}803{,}207.
   ```

   The Step-4 list shows that the upper envelope is maximized at
   $(a_1,A,s_2)=(2,4,3)$ for $e=4$ and $(1,4,5)$ for $e=2$. Thus the two
   $e=4$ cells and $e=2$, $\mu=5$ are impossible.
6. For $e=2$, $\mu=3$, the direct target is $7\pmod8$. The first-cap
   residues are $1,3,5$, while the earliest legal second cap has
   $t_2=4$ and correction divisible by $2^{4+1-2}=8$. This cell is
   impossible.
7. For $e=2$, $\mu=1$, the exact comparisons in `RWZ-R12.8` follow from

   ```math
   4\cdot3^{26}=10{,}167{,}463{,}313{,}316
   >9(2M+1)=10{,}014{,}968{,}250{,}693,
   ```

   ```math
   3\cdot3^{26}=7{,}625{,}597{,}484{,}987
   <7(2M-1)=7{,}789{,}419{,}750{,}525.
   ```

   Put $C_5=\sum_{j=0}^4(2/3)^j=211/81$. The mandatory cap layer
   $A-1$ contributes at least
   $2^{A-1}(2/3)^{s_2}C_5$ in the first five post-switch phases. Together
   with the pre-switch height-zero contribution, the ten Step-4 schedules
   show that every class outside `RWZ-R12.9` has the following lower bound;
   its minimum occurs at $(A,s_2,\theta_1)=(2,5,2)$:

   ```math
   G\ge\frac{46{,}309}{19{,}683}
   >\frac{45{,}927}{19{,}683}=\frac73.
   ```

8. Direct normalized evaluation of the five remaining classes modulo $64$
   gives $33,1,1,23,1$, with target $23$. The sole match is
   $(A,s_2,\theta_1)=(2,6,2)$. Modulo $128$, its only nonzero terms give
   $1+2/3=87$, while the target remains $23$. This proves
   `RWZ-R12.10` and eliminates $e=2$, $\mu=1$.
9. For $e=3$, work modulo $128$ and truncate after seven offsets. If
   $C_j=\sum_{i<j}(2/3)^i$, then

   ```math
   (C_1,\ldots,C_7)=(1,87,59,83,99,67,3).
   ```

   The height-threshold decomposition is

   ```math
   \begin{aligned}
   A=2:&\quad C_{\theta_1}+2(C_7-C_{s_2}),\\
   A=3:&\quad C_{\theta_1}
   +2(C_{\max(s_2,\theta_2)}-C_{s_2})
   +4(C_7-C_{s_2}),\\
   A=4:&\quad C_{\theta_1}
   +2(C_{\max(s_2,\theta_2)}-C_{s_2})
   +4(C_{\max(s_2,\theta_3)}-C_{s_2})
   +8(C_7-C_{s_2}).
   \end{aligned}
   ```

   Enumerating the monotone clamped thresholds gives exactly
   `RWZ-R12.11`. None of its required values is one of the seven possible
   $C_{\theta_1}$ values, so the $e=3$ cell is impossible.
10. All $r=23$ cells are excluded. Combine this with the $r=24$ exclusion
    in `RWZ-R10` to obtain $\operatorname{edge}_3(F)\le22$.

## Proof Of RWZ-R13

1. For binary words $U,V$, the repository convention gives

   ```math
   T_{UV}=T_V\circ T_U,
   \qquad
   \rho(UV)=3^{|V|_1}\rho(U)+2^{|U|}\rho(V).
   ```

   Since $D$ is odd, $T_B$ is an invertible affine map modulo $D$ for every
   $B$. Comparing its linear and translation parts proves `RWZ-R13.1`--
   `RWZ-R13.2`.
2. Suppose $W=UV$ has target signature $(n,u)$ and both $T_W$ and $T_U$
   are identities. Then $T_V=T_W\circ T_U^{-1}$ is an identity. Equivalently,
   if $(\ell,v)=(|U|,|U|_1)$, the multiplier clauses are compatible through

   ```math
   D=
   2^{n-\ell}(2^\ell-3^v)
   +3^v(2^{n-\ell}-3^{u-v}),
   ```

   while the concatenation identity above gives the translation clause.
3. If $v=0$, then $U=0^\ell$ with $1\le\ell\le z$ and identity forces
   $D\mid2^\ell-1$. If $v=u$, the nonempty complement is a pure-zero
   identity word of length at most $z$. Both contradict the first inequality
   in `RWZ-R13.3`.
4. Let $B$ have length $N$, weight $K\ge1$, and one-positions
   $j_0<\cdots<j_{K-1}$. Then $j_r\le N-K+r$, and summing the resulting
   geometric series proves `RWZ-R13.5`. Equality occurs exactly for
   $B=0^{N-K}1^K$.
5. For $1\le v\le u-1$, both $\rho(U)$ and $\rho(V)$ are positive multiples
   of $D$. Apply `RWZ-R13.5` to both words. Their zero counts sum to $z$, so
   their product gives `RWZ-R13.6`.
6. With $a=3/2$,

   ```math
   \frac{(3^v-2^v)(3^{u-v}-2^{u-v})}{2^u}
   =a^u+1-a^v-a^{u-v}.
   ```

   Convexity makes $a^v+a^{u-v}$ minimal at the two central integers.
   Therefore the right side of `RWZ-R13.6` is at most the forbidden bound in
   `RWZ-R13.3`, a contradiction.
7. If $W=AB$ is an identity, then
   $T_{BA}=T_A\circ T_W\circ T_A^{-1}$ is an identity. Rotate any proper
   cyclic factor to a prefix and apply the preceding steps. Concatenation of
   shorter identity words whose signatures sum to $(n,u)$ creates a target
   word with its first constituent as a proper identity prefix, proving
   `RWZ-R13.4`.
8. On the displayed row, `RWZ-R12.6` and $M<2^{40}$ give
   $\Lambda_{n,u}-1>2^{-41}$. The exact inequality $3^{10}>2^{15}$ gives
   $(2/3)^{100}<2^{-50}$. Since $u>200$ and $z<u$,

   ```math
   \frac{2^z}{3^u}
   <\left(\frac23\right)^u
   <\left(\frac23\right)^{200}
   <(\Lambda_{n,u}-1)^2.
   ```

   Multiplication by $3^{2u}$ proves `RWZ-R13.7`. The same gate implies both
   hypotheses in `RWZ-R13.3`.
9. For the scope counterexample, direct evaluation gives `RWZ-R13.8`. The
   multiplier of no prefix is the identity: prefixes $0^\ell$ have
   $1\le\ell\le3$, and prefixes $0^31^j$ would require
   $3+j\equiv3j\pmod4$. Since a repetition count divides both $10$ and $6$,
   only a square is possible, while the two halves differ. The factor $11$
   is itself an identity modulo $5$, establishing the stated rooted-only
   scope.

## Proof Of RWZ-R14

1. Put $p_\star=p_{t_1}$ and $t=t_1+k$ in `RWZ-R10.2`. Since
   $\ell=t_1+p_\star$, division by
   $2^{\ell-2}3^{u-1-t_1}$ gives

   ```math
   2^{-p_\star}\left(\frac23\right)^k
   (2^{c_t}-2^{p_t})_+.
   ```

   The left side becomes
   $\mu(\Lambda_{n,u}-1)3^{r+t_1+1}$, proving `RWZ-R14.1`.
2. Since $p_t\ge p_\star$, the first-cap width after normalization is at
   most $2^{\delta_1}-1$. At and after $t_2$, use

   ```math
   (2^{a_2}-2^{p_t})_+
   \le
   (2^{a_1}-2^{p_t})_++(2^{a_2}-2^{a_1}).
   ```

   Summing the two geometric majorants of ratio $2/3$ gives the first line
   of `RWZ-R14.2`. The inequality is strict because the actual cap support is
   finite while the positive majorant is infinite.
3. Gap positivity $a_2u<t_2z$ gives

   ```math
   \frac{2^{a_2+t_2}}{3^{t_2}}
   <\Lambda_{n,u}^{t_2/u}<\Lambda_{n,u}.
   ```

   Multiply by $(3/2)^{t_1}$ and by
   $2^{-p_\star}=2^{t_1-\ell}$ to obtain the second line of `RWZ-R14.2`.
   Replacing $a_2$ by $U_{t_2}-h$ gives `RWZ-R14.3`.
4. Write $E=\Lambda_{n,u}-1$, so $E\ge(2M+1)^{-1}$ and
   $\Lambda_{n,u}=1+E$. After multiplying `RWZ-R14.2` by $2^\ell$ and
   collecting the $E$ terms, any surviving cell must satisfy the strict
   reverse of `RWZ-R14.4`. This proves the screen.
5. At $r=22$, impose

   ```math
   p_{t_1}=\ell-t_1,
   \qquad
   p_{t_1}<a_1<\frac zu t_1,
   \qquad
   2^{\ell-2}3^{22}\mu\le M,
   ```

   with $\mu$ positive odd. Exact integer enumeration gives the $11$ rows
   and $24$ cases in `RWZ-R14.5`.
6. The nine applications of `RWZ-R14.4` are certified by the positive
   integer margins

   ```math
   \begin{array}{c|r}
   \text{comparison}&\text{left side minus right side}\\ \hline
   64\cdot3^{28}-3^6>921(2M+1)&439{,}249{,}632{,}795{,}858\\
   64\cdot3^{29}-3^7>2379(2M+1)&1{,}745{,}054{,}210{,}417{,}142\\
   64\cdot3^{29}-3^7>2763(2M+1)&1{,}317{,}748{,}898{,}387{,}574\\
   64\cdot3^{29}-3^7>3531(2M+1)&463{,}138{,}274{,}328{,}438\\
   48\cdot3^{27}-3^5>291(2M+1)&42{,}211{,}372{,}506{,}726\\
   56\cdot3^{26}-3^4>105(2M+1)&25{,}503{,}190{,}128{,}258\\
   52\cdot3^{25}-3^3>39(2M+1)&660{,}811{,}938{,}006.
   \end{array}
   ```

   The last line excludes $\mu=13$ in the $\ell=2$ cell, hence also
   $\mu=15,17$ by monotonicity. The other lines exclude the four
   $\ell=6$ cases, $(\ell,a_1,\mu)=(4,1,3)$, and $(3,1,7)$.
7. In the $\ell=2$, $\mu=1$ cell, the first normalized summand is $1$, so
   $\mathcal G_{\mathrm{cap}}\ge1$. But

   ```math
   3^{25}=847{,}288{,}609{,}443<2M-1
   ```

   and `RWZ-R12.6` give
   $\mathcal G_{\mathrm{cap}}=3^{25}(\Lambda_{n,u}-1)<1$, a contradiction.
8. For $(\ell,t_1,p_{t_1},a_1,\mu)=(5,4,1,2,1)$, the normalized target is
   $-3^{27}\equiv5\pmod8$. No second cap is legal at $t=5$. Including the
   only possible early cap $a_2=3$ at $t=6$, the complete reachable set is
   $\{1,3,7\}$. This excludes the cell and leaves exactly `RWZ-R14.6`.
9. At $r=21$, the six unconditional screens in `RWZ-R14.7` have positive
   margins

   ```math
   \begin{array}{c|r}
   160\cdot3^{26}-3^5>339(2M+1)&29{,}468{,}061{,}756{,}294\\
   160\cdot3^{27}-3^6>825(2M+1)&302{,}056{,}841{,}283{,}666\\
   160\cdot3^{27}-3^6>1017(2M+1)&88{,}404{,}185{,}268{,}882\\
   128\cdot3^{28}-3^7>2571(2M+1)&67{,}286{,}837{,}284{,}854\\
   128\cdot3^{29}-3^8>6945(2M+1)&1{,}056{,}471{,}135{,}913{,}698\\
   128\cdot3^{29}-3^8>7713(2M+1)&201{,}860{,}511{,}854{,}562.
   \end{array}
   ```

10. Apply `RWZ-R14.3` with $h=1$ to the
    $(5,21,5,0,2,3)$ cell and with $h=2$ to the
    $(7,21,7,0,4,1)$ cell. The corresponding positive margins are

    ```math
    (64\cdot3^{28}-729)-1305(2M+1)
    =11{,}944{,}320{,}766{,}290,
    ```

    ```math
    (512\cdot3^{29}-6561)-29601(2M+1)
    =2{,}199{,}522{,}634{,}284{,}258.
    ```

    Hence the respective offsets are $0$ and at most $1$, proving
    `RWZ-R14.8`.

## Proof Of RWZ-R15

1. From the definitions,

   ```math
   d=(t_2-t_1)+(p_{t_2}-p_{t_1}),
   \qquad
   t_2-t_1=h_1+g_{\mathrm{sep}},
   \qquad
   \delta_1=a_1-p_{t_1}.
   ```

   Subtracting $h_1+\delta_1$ proves `RWZ-R15.1`. If the cones overlap,
   $q_1=t_2-1$ and $p_{t_2}<a_1$; at a disjoint seam,
   $q_1=t_2-1$ and $p_{t_2}\ge a_1$; across a genuine gap,
   $q_1\le t_2-2$ and $p_{t_2}\ge a_1$. This proves `RWZ-R15.2`.
2. Divide `RWZ-R11.5` by $2^d$ and use
   $d=h_1+\delta_1+\operatorname{sep}_{12}$ to get `RWZ-R15.3`.
3. In overlap $\operatorname{sep}_{12}\le-1$. The lower bound in `RWZ-R15.3` proves
   $\mathcal P_1>2^d$ except possibly at the smallest integer parameters.
   If $h_1=1$, the exact expansion gives
   $\mathcal P_1=2^{\delta_1}-1$; comparison with
   $d=1+\delta_1+\operatorname{sep}_{12}$ leaves only
   $\operatorname{sep}_{12}=-1$ below $2^d$.
   The remaining boundary case
   $(h_1,-\operatorname{sep}_{12},\delta_1)=(2,1,1)$ has
   $\mathcal P_1=5>4=2^d$. This proves `RWZ-R15.4`.
4. When $g_{\mathrm{sep}}=0$, one has $s=h_2$. If $\delta_2=1$, every
   active phase has the same $p_t$, so
   $\mathcal P_2=3^{h_2}-2^{h_2}<3^s$. If $\delta_2\ge2$, then
   `RWZ-R11.5` gives
   $\mathcal P_2\ge(2^{\delta_2}-1)3^{h_2-1}\ge3^{h_2}$.
   This proves `RWZ-R15.5`.
5. If $\mu D/(2^d3^s)<1$, positivity makes each of its two summands less
   than $1$. In overlap, Steps 3--4 force
   $h_1=1$, $\operatorname{sep}_{12}=-1$, and $\delta_2=1$. The two remaining ratios
   sum to less than $1$ only when $\delta_1=h_2=1$. The primitive equation
   then gives $\mu D=3+2=5$. Since the displayed determinant exceeds $5$
   and equality $\mu D=2^d3^s$ has opposite parity, `RWZ-R15.7` follows.
6. At $t=q-j$,

   ```math
   j_t-j_{t_2}=h_2-1-j+\delta_2-f_j.
   ```

   Substitute this identity into `RWZ-R11.2` and factor
   $2^{h_2-1+\delta_2}$ to prove `RWZ-R15.8`.
7. Reduce `RWZ-R11.3` modulo $3^s$. Both $2^d$ and $D$ are units, so the
   $3$-adic orders of $\mu$ and $\mathcal P_2$ agree after truncation at
   $s$, proving `RWZ-R15.9`. For $e\le h_2$, every term of `RWZ-R15.8`
   with $j\ge e$ vanishes modulo $3^e$, proving `RWZ-R15.10`.
8. Modulo $3$, $1-2^{-f_0}$ vanishes exactly when $f_0$ is even. When
   $h_2\ge2$, reduce the first two terms modulo $9$ and use the order $6$ of
   $2$ modulo $9$. The three noncancellation patterns and two cancellation
   patterns are exactly `RWZ-R15.11`.
9. Since
   $m=2^{\ell-2}3^{r+\nu_3(\mu)}\mu_0$ with $\mu_0$ a positive integer,
   the mass ceiling proves `RWZ-R15.12`. On the displayed row, substitution
   of the $\mathfrak B_2$ interval at $r=22$ gives `RWZ-R15.13`.

## Proof Of RWZ-R16

1. Assume that a full-$D$ neutral two-generator filter has
   $r=\operatorname{edge}_3(F)=22$. Exact top-contact enumeration in
   `RWZ-R14.5` gives $11$ geometric cells and $24$ multiplier cases.
2. The nine positive cap-envelope margins, the lower real pin, and the exact
   early-cap-aware modulo-$8$ calculation in the proof of `RWZ-R14` exclude
   $11$ cases. The remaining $13$ targets in six cells are exactly the table
   `RWZ-R16.2`.
3. Fix one table cell and depth $Q$. Since

   ```math
   t+p_t-\ell\ge Q
   \qquad(t\ge t_1+Q),
   ```

   every later collision term is zero modulo $2^Q$. Conversely, any terminal
   prefix in the retained window can be held fixed until the mechanical
   ceiling admits a cap $a_2>p_t$, then held below that cap through
   $t_{\mathrm{last}}=u-23$. Thus one late branch represents exactly all
   $t_2\ge t_1+Q$ schedules.
4. For $t_1<t_2<t_1+Q$, enumerate every

   ```math
   a_1<a_2\le\left\lfloor\frac{zt_2-1}{u}\right\rfloor
   ```

   and every monotone prefix with $p_t\le U_t$ and $p_t<a_2$ after the
   switch. The normalized phase contribution is

   ```math
   \mathbf1_{p_t<c_t}
   2^{t+p_t-\ell}(2^{c_t-p_t}-1)3^{-(t-t_1)}
   \pmod{2^Q}.
   ```

   Hence the union of these early schedules and Step 3 is exactly the local
   prefix relaxation $\operatorname{Reach}^{\mathrm{loc}}_Q(c)$.
5. Every actual filter in the assumed $r=22$ slice supplies a cap schedule
   and monotone prefix in $\operatorname{Reach}^{\mathrm{loc}}_Q(c)$, together
   with its required target $-\mu3^{22+t_1+1}\pmod{2^Q}$.
6. The canonical exact certificate listed in the `RWZ-R16` Compute Support
   block independently constructs this union by forward and backward dynamic
   programs. All $371$ schedule bitsets agree, and all $13$ target-membership
   tests are false. This proves `RWZ-R16.3` and contradicts the assumption
   $r=22$.
7. `RWZ-R12.1` already gives $r\le22$. Step 6 therefore proves
   $r\le21$, which is `RWZ-R16.1`.

## Proof Of RWZ-R17

1. Fix a feasible proper factor signature $(\ell,v)$ as in `RWZ-R17.2` and
   suppose $D\mid2^\ell-3^v$. The complementary determinant identity is
   `RWZ-R17.4`. Because $3\nmid D$, it follows that
   $D\mid2^{n-\ell}-3^{u-v}$ as well.
2. Neither determinant difference vanishes: equality between a positive
   power of $2$ and a positive power of $3$ forces both exponents to vanish,
   whereas $1\le\ell<n$. Let
   $q_{\mathrm{fac}},q_{\mathrm{comp}}\in\mathbb Z\setminus\{0\}$ be the
   two $D$-quotients. Equation `RWZ-R17.5` follows.
3. The two quotients have opposite signs. If they were both positive, the
   right side of `RWZ-R17.5` would exceed $1$; if both were negative, it
   would be negative.
4. If $q_{\mathrm{fac}}>0>q_{\mathrm{comp}}$, positivity of the two
   integral multiples of $D$ gives

   ```math
   D\le2^\ell-3^v<2^\ell,
   \qquad
   D\le3^{u-v}-2^{n-\ell}<3^{u-v}.
   ```

   Hence the strict logarithmic inequality in `RWZ-R17.6` holds. Its final
   bound is $\ell+u-v=u+(\ell-v)\le u+z=n$.
5. If $q_{\mathrm{fac}}<0<q_{\mathrm{comp}}$, the symmetric estimates give

   ```math
   D<3^v,
   \qquad
   D<2^{n-\ell},
   ```

   and therefore `RWZ-R17.7`, using $n-\ell+v\le n$. Both sign cases
   contradict `RWZ-R17.1`.
6. For the displayed-row import, take base-$2$ and base-$3$ logarithms of
   `RWZ-R13.7`, add the resulting strict lower bounds, and use
   $\lambda_3=\log_2 3$. The exact excess over $n$ is the last term of
   `RWZ-R17.8`, which is positive because $z<u<\lambda_3u$. This proves the
   displayed-row corollary without a verified-basin or state-size input.

## Proof Of RWZ-R18

1. Assume the terminal plateau in `RWZ-R18.1`. In the $3$-adic expansion
   `RWZ-R15.8`, every term with $j\ge b_{\mathrm{term}}$ is divisible by
   $3^{b_{\mathrm{term}}}$. For the remaining terms,

   ```math
   \sum_{j=0}^{b_{\mathrm{term}}-1}
   \left(\frac32\right)^j
   \equiv-2\pmod{3^{b_{\mathrm{term}}}}.
   ```

   Multiplication by
   $2^{h_2-1+\delta_2}(1-2^{-f_\star})$ proves the first line of
   `RWZ-R18.1`.
2. Since $b_{\mathrm{term}}\le h_2\le s$, reduce `RWZ-R11.3` modulo
   $3^{b_{\mathrm{term}}}$. The first primitive block vanishes, and Step 1
   gives

   ```math
   \mu D
   \equiv
   -2^{d+h_2+\delta_2-f_\star}(2^{f_\star}-1)
   \pmod{3^{b_{\mathrm{term}}}}.
   ```

   Use $D\equiv2^n$ and

   ```math
   n-(d+h_2+\delta_2-f_\star)
   =z+r+\ell+f_\star-a_2
   ```

   to prove the divisibility statement in `RWZ-R18.1`.
3. If $\delta_2=1$, monotonicity and
   $1\le f_0\le\cdots\le f_{h_2-1}\le\delta_2$ force $f_j=1$ throughout.
   Set $b_{\mathrm{term}}=h_2$ in Step 2 and use
   $a_2=p_{t_2}+1$ to get `RWZ-R18.2`. Its reduction modulo $3$ shows
   $3\nmid\mu$.
4. The bound $p_{t_2}\le U_{t_2}\le z-1$ gives
   $k_{\mathrm{term}}=z+r+\ell-p_{t_2}>0$. If $\mu=1$, divisibility by
   $3$ makes $k_{\mathrm{term}}$ odd. LTE gives

   ```math
   \nu_3(2^{k_{\mathrm{term}}}+1)
   =1+\nu_3(k_{\mathrm{term}}),
   ```

   proving `RWZ-R18.3`.
5. For the displayed $r=21$ slice, define the exact screen margins

   ```math
   \begin{aligned}
   \operatorname{Env}_{21}(\ell,t_1,p_\star,a_1;\mu)
   &:=
   2^\ell\mu3^{22+t_1}-3^{t_1+1}\\
   &\quad-(2M+1)
   \left[3\cdot2^\ell(2^{a_1-p_\star}-1)+3^{t_1+1}\right],\\
   \operatorname{Pin}_{21}(\ell,t_1,p_\star,a_1;\mu)
   &:=
   (2^{a_1-p_\star}-1)(2M-1)-\mu3^{22+t_1}.
   \end{aligned}
   ```

   The global envelope excludes whenever $\operatorname{Env}_{21}\ge0$.
   The mandatory first summand requires $\operatorname{Pin}_{21}<0$.
   Exact top-contact enumeration gives the following complete endpoint
   table. Each displayed range advances through odd integers.

   | $(\ell,t_1,p_\star,a_1)$ | raw $\mu$ | last $\operatorname{Env}_{21}<0$ | first $\operatorname{Env}_{21}\ge0$ | after both screens |
   |---|---:|---:|---:|---:|
   | $(2,2,0,1)$ | $1,\ldots,53$ | $37:-1{,}598{,}624{,}353{,}842$ | $39:660{,}811{,}938{,}006$ | $5,\ldots,37$ |
   | $(3,3,0,1)$ | $1,\ldots,25$ | $17:-1{,}610{,}045{,}373{,}918$ | $19:11{,}946{,}572{,}377{,}170$ | $3,\ldots,17$ |
   | $(4,4,0,1)$ | $1,\ldots,13$ | $7:-39{,}128{,}333{,}999{,}802$ | $9:42{,}211{,}372{,}506{,}726$ | $1,3,5,7$ |
   | $(4,4,0,2)$ | $1,\ldots,13$ | $9:-64{,}614{,}955{,}500{,}666$ | $11:16{,}724{,}751{,}005{,}862$ | $3,5,7,9$ |
   | $(5,4,1,2)$ | $1,3,5$ | $3:-133{,}211{,}351{,}256{,}762$ | $5:29{,}468{,}061{,}756{,}294$ | $1,3$ |
   | $(5,5,0,1)$ | $1,3,5$ | $3:-185{,}981{,}397{,}755{,}502$ | $5:302{,}056{,}841{,}283{,}666$ | $1,3$ |
   | $(5,5,0,2)$ | $1,3,5$ | $3:-399{,}634{,}053{,}770{,}286$ | $5:88{,}404{,}185{,}268{,}882$ | $1,3$ |
   | $(6,5,1,2)$ | $1,3$ | $1:-536{,}826{,}845{,}282{,}478$ | $3:439{,}249{,}632{,}795{,}858$ | $1$ |
   | $(6,6,0,1)$ | $1,3$ | $1:-1{,}183{,}175{,}223{,}817{,}866$ | $3:1{,}745{,}054{,}210{,}417{,}142$ | $1$ |
   | $(6,6,0,2)$ | $1,3$ | $1:-1{,}610{,}480{,}535{,}847{,}434$ | $3:1{,}317{,}748{,}898{,}387{,}574$ | $1$ |
   | $(6,6,0,3)$ | $1,3$ | $1:-2{,}465{,}091{,}159{,}906{,}570$ | $3:463{,}138{,}274{,}328{,}438$ | $1$ |
   | $(7,6,1,2)$ | $1$ | -- | $1:67{,}286{,}837{,}284{,}854$ | empty |
   | $(7,6,1,3)$ | $1$ | $1:-787{,}323{,}786{,}774{,}282$ | -- | $1$ |
   | $(7,7,0,1)$ | $1$ | -- | $1:1{,}056{,}471{,}135{,}913{,}698$ | empty |
   | $(7,7,0,2)$ | $1$ | -- | $1:201{,}860{,}511{,}854{,}562$ | empty |
   | $(7,7,0,3)$ | $1$ | $1:-1{,}507{,}360{,}736{,}263{,}710$ | -- | $1$ |
   | $(7,7,0,4)$ | $1$ | $1:-4{,}925{,}803{,}232{,}500{,}254$ | -- | $1$ |

   The lower-pin endpoint checks are

   | $(\ell,t_1,p_\star,a_1)$ | last excluded | first permitted |
   |---|---:|---:|
   | $(2,2,0,1)$ | $\mu=3:265{,}485{,}640{,}632$ | $\mu=5:-299{,}373{,}432{,}330$ |
   | $(3,3,0,1)$ | $\mu=1:265{,}485{,}640{,}632$ | $\mu=3:-1{,}429{,}091{,}578{,}254$ |
   | $(4,4,0,2)$ | $\mu=1:796{,}456{,}921{,}896$ | $\mu=3:-4{,}287{,}274{,}734{,}762$ |

   For every other cell, $\operatorname{Pin}_{21}(\ell,t_1,p_\star,a_1;1)<0$;
   the largest value is $-1{,}429{,}091{,}578{,}254$. Both margins are
   monotone in the needed direction, so the table proves the exact
   $17/77\to14/46$ reduction `RWZ-R18.4`.
6. Under $\delta_2=1$ and $\mu=1$ on this slice,
   $k_{\mathrm{term}}\le z+21+7=z+28=80{,}448{,}749{,}333<3^{23}$.
   Therefore $\nu_3(k_{\mathrm{term}})\le22$, and Steps 3--4 give
   $h_2\le23$. Since $h_2=u-r-t_2$, this is $t_2\ge u-44$, proving
   `RWZ-R18.5`.
7. In the cell of `RWZ-R18.6`, `RWZ-R14.8` gives
   $a_2=U_{t_2}$, so $\delta_2=U_{t_2}-p_{t_2}=L_{t_2}$.
   Because $3\mid\mu$, `RWZ-R11.16` makes $f_0$ positive and even. Hence
   $2\le f_0\le\delta_2=L_{t_2}$.
8. In the cell of `RWZ-R18.7`, assume $\delta_2=1$ and put
   $o=h_2^{\mathrm{off}}\in\{0,1\}$. Direct floor substitution gives

   | $h_2$ | $\lceil z(h_2+21)/u\rceil$ | $k_{\mathrm{term}}$ for $o=0$ | $k_{\mathrm{term}}$ for $o=1$ | permitted |
   |---:|---:|---:|---:|---:|
   | $1$ | $13$ | $42$ | $43$ | $o=1$ |
   | $2$ | $14$ | $43$ | $44$ | none |
   | $3$ | $15$ | $44$ | $45$ | $o=1$ |
   | $4$ | $15$ | $44$ | $45$ | none |

   The bound $z/u<3/5$ gives $k_{\mathrm{term}}\le57$ for $h_2\le23$;
   LTE excludes $h_2\ge5$. The table leaves exactly
   $(h_2^{\mathrm{off}},h_2)=(1,1),(1,3)$. Substitution in
   $t_2=u-21-h_2$, $a_2=U_{t_2}-1$, and
   $p_{t_2}=a_2-1$ gives the two triples in `RWZ-R18.7`.

## Proof Of RWZ-R19

1. Assume $r=\operatorname{edge}_3(F)=21$. The exact residual-$Q=20$
   prefix certificate regenerates every top-contact tuple allowed by the edge
   budget, top contact, gap positivity, and multiplier ceiling. Every actual
   filter prefix lies in its local reachable relaxation. Exact target
   membership leaves only the two cells in `RWZ-R19.2`.
2. For $(\ell,t_1,p_{t_1},a_1)=(7,7,0,4)$, the multiplier ceiling gives
   $\mu=1$. The residual-$Q=24$ continuation exhausts one late and $152$
   early cap schedules. Its target

   ```math
   12{,}354{,}157\pmod{2^{24}}
   ```

   is absent from their union. An independent replay made the corrected
   forward engine, backward engine, and original prefix engine agree
   schedule by schedule.
3. For $(\ell,t_1,p_{t_1},a_1)=(5,5,0,2)$, the multiplier ceiling gives
   $\mu\in\{1,3,5\}$. The exact positive margin

   ```math
   88{,}404{,}185{,}268{,}882
   ```

   obtained by evaluating `RWZ-R14.4` excludes $\mu=5$.
4. For $\mu=1,3$, enumerate one late and every $5<t_2<29$ early schedule,
   with

   ```math
   2<a_2\le
   \left\lfloor\frac{zt_2-1}{u}\right\rfloor.
   ```

   There are exactly $173$ schedules. Terms from $t\ge29=t_1+24$ vanish
   modulo $2^{24}$, and every retained late terminal prefix extends to a
   later legal generator. Thus this union contains every actual fixed-cell
   prefix relevant to the two targets.
5. The canonical exact certificate constructs every schedule union by
   independent forward and backward dynamic programs. All $173$ pairs agree.
   Their combined reachable set has cardinality $569{,}219$ and SHA-256
   `fb2c04d9ebb67c18af79fa79f69f7ef490707e600789345d37c6cc71776bd75d`.
   Neither target in the first line of `RWZ-R19.3` occurs. Independent audit
   recomputed the union, hash, geometry counts, and both target absences.
6. Steps 2--5 exclude both cells in `RWZ-R19.2`, contradicting $r=21$.
   Hence $r\ne21$. Combining this with `RWZ-R16.1` proves
   $\operatorname{edge}_3(F)\le20$.

## Proof Of RWZ-R20

1. Let a cyclic factor $B$ occur at two distinct roots of a target affine
   identity word $W$, and write the rooted rotations as $BC$ and $BC'$.
   Rotation conjugacy and $\gcd(D,6)=1$ give

   ```math
   T_C=T_{C'}=T_B^{-1}.
   ```

   The complements have the same length and weight, so equality of their
   affine maps is exactly $D\mid\rho(C)-\rho(C')$.
2. If $C=C'$, the two full rotations are equal. The corresponding
   nontrivial repetition count divides both $n$ and $u$, contradicting
   $\gcd(n,u)=1$. Thus $C\ne C'$.
3. For a fixed signature $(N,K)$, parity of $\rho(C)$ recovers the first
   bit. The recurrences

   ```math
   \rho(0V)=2\rho(V),
   \qquad
   \rho(1V)=3^{K-1}+2\rho(V)
   ```

   then recover the word inductively. Hence the difference in Step 1 is a
   nonzero multiple of $D$. It also forces $1\le K\le N-1$, since either
   endpoint weight has a unique word. Placing all $K$ ones first or last
   gives the exact endpoint interval

   ```math
   3^K-2^K\le\rho(C)\le2^{N-K}(3^K-2^K).
   ```

   Its diameter proves `RWZ-R20.2`.
4. On the displayed row, `RWZ-R12.6` gives
   $D/3^u\ge(2M+1)^{-1}$. The exact inequalities

   ```math
   2(2M+1)<3^{26},
   \qquad
   6(2M+1)<3^{27},
   \qquad
   5(2M+1)<3^{27}
   ```

   prove `RWZ-R20.3`.
5. Suppose a factor of length $\ell\ge z+24$ repeats. If $\ell=n$, two full
   rotations coincide, so a nontrivial repetition count divides both $n$ and
   $u$, contrary to $\gcd(n,u)=1$. Hence $z+24\le\ell<n$ and `RWZ-R20.2`
   applies. Put $q_C=N-K$. If $\ell\ge z+25$, then
   $N=n-\ell\le u-25$. The case $q_C=0$ has a
   unique complement, while for $q_C\ge1$,

   ```math
   \frac{2^{q_C}-1}{3^{q_C}}\le\frac13
   ```

   makes the diameter in `RWZ-R20.2` smaller than
   $3^{N-1}\le3^{u-26}<D$. Thus only $\ell=z+24$ remains, with
   $N=u-24$ and $K=u-24-q_C$.
6. At $\ell=z+24$, $q_C=0$ is unique. For $q_C\ge4$, the sharper ratio bound
   $(2^{q_C}-1)/3^{q_C}\le15/81$ makes the diameter smaller than
   $5\cdot3^{u-27}<D$. For $q_C=1$, zeros at canonical physical indices
   $j^{(0)}_1<j^{(0)}_2$ give the complements $C^{[1]},C^{[2]}$ and

   ```math
   \rho(C^{[1]})-\rho(C^{[2]})
   =2^{j^{(0)}_1}3^{K-j^{(0)}_2}
   \left(3^{j^{(0)}_2-j^{(0)}_1}-2^{j^{(0)}_2-j^{(0)}_1}\right).
   ```

   A collision would therefore contradict `RWZ-R17.2` at the feasible
   proper signature
   $(j^{(0)}_2-j^{(0)}_1,j^{(0)}_2-j^{(0)}_1)$.
7. For $q_C\in\{2,3\}$ and physical zero indices
   $0\le j^{(0)}_1<\cdots<j^{(0)}_{q_C}<N$, telescope the one-position
   expansion of $\rho$ to obtain `RWZ-R20.5`. When $q_C=2$,
   `RWZ-R20.3` and the diameter show that the absolute difference equals
   $D$. Name the complements so that
   $\rho(C_{\mathrm{hi}})-\rho(C_{\mathrm{lo}})=D$. The higher
   zero-index sum exceeds $2$. The inequality

   ```math
   (2/3)^{j^{(0)}_1}+3(2/3)^{j^{(0)}_2}>2
   ```

   holds only for $\{j^{(0)}_1,j^{(0)}_2\}=\{0,1\}$ or $\{0,2\}$. When
   $q_C=3$, the corresponding threshold is $6$, and

   ```math
   (2/3)^{j^{(0)}_1}
   +3(2/3)^{j^{(0)}_2}
   +9(2/3)^{j^{(0)}_3}>6
   ```

   holds only for the high zero set $\{0,1,2\}$. Each classified high
   complement has no trailing zero.
8. The last one of the lower complement is at physical index
   $N-1-\operatorname{trail}_0(C_{\mathrm{lo}})$, whereas the high
   complement ends in one. Hence

   ```math
   \rho(C_{\mathrm{hi}})\equiv2^{N-1},
   \qquad
   \rho(C_{\mathrm{lo}})
   \equiv2^{N-1-\operatorname{trail}_0(C_{\mathrm{lo}})}\pmod3.
   ```

   For $q_C=2$, the high-minus-low residues at
   $\operatorname{trail}_0(C_{\mathrm{lo}})=0,1,2$ are
   $0,-2^{u-25},0$. For $q_C=3$, those at
   $\operatorname{trail}_0(C_{\mathrm{lo}})=0,1,2,3$ are
   $0,-2^{u-25},0,-2^{u-27}$. The zero cases cannot equal $D$ modulo $3$.
   A nonzero case and $D\equiv2^n$ would give
   $-1\equiv2^{z+25}$ or $-1\equiv2^{z+27}\pmod3$, impossible because the
   displayed $z$ is odd. Hence no length-$(z+24)$ factor repeats.
9. Equal cyclic factors of any greater length have equal first $z+24$ bits
   at the same roots, contradicting Step 8. This proves `RWZ-R20.4`.

## Proof Of RWZ-R21

1. Retain the primitive two-block notation from `RWZ-R11`. Since
   $q_1=t_1+h_1-1$, $q=u-1-r$, and $d<n$, `RWZ-R11.7` gives

   ```math
   d=\nu_2\!\left(
   \mu3^{r+t_1+1}
   +\sum_{k=0}^{h_1-1}
   \left(\frac23\right)^k
   (2^{\delta_1}-2^{e_{1,k}})
   \right).
   ```

   Summation by parts proves the head identity in `RWZ-R21.3`.
2. Order the head jump indices as
   $0<\iota_1<\cdots<\iota_{\operatorname{jmp}_{\mathrm{hd}}}<h_1$, with
   $\iota_0=0$ and
   $\iota_{\operatorname{jmp}_{\mathrm{hd}}+1}=h_1$. The geometry gives

   ```math
   d=(t_2-t_1)+(p_{t_2}-p_{t_1})\ge h_1.
   ```

   Before the jump at $\iota_i$, every omitted jump term is divisible by
   $2^{\iota_i}$ in $\mathbb Z[1/3]$, as is the terminal term. The complete
   expression is divisible by $2^d$, so the partial expression is divisible
   by $2^{\iota_i}$.
3. Clearing the partial expression by $3^{\iota_{i-1}}$ gives a positive
   integer. Indeed,

   ```math
   \sum_{e_{1,k}>e_{1,k-1}}
   (2^{e_{1,k}}-2^{e_{1,k-1}})
   \le2^{\delta_1-1}-1
   <\operatorname{amp}_{\mathrm{hd}}.
   ```

   Its upper bound is
   $3^{\iota_{i-1}}\operatorname{amp}_{\mathrm{hd}}$, hence

   ```math
   \iota_i
   <\lambda_3\iota_{i-1}
   +\log_2\!\operatorname{amp}_{\mathrm{hd}}.
   ```

   Iteration and $\operatorname{jmp}_{\mathrm{hd}}+1\le\delta_1$ prove
   the $h_1$ inequalities in `RWZ-R21.2`.
4. Clearing the complete head identity by $3^{h_1}$ gives a positive integer
   below $3^{h_1}\operatorname{amp}_{\mathrm{hd}}$. Therefore

   ```math
   d<\lambda_3h_1+\log_2\!\operatorname{amp}_{\mathrm{hd}},
   ```

   which proves the remaining head inequalities. If $\delta_1=1$, there are
   no head jumps. Direct factorization gives `RWZ-R21.4`; if its first
   inequality is strict, the residual factor is odd and $d=h_1$.
5. Since $h_2\le s$, reduce `RWZ-R11.3` modulo $3^{h_2}$ and substitute
   `RWZ-R15.8`. The exponent identity

   ```math
   n-d-h_2-\delta_2+1
   =k_{\mathrm{term}}-\delta_2+1
   ```

   proves the terminal congruence in `RWZ-R21.3`.
6. Exact summation by parts gives

   ```math
   \begin{aligned}
   \sum_{j<h_2}\left(\frac32\right)^j(1-2^{-f_j})
   =&-2(1-2^{-f_0})\\
   &-2\sum_{f_j>f_{j-1}}
   \left(\frac32\right)^j(2^{-f_{j-1}}-2^{-f_j})\\
   &+2\left(\frac32\right)^{h_2}(1-2^{-f_{h_2-1}}).
   \end{aligned}
   ```

   The last term vanishes modulo $3^{h_2}$. Every positive partial before a
   terminal jump is divisible by the corresponding power of $3$ in
   $\mathbb Z[1/2]$.
7. Put $k_{\mathrm{base}}:=k_{\mathrm{term}}-\delta_2+1$. Since
   $a_2u<t_2z$ and
   $\varepsilon_{n,u}:=n-\lambda_3u>0$,

   ```math
   k_{\mathrm{base}}-(\lambda_3-1)h_2
   >\varepsilon_{n,u}\left(1-\frac{t_2}{u}\right)
    +\lambda_3r+\ell+1>0.
   ```

   Hence $3^j<2^{k_{\mathrm{base}}+j}$ for $j<h_2$ and
   $k_{\mathrm{term}}\ge\delta_2$.
8. Order the terminal jump indices as
   $0<\xi_1<\cdots<\xi_{\operatorname{jmp}_{\mathrm{term}}}<h_2$, with
   $\xi_0=0$ and
   $\xi_{\operatorname{jmp}_{\mathrm{term}}+1}=h_2$.
   Before $\xi_i$, let $f_{\max}$ be the largest included deficit.
   Multiplication by $2^{\xi_{i-1}+f_{\max}-1}$ clears all denominators.
   The target contributes at most $\mu$ units of size
   $2^{k_{\mathrm{term}}+\xi_{i-1}}$; the baseline
   contributes less than one; each previous jump contributes less than one;
   and there are at most $f_{\max}-1$ such jumps. Thus the cleared positive
   integer is below

   ```math
   (\mu+\delta_2)2^{k_{\mathrm{term}}+\xi_{i-1}}.
   ```

   Divisibility by the next power of $3$ yields the terminal recurrence in
   the proof of `RWZ-R21.2`. Iteration gives its first terminal inequality;
   $\operatorname{jmp}_{\mathrm{term}}+1
   \le\delta_2-f_0+1\le\delta_2$ gives the second.
9. At displayed $r=21$, the $35$ cells of `RWZ-R18.4` with
   $\delta_1=1$ have $r+t_1\in\{23,24,25,26,27\}$. The residues

   ```math
   -3^{-(r+t_1)}\pmod{256}
   \in\{157,223,245,167,141\}
   ```

   miss all allowed multipliers. Thus
   $\nu_2(\mu3^{r+t_1}+1)\le7$. Formula `RWZ-R21.4` and the exact table give

   ```math
   d\le60,
   \quad t_2\le66,
   \quad\delta_2\le39,
   \quad h_2\ge u-87,
   \quad k_{\mathrm{term}}\le z+27.
   ```

   The terminal contraction instead gives
   $h_2<\sum_{i=1}^{39}\lambda_3^{-i}(z+34)<u-87$, a contradiction.
10. The other $11$ displayed $r=21$ multiplier cases have
    $\log_2\operatorname{amp}_{\mathrm{hd}}<49$ and
    $\sum_{i=0}^4\lambda_3^i<16$. Hence

    ```math
    d<784,
    \quad t_2\le790,
    \quad h_2\ge u-811,
    \quad\delta_2\le473,
    \quad
    k_{\mathrm{term}}+\log_2(\mu+\delta_2)<z+37.
    ```

    If $\operatorname{jmp}_{\mathrm{term}}\le38$, terminal contraction
    gives
    $h_2<\sum_{i=1}^{39}\lambda_3^{-i}(z+37)<u-811$. The exact inequalities

    ```math
    \lambda_3^{-39}>
    \left(\frac58\right)^{39}>
    \left(\frac2{21}\right)^7\frac3{20},
    \qquad
    384z>846\cdot20\cdot21^7
    ```

    certify both strict comparisons in Steps 9--10. Therefore
    $\operatorname{jmp}_{\mathrm{term}}\ge39$ and $\delta_2\ge40$.
    The terminal valuation cases in `RWZ-R15.11` give the two refinements in
    `RWZ-R21.5`.
11. In the fixed cell of `RWZ-R21.6`, the complete evaluation of the head
    identity is

    ```math
    \begin{array}{c|c|c|c}
    \mu&\text{head jump}&h_1&d\\ \hline
    1&\text{none}&1&1\\
    1&\text{none}&2&6\\
    1&\iota_1=2&3&3\\
    3&\text{none}&1&2\\
    3&\iota_1=1&2&5\\
    3&\iota_1=1&3&3
    \end{array}
    ```

    The no-jump branch ends at
    $h_1\le\nu_2(\operatorname{amp}_{\mathrm{hd}})$; if a jump occurs,
    its index is forced to equal that valuation, and the remaining valuation
    is respectively $1$ or $2$. Hence this list is exhaustive and gives
    $d\in\{1,3,6\}$ for $\mu=1$ and $d\in\{2,3,5\}$ for $\mu=3$.

    Thus $t_2\le11$, $\delta_2\le6$, $h_2\ge u-32$, and
    $k_{\mathrm{term}}+\log_2(\mu+\delta_2)<z+30$. Since

    ```math
    \sum_{i=1}^{6}\lambda_3^{-i}<\frac{13}{8},
    \qquad
    13(z+30)<8(u-32),
    ```

    terminal contraction is impossible. This proves `RWZ-R21.6`.
12. At displayed $r=20$, the edge budget, top contact, gap positivity, and
    multiplier ceiling give

    ```math
    \ell,t_1\le9,
    \quad a_1,\delta_1\le5,
    \quad\mu<256,
    \quad r+t_1\le29.
    ```

    Hence
    $\log_2\operatorname{amp}_{\mathrm{hd}}<55$ and
    $\sum_{i=0}^5\lambda_3^i<27$. Head contraction gives

    ```math
    d<1485,
    \quad t_2\le1493,
    \quad h_2\ge u-1513,
    \quad\delta_2\le895,
    \quad
    k_{\mathrm{term}}+\log_2(\mu+\delta_2)<z+40.
    ```

    If $\operatorname{jmp}_{\mathrm{term}}+1\le37$, terminal contraction
    contradicts $h_2\ge u-1513$. The exact comparison is certified by

    ```math
    \lambda_3^{-37}>
    \left(\frac58\right)^{37}>
    \left(\frac2{21}\right)^7\frac38,
    \qquad
    384z>1554\cdot8\cdot21^7.
    ```

    Therefore $\operatorname{jmp}_{\mathrm{term}}\ge37$ and
    $\delta_2\ge38$. The $3$- and $9$-divisibility refinements follow as in
    Step 10, proving `RWZ-R21.7`.

## Proof Of RWZ-R22

1. Let $L$ be a decoded full-zero legal parent on the displayed row and let
   $I(L')=I(L)\setminus F$ be the legal child obtained by removing a
   nonempty proper full-$D$ neutral upper filter. Since
   $D\mid\rho(L)$ and `RWZ-R7.7` gives

   ```math
   \rho(L')-\rho(L)=4mD,
   ```

   one has $D\mid\rho(L')$. The child word has the same length $n$ and
   weight $u$ as the parent. Together with $D=2^n-3^u$, `RWZ-R13.2`
   therefore gives $T_{w(L')}=\operatorname{id}\pmod D$.
2. Write $(a_k,b_k)$ for the last irredundant generator,
   $t_k=u-b_k$, $r=\operatorname{edge}_3(F)$, and
   $q=u-1-r=t_{\mathrm{last}}(F)$. On every $t_k\le t\le q$, the last cap
   is $a_k$. Monotonicity of $\mathfrak p_t(L)$ and the definition of $q$
   as the last affected phase give $\mathfrak p_t(L)<a_k$ throughout.
   Hence `RWZ-R7.5` gives

   ```math
   \mathfrak p_t(L')=a_k,
   \qquad
   j_t(L')=t+a_k.
   ```

   Thus $w(L')$ has one-bits at each physical position in the integer
   interval $[t_k+a_k,q+a_k]$, a certified run of length
   $q-t_k+1=u-r-t_k$.
3. If this run had length at least $z+25$, the length-$(z+24)$ cyclic
   factors beginning at its first two positions would both be
   $1^{z+24}$. This contradicts `RWZ-R20.4`, because Step 1 typed $w(L')$
   as a target affine identity word. Therefore

   ```math
   u-r-t_k\le z+24,
   \qquad
   t_k+r\ge u-z-24=57{,}079{,}295{,}983,
   ```

   proving `RWZ-R22.1`.
4. For $k=1$, `RWZ-R7.2`--`RWZ-R7.3` and
   $\mathfrak B_1=\mathfrak B_2-1<41$ give

   ```math
   t_1+r\le\ell+r\le\ell+\lambda_3r<41.
   ```

   Hence the integer $t_1+r$ is at most $40$, contradicting Step 3.
5. Let $k=2$. The edge budget gives $\ell,t_1\le41$ and $r\le39$, while
   `RWZ-R11.11` gives

   ```math
   \log_2\mu<42-\ell-\lambda_3r.
   ```

   Exact arithmetic gives $41z<24u$, so gap positivity gives
   $a_1,\delta_1\le23$. Since $t_1\le\ell$ and $\lambda_3<8/5$,

   ```math
   \log_2\!\left(\mu3^{r+t_1}\right)
   <42-\ell+\lambda_3t_1
   \le\frac{333}{5}<67,
   \qquad
   \operatorname{amp}_{\mathrm{hd}}<2^{67}+2^{23}<2^{68},
   \qquad
   \log_2\operatorname{amp}_{\mathrm{hd}}<68.
   ```
6. Apply the head bound in `RWZ-R21.2`:

   ```math
   d
   <68\sum_{i=0}^{23}\lambda_3^i
   <68\cdot2^{24}
   =1{,}140{,}850{,}688.
   ```

   Since $d\ge t_2-t_1$ and $t_1\le41$,

   ```math
   t_2\le1{,}140{,}850{,}728,
   \qquad
   t_2+r\le1{,}140{,}850{,}767.
   ```

   This contradicts Step 3 and proves `RWZ-R22.2`. The proof did not use
   `RWZ-R16`, `RWZ-R19`, or any verified-basin or state-size conclusion.

## Proof Of RWZ-R23

1. Let $F$ have $k\ge2$ ordered irredundant generators and retain the block
   data of `RWZ-R23.1`. On the $i$th actual occupied cap interval, the
   contribution to `RWZ-R7.7` divided by $4$ is

   ```math
   2^{j_{t_i}-2}3^{u-1-q_i}\mathcal P_i.
   ```

   Dividing the sum of these contributions by
   $2^{\ell-2}3^{\operatorname{edge}_3(F)}$ gives

   ```math
   \mu D
   =\sum_{i=1}^k
   2^{\operatorname{disp}_i}3^{\operatorname{tail}_i}\mathcal P_i.
   ```

   The first summand in each $\mathcal P_i$ is positive and odd, while every
   later summand is even. Thus each $\mathcal P_i$ is positive odd. Exact
   dyadic edge divisibility makes $\mu$ odd. Strictly increasing physical
   contacts and strictly increasing terminal block endpoints give

   ```math
   0=\operatorname{disp}_1<\cdots<\operatorname{disp}_k<n,
   \qquad
   u>\operatorname{tail}_1>\cdots>\operatorname{tail}_k=0.
   ```

   This proves `RWZ-R23.2`.
2. Subtracting the first block leaves a sum whose $i=2$ term has uniquely
   least dyadic valuation. Therefore

   ```math
   \nu_2\!\left(
   \mu D-3^{\operatorname{tail}_1}\mathcal P_1
   \right)=\operatorname{disp}_2.
   ```

   Repeat the summation-by-parts argument of the head portion of the proof of
   `RWZ-R21`, now using this exact residual valuation. That calculation uses
   only $\mathcal P_1$, the head jumps, and
   $\operatorname{amp}_{\mathrm{hd}}$; it does not use the number of later
   blocks. It gives

   ```math
   \operatorname{disp}_2
   <\log_2\operatorname{amp}_{\mathrm{hd}}
   \sum_{i=0}^{\operatorname{jmp}_{\mathrm{hd}}+1}\lambda_3^i
   \le
   \log_2\operatorname{amp}_{\mathrm{hd}}
   \sum_{i=0}^{\delta_1}\lambda_3^i.
   ```

   This is the generalized first-block contraction, not an invocation of the
   two-generator scope of `RWZ-R21.2`.
3. Reduce the identity of Step 1 modulo
   $3^{\operatorname{tail}_{k-1}}$. Every block except the last vanishes.
   Because $0<\operatorname{tail}_{k-1}<u$ and
   $0\le\operatorname{disp}_k<n$, division by the dyadic unit gives

   ```math
   \mathcal P_k
   \equiv\mu2^{n-\operatorname{disp}_k}
   \pmod{3^{\operatorname{tail}_{k-1}}}.
   ```

   Moreover
   $\operatorname{tail}_{k-1}
   =\operatorname{len}_k+\operatorname{sep}_{k-1,k}$. The
   primitive-block sandwich therefore gives

   ```math
   2^{\delta_k}<3^{\operatorname{sep}_{k-1,k}}
   \Longrightarrow
   0<\mathcal P_k<3^{\operatorname{tail}_{k-1}}.
   ```

   Steps 2--3 prove `RWZ-R23.3`.
4. Let $W$ be a target affine identity word with a cyclic one-run of length
   $\ell_{\mathrm{run}}\ge2$, rooted as
   $W=1^{\ell_{\mathrm{run}}}A$. Put
   $K=u-\ell_{\mathrm{run}}$. The two adjacent rotations have common prefix
   $1^{\ell_{\mathrm{run}}-1}$. Cyclic rotation conjugates $T_W$ by an
   invertible branch map modulo $D$, so both rotations remain identity.
   Cancelling the common prefix makes the complementary factors $1A,A1$ have
   equal affine maps. Hence $D$ divides their translation difference.
   Directly,

   ```math
   \rho(1A)-\rho(A1)=3^K-\rho(A)-2^{K+z}<0.
   ```

   The exact fixed-signature bounds on $\rho(A)$ give

   ```math
   0<|\rho(1A)-\rho(A1)|
   \le(2^z-1)3^K.
   ```

   This proves `RWZ-R23.4`.
5. On the displayed row, `RWZ-R12.6` and
   $2(556{,}387{,}125{,}038)+1<2^{41}$ give
   $D/3^u>2^{-41}$. Together with

   ```math
   3^{53}>2^{84},
   \qquad
   53(z+41)=84\cdot50{,}759{,}329{,}944+42,
   ```

   Step 4 excludes a run of length $50{,}759{,}329{,}945$. This proves
   `RWZ-R23.5`.
6. Now assume the decoded full-zero hypotheses of `RWZ-R22.1` and $k=3$.
   The bound $\mathfrak B_3<42$, top-contact geometry, and gap positivity
   give

   ```math
   \ell,t_1\le41,
   \qquad \operatorname{edge}_3(F)\le39,
   \qquad a_1,\delta_1\le23,
   \qquad \log_2\operatorname{amp}_{\mathrm{hd}}<68.
   ```

   Applying Step 2 gives

   ```math
   \operatorname{disp}_2<68\cdot2^{24}=1{,}140{,}850{,}688,
   \qquad
   t_2\le1{,}140{,}850{,}728.
   ```
7. The decoded child is a target affine identity word. On each occupied cap
   interval, `RWZ-R7.5` gives $j_t(L')=t+a_i$, so the middle and final
   intervals produce one-runs of lengths $\operatorname{len}_2$ and
   $\operatorname{len}_3$. Step 5 bounds both by
   $50{,}759{,}329{,}944$. Hence

   ```math
   t_2+\operatorname{len}_2\le51{,}900{,}180{,}672,
\qquad
   t_3=u-\operatorname{edge}_3(F)-\operatorname{len}_3
   \ge86{,}768{,}715{,}329,
   ```

   and therefore

   ```math
   \operatorname{sep}_{2,3}=t_3-(t_2+\operatorname{len}_2)
   \ge34{,}868{,}534{,}657.
   ```

   Exact integer arithmetic gives the two positive margins

   ```math
   59\operatorname{sep}_{2,3}-36(t_2+\operatorname{len}_2)
   \ge188{,}837{,}040{,}571,
   ```

   ```math
   5\operatorname{sep}_{2,3}-3(t_2+\operatorname{len}_2)-215
   \ge18{,}642{,}131{,}054.
   ```

   This proves `RWZ-R23.6`.
8. Exact arithmetic gives
   $3u-5z=10{,}340{,}389{,}411>0$ and $3^{12}>2^{19}$. Thus
   $z/u<3/5$ and $\lambda_3>19/12$, and the first margin in Step 7 gives

   ```math
   \delta_3\le a_3<\frac zu t_3
   <\lambda_3\operatorname{sep}_{2,3}.
   ```

   Step 3 then gives
   $0<\mathcal P_3<3^{\operatorname{tail}_2}$.
9. Put $\varepsilon_{n,u}=n-\lambda_3u\in(0,1)$. Using
   $\operatorname{disp}_3=t_3+\mathfrak p_{t_3}(L)-\ell$ and the multiplier
   ceiling,
   direct cancellation gives

   ```math
   \lambda_3\operatorname{tail}_2
   -\left(n-\operatorname{disp}_3+\log_2\mu\right)
   >\operatorname{sep}_{2,3}
   -(\lambda_3-1)(t_2+\operatorname{len}_2)-43.
   ```

   The second margin in Step 7 and $\lambda_3-1<3/5$ make the right-hand
   side positive. Thus
   $0<\mu2^{n-\operatorname{disp}_3}<3^{\operatorname{tail}_2}$.
10. The terminal congruence in Step 3 now identifies two positive least
    representatives:

    ```math
    \mathcal P_3=\mu2^{n-\operatorname{disp}_3}.
    ```

    The left side is odd. The right side is even because $\mu$ is odd and
    $j_{t_3}=\ell+\operatorname{disp}_3\le n-1$ implies
    $n-\operatorname{disp}_3\ge1$. This contradiction proves
    `RWZ-R23.7`. Combining it with `RWZ-R22.2` proves `RWZ-R23.8`: any
    neutral containment satisfying these decoded full-zero hypotheses has
    at least four irredundant generators.

## Proof Of RWZ-R24

1. Let $W\in\operatorname{CanZero}_{u,z}(D)$. Iterating the adjacent
   rotation law `RWZ-R1.1` through its first $j$ physical bits gives

   ```math
   \rho\!\left(\operatorname{rot}^j(W)\right)
   \equiv
   3^{\operatorname{ones}_{<j}(W)}2^{-j}\rho(W)
   \pmod D.
   ```

   The multiplier is a unit because $\gcd(D,6)=1$, so every rotation remains
   a zero word. Coprimality of $(n,u)$ makes the necklace primitive, while
   `EIS-R1` gives it one canonical legal root. Hence every rotation
   canonicalizes to $W$, and only the unshifted word is itself canonical.
   Summing one orbit of $n$ roots per canonical zero word proves
   `RWZ-R24.2`--`RWZ-R24.3`.
2. For canonical zero words $W,V$, periodic reindexing gives

   ```math
   \operatorname{bal}_{\operatorname{rot}^j(W),\operatorname{rot}^j(V)}(\ell)
   =\operatorname{bal}_{W,V}(j+\ell)-\operatorname{bal}_{W,V}(j).
   ```

   Their equal total weight makes the ballot function $n$-periodic. The
   shifted differences are all nonnegative exactly when $j$ is a global
   minimum. This proves `RWZ-R24.5`.
3. Prefix ballot order means that, at every physical cut, $V$ has used no
   more one-bits than $W$. Equivalently, every one position of $V$ is delayed
   weakly from the corresponding one position of $W$. In bridge coordinates
   this is $L_V\le L_W$, and the column encoding identifies it with
   $I_V\subseteq I_W$. Since $W\ne V$, equality cannot occur. Therefore

   ```math
   I_V\subsetneq I_W
   \iff
   \operatorname{bal}_{W,V}(\ell)\ge0
   \quad(0\le\ell\le n).
   ```

   Step 2 at $j=0$ identifies this with zero being a global minimum, proving
   `RWZ-R24.6`. This is the orientation-free column argument underlying
   `OAC-R18.2`--`OAC-R18.3`; it does not assume a pre-oriented decoded pair.
4. Fix $W$. If $F\in\operatorname{Del}_D(W)$, then
   $I_W\setminus F$ is a proper legal ideal. Equation `EIS-R6.4` identifies
   $D\mid S_+(F)$ with equality of the parent and child endpoint residues;
   hence the child has a unique canonical word
   $V_F\in\operatorname{CanZero}_{u,z}(D)$. It lies strictly below $W$.
   Conversely, if $I_V\subsetneq I_W$, then $I_W\setminus I_V$ is a
   nonempty proper upper filter, and `EIS-R6.4` gives
   $S_+(I_W\setminus I_V)=mD$ for a unique $m>0$. These maps are inverse,
   proving `RWZ-R24.8`.
5. Step 2 always supplies a ballot-ordered simultaneous rotation. Step 1
   shows that a nonzero shift is not either necklace's canonical root;
   recanonicalization returns $W,V$. Step 3 shows that the returned roots are
   comparable in the required orientation exactly when zero was already a
   global minimum. The bijection in Step 4 now gives

   ```math
   \operatorname{Del}_D(W)=\varnothing
   \iff
   I_W\text{ has no strictly smaller canonical zero ideal}.
   ```

   Applying this to every $W$ is exactly the antichain condition. A singleton
   canonical zero set is an antichain, proving `RWZ-R24.9`. No converse
   cardinality statement follows from this order argument.
6. In the displayed cycle-facing containment scope, `OAC-R13.4` gives
   $m\not\equiv1\pmod8$ and hence $m\ge2$. The parent and child satisfy the
   decoded full-zero hypotheses of `RWZ-R23.8`, so
   $\operatorname{gen}(F)\ge4$. Finally, `EIS-R6.8` gives

   ```math
   \rho(V)-\rho(W)=4S_+(F)=4mD,
   \qquad
   x_V=x_W+4m,
   ```

   Containment and the bijection `RWZ-R24.8` type $W,V$ as the supplied
   decoded rungs separated by $m$. Thus `OAC-R18.5`--`OAC-R18.6` give the
   exact common-prefix length and first-difference bits. This proves
   `RWZ-R24.10`.

## Proof Of RWZ-R25

1. Assume the multi-cap primitive normal form `RWZ-R23.2`, extend the endpoint
   indices as in `RWZ-R25.1`, and fix $1\le i\le k$. In the suffix mass

   ```math
   \operatorname{mass}^{\mathrm{suf}}_i
   =
   \sum_{i'=i}^k
   2^{\operatorname{disp}_{i'}-\operatorname{disp}_i}
   3^{\operatorname{tail}_{i'}}\mathcal P_{i'},
   ```

   the first term is odd and positive, while every later term is even.
   Therefore every suffix mass is positive odd.
2. Subtract the suffix contribution from the normalized global identity and
   multiply by $2^{\operatorname{disp}_i}$:

   ```math
   \begin{aligned}
   2^{\operatorname{disp}_i}
   \left(
   \mu2^{n-\operatorname{disp}_i}
   -\operatorname{mass}^{\mathrm{suf}}_i
   \right)
   ={}&\mu3^u\\
   &+\sum_{i'<i}
   2^{\operatorname{disp}_{i'}}
   3^{\operatorname{tail}_{i'}}\mathcal P_{i'}.
   \end{aligned}
   ```

   The right side is positive and divisible by
   $3^{\operatorname{tail}_{i-1}}$. Coprimality with
   $2^{\operatorname{disp}_i}$ proves that
   $\operatorname{quo}^{\mathrm{wrap}}_i$ is a positive integer. Because
   $\operatorname{disp}_i<n$, its numerator is even minus odd; division by
   an odd power preserves oddness. For $i=1$, the suffix mass is $\mu D$,
   so $\operatorname{quo}^{\mathrm{wrap}}_1=\mu$. The other endpoint is
   defined as $\operatorname{quo}^{\mathrm{wrap}}_{k+1}=\mu$.
3. For $i<k$, adjacent suffixes satisfy

   ```math
   \operatorname{mass}^{\mathrm{suf}}_i
   =
   3^{\operatorname{tail}_i}\mathcal P_i
   +2^{\operatorname{disp}_{i+1}-\operatorname{disp}_i}
   \operatorname{mass}^{\mathrm{suf}}_{i+1}.
   ```

   Substitution into the wrap-quotient definitions gives

   ```math
   2^{\operatorname{disp}_{i+1}-\operatorname{disp}_i}
   \operatorname{quo}^{\mathrm{wrap}}_{i+1}
   =
   \mathcal P_i+
   3^{\operatorname{span}^{\mathrm{wrap}}_i}
   \operatorname{quo}^{\mathrm{wrap}}_i.
   ```

   At $i=k$, the same equation follows directly from
   $\operatorname{mass}^{\mathrm{suf}}_k=\mathcal P_k$ and
   $\operatorname{disp}_{k+1}=n$. Oddness of the next quotient gives the
   exact valuation in `RWZ-R25.5`. Multiplying the $i$th equation by
   $2^{\operatorname{disp}_i}3^{\operatorname{tail}_i}$ and summing
   telescopes from $\mu3^u$ to $\mu2^n$, so the chain is equivalent to
   `RWZ-R23.2`.
4. Divide the $i$th local equation by
   $3^{\operatorname{span}^{\mathrm{wrap}}_i}
   \operatorname{quo}^{\mathrm{wrap}}_i$. Multiplication over all blocks
   cancels the intermediate quotients and gives

   ```math
   \prod_{i=1}^k
   \left(1+\operatorname{gain}^{\mathrm{wrap}}_i\right)
   =
   2^{\sum_i(\operatorname{disp}_{i+1}-\operatorname{disp}_i)}
   3^{-\sum_i\operatorname{span}^{\mathrm{wrap}}_i}
   =\frac{2^n}{3^u}.
   ```

   Since $k\ge2$ and every gain is positive, expansion of the product proves
   `RWZ-R25.8`. Base-$2$ logarithms prove `RWZ-R25.9`.
5. In the definition `RWZ-R23.1`, the $v=0$ term of the $i$th primitive
   block is

   ```math
   (2^{\delta_i}-1)3^{\operatorname{len}_i-1}
   \le\mathcal P_i,
   ```

   because every later term is positive. This derivation applies at arbitrary
   generator rank and does not import the two-generator scope of `RWZ-R11`.
   Combine this with
   $\operatorname{gain}^{\mathrm{wrap}}_i<\Lambda_{n,u}-1$ and
   $\operatorname{span}^{\mathrm{wrap}}_i
   =\operatorname{pre}^{\mathrm{wrap}}_i+\operatorname{len}_i$ to obtain
   the strict all-cap bound `RWZ-R25.10`.
6. Multiply only the local equations with $1\le i'<i$. The same cancellation
   gives

   ```math
   1<
   \frac{
   2^{\operatorname{disp}_i}\operatorname{quo}^{\mathrm{wrap}}_i
   }{
   \mu3^{u-\operatorname{tail}_{i-1}}
   }
   <\Lambda_{n,u},
   \qquad 2\le i\le k.
   ```

   Solving for the positive odd quotient proves `RWZ-R25.12`. Since
   $\Lambda_{n,u}-1=D/3^u$, subtraction of the corridor endpoints gives
   the exact width `RWZ-R25.13`.
7. The block geometry gives

   ```math
   u-\operatorname{tail}_{i-1}
   =\operatorname{edge}_3(F)+t_{i-1}+\operatorname{len}_{i-1},
   ```

   ```math
   \operatorname{disp}_i
   =t_{i-1}+\operatorname{len}_{i-1}
   +\operatorname{sep}_{i-1,i}
   +\mathfrak p_{t_i}(L)-\ell.
   ```

   Substitute both identities into the logarithm of the corridor from Step 6.
   Rearrangement proves the width-$\varepsilon_{n,u}$ cut law
   `RWZ-R25.15`. If $0<\varepsilon_{n,u}<1$, the open interval contains at
   most one integer. Its validity also rules out an integral left endpoint,
   so the contact coordinate is the ceiling in `RWZ-R25.16`.
8. The wrap-quotient definition is equivalently

   ```math
   \mu2^{n-\operatorname{disp}_i}
   =
   \operatorname{mass}^{\mathrm{suf}}_i
   +3^{\operatorname{tail}_{i-1}}
   \operatorname{quo}^{\mathrm{wrap}}_i.
   ```

   Taking logarithms and applying the two block identities from Step 7 gives
   the exact balance `RWZ-R25.17`. Both terms on the right are positive and
   the wrap quotient is at least one, proving the strict right-hand no-wrap
   obstruction `RWZ-R25.18`.
9. At $k=4$, Steps 1--8 leave three internal positive odd quotients. The
   displayed one-run cap satisfies

   ```math
   3\operatorname{RunCap}_1
   =152{,}277{,}989{,}832
   >u,
   ```

   so the present run bound alone forces no large intermediate separator.
   No step above bounds those three quotients or excludes rank four.

## Proof Of RWZ-R26

1. Assume the wrap chain `RWZ-R25` and the strict upper-record hypothesis
   `RWZ-R26.1`. For a proper segment
   $1\le i_0<i_1\le k+1$, sum `RWZ-R25.9` over
   $i_0\le i<i_1$. The displacement and quotient logarithms telescope:

   ```math
   \log_2
   \frac{\operatorname{quo}^{\mathrm{wrap}}_{i_1}}
   {\operatorname{quo}^{\mathrm{wrap}}_{i_0}}
   =
   \operatorname{phase}^{\mathrm{wrap}}_{i_0,i_1}
   -\left(
   \operatorname{dyad}^{\mathrm{wrap}}_{i_0,i_1}
   -\lambda_3\operatorname{tern}^{\mathrm{wrap}}_{i_0,i_1}
   \right).
   ```
2. The displacement endpoints are strictly increasing from $0$ to $n$, so a
   proper segment has dyadic displacement strictly between $0$ and $n$.
   Every wrap span and local phase is positive, and their respective full
   sums are $u$ and $\varepsilon_{n,u}$. A proper segment omits at least one
   term of each sum. Therefore

   ```math
   \begin{gathered}
   0<\operatorname{dyad}^{\mathrm{wrap}}_{i_0,i_1}<n,
   \qquad
   0<\operatorname{tern}^{\mathrm{wrap}}_{i_0,i_1}<u,
   \\
   0<\operatorname{phase}^{\mathrm{wrap}}_{i_0,i_1}
   <\varepsilon_{n,u}.
   \end{gathered}
   ```

   Steps 1--2 prove `RWZ-R26.3`.
3. Irrationality of $\lambda_3$ makes the segment separation nonzero. If

   ```math
   \operatorname{dyad}^{\mathrm{wrap}}_{i_0,i_1}
   -\lambda_3\operatorname{tern}^{\mathrm{wrap}}_{i_0,i_1}<0,
   ```

   Step 1 makes the quotient logarithm positive. If it is positive,
   integrality and the strict-record condition give

   ```math
   \begin{aligned}
   \operatorname{dyad}^{\mathrm{wrap}}_{i_0,i_1}
   -\lambda_3\operatorname{tern}^{\mathrm{wrap}}_{i_0,i_1}
   &\ge
   \operatorname{err}_+\!\left(
   \operatorname{tern}^{\mathrm{wrap}}_{i_0,i_1}
   \right)\\
   &>\operatorname{err}_+(u)
   =\varepsilon_{n,u}
   >\operatorname{phase}^{\mathrm{wrap}}_{i_0,i_1}.
   \end{aligned}
   ```

   Step 1 now makes the quotient logarithm negative. This proves the two
   order equivalences in `RWZ-R26.4` with the corrected orientation: quotient
   rise corresponds to cumulative slope below $\lambda_3$.
4. Every pair among
   $\operatorname{quo}^{\mathrm{wrap}}_1,\ldots,
   \operatorname{quo}^{\mathrm{wrap}}_k$ defines a proper segment, so Step 3
   makes these quotients pairwise distinct. Result `RWZ-R25.4` gives their
   positivity and oddness and the endpoint equality
   $\operatorname{quo}^{\mathrm{wrap}}_{k+1}
   =\operatorname{quo}^{\mathrm{wrap}}_1=\mu$.
5. If $k=4$, the four distinct odd values differ pairwise by at least two.
   The cyclic adjacent sequence returns to its first value and has no equal
   neighbors, so it cannot consist only of rises or only of falls. It has at
   least one of each. Applying Step 3 to those one-block segments gives the
   two local slope orientations in `RWZ-R26.5`. This result controls relative
   order only and supplies no absolute quotient bound.

## Proof Of RWZ-R27

1. Fix ordered distinct
   $W,V\in\operatorname{CanZero}_{u,z}(D)$. If
   $x\in I_W\setminus I_V$ and $x\le y\in I_W$, then $y\in I_V$ would imply
   $x\in I_V$ because $I_V$ is an ideal. Hence $I_W\setminus I_V$ is an
   upper filter of $I_W$.
2. Let $C$ be one induced undirected Hasse component of this difference. For
   $x\in C$ and $x\le y\in I_W$, choose a saturated chain from $x$ to $y$.
   Step 1 keeps the full chain in $I_W\setminus I_V$, while its Hasse edges
   keep it in $C$. Thus $C$ is itself an upper filter. The same is true of
   every nonempty union of components, proving `RWZ-R27.3`.
3. Equations `EIS-R6.2`--`EIS-R6.4` give

   ```math
   S_+(I_W)
   \equiv
   \operatorname{Tgt}_{S_+}(D)
   =-\kappa_D^{-1}
   \not\equiv0
   \pmod D,
   ```

   because $\kappa_D$ is a unit. This proves `RWZ-R27.2`.
4. Suppose a nonempty component subfamily in `RWZ-R27.1` has mass zero
   modulo $D$, and let $F$ be its union. By Step 2, $F$ is an upper filter
   of $I_W$, so $I_W\setminus F$ is a legal ideal. Equation `EIS-R6.4`
   preserves the zero endpoint. Step 3 prevents $F=I_W$, while nonemptiness
   makes the child distinct from the parent. Thus `RWZ-R24.8` supplies a
   distinct canonical zero ideal strictly below $I_W$.
5. Conversely, suppose $I_V\subsetneq I_W$. Take every component of
   $I_W\setminus I_V$. Their union has mass

   ```math
   S_+(I_W)-S_+(I_V)\equiv0\pmod D.
   ```

   Steps 4--5 prove `RWZ-R27.4`. Combining this equivalence with the
   neutral-deletion antichain gate `RWZ-R24.9` proves `RWZ-R27.5`.
6. Put

   ```math
   \operatorname{ExMassRes}_D(W,V)
   =\left[S_+(I_W\setminus I_V)\right]_D.
   ```

   Decomposing $I_W$ and $I_V$ over their intersection gives

   ```math
   S_+(I_W\setminus I_V)
   \equiv
   S_+(I_V\setminus I_W)
   \pmod D.
   ```

   Subtracting the common lobe residue from the target residue gives the
   intersection formula in `RWZ-R27.7`. Adding the opposite lobe gives its
   union formula. By `EIS-R6.4`, either meet or join is a zero ideal exactly
   when this lobe residue vanishes. Finally,

   ```math
   \begin{aligned}
   &S_+(I_W\setminus I_V)-S_+(I_V\setminus I_W)\\
   &\qquad=S_+(I_W)-S_+(I_V)
   \in D(\mathbb Z\setminus\{0\})
   \end{aligned}
   ```

   by the fixed-row injectivity in `EIS-R6.10`. This proves `RWZ-R27.7`.
7. Assume the canonical zero ideals form an antichain. Retain repeated
   component residues as distinct terms and order them arbitrarily. If there
   were at least
   $|\operatorname{ExResGrp}_D(W\mid V)|$ components, their initial partial
   sums together with the empty sum would give at least
   $|\operatorname{ExResGrp}_D(W\mid V)|+1$ elements of that subgroup. Two
   would agree, so the intervening nonempty component subfamily would have
   zero total residue. This contradicts `RWZ-R27.5`. Therefore

   ```math
   |\operatorname{ExComp}(W\mid V)|
   \le|\operatorname{ExResGrp}_D(W\mid V)|-1\le D-1,
   ```

   proving `RWZ-R27.9` without importing an external zero-sum theorem.

## Proof Of RWZ-R28

1. Fix $I,J\in\mathcal J_{u,z}$. The full component-assignment bijection in
   `EIS-R2` makes
   $\operatorname{Assign}(I,J;\mathscr F)$ a legal ideal for every
   $\mathscr F\subseteq\operatorname{SkewComp}(I,J)$. The components are
   nonempty, and their cell weights are positive integers by `EIS-R6.1`.
   Hence every component mass lies in $\mathbb Z_{>0}$. The components are
   disjoint, so additivity of $S_+$ gives the mass identity in `RWZ-R28.2`.
2. If two component subfamilies have equal integer mass sums, their assigned
   legal ideals have equal $S_+$-mass. The fixed-row serialization in
   `EIS-R6.8`--`EIS-R6.9` makes the ideals equal, and the `EIS-R2`
   assignment bijection makes the
   component subfamilies equal. This proves integer dissociation and, by
   comparing singleton subfamilies, pairwise distinctness of the component
   masses.
3. Step 2 gives $2^{|\mathscr F|}$ distinct nonnegative integer subset sums
   between zero and the total mass of $\mathscr F$. Hence that total is at
   least $2^{|\mathscr F|}-1$. Equality means that the subset sums are
   exactly $0,1,\ldots,2^{|\mathscr F|}-1$. The empty-family case is
   immediate. Otherwise the unique representation of $1$ supplies a
   component of mass $1$. The subset sums omitting it and their translates
   by $1$ partition the full interval uniquely; induction through consecutive
   pairs makes the former sums precisely the even integers. Every remaining
   component mass is even. Divide those masses by $2$ and induct on
   $|\mathscr F|$. This yields the powers of two in `RWZ-R28.3`, whose binary
   subset sums also prove the converse.
4. For distinct canonical zeros $W,V$, the two exchange lobes are
   cross-incomparable by the ideal property. Hence no Hasse component of the
   full skew interval meets both lobes, and its components split exactly as
   $\operatorname{ExComp}(W\mid V)\mathbin{\dot\cup}
   \operatorname{ExComp}(V\mid W)$. Apply Step 3 to either lobe and to their
   full union. This proves `RWZ-R28.4`, including its equality cases.
5. The unique subgroup of $\mathbb Z/D\mathbb Z$ of order
   $|\operatorname{ExResGrp}_D(W\mid V)|$ consists of the classes divisible
   by $\operatorname{ExStep}_D(W\mid V)$. Every generating component
   residue lies in this subgroup, so the step divides every integer component
   mass. This proves `RWZ-R28.5`.
6. Assume the one-sided spectrum is zero-free and divide every lobe-component
   mass by the subgroup step. Step 2 gives
   $2^{|\operatorname{ExComp}(W\mid V)|}$ distinct integer subset sums
   between zero and
   $S_+(I_W\setminus I_V)/\operatorname{ExStep}_D(W\mid V)$.
   Zero-freeness excludes every positive multiple of the subgroup order.
   Counting the remaining slots gives exactly the first inequality in
   `RWZ-R28.6`.
7. If the lobe is nonempty, a nonzero singleton residue makes the subgroup
   order at least two. The
   $\bigl(2^{|\operatorname{ExComp}(W\mid V)|}-1\bigr)$th positive integer
   not divisible by that subgroup order is the right side of the second
   inequality in `RWZ-R28.6`. This proves its equivalent lobe-mass form.
8. Finally assume the extremal cardinality hypothesis in `RWZ-R28.7`. In any
   ordering of the component residues, the nonempty initial partial sums are
   distinct and nonzero and their count is one less than the subgroup order.
   Hence they exhaust the nonzero subgroup elements. Swapping two adjacent
   residues
   changes only the partial sum at their boundary. The swapped list again
   exhausts the same set, so that changed value equals the old one and the
   two adjacent residues coincide. Arbitrary ordering makes every component
   residue equal, and their common value generates the subgroup.
9. By Step 2 the corresponding positive integer masses are distinct and Step
   8 puts all of them in the same residue class modulo $D$. Their increasing
   order is therefore bounded below by the common least residue plus the
   successive multiples
   $0,D,\ldots,(|\operatorname{ExComp}(W\mid V)|-1)D$. Summation gives the
   final mass floor in `RWZ-R28.7`.

## Proof Of RWZ-R29

1. For the mechanical bridge, the $t$th one has position
   $j_t=\lfloor tn/u\rfloor$. Substitution into the affine translation sum
   and division by $3^{u-1}$ give `RWZ-R29a.1`. Coprimality makes
   $u\{tn/u\}$ a permutation of $0,\ldots,u-1$, while
   $2^{\varepsilon_{n,u}t/u}<\Lambda_{n,u}$ for $t<u$. The geometric sum
   is $1/(2(1-2^{-1/u}))$. Since
   $D=3^u(\Lambda_{n,u}-1)$, this proves both mechanical envelope bounds.
2. `EIS-R6` gives
   $\rho(w(L))=\rho_{\mathrm{mech}}-4S_+(I(L))$. A decoded positive zero
   therefore has $0<\rho(w(L))/D\le X_{\mathrm{mech}}$.
3. If $I_V=I_W\setminus F$ and $S_+(F)=mD$, subtraction in the same mass
   identity gives $x_V-x_W=4m$. The actual-filter edge normalization from
   `RWZ-R7` is $m=\mu2^{\ell-2}3^r$ with $\mu$ positive odd. Step 2 and
   $x_W>0$ give `RWZ-R29b.2`; the definition
   $\ell=j_{t_1}=t_1+\mathfrak p_{t_1}(L)$ gives $t_1\le\ell$.
4. In the first exact primitive block,
   $0\le\operatorname{inc}_{1,v}<\delta_1$. Hence every coefficient
   $2^{\delta_1}-2^{\operatorname{inc}_{1,v}}$ is at least
   $2^{\delta_1-1}$, which proves `RWZ-R29c.2` by the mixed geometric sum.
5. The first wrap span is $t_1+r+L_1$, its quotient is $\mu$, and
   `RWZ-R25.8` bounds its gain by $\Lambda_{n,u}-1$. Step 4 therefore gives
   `RWZ-R29c.3`. The strict edge inequality from Step 3 and
   $(\Lambda_{n,u}-1)X_{\mathrm{mech}}=R_{\mathrm{mech}}/3$ give
   `RWZ-R29c.4`. Substituting
   $\ell=t_1+\mathfrak p_{t_1}(L)$ and
   $a_1=\delta_1+\mathfrak p_{t_1}(L)$ proves `RWZ-R29c.1`.
6. Directed MPFR evaluation in `tools/verify_rwz_bounds.py` certifies
   `RWZ-R29d.2`. Integrality gives $\ell,t_1\le74$. Because
   $m=\mu2^{\ell-2}3^r$ is integral and $\mu$ is odd, $\ell\ge2$, and the
   logarithmic edge bound gives $r\le46$. `OAC-R18` gives
   $\operatorname{lcp}(W,V)=2+\nu_2(m)=\ell$. The first-cap inequality has
   right side below $80.817$, giving $a_1\le80$ and
   $\delta_1\le a_1\le80$.

## Proof Of RWZ-R30

1. The decoded child is a positive integer-admissible legal profile on the
   same determinant-one Farey child row as the parent. Apply `XRS-R12.2` to
   that profile and `CCA-R9.4` to its canonical root. This gives the child
   scaled-state window in `RWZ-R30.2`. Apply `RWZ-R29a.2` to the child to
   obtain $y_{\min}\le X_{\mathrm{mech}}$.
2. On the $i$th occupied cap interval, actual-cap decoding gives
   $\mathfrak p_t(L')=a_i$ for $t_i\le t\le q_i$. Hence
   $j'_t=t+a_i$ there. The first
   $R_i=\operatorname{len}_i-1$ successive odd transitions all divide by
   two, so iteration of $(3y+1)/2$ gives `RWZ-R30a.3`.
3. At first contact $L'_{t_i}=U_{t_i}-a_i$. If
   $R_i\ge U_{t_i}-a_i+C_X$, then

   ```math
   y_{t_i}\ge2^{R_i}-1
   \ge2^{U_{t_i}-a_i} (2X+1)-1
   \ge2^{U_{t_i}-a_i+1}X,
   ```

   contradicting Step 1. Thus
   $\operatorname{len}_i\le U_{t_i}-a_i+C_X$. On the displayed row,
   `RWZ-R29d.2` gives $C_X\le76$; generator positivity gives $a_i\ge1$;
   and $z/u<3/5$. This proves `RWZ-R30a`.
4. At internal cut $i+1$, `RWZ-R25.18` gives

   ```math
   \mu2^{n-\operatorname{disp}_{i+1}}>3^{\operatorname{tail}_i}.
   ```

   Substitute
   $\operatorname{tail}_i=u-r-(t_i+\operatorname{len}_i)$ and
   $\operatorname{disp}_{i+1}
   =t_{i+1}+\mathfrak p_{t_{i+1}}(L)-\ell$, take logarithms, and cancel
   $\lambda_3u$ against $n=\lambda_3u+\varepsilon_{n,u}$. The result is

   ```math
   t_{i+1}+\mathfrak p_{t_{i+1}}(L)
   <\lambda_3(t_i+\operatorname{len}_i)
   +\ell+\lambda_3r+\log_2\mu+\varepsilon_{n,u}.
   ```

   Now use `RWZ-R29b.2` and drop the nonnegative prefix. This proves
   `RWZ-R30b.1`. Step 3, $\lambda_3<8/5$,
   $\varepsilon_{n,u}<1$, and $\log_2X<74.963$ give `RWZ-R30b.2`.
5. Since $t_1\le74$, strict recurrence `RWZ-R30b.2` implies
   $t_i\le T_i$ for the exact integer recurrence in `RWZ-R30c.2`.
   Exact iteration gives $T_{22}=74{,}580{,}727{,}484$.
   On the other hand,
   $r=u-1-q_k$ and
   $q_k=t_k+\operatorname{len}_k-1$ give
   $u=t_k+\operatorname{len}_k+r$. Step 3 and $r\le46$ imply
   $t_k>5(u-121)/8$, hence
   $t_k\ge85{,}955{,}028{,}245$. These inequalities contradict $k\le22$
   and prove `RWZ-R30c`.
6. In the general strict-record row domain, Steps 3--4 give
   $t_{i+1}<At_i+B$ and `RWZ-R29b.2` gives $t_1<\log_2X$.
   Iteration gives $t_k<A^{k-1}H$. The final-cap identity, Step 3, and
   $r<(\log_2X)/\lambda_3$ give $M<t_k$. This proves
   `RWZ-R30d.2`. Since
   $\alpha=\lambda_3-1+\varepsilon_{n,u}/u$ and
   $0<\varepsilon_{n,u}<1$, one has $A\to\lambda_3^2$.
   The hypotheses in `RWZ-R30d.3` and `RWZ-R30d.4` make
   $M/H$ tend to infinity at the displayed rates, proving both conclusions.
7. For each profile, the standard phase identity is

   ```math
   2^{j_t}x_t
   =3^tx_0+\sum_{v=0}^{t-1}2^{j_v}3^{t-1-v}.
   ```

   Subtract the parent identity from the child identity, using
   $y_0-x_0=4m$ and
   $\kappa_v=(2^{j'_v}-2^{j_v})/4$. Replace the prefix filter mass by
   $mD$ minus the suffix mass. At contact $t_i$, the suffix is

   ```math
   2^{\ell-2}3^r
   2^{\operatorname{disp}_i}
   \operatorname{mass}^{\mathrm{suf}}_i.
   ```

   Apply `RWZ-R25.2` and divide by $2^{j_{t_i}}$. The remaining ternary
   exponent is $r+t_1$ at $i=1$ and
   $r+\operatorname{tail}_{i-1}-(u-t_i)
   =\operatorname{sep}_{i-1,i}$ otherwise. This proves the equality and
   congruence in `RWZ-R30e.2`. Since
   $L'_{t_i}=L_{t_i}-\delta_i$, Step 1 gives its final bound.
8. In `RWZ-R25.17`, replace
   $\operatorname{sep}_{i,i+1}$ by
   $t_{i+1}-t_i-\operatorname{len}_i$ and solve for $t_{i+1}$.
   Then substitute

   ```math
   \operatorname{len}_i
   =\frac zu t_i-\left\{\frac{t_i z}{u}\right\}
   -a_i+76-\operatorname{slack}^{\mathrm{run}}_i.
   ```

   This gives the internal equation in `RWZ-R30f.3` with exactly the
   positive slack in `RWZ-R30f.2`. Make the same substitution in
   $u=t_k+\operatorname{len}_k+r$ for the terminal equation. Iteration of
   the internal affine equation proves `RWZ-R30f.4`.

## Proof Of RWZ-R31

1. The mechanical one-positions are
   $m_t=\lfloor tn/u\rfloor$. Counting those positions below $i$ gives

   ```math
   \#\{t:m_t<i\}=\left\lceil\frac{iu}{n}\right\rceil,
   ```

   so the mechanical bit at $i$ is the difference of the consecutive
   ceilings in `RWZ-R31a`.
2. For a cyclic start $s$, telescope the ceilings and put
   $k_s=[su-1]_n$. This gives

   ```math
   C_s(h)=\left\lfloor\frac{k_s+hu}{n}\right\rfloor.
   ```

   Coprimality makes the $k_s$ exhaustive and the thresholds
   $n-[hu]_n$, $1\le h\le\ell<n$, distinct. Their $\ell+1$ cells give
   exactly the $\ell+1$ cumulative vectors and hence factors in
   `RWZ-R31.2`.
3. If an edit interval $J$ has size $s\ge1$, an $\ell$-window changes only
   when its start lies in $J-\{0,\ldots,\ell-1\}$, whose size is at most
   $s+\ell-1$. Add the $\ell+1$ mechanical factors. When $s=0$, use
   `RWZ-R31.2` directly. This proves `RWZ-R31.3` without invoking a
   nonempty interval in the zero-edit case.
4. On the displayed row, exact arithmetic gives

   ```math
   \ell_0=z+24=80{,}448{,}749{,}329,
   \qquad
   n-2\ell_0=57{,}079{,}295{,}959>0.
   ```

   `RWZ-R20.4` gives $p_W^{\mathrm{cyc}}(\ell_0)=n$ for every target
   affine identity. An edit span below $n-2\ell_0$ gives either
   $p_W^{\mathrm{cyc}}(\ell_0)=\ell_0+1<n$ or, by Step 3,
   $p_W^{\mathrm{cyc}}(\ell_0)<n$. This proves `RWZ-R31.5`.
5. For a legal bridge, telescope

   ```math
   p_t
   =t+\sum_{q<t}(a_q+L_q-L_{q+1})
   =t+U_t-L_t
   =m_t-L_t,
   ```

   using $L_0=0$. Every bit change lies in the ordinary physical interval
   spanning the $m_t-L_t$ and $m_t$ with $L_t>0$, which proves
   `RWZ-R31.8`. Divisibility by $D$ on the fixed signature makes the affine
   map an identity, so Step 4 proves `RWZ-R31.9`.
6. If $L=e_p$ with $a_{p-1}=1$, its only $0\to1$ bridge transition is
   legal and its moved one travels from $m_p$ to $m_p-1$. Thus its
   displacement band is two. Since $\sum_ta_t=z$ and $a_{u-1}=1$, there
   are $z-1$ such rooted singleton bridges, proving the proper-loss claim.
7. Under `RWZ-R31.11`, repeat Step 4 with $\ell_\star$ in place of
   $\ell_0$. This proves the conditional family transfer `RWZ-R31.12`.

## Proof Of RWZ-R32

1. Put $d:=\operatorname{Shift}_{\mathrm{mech}}(n,u)=[u^{-1}]_n$ and
   $r_i:=[iu]_n$. The ceiling description proved in `RWZ-R31` gives

   ```math
   (w_{\mathrm{mech}})_i=1
   \iff
   r_i=0\ \text{or}\ r_i>z.
   ```

   Since $du\equiv1\pmod n$,
   $r_{i+d}=[r_i+1]_n$.
2. The indicator of $\{0,z+1,\ldots,n-1\}$ changes under addition by one
   only at residues $0$ and $z$. Coprimality gives
   $r_i=0\iff i=0$ and
   $r_i=z=-u\pmod n\iff i=n-1$. Therefore the $d$-shift fixes all
   mechanical bits except the bits at $0$ and $n-1$, which it exchanges.
   This proves `RWZ-R32.3`--`RWZ-R32.4`.
3. Compare the length-$\ell$ factors at starts $s$ and $s+d$ in the same
   coordinate order. They differ exactly when the first factor window meets
   $0$ or $n-1$. The union of the two start sets is

   ```math
   \{n-\ell,\ldots,n-1,0\}
   =\mathcal B_\ell^{\mathrm{mech}},
   ```

   proving `RWZ-R32.5`.
4. Because $\gcd(d,n)=1$, all edges $\{s,s+d\}$ form one cyclic ordering
   of the $n$ vertices. Removing the $\ell+1$ edges whose origins lie in
   $\mathcal B_\ell^{\mathrm{mech}}$ leaves exactly $\ell+1$ path
   components. Step 3 makes the mechanical factor map constant on every
   component.
5. `RWZ-R31.2` proves that the factor map has exactly $\ell+1$ values.
   Since the graph has the same number of components, no two components can
   carry the same value. This proves `RWZ-R32.6`.
6. Each path terminates at the origin of one deleted edge and contains no
   second deleted-edge origin. Therefore
   $\mathcal B_\ell^{\mathrm{mech}}$ meets every path exactly once. This
   proves `RWZ-R32.7` and the abstract sharpness of the clean-start
   cardinality bound.

## Proof Of RWZ-R33

1. Exact Euclidean arithmetic gives

   ```math
   d=114{,}208{,}327{,}604,
   \qquad
   ud-n\cdot72{,}057{,}431{,}991=1.
   ```

   Thus this $d$ is the least positive inverse shift. Translate the deleted
   interval to $B=\{0,\ldots,L_0-1\}$, where
   $L_0=80{,}448{,}749{,}330$.
2. A path component begins immediately after one deleted $d$-edge and ends
   at the next deleted edge. Its vertex count is therefore

   ```math
   \tau(x):=\min\{r\ge1:x+rd\in B\pmod n\}
   \qquad(x\in B).
   ```
3. Put

   ```math
   q:=2d-n=10{,}439{,}860{,}591,
   \qquad
   A:=n-d-3q=72{,}448{,}885{,}240.
   ```

   Since $d>L_0$ and $d+L_0<n$, no point returns in one step. The identity
   $2d=n+q$ gives $\tau(x)=2$ for $0\le x<L_0-q$.
4. On $L_0-q\le x<L_0$, the reduced displacements at steps $3$ through
   $6$ are respectively $d+q$, $2q$, $d+2q$, and $3q$; their ranges avoid
   $B$. At step $7$, displacement $d+3q$ wraps into $B$ exactly when
   $x\ge A$. Thus $\tau(x)=7$ on $[A,L_0)$.
5. On the residual interval $[L_0-q,A)$, displacement $4q$ at step $8$
   remains outside $B$, while displacement $d+4q$ at step $9$ wraps into
   $B$. Hence $\tau(x)=9$ there.
6. The three interval lengths are

   ```math
   \begin{aligned}
   c_2&=L_0-q=70{,}008{,}888{,}739,\\
   c_7&=L_0-A=7{,}999{,}864{,}090,\\
   c_9&=A-(L_0-q)=2{,}439{,}996{,}501.
   \end{aligned}
   ```

   The identities
   $c_2+c_7+c_9=L_0$ and
   $2c_2+7c_7+9c_9=n$ check the component and vertex totals. Requiring all
   but at most one vertex of each path gives occupancy
   $c_2+6c_7+8c_9=u-25$, proving `RWZ-R33.3`--`RWZ-R33.4`.

## Proof Of RWZ-R34

1. The irredundant generators have strictly increasing $a$-coordinates and
   strictly decreasing $b$-coordinates in
   $1\le a<z$, $1\le b<u$. Hence
   $k\le\min(z-1,u-1)$.
2. `RWZ-R7.1` gives

   ```math
   m<\frac{k2^{n-2}}D.
   ```

   Since $m\ge1$, every survivor has $k>4D/2^n$. On each of the four rows
   in `RWZ-R34.2`, exact cross-multiplication places this last ratio strictly
   between $3$ and $4$, so $k\ge4$.
3. For each remaining integer $k$, strictness makes the largest possible
   multiplier

   ```math
   \left\lceil\frac{k2^{n-2}}D\right\rceil-1.
   ```

   Evaluating this integer expression through
   $k=10,11,10,10$, respectively, gives the complete table
   `RWZ-R34.3` and in particular $m\le3$.
4. The definition
   $\operatorname{edge}_2(F)=2+\nu_2(m)$ and divisor
   $3^{\operatorname{edge}_3(F)}\mid m$ from `RWZ-R6.4` give exactly the
   signatures in `RWZ-R34.4`.
5. At binary valuation $A$, substitution
   $b=u+a-A-3$ into the strict Frobenius triangle gives
   $1\le a\le\lfloor(A+3)z/n\rfloor$. Since
   $2/5<z/n<1/2$, the layer counts at $A=0,1,2$ are $1,1,2$, producing the
   four cells and order relations in `RWZ-R34.6`--`RWZ-R34.7`.
6. Restriction of a legal ideal to the induced four-cell poset is an ideal.
   Direct downward closure gives exactly the six states in `RWZ-R34.12`.
   Reducing their nested differences modulo $8$, with the weights and
   determinant residues in `RWZ-R34.13`, leaves precisely the five
   transitions in `RWZ-R34.8`. The lists agree for odd and even $u$, which
   covers all four rows.

## Remaining Proof Debt

No upper bound is proved for the conditioned collection of past blocks at low
height. In particular, the proof does not contradict the lower bound of
$6{,}183{,}983{,}786$ distinct length-$53$ blocks on the displayed row.
The corrected filter proof gives exact two-sided and primitive-block decoders.
Affine identity-prefix and multiplier-factor rigidity rule out decomposition
into shorter identity or multiplier-identity atoms, but do not exclude the
target identity word or its translation zero fiber. The global cap envelope
leaves the $13$ multiplier parameter cases in `RWZ-R14.6` after its necessary
screens, and the exact finite certificate `RWZ-R16.3` excludes all of them. The proof
also separates overlap, seam, and gap no-wrap behavior and supplies a
truncated terminal valuation sieve plus the exact terminal-plateau
congruence. Exact local certificates discharge $r=22$ and $r=21$. More
decisively, long-factor translation rigidity and the actual-block head
contraction exclude every nonempty proper full-$D$ neutral upper filter with
one or two irredundant generators whose removal from a decoded full-zero
parent yields a decoded legal child on the displayed row. The multi-cap
endpoint identity and affine one-run barrier add a terminal no-wrap parity
contradiction for exactly three generators.

The exact wrap chain now types every intermediate residual as a positive odd
quotient and pins every internal contact to a width-$\varepsilon_{n,u}$
corridor. Strict upper-record arithmetic fixes their complete relative order
from the cumulative dyadic/ternary span slopes. The mechanical cap-run
amplification and child state window exclude every supplied displayed-row
containment through rank $22$. At the surviving high ranks, the exact
contact-state carries and weighted structural slack remain uncontrolled.
Mechanical edit-span dispersion removes the single-band neighborhood of the
mechanical word. The absolute-phase path classification now gives the exact
factor fibers for arbitrarily many edit bands and the displayed-row
$2$--$7$--$9$ path spectrum. No theorem yet forces every cycle-facing legal
bridge to fail the required path cover.
The generic pre-onset theorem `RWZ-R34` reduces every comparable collision
on the four unaudited rows to a high-rank, low-multiplier, edge-spanning
filter and five low-binary seam transitions. It does not determine whether
those local transitions extend to a global legal parent-child pair or which
absolute endpoint fiber contains such a pair.
Closure still requires incompatibility with the terminal cap equation, a
contradictory right-hand no-wrap cut, an empty odd carry corridor, or a lower
gain sum reaching $\Lambda_{n,u}-1$.

The proof does not exclude $k\ge23$, force a neutral filter to exist, or
exclude the parent affine identity word. The canonical-root firewall proves
that rotation multiplicity cannot fill this existence gap:
a proper neutral deletion is equivalent to a second canonical zero ideal
strictly below the parent, hence to a second zero necklace whose independent
canonical root already satisfies the one-sided ballot condition.
For any supplied distinct zero pair, `RWZ-R27` identifies the remaining
arrangement datum exactly: some nonempty family of one-sided exchange Hasse
components must have total mass zero modulo $D$. The signed equality of the
two full exchange lobes does not imply this one-sided subset-sum. No theorem
here forces a second zero word or forces that zero-sum spectrum to contain
zero. Result `RWZ-R28` makes the component masses integer-dissociated and
imposes exponential and subgroup-normalized lobe-mass floors, but no
independent upper bound on an actual exchange-lobe mass is yet available.
