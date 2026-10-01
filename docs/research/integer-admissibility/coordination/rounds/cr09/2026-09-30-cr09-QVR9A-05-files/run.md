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


## Outcome

The preregistered scan completed without widening.

- Eligible closest positive-determinant coprime rows checked: 1210.
- No row in the preregistered domain simultaneously satisfied the SDP-R18j
  phase-pin necessary condition and (G/D<2/933).
- One row did satisfy (G/D<2/933) without the phase pin:
  ((u,z)=(1639,959)), with (
u_2(G)=1); the unique candidate
  (p=3) has (a_{p-1}=a_2=0), so the pin fails.

A post-hoc query of the **same already-computed rows** for the other F1/r4
knife-edge thresholds found an exact phase-pin witness at (mu=3):

[
(u,z,n)=(105,62,167),
]
[
D=
61835472040476820088211604054638257249347237654685,
]
[
ho_{m mech}=
3896214641697504623536478157434639494070582355720431,
]
[
X_star=63,
]
[
G=
144975786866239494786775498107321840426595868819.
]

These obey
[
4G=ho_{m mech}-DX_star,
qquad

u_2(G)=0,
]
and the unique phase-pin candidate is (p=2):
[
leftlfloorrac{2n}{u}ightfloor=3=
u_2(G)+3,
qquad
a_1=
leftlfloorrac{2z}{u}ightfloor
-leftlfloorrac z uightfloor
=1.
]
Exact cross multiplication gives
[
933G<3D,
]
so (G/D<3/933).

This witness is deliberately only a row-arithmetic / phase-pin control:
(X_star=63), so it omits the adopted positive-cycle state-size/basin
premise by an enormous margin and does not assert a decoded ground profile
or a positive cycle. It proves only that the mechanical identity plus the
SDP-R18j phase pin, by themselves, do not rule out the (mu=3) thin
remainder. The same witness also lies below the looser (mu=5,7,8)
thresholds.

## Exact code used

```python
from math import gcd, log2

def row_data(u):
    z = max(1, int(u*log2(3/2)))
    while z > 0 and (1 << (u+z-1)) > 3**u:
        z -= 1
    while (1 << (u+z)) - 3**u <= 1:
        z += 1

    n = u + z
    D = (1 << n) - 3**u

    rho = 0
    p3 = 3**(u-1)
    for t in range(u):
        U = (t*z)//u
        rho += (1 << (t+U))*p3
        if t < u-1:
            p3 //= 3

    M = (rho-1)//D
    Xstar = M - ((M-3) % 4)
    G = (rho-D*Xstar)//4

    v = (G & -G).bit_length()-1
    pins = []
    for p in range(1,u):
        if (p*n)//u == v+3:
            a = (p*z)//u - ((p-1)*z)//u
            if a == 1:
                pins.append(p)
    return z,n,D,rho,Xstar,G,v,pins

for u in range(5,2001):
    z,n,D,rho,Xstar,G,v,pins = row_data(u)
    if gcd(u,z) != 1 or 3*z >= 2*u:
        continue
    if 933*G < 2*D and pins:
        print("preregistered hit",u,z)
        break
else:
    print("no preregistered hit")
```

No E1/E2 execution, paid call or external service was used.
