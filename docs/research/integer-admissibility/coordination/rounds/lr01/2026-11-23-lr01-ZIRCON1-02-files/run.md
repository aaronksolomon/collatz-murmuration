# ZIRCON1/02 — bounded checks

## 1. Uniform-valuation reset capacity — preregistration

**Recorded before research execution, 2026-11-23 America/Los_Angeles.**
Purpose: test Z4.9 of the owned work, using a finite arithmetic packet
population rather than trajectories or an inverse tree.

- Domain: $B=2^{20}$, $T=2^{17}$, $1\le a\le11$, odd positive $t$,
  $b=2^at-1<T$, $(2B-1)/3<p=2\,3^{a-1}t-1<B$.
  Retain the native terminal valuation $q=\nu_2(3p+1)$ and exact rational
  $Q=(1+[1-(2/3)^a]/b)/A_T^a$. Nondivisibility by three, joins, counts and
  minimum bounds may be dropped only in the stated upper relaxation.
- Discriminator: for each possible $q$, compare the product of positive
  per-reset maxima against $L/\mathcal U_*$. Check the independent coarse
  bound obtained by summing positive $1/b-a/(3T+1)$ over the 34-pair table.
  Record either strict insufficiency or the actual unresolved capacity.
- Coverage cross-check: independently generate packets from all 65,536 odd
  starts $1\le b<T$, using $a=\nu_2(b+1)$ and its exact first reset.
  This is a finite integer eligibility calculation; do not iterate Collatz
  trajectories or search for a target path.
- Exact arithmetic: Python standard library `fractions.Fraction`, integer
  powers and valuations. Decimal approximations are explanatory output only.
- Limits: one pass over the stated odd starts, at most 11 progression rows,
  at most 34 potentially positive pairs, no dynamic program, no unbounded
  exploration, no packages/network/jobs. Stop and record any assertion
  failure rather than silently changing the population.
- Additional fixed checks: CH1.23's nine escape representatives and exact
  $\mathcal U_*$; $\theta<1$; the lower and upper correction endpoints; the
  $a\le7$ pruning inequalities. These reproduce finite imported constants,
  not a new escape census.
- Environment: workspace Python standard library, local container; exact
  Python version and hashes will be recorded with the outcome.
- Command from this matching files directory:
  `python verify_uniform_reset.py`.
- Artifacts: `verify_uniform_reset.py`, `uniform_reset_capacity.json`.
  Keep every eligible progression candidate in the artifact, the 34-pair
  reduction, per-valuation representatives and exact comparison values.
- Status at preregistration: not run. No numerical result claimed.

### Outcome of §1

Executed the registered command under Python 3.12.14; exit 0. Both arithmetic
generators agreed on 483 pairs; 30 positive pairs were covered by the stated
34-pair table. Every fixed-valuation product was below $L/\mathcal U_*$.
The coarser per-valuation rational sums were all below $1/10000$, and the
exact bridge to $\log L$ passed. The output retains exact rationals and
all candidates. Source code and output hashes are recorded at publication.
This proves a finite upper-capacity comparison, not target enumeration or
native attainment of the dominating pieces.

## 2. Two product complements and changing-row controls — preregistration

**Recorded before execution, 2026-11-23 America/Los_Angeles.**

The command is `python verify_extensions.py` in this matching directory.
Use standard-library exact integers and fractions, no installations or
network. The output is `extensions.json`.

1. Read the already generated `uniform_reset_capacity.json`, retain its
   SHA-256, and compare $\mathcal U_*\prod_{q\ne2}P_q$ and
   $\mathcal U_*\prod_{q\ne3}P_q$ to $L$. Also retain the corresponding
   exact signed deficit ratios and the per-$q$ low-reset deficits from
   Z4.12. This adds two fixed products, with no expanded packet population.
2. Test the explicitly constructed family with even $h\ge2$, even $e$,
   $2^{e+h+4}>3^{h+4}$, and $c=13+24t$:
   $m=c2^{h+1}-1$, $X=(2^e m-1)/3$,
   $p=2c3^h-1$, $r=(c3^{h+1}-1)/2$,
   $s=(c3^{h+2}-1)/4$, $y=(c3^{h+3}+1)/8$,
   $B_h=2c3^h$, word $10^{e-1}1^{h+1}011$.
   Fixed cases: $h=2,4,6,12$; for each, $e=h+4$ and the least even
   $e\in\{2,4,\ldots,h+4\}$ with positive detuning; $t=0,1,7$.
   Add $(h,e,t)=(78,48,0),(608,358,0)$, corresponding to rows
   130/82 and 970/612. At most 26 cases, each at most 970 shortcut steps.
3. Verify each actual parity word, original odd-source count, minimum,
   high first/last source, full low next-rank map, exactly two breaks,
   and that $G=(c3^{h-1}4-1,p)$ contains precisely the low-reset
   destination $r$. Exclude the endpoint from the source list.
4. Verify $n=e+h+4$, $u=h+4$, determinant sign,
   $\rho=2^{e+h+1}+(2^e+1)3^{h+3}$, exact closing root, complete
   correction, absolute/relative gaps, and $\delta>76/103>1/4$.
   Compare the actual correction with both quarter-interval endpoints.
   These fixed cases check a separately stated analytic family theorem;
   they do not establish its universal quantifiers by enumeration.
5. Preserve each entrance, word, generating parameters and observed horizon.
   Retain full shortcut paths for $h\le12$; for larger fixtures the exact
   entrance and word reproduce the path without a large duplicate listing.
   Stop on any discrepancy and record it before changing the family.

Status at preregistration: neither the two complement products nor these
new fixed family controls has been executed.


### Outcome of §2

Executed under Python 3.12.14; exit 0. Both complement products are strictly
below $L$: margins approximately 0.00001442117165 when valuation two is
absent and 0.00000635191085 when valuation three is absent. All 26 fixed
native family controls passed, including the 970-step 612-odd row.
Their actual correction is below the lower quarter-interval endpoint.
Exact rationals, generator parameters, entrances, words and horizons are
retained in `extensions.json`. The universal family statement is proved
analytically in the work; finite fixtures are checks of that statement.



## 3. Final artifact identities

No further research population was executed for the analytic Z5/Z6
arguments. Final retained code/evidence SHA-256 values:

- `verify_uniform_reset.py`:
  `296e61e5f63534dce8ea51457ba798c672250d81d29ff130d0491935a7761c86`.
- `uniform_reset_capacity.json`:
  `54865beb531ab923a0cb13176b29c178596f43d55e94a7d242930ced6160e1a1`.
- `verify_extensions.py`:
  `7e089ae8391fe4699167a98c8e079b3be0525a71cfefeb96991b75997138380c`.
- `extensions.json`:
  `8709dda13ca9c1750c61568511dae19ad47bb8e4f5b96bd2592a1bdebe728876`.

The extension checker was rerun within its original fixed domain after
replacing one height comparison by its exact integer cross-product.
All outcomes were unchanged; the hashes above identify the final
strictly exact comparison implementation and its output.




