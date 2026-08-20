# EIS Direction-12 Exact-Audit Compute Return

Date: 2026-08-18

Status: completed exact finite probe outcome; factual return only; no
interpretation or promotion

- **Scope.** Reused the hash-pinned complete flat-endpoint census on all $22$
  positive coprime rows with $u+z\le23$ ($216{,}245$ ideals, including the
  empty ideal). Local-target closure and CRT minimal-nonface audits used all
  $13$ rows with $u+z\le18$. The component audit enumerated every comparable
  ideal interval $K\subseteq U$ on $(n,u,z,D)=(21,13,8,502829)$ and every
  distinct connected component of $U\setminus K$. Arithmetic was exact;
  there was no randomness or adaptive stopping.

- **Positive mass and target.** All $216{,}245$ profiles satisfied
  $E_D(I)\equiv1+\kappa_DS_+(I)\pmod D$; failures: $0$. Target hits
  $S_+(I)\equiv\operatorname{Tgt}_{S_+}(D)\pmod D$: $0$. Coverage divisor
  was $1$ for $199{,}257$ profiles and nontrivial for $16{,}988$, with $20$
  distinct divisor values. Both recorded endpoint collisions had
  $S_+(I)-S_+(J)=D$ and wrap $m=1$; their signed component masses also summed
  to $D$.

- **Local-target closure.** The $21$ prime-power target sets comprised $12$
  vacuous sets and $9$ nonvacuous sets. Of the nonvacuous sets, exactly one,
  $(n,u,z,q,|Z_q|)=(12,7,5,23,2)$, was meet- and join-closed; the other $8$
  failed both tests. All $9$ nonvacuous sets failed order/chain convexity.
  Totals over all records: meet closed $13/21$, join closed $13/21$,
  sublattice $13/21$, and order/chain convex $12/21$; $25$ first witnesses
  were retained.

- **Connected-component aliases.** The complete $(13,8)$ audit checked
  $13{,}478{,}541$ comparable intervals and retained $1{,}331{,}349$ distinct
  connected components. Exactly $1{,}286{,}978$ components lay in $189{,}616$
  repeated-mass classes; $44{,}371$ had singleton mass. The repeated classes
  contained $6{,}303{,}138$ unordered equal-mass pairs: $536{,}120$ were
  related by a direct oriented `EIS-R7.1` rewrite and $5{,}767{,}018$ were not.
  Class size ranged from $2$ to $44$. A one-step rule applied to $1{,}319{,}452$
  components and retained connected support for $1{,}011{,}482$ components;
  the maximum applicable-rule count was $44$.

- **Known collision alias.** Mass $627488$ had exactly two components, of
  sizes $17$ and $21$. There was exactly one direct edge between them, the
  rule $(p,q,k)=(3,8,4)$ oriented from the $21$-cell support to the $17$-cell
  support. Both collision records used that alias against component mass
  $124659$.

- **CRT baselines.** There was one minimal nonface on each of the $13$ rows:
  $11$ singleton nonfaces with empty local target set and $2$ pair nonfaces.
  For $(n,u,z)=(15,8,7)$, the pair $(73,359)$ had target sizes $(10,1)$,
  $\lambda=10/429$, and independent-subset disjointness probability $419/429$.
  For $(17,9,8)$, the pair $(29,167)$ had target sizes $(47,11)$,
  $\lambda=47/130$, and disjointness probability
  $1676690819501158222227/2424799964620349393042$.

- **Artifacts.** Operational manifest:
  `working_data/endpoint-image-tractability/EIS-D12-01-summary.md`. Raw prefix:
  `working_data/endpoint-image-tractability/EIS-D12-01`; files include masses,
  wraps, closure records/witnesses, components, aliases, nonfaces, events,
  checkpoint, and log. Input hashes and exact stop rules are recorded in
  [`2026-08-18-EIS-D12-prereg.md`](../preregistrations/2026-08-18-EIS-D12-prereg.md).

- **Boundary.** These are exact finite probe outcomes on the stated domains.
  They make no infinite-row claim and do not establish a canonical refinement
  normal form, confluence, CRT-Helly theorem, or cycle exclusion.
