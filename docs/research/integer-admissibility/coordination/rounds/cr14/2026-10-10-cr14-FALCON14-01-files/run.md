# FALCON14 / CR14 / 01 — bounded two-seam factor audit

Status: **preregistered before numerical research execution**, 2026-10-10 America/Los_Angeles.

## Goal, exact domain and predicate

Test the candidate exact two-block product factorization for canonical legal
binary words of short sizes `3 <= u <= 10`, `e_t in {1,2}`,
`u<n<2u`, `D=2^n-3^u>0`, and
`L_t=floor(t n/u)-E_t>=0` for every index. The word must be
primitive, to avoid obvious periodic duplication. Partition after any internal
index `1 <= r < u`; the only allowed mismatches are the two designated
seam edges. Enumerate all signed factors of the odd product of block numerators
and recover integer block roots by the conjectured formulas. Validate every
block-step valuation, odd positivity and product equality by direct exact
integer computation. Observe both inclusive relaxations and stricter
pairwise-distinct, prime-to-three, phase-cap conditions; track each separately.
Hard large-`u`, `X>2^71`, nearcritical and prime-`D` transfer are
**not** claimed.

Falsifiers: any factor solution missing the asserted parity/congruence formula;
any directly balanced two-seam skeleton not obtained from its factor pair;
or any assumption of endpoint attainment without indexed matching.
Expected branch outcomes: nonempty relaxed nonmatching examples, or an empty
small tested stratum without projecting to larger rows. Asymptotic coverage
is not inferred from a finite panel.

## Allowed environment and execution bounds

Python 3 stdlib only, deterministic exhaustive bounded integer enumeration:
`python3 /mnt/data/falcon14_two_seam.py` from the container workspace.
No installations, network, jobs or external paid calls. Fixed max `u=10`,
at most `2^10` binary candidate words per length, at most nine block
splits per word, signed divisors of the exact integer block-numerator product
per split; no randomized or repeated adaptive expanding search. Save
complete code to the owned `...-files/falcon14_two_seam.py`, and record
counters, exact witness and stronger gate failures here before publishing
a theorem claim. Operations/source inspection and math proof are separate.

## Outcome

Pending execution; append results without replacing this prerecord.
