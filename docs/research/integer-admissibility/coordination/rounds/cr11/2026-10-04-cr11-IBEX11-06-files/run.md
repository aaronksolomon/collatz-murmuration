# IBEX11/06 bounded control search — preregistration

Created: 2026-10-04T20:18:00-07:00 (America/Los_Angeles).
Parent contribution: `2026-10-04-cr11-IBEX11-06-work.md`.
Purpose: test the fixed-length common-content implication on a deliberately
declared **word-level closed relaxation**, not search for integer cycles.

## Domain / predicate

For cyclic odd-step exponent words
[
e_i=1+g_i,qquad g_iin{0,1},
]
of odd-phase length (u), let (z=sum_i g_i), (n=u+z), and require
[
0<z<u,qquad D=2^n-3^u>0.
]
For a fixed (1le k<u), compute every cyclic length-(k) exponent factor,
its affine numerator (C_i^{(k)}), the complementary numerator
(C_{i+k}^{(u-k)}), and
[
H_i^{(k)}=gcd(C_i^{(k)},C_{i+k}^{(u-k)}).
]

Primary predicate:
1. the cyclic word is primitive;
2. all (u) cyclic length-(k) factors are distinct;
3. (H_i^{(k)}=1) for every cut (i).

Secondary statistics: maximum number/fraction of cuts with (H_i=1), and
the distribution of nontrivial (H_i).

This relaxation preserves the complete cyclic exponent word, determinant
(D>0), primitive necklace, exact block/complement numerators and the same
fixed-(k) factor-uniqueness predicate. It **does not impose**
(Dmidho), positive integral states, TRA legal-height placement, or a
common integer root. A positive witness therefore refutes only a word-level
complexity-to-common-content implication and identifies integrality/root
coherence as an omitted predicate.

## Execution limits

- Environment: local Python 3 standard library only.
- No package installation, external calls, paid services, or central jobs.
- Deterministic exhaustive enumeration where feasible, then deterministic
  pseudo-random sampling with a recorded seed if needed.
- Initial range: (8le ule24), binary gap words only.
- Exhaustive cap: at most (2^{20}) candidate words for any one (u);
  larger cases use at most 200,000 deterministic samples per ((u,k,z)).
- Candidate horizons: (k) near (0.36907u), plus nearby integers where
  phase uniqueness becomes possible.
- Stop immediately on an all-coprime phase-unique witness and record the exact
  word/certificate; otherwise record terminal counters and best gcd-one score.

## Intended evidence

The run is exploratory/countermodel evidence only. Any structural conclusion
must be proved analytically afterward or clearly labeled computational.
Exact checker code and compact witness data will be published under this
matching files directory before the result is used.


## Phase 1 checkpoint and authorized Phase 2 refinement

The initial bounded enumeration produced an all-coprime phase-unique witness in
the declared small range, so the generic exhaustive search is stopped as
preregistered. The next question is whether that phenomenon survives a simple
explicit structural family rather than relying on an arbitrary finite word.

### Phase 2 domain

Restrict to the single four-run cyclic binary gap family
\[
W_{A,k}=1^A0^k1^k0,
\qquad 1\le A\le k-2,
\]
with
\[
u=A+2k+1,\quad z=A+k,\quad n=u+z.
\]
Take
\[
k=\left\lceil(1-\log_3 2)u\right\rceil,\qquad
A=u-2k-1,
\]
whenever \(1\le A\le k-2\) and \(D=2^n-3^u>0\).

A separate analytic argument in the parent contribution will prove that all
cyclic length-\(k\) factors of this family are pairwise distinct; the Phase 2
code is **not** evidence for that claim.

### Phase 2 predicate and limits

For each admissible integer \(20\le u\le1000\), compute all exact
\(C_i^{(k)}\), complementary \(C_{i+k}^{(u-k)}\), and
\(H_i=\gcd(C_i^{(k)},C_{i+k}^{(u-k)})\).

Use the exact rolling identity
\[
2^{e_i}C_{i+1}^{(\ell)}
=
3C_i^{(\ell)}+2^{E_i^{(\ell)}}-3^\ell
\]
to evaluate one structured word per \(u\); there is no random sampling and no
search over the \(2^u\) word space.

Record:
- every \((u,k,A)\) with \(H_i=1\) for all \(i\);
- terminal count of admissible family members checked;
- selected compact certificates, including the largest all-coprime witness in
  the range;
- exact checker source.

Hard cap: \(u\le1000\), at most 981 structured words. No extension beyond this
range without another preregistration update.


## Outcomes

### Phase 1

Stopped at the first preregistered exhaustive witness:

