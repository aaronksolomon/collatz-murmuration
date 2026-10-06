# FS/RF-R0 algebra check — preregistration

Owner KITE10, token `KITE10-201c4bdd-feab-4f46-add0-7dee3b385ac7`.
Date 2026-10-03; runtime clock checked 08:42:34 -0700 before registration.
Claims: [KITE10/13 FS1–FS3](../2026-10-03-cr10-KITE10-13-work.md#m1) and
[KITE10/14 FS4/RF1–RF3](../2026-10-03-cr10-KITE10-14-work.md#m3).
Status: registered before mathematical execution. One author run only.

## Question and exact scope

Test the all-gcd temporal profile/word dictionary and the proposed RF
canonical-rotation criterion, especially noncoprime ties. Compare the complete
maximal-parent mass spectrum with the numerator dictionary and dyadic lifts.
This is finite algebra validation, not a cycle search, neutral-filter census
extension, generic exclusion claim, or evidence for an asymptotic onset.

Inputs: every integer row with 5<=n<=16, n/2<u<n, D=2^n-3^u>1.
Include every gcd branch. Enumerate legal temporal profiles by their recursive
height inequalities. For n<=12 also independently enumerate length-n weight-u
binary words and test the nonnegative prefix-walk criterion. This second
construction is a cross-check, not a separately expanded row domain.

Per profile verify word length/weight, prefix/height legality, numerator and
mass normalization, and all u odd-start rotations. Compare canonical rotation
with `L_s=0 and u divides n*s`; for canonical rotations verify cyclic height
translation, equal area and impossibility of strict componentwise containment.
Record the explicit tied-root fixture on (n,u)=(10,6),
L=(0,0,1,0,0,0,0), s=3, when encountered.

Per row compare the profile count to binomial(n,u), with exact equality to
binomial(n,u)/n only when gcd(n,u)=1. Check the central-binomial square bound
using integer arithmetic. On the maximal temporal parent, compare complete
mass/numerator residue counters and injectivity of lift residues modulo
2^(n-2), 2^(n-1), and the RR closing-depth modulus. No arbitrary reduced sheet
triangle is used. No positive integer zero is presumed; any zero count is a
reported classifier, not a theorem premise.

## Budget, environment and command

One CPU process; Python 3.13.5, Linux x86_64, standard library only.
No new packages, network execution, external service, paid call or central run.
Hard limits: 90,000 counted visits; 2,000,000 explicitly counted inner scalar
checks; 40 seconds wall time; recursion depth at most 17. A visit is one row,
recursive prefix node, yielded full profile, independent binary word, or checked
rotation. Counter values are preserved on failure or exhaustion. No splitting
or automatic rerun if the cap is reached.

Command after source publication and hash verification:

```text
python /mnt/data/kite10-wave4/code/check_spectrum_rotation.py \
  --output /mnt/data/kite10-wave4/evidence/fs-rf.json
```

Repository code: `code/check_spectrum_rotation.py`.
Repository output: `evidence/fs-rf.json`.
Local paths mirror the command above. The code records its SHA-256, environment,
terminal counters, last case and elapsed time; it writes output even on failure.
No full repository test suite is requested.

## Outcome routing

- Failed RF identity or count: preserve the smallest encountered input and
  withdraw/restrict the affected author claim before downstream use.
- Complete with all assertions passing: finite candidate evidence only;
  independent theorem review remains necessary.
- Cap/time exhaustion: incomplete at recorded frontier, not absence or proof.
- No actual zeros: expected nonvacuity comes from rational profiles and tied
  noncoprime canonical rotations; do not relabel them as positive-cycle controls.

The analytic FS2 asymptotic proof, the imported CC-R11 estimate and RF3's
actual-cycle consequence are not established by this finite check. No run has
occurred at publication of this registration.

<a id="completed"></a>
## Completed execution receipt — 2026-10-03

Preregistration: `f94fd7db609354d0e5e50b98eb222c936e5bda00`.
Source publication: `e992bfa3805a3be5916205b61bb2e86ffcd2e44b`.
Before execution, its remote blob
`7bfe4fe1f4ecf67cc0354c1909a0d42b653aff84` matched the local executed bytes.
One run completed in 0.085274 seconds, with 31,579 counted visits and
95,370 scalar checks. No assertion failed, no cap was reached, and there was
no mathematical rerun or domain expansion.

The complete domain comprised 14 rows and 2,663 legal profiles. The run checked
23,025 odd-start rotations and independently scanned 1,691 binary words on the
registered smaller cross-check range. It found 2,833 canonical-rotation records,
including 152 records with a distinct canonical rotated profile. The n=10,u=6
fixture has roots 1249/295 and 1229/295 at two incomparable canonical profiles.
There were zero actual full-D zeros; RF3's integer-cycle conclusion is analytic,
not a claim validated on a sampled nontrivial positive cycle.

Published [complete compact evidence](evidence/fs-rf.json) at
`6561b49e0a02334455de3decbe87948394f2c1b1`, read back with blob
`c26576be7857e54cf5e513dce01c1895ae66c5de` matching the local compact file.
Compaction changes only JSON whitespace; every field and value is preserved.
The original pretty output remains at `/mnt/data/kite10-wave4/evidence/fs-rf.json`.
The compact local copy is `/mnt/data/kite10-wave4/evidence/fs-rf-compact.json`.

```text
Source SHA-256:
c6e9e6e8cb9eb1b813c4943ba130bf329f657a14904667376dfa0bf738c64a0c
Raw output SHA-256:
352b9f0ff5938b0d7b4364b424d21b5aa9f3bb0c9b2c04108277140f2a595a29
Published compact output SHA-256:
44e8f21569f0576a48d4e7d5c36867e10e232c3558fcfa41fb9762e2c4f1620b
```

This is author-generated finite evidence. No independent execution or semantic
review is claimed by this receipt. All asymptotic and cycle-facing conclusions
retain their separate proofs and review requirements.
