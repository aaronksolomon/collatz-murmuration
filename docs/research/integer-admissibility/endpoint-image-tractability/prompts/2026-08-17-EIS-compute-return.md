# EIS Compute Return Since The Last Theory Update

Date: 2026-08-17

Status: factual compute return; exact and sampled finite outcomes; no
interpretation or theorem claim

## Reconciled Notation

- $n:=u+z$, $0<z<u$, $\gcd(u,z)=1$, and
  $D:=2^n-3^u>1$.
- $P_{u,z}:=\mathbb Z_{\ge0}\setminus\langle u,z\rangle$ and
  $\mathcal J_{u,z}:=J(P_{u,z})$; legal profiles are identified with ideals
  $I\in\mathcal J_{u,z}$.
- $\alpha\in(\mathbb Z/D\mathbb Z)^\times$ is the inverse Knight unit,
  $\alpha^u=2^{-1}$ and $\alpha^z=2\cdot3^{-1}$.
- For $M\mid D$,

  ```math
  E_M(I):=1+(\alpha-1)\sum_{g\in I}\alpha^g\pmod M,
  \qquad
  \omega_M(C):=(\alpha-1)\sum_{g\in C}\alpha^g\pmod M.
  ```

- For $K\subseteq U$ in $\mathcal J_{u,z}$,
  $\mathcal C(K,U)$ is the set of connected components of the induced
  undirected Hasse graph on $U\setminus K$.
- The received $Z_{u,z}(M)$ is now
  $\operatorname{Hit}_{u,z}(M):=\#\{I:E_M(I)=0\}$; the received joint
  coverage object is now $\operatorname{CovCx}_{u,z}$, the downward-closed
  complex of jointly attained full prime-power factors. These names avoid the
  existing Fourier $Z_\chi$ and arithmetic/rung $\mathcal K$ namespaces.

## Round 1 — Exact Flat-Endpoint, Normalization, And CRT Audit

- **Exact direct domain:** every legal $I\in\mathcal J_{u,z}$ on all $22$
  coprime positive rows with $n\le23$; $216{,}245$ profiles including the
  zero ideal.
- **Flat endpoints:** $216{,}243$ endpoint classes; $2$ unordered collision
  pairs; maximum fiber size $2$; $0$ solutions of $E_D(I)=0$.
- **Complete `EIS-R2` identity check:** on all $13$ rows with $n\le18$,

  ```math
  \sum_{\substack{0<z<u,\ \gcd(u,z)=1,\ D>1\\u+z\le18}}
  |\mathcal J_{u,z}|^2
  =7{,}208{,}345
  =\sum_{\substack{0<z<u,\ \gcd(u,z)=1,\ D>1\\u+z\le18}}
  \sum_{K\subseteq U}
  2^{|\mathcal C(K,U)|};
  ```

  identity failures: $0$.
- **Legacy-coordinate audit:** all $5{,}840$ positive profiles in the prior
  thirteen-row SSR ledger satisfied, rowwise for a unit $c_{u,z}$,

  ```math
  \operatorname{SSRend}(L)
  =c_{u,z}2^{H(L)-1}E_D(I(L))\pmod D.
  ```

  The ledger contained $51$ `SSRend` collision pairs; $0$ remained collisions
  under $E_D$.
- **CRT coverage:** one minimal nonface on each of the $13$ legacy rows;
  $11$ marginal and $2$ correlational. The $2$ actual tested divisors
  $M\mid D$ with $1<M\le z$ both had
  $\operatorname{Hit}_{u,z}(M)>0$:
  $(u,z,M,\operatorname{Hit}_{u,z}(M))=(7,6,5,21)$ and
  $(10,7,7,166)$.

## Round 2 — Multiscale Uniform And Adversarial Interval Sample

