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
