# QVR9A/05 bounded row-arithmetic control

Purpose: test whether the row-only mechanical ground identity plus the
SDP-R18j first-phase necessary pin can coexist with the F1/r4 thin-ground
inequality. This is a relaxed arithmetic control, not a decoded profile,
positive cycle, or E1/E2 run.

## Preregistered domain and predicate

- Environment: local Python 3 exact integer arithmetic; no external service.
- Rows: integers 5 <= u <= 2000.
- For each u, choose only the closest positive-determinant row: the least
  integer z with 0 < z < u and D = 2^(u+z)-3^u > 1.
- Require gcd(u,z)=1 and z/u < 2/3.
- Compute U_t=floor(t z/u),
  rho_mech=sum_{t=0}^{u-1} 2^(t+U_t) 3^(u-1-t),
  X_star=max{x>0: x=3 mod 4 and D x < rho_mech},
  and G=(rho_mech-D X_star)/4.
- Thin target: 0 < G/D < 2/933.
- Phase-pin necessary test: with v=nu_2(G), there is p in [1,u-1] such that
  floor(p(u+z)/u)=v+3 and a_{p-1}=1, where
  a_t=floor((t+1)z/u)-floor(t z/u).

Stop at the first witness and print its exact integers plus the phase-pin
data. If none exists in the preregistered domain, report no hit; do not widen
the search automatically.

Interpretation: a hit shows that the mechanical identity and phase pin alone
do not exclude the thin remainder. It does not show ground decoding, parent
existence, or a Collatz cycle.
