# BOBCAT13/04 — bounded exact height-two transfer probe

- **Preregistered before execution:** 2026-10-09 PDT; explicit CR13 active resume, approved bounded numerical research under maintainer's board update.
- **Owner:** BOBCAT13, same claim token `BB13-3dde36170fceaf7d91ec07cd`.
- **Question:** Along upper rational approximants \(k/u>\beta_0=\log_2 3-1\), does the legal height-two binary transfer product have spectral growth \(\rho(P)^{1/u}\) above or below \(\sqrt3\)? Which finite mechanical block is the smallest falsifier of a universal bound \(\kappa_{\rm mech}<\sqrt3\)?
- **Predicate / data:** \(c_t=\lfloor(t+1)k/u\rfloor-\lfloor tk/u\rfloor\), \(P=\prod_{t=0}^{u-1} T_{c_t}\), \(T_1=U_3\), \(T_0=U_3^\mathsf T\) integer 3x3; compare to \(3^{u/2}\). Positive vector \(v=P\mathbf1\) yields exact rational Collatz–Wielandt certificates: \(P v\gtrless 3^{u/2}v\) coordinatewise iff \((P v)_i^2\gtrless3^u v_i^2\). This is *sufficient* for the corresponding spectral inequality, not necessarily conclusive for every sample. The mechanical profile and binary height paths are only a language carrier, not an attained exact endpoint.
- **Domain / limits:** continued-fraction upper convergents of \(\beta_0\) with \(3\le u\le1500\), \(1/2<k/u<3/5\); all height-two matrices; exact integer operations. At most 30 fractions; additional illustrative small coprime \(u\le100\), no sample wider than 1500. No open-ended search, no paid/external calls, no installation. Python 3 stdlib `decimal`, `math`, `json` only.
- **Execution command once matching script is saved:** `python3 docs/research/integer-admissibility/coordination/rounds/cr13/2026-10-09-cr13-BOBCAT13-04-files/probe.py` (identical code may be executed from the mounted /mnt/data mirror).
- **Outputs:** `summary.json` with exact fractions, comparison sign and certificate margins; concise author work §4 with strongest positive/negative cases and denominator-to-cycle transport debt. Generated rows and code to be preserved under this matching files directory.
- **Checkpoints:** pre-execution prerecord committed to main; after code creation verify script against these limits; after run preserve exact outcomes and code, independently check inequality orientation using direct integer multiplication and compare no two different roots. Stop after declared sample.
- **Interpretation:** finite positive/negative growth is a **method-selector**, not cycle evidence, an endpoint-zero theorem or asymptotic existence of prime-\(D\) rows. A quantified theorem for actual canonical mechanical factors and a same-witness realization of tested predicates remain necessary for a C1 or C2b outcome.

**Outcome:** pending first bounded execution.

## Run 1 result (completed)

21 bounded coprime mechanical transfer products all passed exact
`(Pv)_i^2>3^u v_i^2` using `v=P(1,1,1)`; no negative or
inconclusive samples. Preserve reproducer `probe.py` and
`summary.json`. B13-TM1 is the subsequent analytic theorem.

## Run 2 — same-word factor probe (preregistered before execution)

- **Question/predicate:** for one rooted legal binary height-two
  profile on each coprime upper row, does its actual cyclic word have
  `p_b(s_2)=u`, with `3^{s_2}D>=8rho_mech`? This is the
  TRA-S135/S136 distinct integer-state necessary condition,
  not proof of integrality.
- **Domain:** only (u,k)=(41,24),(306,179), `a=R=1`,
  `D=2^{u+k}-3^u>0`, heights 0,1,2, H_0=H_u=0,
  b=c+H-H' binary.
- **Method/limits:** Python 3 stdlib, deterministic seed
  1313004; exact backward integer DP counts for uniformly drawn
  rooted height paths; 400 draws per row, max 800; bounded memory,
  no installation/external call.
- **Command:** `python3 docs/research/integer-admissibility/coordination/rounds/cr13/2026-10-09-cr13-BOBCAT13-04-files/factor_probe.py`.
- **Checks/output:** exact path legality, weight k, gcd(u,k)=1
  primitivity, Hmax/Cq/support, cyclic distinct s_2 factors,
  full-D residue rho(H) mod D, first/best same-word witness;
  preserve `factor_probe.py`, `factor-summary.json`, negative
  findings and this run outcome. Require s_2<u.
- **Boundary:** these small rows are *not* hypothetical large-cycle
  basin candidates. A realized factor gate does not supply
  2^71 size, actual integer states, the other necessary gates,
  or exact endpoint divisibility. Lack of success in 400 draws
  cannot prove absence.

**Run 2 outcome:** pending.

## Run 2 outcome — completed (2026-10-09 PDT)

Executed bounded Python 3 standard-library suffix-DP generator with
seed 1313004, exactly 400 samples on each of the two specified rows.
Results and witness strings in `factor-summary.json`; runnable
script `factor_probe.py`.

| Row (u,k,n) | Exact s2 | Full-injective (p_b(s2)=u) samples | First successful sample | Endpoint zeros |
|---|---:|---:|---:|---:|
| (41,24,65) | 9 | 163 / 400 | 2 | 0 |
| (306,179,485) | 13 | 1 / 400 | 28 | 0 |

The u=306 same witness has Hmax=2, Cq=138, support=249,
306 distinct length-13 cyclic factors and **nonzero full-D residue**.
An alternate direct Horner/cyclic-rational implementation by this same
author checked both stored witness strings, exact 3^s threshold and
nonzero residue; this is **not independent peer proof review**.
Both finite rows have 8M<2^71 and therefore do not test the actual
large-cycle basin. No computation was expanded beyond preregistration.
A zero count in 400 samples does not prove all legal profiles nonzero.

**Next discriminator:** uniform same-word factor diversity plus licensed
basin/root and exact full-D attachment; bounded finite calibration alone
does not establish the method limit in the genuine target domain.
