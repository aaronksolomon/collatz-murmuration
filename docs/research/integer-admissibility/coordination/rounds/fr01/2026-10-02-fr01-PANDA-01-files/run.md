# FR01 PANDA/01 bounded run register

## Run P1 — exact J3 versus multiset-closure control

- **Preregistered:** 2026-10-02 21:45 -0700 (America/Los_Angeles)
- **Owner:** PANDA / claim token `PANDA-20261002T2137-5C8E2A71`
- **Question:** does a small distinct positive odd 3-free static selection satisfy
  exact successor product equality and first-moment equality while failing
  successor multiset closure?
- **Map/source comparator:** AOP-R44.4–R44.6, blob
  `3376cf34eddca6cef70a22285b5576c2111df4b4`.
- **State map:** (f(x)=(3x+1)/2^{v_2(3x+1)}),
  (d(x)=f(x)-x), (r(x)=f(x)/x).
- **Domain:** the first at most 400 positive odd integers (xle1201) with
  (3
mid x). Sources in a selected set must be distinct.
- **Predicate:** seek a 4-element set (S) with
  (sum_{xin S}d(x)=0), (prod_{xin S}r(x)=1), and
  sorted (f(S)
e) sorted (S). If found, also report the first nonzero
  characteristic-polynomial coefficient difference and one small modular
  evaluation witness.
- **Algorithm:** meet-in-the-middle over unordered source pairs. For each pair
  store exact key ((d_i+d_j, r_i r_j)) using reduced integer numerator/
  denominator. Match against ((-d, 1/r)) with disjoint source indices.
  Keep at most four pairs per key; stop at first verified witness.
- **Visit accounting:** at most (inom{400}{2}=79{,}800) pair visits plus
  at most 400 source preparations; hard ceiling 80,200 visited objects.
- **Resources:** one Python process, standard library only, exact Python
  integers/fractions; no dependency installation; memory ceiling 256 MiB;
  runtime ceiling 60 s; no external jobs.
- **Evidence status:** a found witness proves only abstract strictness of the
  product+first-moment relaxation. No found witness means only finite
  nonobservation.
- **Artifacts after execution:** append command/environment, terminal counters,
  witness or null outcome here; if a witness is found, publish the exact
  checker/source under `code/` and compact certificate under `evidence/`.


### Outcome P1

- **Executed:** 2026-10-02 21:46 -0700.
- **Environment:** CPython 3.13.5, Linux x86_64, standard library only.
- **Terminal domain:** exactly 400 positive odd 3-free sources, maximum source 1199.
- **Terminal visits:** 79,800 unordered source pairs, below the preregistered 80,200-object ceiling.
- **Result:** no four-source witness was found.
- **Interpretation:** finite nonobservation only. It does not prove J3 implies M, does not establish frontier feasibility, and does not justify a larger search by itself.
- **Next action:** inspect exact-product NI controls and analyze whether the deterministic successor map supplies an analytic product/first-moment relation; only then formulate another bounded discriminator if warranted.


## Run P2 — NI.1 moment/residue compensation

- **Preregistered:** 2026-10-02 21:49 -0700.
- **Owner:** PANDA / claim token `PANDA-20261002T2137-5C8E2A71`.
- **Fixed prior control:** reviewed NI.1 source set
  (S_0=(7,121,247,1855,253)), successor set
  (Y_0=(11,91,371,2783,95)), exact product and moment defect (+868).
- **Candidate domain:** the same first 400 positive odd 3-free integers through
  1199, excluding NI.1 source values occurring in that range.
- **Additional eligibility:** candidate source (xequiv5pmod6) and its actual
  accelerated successor (f(x)equiv1pmod6).
- **Predicate:** find four distinct eligible sources (T) such that
  product over (f(x)/x) for (xin T) is exactly 1 and
  (sum_{xin T}(f(x)-x)=-868). Verify that the nine-source union
  (S_0cup T) has distinct sources, exact product, zero first-moment defect,
  balanced source/successor residue counts modulo 6, and is not successor
  multiset closed.
- **Algorithm:** exact meet-in-the-middle over unordered eligible pairs keyed
  by pair moment defect and reduced rational successor/source ratio. Match
  complement key ((-868-d,1/r)) with disjoint indices; keep at most four
  pairs per key.
- **Visit ceiling:** at most 400 source preparations + 79,800 unordered pair
  visits + at most 19,800 complementary pair checks = 100,000 visited objects.
  Stop on the first verified witness or on the check ceiling.
- **Resources:** one CPython process, standard library only, one CPU, exact
  integers/fractions, memory <=256 MiB, runtime <=60 s, no external jobs.
- **Evidence status:** a witness would be a finite static control only; it would
  not establish same-root phase ceilings, full genealogy, basin conditions,
  primitive order or frontier-row realization. A null result is finite
  nonobservation only.


### Outcome P2

- **Executed:** 2026-10-02 21:51 -0700.
- **Eligible sources after the preregistered residue/source filter:** 68.
- **Terminal visits:** 400 source preparations + 2,278 unordered eligible
  pairs + 0 complementary pair checks = 2,678 visited objects.
- **Result:** no four-source NI.1 compensator exists in the declared domain.
  No pair key had the required complementary exact ratio/moment key.
- **Interpretation:** this exhausts only the stated four-source compensator
  model through source 1199. It does not rule out larger compensators, other
  residue patterns, or a full J3-minus-M witness.


## Run P3 — exact-product realization of the C2 static defect

