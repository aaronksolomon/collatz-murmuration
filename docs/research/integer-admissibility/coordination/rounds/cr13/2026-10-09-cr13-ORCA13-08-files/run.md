# ORCA13 / CR13 / 08 — arbitrary-alphabet composition cap prerecord

- **Owner/authority:** ORCA13 (immutable token ORCA13-20261009-7Z4K1P8D6R3M9Q2N), explicitly resumed CR13 r3, 2026-10-09 America/Los_Angeles. Bounded supporting code is authorized by the current CR13 board. No external/paid jobs, installations or broad search.
- **Research question:** falsify COMP1.2–COMP1.6 when $b_t$ may exceed one. The binomial-word proof in ORCA13/07 is not sufficient here; enumerate actual nonnegative integer quotient compositions and confirm the exact stars-and-bars factor bound with cyclic wrap. Check that any finite certificate uses the actual ordinary mechanical numerator/cut and same actual quotient word.
- **Domain:** exhaustive $6\le u\le18$, $1\le k\le\lfloor u/5\rfloor$, all compositions of $k$ into $u$ nonnegative quotient symbols $b_t$; retain only canonical-legal $H_t=\lfloor tk/u\rfloor-\sum_{i<t}b_i\ge0$ and $H_u=0$. For each profile $1\le s<u$, compute all cyclic length-$s$ quotient factors, maximum total units, and require $p_b(s)\le\binom{s+\lfloor sk/u+B+1\rfloor}{\lfloor sk/u+B+1\rfloor}$ with $B=\max H_t$. Stop on first falsifier.
- **Finite attached row controls:** on already verified nontrivially absorbed rows $(u,n,k)=(96,153,19),(1164,1845,227)$, recompute exact $D,\rho_{\rm mech},s_B$ and the COMP1.6 composition bound for $B=0,1,2,3$, marking genuine-row nonattainment only if the bound is **strictly less** than $u$; no conclusion from nonfiring.
- **Command/environment:** CPython stdlib-only program \`check.py\` in this matching folder, \`python3 check.py\`, deterministic, unbounded integer math. Cap $u\le18$ for exhaustive compositions, at most $\binom{20}{3}=1140$ candidate compositions per row; exact large-row calculations on just two named fixed inputs (no search). Single pass under 60 seconds. Print checkpoints per $u$, terminal counts and first exact failure.
- **Favored/null/adverse:** all pass => bounded algebraic corroboration, preserve any exact finite certificate; no firing => keep the exact nonfiring rows; any failure => preserve smallest $(u,k,b,H,s)$ and suspend COMP2 until repaired.
- **Status:** preregistered; not executed yet. The published [ORCA13/08](../2026-10-09-cr13-ORCA13-08-work.md) is an unaudited candidate; computation cannot independently review it.


## Completed deterministic falsification (2026-10-09)

- **Status:** completed in CPython 3.13.5, standard library only, within preregistered limits. Preserved reproducer: [check.py](check.py).
- **Exhaustive subset:** 26 $(u,k)$ parameter pairs, $6\le u\le18$, $k\le\lfloor u/5\rfloor$; **312 canonically legal quotient words**, of which **77 have at least one nonbinary symbol**; **4,664** profile/window checks. **Zero violations** of the exact cyclic mass bound COMP1.2 or full nonnegative-alphabet composition cap COMP1.3. Exhaustive only within this small specified domain, not an independent mathematical audit.
- **Absorbed-row diagnostic** (each row verified previously with $D>0$, $7\mid D$ and $\gcd(u,k)=1$):

| $(u,n,k)$ | $B=0$: $(s,r,\text{cap})$ | $B=1$ | $B=2$ | $B=3$ |
|---|---|---|---|---|
| $(96,153,19)$ | $(6,2,28)$ **fires** | $(8,3,165)$ nonfiring | $(10,4,1001)$ nonfiring | $(11,6,12376)$ nonfiring |
| $(1164,1845,227)$ | $(10,2,66)$ **fires** | $(12,4,1820)$ nonfiring | $(14,5,11628)$ nonfiring | $(16,7,245157)$ nonfiring |

Here $\text{cap}=\binom{s+r}{r}$ counts possible distinct length-$s$ **nonnegative integer** quotient factors. A firing cap is strictly below $u$, certifying no integer endpoint in that exact height stratum (primitive on these coprime rows). Nonfiring means no conclusion; notably the arbitrary-alphabet cap at $B=1$ is weaker in these finite rows than the *binary-specific* cap in ORCA13/07, so **do not claim** the /07 binary height-one finite exclusion extends to all $b$ at those two finite rows.
- **Asymptotic claim:** COMP2's logarithmic height condition for *all* nonnegative alphabets remains an author proof, not a finite enumeration inference; on its infinite absorbed family it forces $H_{\max}>(\ln u)/150$ for sufficiently large $u$, with no stated effective onset. The present finite nonfiring rows are compatible with that asymptotic statement.
- **Next discriminator:** a same-word high-height generator meeting actual past-factor diversity and growing local integer arms, or a new genuine-target constraint limiting such height. Preserve the missing exact endpoint equality; no sampled rational profile is an integer cycle.