- **Fixed rows:** $46$ distinct coprime positive rows from

  ```math
  n\in\{31,47,63,95,127,191,255,383,511,767,1023,1535,2047,
  4095,9999,19999\}.
  ```

  At each band the deterministic selectors were the nearest valid rows to
  $u=(n+1)/2$ and $u=3n/5$, and the nearest valid row below
  $u=n/\log_2 3$; duplicates were removed.

- **Uniform control:** $18{,}518$ ordered pairs of independent exact-uniform
  legal profiles, drawn by uniform weak compositions followed by the unique
  coprime maximum-walk root: $500$ pairs per row for $n<4000$ and $2$ per row
  for $n\ge4000$.
- **Adversarial sample:** $3{,}880{,}000$ legal single-phase proposals;
  $1{,}758{,}923$ accepted. The score was lexicographic in

  ```math
  \left(
  \mathbf1_{E_D(I)=E_D(J)},
  \operatorname{bitlength}\gcd(D,E_D(I)-E_D(J))
  \right),
  ```

  with independent $0.02$ acceptance of a worse proposal and scheduled
  exact-uniform restarts.
- **Retained exact intervals:** $22{,}330$ component decompositions; every
  signed component-weight sum equaled $E_D(I)-E_D(J)$ modulo $D$.
- **Circuit depths:** $18{,}518$ support-$2$ checks, $3{,}736$ support-$3$
  checks, and $76$ support-$4$ checks among the smallest $128$ components by
  $(|C|,\operatorname{span}(C),\min C)$.
- **Outcomes:** $0$ full-$D$ endpoint collisions and $0$ signed circuits in
  the checked support/component domains.
- **Proper-divisor coverage:** maximum retained
  $\operatorname{bitlength}\gcd(D,E_D(I)-E_D(J))=20$. The maximum by the two
  largest bands was $13$ bits at $n=9999$ and $11$ bits at $n=19999$.
- **Cap boundary:** $44$ of $22{,}330$ retained intervals had more than $128$
  components; maximum component count $261$. No circuit check included an
  omitted component.

## Selected Exact Cases

- **Two flat collisions:** both on $(u,z,D)=(13,8,502829)$, with common
  endpoints $1898$ and $20036$. Both were nonnested minimal signed
  $(+1,-1)$ circuits with two equal component weights
  $(335807,335807)\pmod{502829}$; component-size pairs $(17,3)$ and $(21,3)$;
  total exponent spans $43$ and $44$.
- **Two correlational CRT nonfaces:** on $(u,z)=(8,7)$,
  $\operatorname{Hit}_{8,7}(73)=10$,
  $\operatorname{Hit}_{8,7}(359)=1$, and
  $\operatorname{Hit}_{8,7}(73\cdot359)=0$; on $(u,z)=(9,8)$,
  $\operatorname{Hit}_{9,8}(29)=47$,
  $\operatorname{Hit}_{9,8}(167)=11$, and
  $\operatorname{Hit}_{9,8}(29\cdot167)=0$.
- **Largest sampled proper gcds:** $688097$ (20 bits) on
  $(n,u,z)=(255,152,103)$; $627119$ (20 bits) on $(95,59,36)$; largest
  uniform-control gcd $68593$ (17 bits) on $(1535,922,613)$.

## Artifacts And Scope

- Round 1 factual return:
  `compute-returns/2026-08-17-IA11-sync-compute.md`.
- Round 1 operational manifest and raw records:
  `working_data/endpoint-image-tractability/IA11-sync-summary.md`,
  `EIS-circuits-01-*`, and `IA11-sync-01-*`.
- Round 2 factual return:
  `compute-returns/2026-08-17-EIS-adv-compute.md`.
- Round 2 operational manifest and raw records:
  `working_data/endpoint-image-tractability/EIS-adv-02-summary.md` and
  `EIS-adv-02-*`.
- Round 1 is exact on its displayed domains. Round 2 is sampled; its
  adversarial records are discovery records, not frequency estimates. No
  statement extends beyond the displayed rows, budgets, support depths, or
  component cap.