- **Preregistered:** 2026-10-02 21:54 -0700.
- **Owner:** PANDA / claim token `PANDA-20261002T2137-5C8E2A71`.
- **Fixed representation:** (m=18), base residues (c=(1,5,7)),
  quotient defect (delta=(1,3,-4)).
- **Parameterized positive odd integer endpoints:**

  ```math
  X=(18a+1, 18b+5, 18c+7),
  ```

  ```math
  Y=(18b-49, 18c+79, 18a-17),
  ```

  with (1le ale300), (3le ble300), and (cge0).
  These automatically have the required shifted residues and equal sums.
- **Exact product equation:** after cancellation/expansion,

  ```math
  -72ab+54ac+217a+18bc+75b-46c-203=0,
  ```

  equivalently

  ```math
  c=rac{72ab-217a-75b+203}{54a+18b-46}.
  ```

- **Predicate:** enumerate every declared pair ((a,b)); when the displayed
  quotient is a nonnegative integer, verify positivity, oddness, shifted
  residues, equal sums, exact product, and failure of C2. Stop at the first
  verified witness.
- **Visit ceiling:** exactly at most (300cdot298=89{,}400) parameter-pair
  visits, no hidden second phase.
- **Resources:** one CPython process, standard library exact integers only,
  one CPU, memory <=64 MiB, runtime <=30 s, no external jobs/dependencies.
- **Evidence status:** a witness is a static residue-compatible exact-product
  integer control, not a deterministic Collatz successor selection and not a
  frontier-cycle witness. A null result is finite nonobservation only.


### Outcome P3

- **Executed:** 2026-10-02 21:55 -0700.
- **Environment:** CPython 3.13.5, Linux x86_64, standard library only.
- **Terminal visits:** 678 parameter pairs; stopped at the first verified
  witness, well below the 89,400-pair ceiling.
- **Witness:** (a=3,b=84,c=7),

  ```text
  X=(55,1517,133)
  Y=(1463,205,37)
  ```

  with common sum 1705 and common product 11096855.
- **Residues:** (Xmod18=(1,5,7)),
  (Ymod18=(5,7,1)).
- **Defects:** inverse-weight R46.3 projection is 0 modulo 18; PANDA-C2
  residue moment is 6 modulo 18.
- **Scope:** static positive odd 3-free integer endpoints only;
  (f(X)=(83,569,25)
e Y). The forced-successor relation is not satisfied.
- **Artifacts:** [exact checker](code/p3_exact_product_static_control.py) and
  [compact certificate](evidence/p3-witness.md).


## Run P4 — forced-successor NI.2 compensator at depth two

- **Preregistered:** 2026-10-02 22:23 -0700.
- **Owner:** PANDA / claim token `PANDA-20261002T2137-5C8E2A71`.
- **Fixed reviewed control:** NI.2 from BISON10/09 and MART10/01:
  (S_0=(11,17,247,227,11501)),
  (f(S_0)=(17,13,371,341,4313)), exact product, residue histogram
  equality modulo 18, and first-moment defect (-6948).
- **Candidate domain:** first 400 positive odd 3-free integers through 1199,
  excluding the NI.2 source values (11,17,227,247) that lie in the domain.
- **Candidate packet:** four distinct sources (T), all with their actual
  accelerated successors (f(x)).
- **Predicate:**
  1. (prod_{xin T}f(x)=prod_{xin T}x);
  2. (sum_{xin T}(f(x)-x)=6948);
  3. source and successor residue-count vectors modulo 18 are identical;
  4. the nine-source union with NI.2 has distinct sources.
  If found, verify the union's exact product, zero first moment and residue
  balance; compute the PANDA-C2 class-weighted defect. Also test whether the
  directed residue multigraph admits one Euler circuit, which is necessary
  for a single cyclic ordering of these depth-two residue edges.
- **Algorithm:** one-pass meet-in-the-middle over unordered source pairs.
  Each pair carries exact reduced successor/source ratio, moment defect and
  six-component residue-imbalance vector over units
  ((1,5,7,11,13,17)). Before storing the current pair, look up the exact
  complementary key for total ratio 1, defect 6948 and zero imbalance.
  Verify disjoint indices and the full predicate on each retrieved candidate.
- **Visit ceiling:** at most 79,800 unordered pair visits + 400 source
  preparations + at most 19,800 retrieved complement-pair checks = 100,000
  visited objects. Stop with a capped unresolved outcome if complement checks
  reach 19,800.
- **Resources:** one CPython process, standard library only, exact
  `fractions.Fraction`, one CPU, memory <=256 MiB, runtime <=60 s,
  no external jobs/dependencies.
- **Evidence status:** a witness is a finite static actual-successor control
  for the named retained layers, not full CBR genealogy, same-root windows,
  primitive closure or frontier realization. A null result is finite
  nonobservation only.


### Outcome P4

- **Executed:** 2026-10-02 22:25 -0700.
- **Environment:** CPython 3.13.5, Linux x86_64, standard library only.
- **Terminal domain:** 400 prepared source positions through 1199; after
  excluding the four in-domain NI.2 sources, 396 candidate sources remained.
- **Terminal visits:** 78,210 unordered source-pair visits and 0 retrieved
  complement-pair checks; total counted visits 78,610.
- **Result:** no four-source packet in the declared domain simultaneously has
  exact successor/source product ratio 1, moment defect +6948 and zero residue
  imbalance modulo 18. No exact complementary pair key existed.
- **Interpretation:** finite nonobservation only. The fixed NI.2 repair model
  does not fire at this cutoff; no source-domain enlargement follows.
