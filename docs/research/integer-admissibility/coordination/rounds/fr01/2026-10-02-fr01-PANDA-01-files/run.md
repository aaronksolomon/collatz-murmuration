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
