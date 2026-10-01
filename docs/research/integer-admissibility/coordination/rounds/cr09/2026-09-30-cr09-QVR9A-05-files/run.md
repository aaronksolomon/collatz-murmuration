# QVR9A/05 bounded row-arithmetic control

Purpose: test whether the row-only mechanical ground identity plus the
SDP-R18j first-phase necessary pin can coexist with the F1/r4 thin-ground
inequality. This is a relaxed arithmetic control, not a decoded profile,
positive cycle, or E1/E2 run.

## Preregistered domain and predicate

- Environment: local Python 3 exact integer arithmetic; no external service.
- Rows: integers \(5\le u\le2000\).
- For each \(u\), choose only the closest positive-determinant row: the least
  integer \(z\) with \(0<z<u\) and \(D=2^{u+z}-3^u>1\).
- Require \(\gcd(u,z)=1\) and \(z/u<2/3\).
- Compute
  \[
  U_t=\left\lfloor\frac{tz}{u}\right\rfloor,
  \qquad
  \rho_{\rm mech}
  =
  \sum_{t=0}^{u-1}2^{t+U_t}3^{u-1-t},
  \]
  \[
  X_\star
  =
  \max\{x>0:x\equiv3\pmod4,\ Dx<\rho_{\rm mech}\},
  \qquad
  G=\frac{\rho_{\rm mech}-DX_\star}{4}.
  \]
- Thin target: \(0<G/D<2/933\).
- Phase-pin necessary test: with \(v=\nu_2(G)\), there is
  \(p\in[1,u-1]\) such that
  \[
  \left\lfloor\frac{p(u+z)}u\right\rfloor=v+3,
  \qquad
  a_{p-1}=1,
  \]
  where
  \[
  a_t=
  \left\lfloor\frac{(t+1)z}{u}\right\rfloor
  -
  \left\lfloor\frac{tz}{u}\right\rfloor.
  \]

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
  phase-pin necessary condition and \(G/D<2/933\).
- One row did satisfy \(G/D<2/933\) without the phase pin:
  \((u,z)=(1639,959)\), with \(\nu_2(G)=1\); the unique candidate
  \(p=3\) has \(a_{p-1}=a_2=0\), so the pin fails.

A post-hoc query of the **same already-computed rows** for the other F1/r4
knife-edge thresholds found an exact phase-pin witness at \(\mu=3\):

\[
(u,z,n)=(105,62,167),
\]

\[
D=
61835472040476820088211604054638257249347237654685,
\]

\[
\rho_{\rm mech}=
3896214641697504623536478157434639494070582355720431,
\]

\[
X_\star=63,
\]

\[
G=
144975786866239494786775498107321840426595868819.
\]

These obey

\[
4G=\rho_{\rm mech}-DX_\star,
\qquad
\nu_2(G)=0,
\]

and the unique phase-pin candidate is \(p=2\):

\[
\left\lfloor\frac{2n}{u}\right\rfloor
=
3
=
\nu_2(G)+3,
\]

\[
a_1
=
\left\lfloor\frac{2z}{u}\right\rfloor
-
\left\lfloor\frac{z}{u}\right\rfloor
=
1.
\]

Exact cross multiplication gives

\[
933G<3D,
\]

so \(G/D<3/933\).

This witness is deliberately only a row-arithmetic / phase-pin control:
\(X_\star=63\), so it omits the adopted positive-cycle state-size/basin
premise by an enormous margin and does not assert a decoded ground profile
or a positive cycle. It proves only that the mechanical identity plus the
SDP-R18j phase pin, by themselves, do not rule out the \(\mu=3\) thin
remainder. The same witness also lies below the looser \(\mu=5,7,8\)
thresholds.

## Exact code used

\`\`\`python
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
\`\`\`

No E1/E2 execution, paid call or external service was used.

## Post-hoc knife-edge branch audit on the same computed data

After HERON9 B1-C16 supplied the necessary first-support pin for every
decoded rung, the already-computed rows were checked against the exact
knife-edge seam residue and parent-rung pin. No new row domain was added.

### Decoded-ground-type arithmetic control for \(\mu=5\) and \(\mu=7\)

The row

\[
(u,z,n)=(567,332,899)
\]

has

\[
D=
855413116789305995900926704056126568927201261044511484221508088281601608575836811122477810014973971681863633651119696975104636090973595806637116304512871002726467917805081017275060829454877636821389209090164391011309432976472499485002263269171512385225007897463221506101,
\]

\[
X_\star=603,
\]

\[
G=
4446124304779349089894812151123149914839733438564001301457620000726864917299534605645377729966174897166765553088986670070395697035862789640519193133895697693868742652796679389779761389558494399156026974462597591352045798038392985480215127735707058534036549333549491080.
\]

It satisfies

\[
8\mid G,
\qquad
\nu_2(G)=3,
\qquad
\frac GD\approx0.005197634005739076.
\]

The ground-pin candidate \(p_0=4\) has \(a_3=1\).

For the \(j=5,\ h=1\) knife edge:

- \(933G<5D\);
- \(G+5D\) has the exact OAC-R14 seam residue for \(h=1\);
- \(\nu_2(G+5D)=0\);
- the B1-C16 parent first-support pin is \(p=2\).

For the \(j=7,\ h=3\) knife edge:

- \(933G<7D\);
- \(G+7D\) has the exact OAC-R14 seam residue for \(h=3\);
- \(\nu_2(G+7D)=0\);
- the B1-C16 parent first-support pin is again \(p=2\).

Thus the mechanical identity, ground phase pin, knife-edge seam arithmetic,
and decoded-parent first-support pin are mutually compatible with the thin
remainder at the declared endpoint-pin relaxation for \(\mu=5,7\).

This remains a relaxed control: \(X_\star=603\), so any corresponding
positive cycle would violate the adopted verified-basin/state-scale premise.

NOVA9's later F2-C9 audit strengthens the \(\mu=5\) use of this row to the
exact B6 decoded-disjoint projection, but correctly shows that the same row
is **not** a faithful decoded-disjoint \(\mu=7\) B6 control. The \(\mu=7\)
claim here is retained only at its original endpoint-pin arithmetic scope.

### Nondecoding-ground arithmetic control for \(\mu=8\)

The row

\[
(u,z,n)=(524,307,831)
\]

has

\[
D=
4050231601016027269651776231138611069697259220273091736682103989113976172494632680846108384407396961588260011446855718101260144348215208913836566290726262883118515830371383142606344412056993025379134578752782280023747007775892675162788814605217201167,
\]

\[
X_\star=379,
\]

\[
G=
32341398264255098305426789785898788712491090531095669970003712491016931179813700418904503310341299651217431261854920203620637470959773445062549527872576784877139173645423126437201131578848556223950190611123832035397234505629056309531809732609659744.
\]

Here

\[
8\mid G,
\qquad
933G<8D.
\]

At \(j=8,\ h=0\), the parent seam residue is correct and B1-C16 has the
legal first-support candidate \(p=4\). But the ground SDP-R18j pin fails:
\(\nu_2(G)=5\) gives target
\(\lfloor p_0n/u\rfloor=8\), and the candidate phase does not have the
required mechanical rise.

This is an exact arithmetic model of the **nondecoding-ground alternative**
retained in F1/r4, again far below actual-cycle state scale.

These post-hoc controls are not evidence of cycle existence or legal ground
decoding. They isolate the positive-cycle scale / full legal realization as
the first missing information after the row and endpoint pins.
