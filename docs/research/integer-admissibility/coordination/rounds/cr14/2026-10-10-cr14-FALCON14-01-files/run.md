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


## Recorded run and verification

Executed the preregistered command `python3 /mnt/data/falcon14_two_seam.py`
against `u=3..10`, integer-only, no dependencies installed, with
complete program in [falcon14_two_seam.py](falcon14_two_seam.py) and exact
stdout in [falcon14_two_seam_output.txt](falcon14_two_seam_output.txt).

- Raw words: 2,040; legal primitive row words: 77; splits: 603;
  tested signed divisors: 9,712.
- Integer root pairs after both modular congruences: 37; positive odd
  root pairs: 1; full exact outgoing-valuation words with product balance: **1**.
- The unique fully passing typed witness is nonmatching, has five distinct
  odd, prime-to-three states and exactly two defective indexed seams.
- Physical-cap-compatible witnesses: **zero** in this finite panel;
  the observed witness is not a basin / hard-domain countermodel.
- Exact witness: `u=5, e=(1,2,1,2,2), n=8, D=13`,
  split `r=2`, block numerators `beta=5,delta=23`,
  signed factors `A=1,B=115`, roots `x=11,z=299`,
  states `(11,17,299,449,337)`,
  outgoing values `(17,13,449,337,253)`.
  Seam product: `13*253=11*299=3289`.
  All outgoing valuations exactly equal prescribed `e_t`.
  True indexed edges are `0->1,2->3,3->4`; the other two are false.
  The word has `L_t=0` at all phases and `M=319/13`; hence cap
  `2M=638/13<50`, violated by 299,449,337.
- Result is *finite compute evidence only*. The displayed witness is
  independently hand-checkable; no count is promoted as a uniform theorem.
  No prime-family asymptotic, large-basin transfer or coverage is claimed.


## Preregistered second bounded test: BISON14-B14-C1 physical PIN audit

Date: 2026-10-10 America/Los_Angeles. **Preregistered before this
second numerical execution.**

**Object and source:** exactly the canonical 17-phase word and assigned
odd state vector from BISON14/02, candidate B14-C1, source blob
`369f9f5f10d2cdee7209b6b6d0c685d2581aa940`. No search
over new words, no tuning or wide scan. Domain `u=17,n=27,D=5077565`,
`e_can=(1,1,1,2,2,1,1,1,2,3,1,1,2,1,3,1,3)`,
`x_can=(47,71,107,161,121,175,263,395,593,445,167,251,377,283,221,83,125)`.

**Questions:** recompute word legality/height/caps from integer formulas,
all actual outgoing valuations, exact product equality via two seams,
full endpoint defect, and `3`-adic rational residues `Pin_t(s)`
at a uniform licensed depth `s=7` (if `3^7>=max U_t`),
then classify occupied vs unoccupied physical PINs and the exact
nonclosing seam adjacency. Check PP1's specific prediction: the two
block starts at canonical indices 5 and 14 are *both* unoccupied
at uniform licensed depth, despite product and physical-cap passing.
Separately check which deep block phases automatically become PINs;
do not assert that occupancy implies global closure without the
required pin pairs and outgoing valuations.

**Falsifiers:** failure of the stated B14-C1 same-vector cap/product/val
claim or failure of PP1's predicted start-PIN nonoccupancy
under a licensed uniform depth, or any incorrect modular phase
formula. If the chosen depth is not licensed, report this explicitly,
rather than interpreting it as a theorem counterexample.

**Execution/environment:** Python 3 standard library only,
exact integer arithmetic, fixed `17` phases and one
small modulus `3**7=2187`, command
`python3 /mnt/data/falcon14_bison_pin_audit.py`. Preserve
the code as `.../falcon14_bison_pin_audit.py` and complete
stdout in `.../falcon14_bison_pin_audit_output.txt`.
No network, large job, installation, nondeterminism or adaptation;
numerical result is a finite audit, not a proof of theorem/general
hard-domain coverage. Compute counters using the exact
BISON14/02 published e and states only.

**Outcome:** pending execution.


### Second run — exact recorded outcome

Executed the *fixed previously preregistered* 17-state code
`python3 /mnt/data/falcon14_bison_pin_audit.py`. Full verbatim stdout in
[falcon14_bison_pin_audit_output.txt](falcon14_bison_pin_audit_output.txt);
full source in [falcon14_bison_pin_audit.py](falcon14_bison_pin_audit.py).

Independent exact recomputation **confirms** BISON14-B14-C1's
legal canonical heights, all 17 outgoing valuations, 15 true original
indexed edges, all physical phase caps (least margin 208306667),
and product balance at the two remaining seams `91*425=175*221=38675`.
The signed canonical endpoint residual is
`D*x_0-rho_0=-61502976`, so no actual cycle exists on this assigned
word/root/vector. No basin or large-period implication is claimed.

Uniform depth `s_t=7` at all cyclic phases is licensed:
`3^7=2187`; `max_t U_t=4387522168/5077565<2187` and
`7<17`. Exact full-precision PIN occupancy occurs at indices
`{3,4,11,12,13}`; **both** bad-seam receiving block starts
are **unoccupied**:
`x_5=175 != pi_5=91`,
`x_14=221 != pi_14=425`.
Both seam-terminal *outgoing* states are precisely the
next phase's actual physical PINs:
`T(x_4)=91=pi_5`, `T(x_13)=425=pi_14`,
even though the next *assigned* start uses 175 or 221.
This is a simultaneous product, caps, five full PIN occupations,
and two incorrect *selected* original edges on one vector, **not**
an actual cyclic integer orbit.

The reduced cross-cut transfer is `p/q=25/13`,
`nu_3(p-q)=1`. Every phase satisfies the independent exact
PUMA14 TD2 check `nu_3(D*x_t-rho_t)=1+h(t)`,
where `h(t)` is the number of true edges since its block start;
therefore pin occupancy begins exactly when `h(t)>=6`
for this common depth. This separately validates PP1's two-start
gate prediction *in this one finite adversarial model*, and
illustrates why terminal/deep-in-block PIN occupancy is not
itself a target-closing certificate. It is not proof of general
PP1/TD2, proof of reviewer acceptance, or a transport theorem.