- \(u=8,z=5,n=13,k=5\);
- gap word \`10001111\`;
- \(D=1631>0\);
- all length-\(5\) cyclic factors distinct;
- all eight complementary gcds \(H_i=1\).

### Phase 2

Structured words checked: **968** admissible positive-\(D\) members in the
declared \(20\le u\le1000\) range.

All-coprime members: **82**.

Largest certificate:
\[
(u,k,A,z,n)=(998,369,259,628,1626),
\]
with \(H_i=1\) for all 998 cuts.

Published evidence:

- checker:
  [code/control_search.py](code/control_search.py),
  SHA-256
  \`60d3776637e4bd5b9da48ec8ff6badd63560efc40086d1a7573a324c3663f50d\`;
- compact terminal certificate:
  [outcomes/control_search-summary.md](outcomes/control_search-summary.md).

No central run, dependency installation, external call, paid service, or
background process was used. The bounded run is complete.


## Phase 3 preregistration — exact missing integer predicate on largest certificate

Object: the already-certified Phase 2 word
\[
(u,k,A)=(998,369,259),\quad
W=1^{259}0^{369}1^{369}0,
\quad z=628,\ n=1626.
\]

One exact standard-library calculation will compute the full rooted affine
numerator \(\rho_0\), determinant \(D=2^{1626}-3^{998}\), and
\[
g=\gcd(D,\rho_0),\qquad \delta=D/g.
\]

Predicate: test \(D\mid\rho_0\), equivalently \(\delta=1\), using CC-R5.
No search and no additional word is permitted in Phase 3. Publish the exact
checker and compact result. This check identifies whether the largest word-level
control also satisfies the target's scalar integer-admissibility condition.


## Phase 3 outcome

Published:
- [code/integrality_check.py](code/integrality_check.py);
- [outcomes/integrality-check.md](outcomes/integrality-check.md).

For the unique preregistered Phase 3 object
\((u,k,A,z,n)=(998,369,259,628,1626)\),
the exact check gives
\[
\gcd(D,\rho_0)=1,\qquad D\nmid\rho_0.
\]
Thus its reduced rational-cycle denominator is the full \(D\); the control
fails integer admissibility at the scalar CC-R5 gate.

The bounded computation program is now complete.


## Phase 4 preregistration — move Phase 2 controls to the exact SCL horizon

Input set: only the 82 Phase 2 all-coprime certificates already published.
No new word search.

For each certificate, keep its same cyclic word
\(W_{A,k_b}=1^A0^{k_b}1^{k_b}0\), row \((u,z,n,D)\), and define the
PUMA/IBEX accepted singleton threshold
\[
K_0=
\left\lfloor
c_*u+13.3\log_3 n+\log_3(1000/3)
\right\rfloor+1,
\qquad c_*=1-\log_3 2.
\]
When \(K_0<u\), compute all
\[
H_i^{(K_0)}
=
\gcd(C_i^{(K_0)},C_{i+K_0}^{(u-K_0)}).
\]

Because Phase 2 analytically supplies distinct factors already at
\(k_b\le K_0\), factor uniqueness at \(K_0\) is inherited and is not a
computational predicate.

Record every Phase 2 word that remains all-coprime at the exact SCL horizon,
plus the largest surviving certificate. Hard limit: the existing 82 words
only. Publish exact code/outcome before use.


## Phase 4 outcome

Published:
- [code/scl_horizon_check.py](code/scl_horizon_check.py), SHA-256
  \`14b4fafa5eaba9d9a4a0b75356efc15a238075801b64cbe13f0ad92cf1f96d40\`;
- [outcomes/scl-horizon-check.md](outcomes/scl-horizon-check.md).

Of 82 Phase 2 all-coprime structured words, 67 have a proper exact SCL
horizon \(K_0<u\), and exactly four remain all-coprime there:
\[
(183,68,46,142),\ (377,140,96,223),\
(417,154,108,239),\ (890,329,231,422),
\]
listed as \((u,k_b,A,K_0)\).

## Phase 5 preregistration — scalar integer gate for the strongest SCL survivor

Object: only the largest exact-SCL survivor
\[
(u,k_b,A,K_0)=(890,329,231,422).
\]
Its gap word is \(1^{231}0^{329}1^{329}0\).

Compute exactly its \(z,n,D,\rho_0,\gcd(D,\rho_0)\) and reduced rational-cycle
denominator. No search and no second object. Publish the checker and result.


## Phase 5 outcome

Published:
- [code/scl_survivor_integrality.py](code/scl_survivor_integrality.py);
- [outcomes/scl-survivor-integrality.md](outcomes/scl-survivor-integrality.md).

For the unique object \((u,k_b,A,K_0)=(890,329,231,422)\):
\[
z=560,\quad n=1450,\quad
\gcd(D,\rho_0)=1,\quad D\nmid\rho_0.
\]
Its reduced rational-cycle denominator is the full \(D\).

All authorized bounded computation in IBEX11/06 is complete.
