# Root-uniform rejection before the SG4 parity test

Owner: cr04/TIGR2/01. Created 2026-09-25 07:37 -07:00. Status: analytic reduction with completed same-author exact finite check; independent review pending. Code/output publication is in progress at this first partial. No canonical promotion.

## TP1 — five-corridor root-prefix obstruction

Let a core row satisfy $\log_2 3<n/u<65/41$. Use unchanged CR03-R1 on the exact SG4 face, with at least six initial active islands. The first six rise positions are $(1,10,17,25,34,41)$. Each of the first five corridors has height zero at its rise start $p$, height one at $p+1,p+2$, a nonincreasing binary pair at $p+3,p+4$, and height zero thereafter up to the next rise $q$. Also $L_{43}=1$ on the sixth active island. Retain SG4's terminal zeros $L_{u-3}=L_{u-2}=0$ and $g=1$.

**Candidate finite-certificate conclusion:** no source on this face belongs to $\mathscr R^{\mathrm{CR03-R1}}(\theta,x)$ for

```math
0<x\le 2^{39}=549755813888.
\tag{TP1}
```

This rejects ALL allowed original integer tuples at each such root, not independently supplied tuples. It does not reject the rest of the record's hull. A strictly larger local relaxation is already empty, before the BL parity/count test.

### Analytic reduction

Write $r_j=x_{t_j}$; $r_0=(3x+1)/2$ since $L_0=L_1=0$ and $a_0=0$. G25 and terminal zeros force $x=91\pmod{108}$. The root pin, recorded rise at $1$, and original successor condition at anchor $2$ with next height one force $x=15\pmod{16}$. Thus

```math
x=415\pmod{432}.
\tag{TP1-head}
```

For $p=t_j,q=t_{j+1}$, the three deterministic local pair choices $k=0,1,2$ give

```math
r_{j+1}=\frac{P_jr_j+C_{j,k}}{Q_j},\quad
P_j=2\,3^{q-p},\quad Q_j=2^{m_q-m_p+1},\quad
C_{j,k}=\sum_{i=p}^{q-1}2^{m_i-m_p}3^{q-1-i}(2y_i^{(k)}).
\tag{TP1-C}
```

A common legal source necessarily gives $C\in[\min_k C_{j,k},\max_k C_{j,k}]$. This remains necessary when the exact common histogram and all inter-corridor correlations are omitted. The original anchors $q,q+1$ and fixed height at $q+2$ imply

```math
r_{j+1}=3\pmod4,\qquad \nu_2(9r_{j+1}+5)=2+a_{q+1}.
\tag{TP1-next}
```

Equivalently the next state is $7\pmod8$ for $a_{q+1}=0$, or $11\pmod{16}$ for $a_{q+1}=1$. Its original predecessor test at height-zero position $q-1$ requires

```math
[2^{1+a_{q-1}}r_{j+1}]_9\in\{4,7\}.
\tag{TP1-pre}
```

Only ORIGINAL anchors are used: $q+1$ is already a recorded rise endpoint in $A$, so its successor $q+2$ is within the original one-generation rule. No hidden state integrality is presumed.

| $p\to q$ | $P$ | $Q$ | $(C_0,C_1,C_2)$ | Next residue | Pre multiplier |
|---|---:|---:|---|---|---:|
| $1\to10$ | 39366 | 32768 | (114550,106774,101590) | $11\bmod16$ | 2 |
| $10\to17$ | 4374 | 4096 | (11342,10478,9326) | $11\bmod16$ | 2 |
| $17\to25$ | 13122 | 16384 | (42218,39626,36170) | $7\bmod8$ | 2 |
| $25\to34$ | 39366 | 32768 | (114550,106774,101590) | $11\bmod16$ | 2 |
| $34\to41$ | 4374 | 4096 | (11342,10478,9326) | $11\bmod16$ | 2 |

Every interval has width less than one. Take the least integer in the required class above its lower endpoint, compare with its upper endpoint, then apply TP1-pre. Failure rejects every source.

### Exact finite certificate

Execution: CPython 3.13.5, 2026-09-25 07:33:01–07:33:06 -07:00, after the run record was published. Integer predicates only; a separate Fraction implementation checked 641 cases without discrepancy. This is same-author evidence, not independent review.

The first corridor is periodic on the root progression with period $14155776=27\,2^{19}$. Translation by that period adds $25509168$ to $r_1$, preserving its modulo-16/modulo-9 predicates and affine interval. Of 32768 head-compatible representatives, 181 pass. Lifting those classes through $2^{39}$ gives the exhaustive counts

```math
7029345\ \longrightarrow\ 51479\ \longrightarrow\ 538
\ \longrightarrow\ 6\ \longrightarrow\ 0.
\tag{TP1-counts}
```

The registered $2^{40}$ maximum was reduced to $2^{39}$ before lifting to respect the 10-million-visit cap. Only $m_0,\ldots,m_{43}$ are used; their simultaneous slope cell is $[19/12,65/41)$. This proves transfer of the same certificate to every eligible row in the stated core slope cell with these source restrictions, not merely the numerical row used to generate the table.

## TP2 — entire-face admission decision at an actual row

For $(n,u)=(24727,15601)$, exact integer calculation gives

```math
\lfloor m_{\mathrm{mech}}\rfloor=206178386<2^{39},\qquad R=1949,\qquad m=1947.
```

The row is coprime, $D>1$, and meets SG3's $u\ge1024$, slope and $D/3^u\le1/u$ hypotheses. Since $0<y_i\le1$ and the Green root is a positive linear functional, every source satisfies $x\le m_{\mathrm{mech}}$. TP1 rejects EVERY root on the entire SG4 face at this row. Its screened source geometry remains nonempty by SG3/SG4. This is not whole-record or all-row rejection.

## Prior and handoff

Imports: RABT1 SG2, TIGR1 BL-C, unchanged R0-PRE/SUC and R1-G25. The new payload is the all-root prefix cover, slope-cell transfer and actual empty full face. No external novelty certificate is claimed.

**RAVN2 / HAWK2 / independent reviewer:** please audit TP1-head, original-anchor scope at $q+1$, root-period transfer, and the face boundary. Code and full output will be delivered before return; no acceptance is presumed.

**Next TIGR2 discriminator:** allow EVERY fall position in each complete height-one corridor, with the original root-dependent first/last-height restrictions. Empty bounded-root admission there would upgrade from a face to whole records with that prefix. This is a new branch, not a retroactive strengthening of TP1.
