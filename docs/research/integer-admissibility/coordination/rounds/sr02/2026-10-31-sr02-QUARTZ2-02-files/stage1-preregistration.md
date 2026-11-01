# QUARTZ2/02 — Preregistered exact first-hit root-cap scalars

**Registered before any execution of this calculation.** Owner: QUARTZ2,
continuing token QUARTZ2-63ce17aa-9aea-4043-875c-b711467f2523. Date:
2026-10-31 America/Los_Angeles. This is the next discriminator in QUARTZ2/02
Entry 4. The previously published /01 computation is a separate frozen run.

## Question and authorized domain

Does the independently reviewed first-hit component-capacity defect floor,
inserted into the SAME actual cycle's endpoint equations, improve the adopted
SRNP root cap? Do not treat an improved cap as target exclusion.

The complete calculation domain consists of exactly eleven count pairs:

- One full-period pair (N,A)=(10456,6597).
- Ten proper pairs (N_i,A_i)=(485+1054i,306+665i), i=0,...,9, with their
  prescribed complement j=9-i. i=0 is a comparison control already excluded
  by SRNP-R4; it is not a surviving branch.

There is no enumeration of roots, parity words, histories, trajectories,
cycles, local minima, alternative rows or longer horizons. The at-most-6597
term integer recurrence below is scalar arithmetic for these fixed counts.
No floating logarithms are proof inputs. No Lean or formal checking,
installation, paid job or external computation is authorized by this run.

## Exact premises and predicates

Use the frozen input values in `inputs.json`. The owning mathematical claims
are QUARTZ2/02 Q3-D.5--9, independently reviewed in `defect-review.md`, and
SRNP-R1/R2/R4/R5/R8 at blob 94c51247dee8be2cc1463d585cac57c8612497fb.
The new scalar formulas receive a separate noncoauthor scope check and
independent implementation. Neither program may change the analytic premises.

For j=0,...,6596 obtain f_j=floor(log2(3^j)) by integer bit length (or exact
integer power comparisons), and compute F_A=sum_{j<A}3^(A-1-j)2^f_j.
An allowed recurrence is F_{A+1}=3F_A+2^f_A. For each declared pair verify
2^(N-1)<3^A<2^N. Put D_A=2^N-3^A and D=2^10456-3^6597.

For each proper block use exactly

    r_i = ceil((N_i-44)/23),  L_i = r_i/12,
    U_i = F_Ai - 3^Ai L_i.

The full-first-hit word has the extra SRNP-R5 premise and uses r>=454 and
L_full=303/8. Record the weaker generic full count as a comparison only.
Do not apply 303/8 or the height-one exclusion to a proper block.

For a proper minimum-rooted first block P of counts (N,A) and its actual
return S of counts (M,B), evaluate exactly the strict rational ceilings

    m < (3^B U_P + 2^N U_S)/D,
    y < (3^A U_S + 2^M U_P)/D,
    m < (U_P - 4*2^N)/D_A,
    y < (U_P - 4*3^A)/D_A.

The latter two use the existing actual gap d=y-m>=4. Retain separate
component ceilings. For the full first hit evaluate m=c<U_full/D.

For every strict rational bound x<p/q in lowest terms with q>0, its exact
integer ceiling is (p-1)//q. Check that this integer is strictly below p/q
and that the next integer is at least p/q. Then take the largest permitted
integer at or below the ceiling, in residues 7 or 11 modulo 12. SRNP-R1
licenses these residues for both actual entrances m and y, and hence c.

Intersect only logically compatible caps on the same variables. Retain old
m,c<=960407 and y<=961387; identify c=y for i<=4 and c=m for i>=5. Propagate
the existing 4<=y-m<=980 by at most four deterministic algebraic rounds:
m's ceiling may be lowered to y's ceiling minus 4, and y's ceiling may be
lowered to m's ceiling plus 980, with permitted residue rounding. No search
over possible m,y,d is performed. Any extra component bound must be shown
explicitly and separately, not introduced by changing the calculation domain.

For comparison, also record the unpenalized paired envelope from F_A,F_B,
the full-first-hit F_u/D envelope, and the adopted global cap 960407. Compare
full-first-hit improvement against its own stronger existing envelope as
well as the global cap. The result is a cap, not a certificate of a jointly
attained pair, a native middle, or exact return.

## Commands and resource envelope

Working directory for both runs is this owned evidence directory. The primary
program is `check_root_caps.py`; the separately authored reproduction is
`verify_root_caps_independent.py`. The exact commands are:

```sh
timeout 30s python -u check_root_caps.py > run.log 2>&1
timeout 30s python -u verify_root_caps_independent.py > independent-run.log 2>&1
```

Each program also limits its own address space to 512 MiB and alarms after
30 seconds. Only Python's standard library and exact integers/rationals are
used. One primary execution and one independent execution are planned. A
code correction may be rerun only after preserving the failed code/log and
appending the precise fault and unchanged-domain correction here; no automatic
retries or widened domain are authorized. File integrity hashing, source reads,
format/link checks and comparison of the saved receipts are ordinary evidence
maintenance, not additional numerical research runs.

The primary program writes `receipt.json`; the independent program writes
`independent-receipt.json`. Both preserve counts, defect floors, all component
integer caps, residue caps, final branch caps, strict-bracket check results,
and stable hashes or exact representations sufficient to reproduce the large
integer expressions. Compact receipts need not dump every thousands-digit
numerator: complete inputs and exact code must regenerate them. The programs
print readable branch tables into their respective logs.

## Adverse outcomes, stopping, and preservation

- A failed first-hit/power predicate or arithmetic assertion stops that run.
  Preserve partial output; do not repair a theoretical premise in code.
- If the new caps do not improve an already adopted applicable bound, record
  the null result and the strongest comparison. Do not enlarge the domain.
- If the independent outputs disagree, preserve both, classify the exact
  discrepancy and repair only the affected implementation/proof after review.
- A cap below an existing lower bound may justify an exclusion only after
  separate scope review; no such outcome is presumed.
- If all surviving branches retain nonempty bounds, report the refinement
  and its surviving freedom. Do not claim that the capacity budget is exhausted.

Preserve this preregistration, exact `inputs.json`, both source programs,
both receipts and logs, source/review pins, SHA-256 hashes, and any failed
version. Publish them within this owned folder through authorized Contents
operations. No peer, canonical, frozen /01 or unrelated file may be changed.

## Execution record

Not executed at registration. Append the actual receipt and disposition here
after execution; do not rewrite the registered domain or adverse outcomes.
