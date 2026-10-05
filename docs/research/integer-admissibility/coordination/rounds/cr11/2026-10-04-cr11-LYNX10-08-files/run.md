# LYNX10 CNG-W1 preregistration

Date: 2026-10-04, America/Los_Angeles. Owner LYNX10.
Authority: explicit CR11 maintainer resume; direction r2.
Status: **registered, not executed**.

## Question

In a deliberately word-level relaxation, do positive-row primitive binary gap
words already exhibit the strongest CNG escape at a linear factor horizon:
all cyclic length-k gap factors distinct while every complementary numerator
gcd H_t = gcd(C_t^(k), C_(t+k)^(u-k)) equals one?

A hit is a method-boundary witness only. It is NOT an integer cycle, a legal
maximum-walk profile, a target-scale row, or evidence against CNG on its actual
target domain.

## Frozen domain

- u = 10,...,18.
- gap alphabet {0,1}; exactly z ones, where z ranges over integers satisfying
  D=2^(u+z)-3^u > 0 and z<u.
- Enumerate combinations lexicographically, with hard total candidate-word cap
  300,000 before primitive/uniqueness filtering.
- k = ceil(c*u), c = log(3/2)/log(3).
- Require the cyclic gap word primitive.
- Require all u cyclic length-k gap factors distinct.
- For each retained word compute exact positive block numerators from odd-step
  exponents e_t=g_t+1 and every H_t exactly with Python integers.
- Record the first all-H=1 witness at each (u,z), plus aggregate counts:
  tested words, primitive, unique-factor, all-H1, and histogram of number of
  nontrivial H_t.

## Resource limits

- One Python process; standard library only.
- <= 300,000 candidate words.
- <= 18*18 block-numerator evaluations per retained word.
- Wall-time target < 30 seconds; hard process timeout 45 seconds.
- No network, dependency installation, random sampling, central job or external
  service.
- Output <= 200 KiB JSON.

## Competing outcomes

1. **Safe word exists:** closure-unique linear factor structure alone does not
   force nontrivial complementary numerator gcd even in this stricter finite
   binary-gap relaxation.
2. **No safe word in panel:** finite diagnostic only; does not establish an
   asymptotic or target theorem. Inspect H-patterns before any larger run.

No second run or expanded panel is authorized by this registration.


## Completed receipt

Executed exactly once under the registered domain. No second run.

- Candidate words visited: **136,658** (below 300,000 cap).
- Primitive words: tested as registered.
- Words with all cyclic length-`k` factors distinct: **59,843**.
- Words also satisfying `H_t=1` at every cut: **25,476**.
- Row choices `(u,z)` with at least one all-`H=1` witness: **22**.
- Wall time: **6.12 s**; max RSS **93,220 KiB**.
- Executed-source SHA-256:
  `aa653a6ec4d8c05c47d95974c87842f9aef99c9ba2cf28138114486eaec0839b`.
- Raw JSON SHA-256:
  `62e55b2b7b2ed757a5f35e00f174613916f9a716fb3115d8121308b667efd536`.
- Compact evidence summary:
  [cng-word-panel-summary.json](evidence/cng-word-panel-summary.json).

First example:
[
(u,z,k)=(10,6,4),qquad g=1111011000,
]
with all ten complementary numerator gcds equal to one.

At the largest checked size, examples persist; e.g.
[
(u,z,k)=(18,11,7),qquad g=111111101111000000,
]
and the exact panel contains **8,586** all-`H=1` words among **18,234**
phase-unique words for that row choice.

**Interpretation:** closure-horizon factor uniqueness, primitivity, positive
determinant sign and binary-gap density alone do not force nontrivial CNG
content in this finite word-level relaxation. The first omitted target predicate
is integer-root/cycle admissibility (and the full target legal/root structure).
This is a method-boundary diagnostic, not an asymptotic theorem or cycle
counterexample.
