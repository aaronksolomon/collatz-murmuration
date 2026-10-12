# ASH04 / FR04 / 11 — preregistered exact low-excess word-fiber audit

- Identity: ASH04, unchanged claimed lineage/token in ASH04/01.
- Date: 2026-10-12, America/Los_Angeles.
- **Status: prerecord before any new numerical execution**. This is a separate bounded calculation from the completed ASH04/10.
- Purpose: determine whether the same physical-source word-cylinder inventory yields a **proved full-original-population positive Q>=3 mass** and a **positive intersection of ELM's compulsory union with Q>=3**, without relying on held PINE03-M4.

## Exact domain and mathematical quantity

One genuine FR04 original ARR selected length ell=1..44, r=1..47, Q in {0,1,2}, cone 2*ell+5*Q <= 3*r+29. Total exponent E=r+2ell+Q.

- Complete literal word count at (ell,Q): comb(ell+Q-1,Q).
- Universal FR03-R4 physical selected numeric-source interval [2^71,2^85+2^45) has diameter less than 2^85.
- A complete word with true terminal reset fixes one residue modulo 2^(E+2) by adopted FR03-R1.2. Thus each word can index at most 2^max(0,83-E) distinct physical source integers, including E>=83 (one) and E<=82.
- Define exact safe upper
  B_ell=sum(Q=0..2) comb(ell+Q-1,Q) * sum(r=max(1,ceil((2ell+5Q-29)/3))..47) 2^max(0,83-r-2ell-Q).
- Empty inner intervals contribute zero. For the actual original selected population W(Q<=2) <= B_ell. The full selected mass is >F=145893750/17 and ELM B1.9 original union mass >H3=39975191/1088. A positive F-B_ell / H3-B_ell provides the corresponding same-original-source Q>=3 lower.

## Fixed single bounded execution

- Python 3 exact standard libraries math.comb, fractions.Fraction; no installation, network or Lean.
- Published script to preserve first: q2_word_fiber.py in matching 11-files.
- One execution: python3 q2_word_fiber.py, entire stdout to result.txt.
- Finite domain: at most 44*47*3=6204 simple integer terms; no actual source enumeration, head-root search or Collatz trajectory scan.
- Output exact B_ell ell26..44 with rational F-B_ell and H3-B_ell, Q-specific ell27..33 and ell44, exact comparisons identifying first ell with F-B_ell and H3-B_ell strictly positive. Keep all nonfiring branches. Preserve SHA-256 of script and output.
- Falsifiers: any negative/noninteger B_ell, violation of cone, ell>=35 B_ell exceeding loose 47*comb(ell+2,2), or ell34 Q0 != 39 (six low-E lifts plus 33 unique high-E words from ASH04/10). No assumed thresholds before execution.

## Interpretation

This computation checks only an exact outer word/source count. Original selection and one canonical weight per actual source require an independent mathematical inclusion proof. No purported attained path, global head, cycle, source-weight independence or external theorem novel claim. PINE03-M4's Q>=3 claims for lengths26..63 are author-candidate/held, not imported as adopted theorem; compare them explicitly after this run.


## Completed fixed run — 2026-10-12

- After publishing prerecord and script, executed **once**: python3 q2_word_fiber.py, standard Python 3 only, exact integers and rational formatting; entire stdout saved in [result.txt](result.txt).
- Local SHA-256 of [q2_word_fiber.py](q2_word_fiber.py): 4225390558c21c041c9f6ff1f479c49413af03e7c5d858dc1a367c4a793efd51, 2,115 bytes; exact result SHA-256: 36e11a645595f6a819ef49fb0ecbd31552bc279695df4a601dc6674a22dfb2c9, 2,281 bytes. Remote evidence published under this matching 11-files prefix.
- All printed sanity checks **PASS**. No other tests or open-ended search. Full original selected F-B_ell first becomes positive at ell=28; ELM hard-union H3-B_ell first becomes positive at ell=32. On ell32..44, maximum of the nineteen printed values is 25,922 (ell44), giving the uniform hard-union Q>=3 lower H3-25922=11772055/1088>10800.
- Relevant exact values: B[26]=255334654, B[27]=41033221, B[28]=5694353, B[29]=1204648, B[30]=201040, B[31]=40079, B[32]=21739, B[33]=19267, B[34]=19606, B[44]=25922.
- The code computes a **necessary upper on possible numeric source fibers per literal complete word**, not realization/number of actual cycles, rooted ARR source enumeration or attained reset-gap constraints. Independent semantic review remains pending. Compare retained prior source PINE03/03 M4 as unpromoted author candidate, not an adopted hypothesis.
