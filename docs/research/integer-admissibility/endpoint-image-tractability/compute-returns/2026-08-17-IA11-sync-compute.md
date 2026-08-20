# IA-11 Synchronization Compute Return

Date: 2026-08-17

## Computation

For every

```math
0<z<u,qquad \gcd(u,z)=1,qquad
D=2^{u+z}-3^u>1,qquad u+z\le23,
```

all legal gap ideals $I\in\mathcal J_{u,z}$ were generated and evaluated by

```math
E_D(I)=1+(\alpha-1)\sum_{g\in I}\alpha^g\pmod D.
```

For each equal-endpoint pair, the meet, join, connected components of the
skew interval, signed component weights, component sizes, extremal counts,
and exponent spans were computed exactly. On the subdomain $u+z\le18$, the
complete interval identity was evaluated over every comparable ideal pair.

Separately, the reviewed thirteen-row `SSR-E1` ledger was converted to the
flat coordinate, and every divisor hit and minimal nonface of the full
prime-power CRT coverage complex was computed.

## Statistics

- direct rows: `22`
- direct legal profiles including zero: `216245`
- direct flat endpoint classes: `216243`
- direct flat collision pairs: `2`
- maximum flat fiber size: `2`
- direct flat endpoint zero hits: `0`
- interval-identity rows: `13`
- ordered pairs in the interval identities: `7208345`
- identity value:

  ```math
  \sum_{u+z\le18}|\mathcal J_{u,z}|^2
  =7208345
  =\sum_{u+z\le18}\sum_{K\subseteq U}
  2^{|\mathcal C(K,U)|}.
  ```

- interval-identity failures: `0`
- legacy positive profiles: `5840`
- legacy row-normalization failures: `0`
- legacy SSR collision pairs: `51`
- legacy pairs that remain flat collisions: `0`
- CRT minimal nonfaces on the legacy panel: `13`
- marginal minimal nonfaces: `11`
- correlational minimal nonfaces: `2`
- linear-range divisor checks: `2`, both passed

On every legacy row there is a unit $c_{u,z}$ for which the exact finite-panel
identity

```math
\operatorname{SSRend}(L)
=c_{u,z}2^{H(L)-1}E_D(I(L))\pmod D
```

holds for every enumerated positive profile. Thus none of the $51$ raw SSR
collision pairs is an equal pair in the flat coordinate.

## Selected Cases

The two direct flat collisions both occur at

```math
(u,z,D)=(13,8,502829).
```

Their common endpoints are $1898$ and $20036$. Both pairs are nonnested and
have exactly two connected skew components with signs $(+1,-1)$ and equal
component weights

```math
(335807,335807)\pmod{502829}.
```

The component-size pairs are $(17,3)$ and $(21,3)$, with total exponent spans
$43$ and $44$. Both signed relations are minimal under deletion of a
component.

The two correlational CRT minimal nonfaces are

```math
73\cdot359=26207
\quad\text{on }(u,z)=(8,7),
```

with individual hit counts $(10,1)$, and

```math
29\cdot167=4843
\quad\text{on }(u,z)=(9,8),
```

with individual hit counts $(47,11)$. Both joint hit counts are zero.

## Artifacts And Scope

- operational manifest:
  `working_data/endpoint-image-tractability/IA11-sync-summary.md`
- direct profiles/collisions/rows:
  `working_data/endpoint-image-tractability/EIS-circuits-01-*.csv`
- legacy normalization, divisor, nonface, and row records:
  `working_data/endpoint-image-tractability/IA11-sync-01-*.csv`
- log:
  `working_data/endpoint-image-tractability/IA11-sync-01.log`
- preregistration: [`IA11-panel-prereg.md`](../IA11-panel-prereg.md)

These are exact finite probe outcomes on the displayed domains. They do not
assert collision sparsity, zero avoidance, or a CRT nonface beyond those
domains.
