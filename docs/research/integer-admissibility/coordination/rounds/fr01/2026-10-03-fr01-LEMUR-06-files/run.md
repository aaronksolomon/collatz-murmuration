# LEMUR/06 bounded run register

## R1 — exact calibration of the L10 finite offset sieve

Status before execution: preregistered; execution now completed as recorded below.

Mathematical input:
- \(u=137528045312\);
- \(z=80448749305\);
- \(u_-=65470613321\), with \(zu_-\equiv1\pmod u\);
- candidate coefficients \(j\in\{-64,\ldots,-1,1,\ldots,64\}\).

Predicate:
\[
d_j\equiv j u_-\pmod u,\qquad
\operatorname{cycdist}(d_j)=\min(d_j,u-d_j)
\]
for the representative \(0<d_j<u\).

Requested outputs:
1. verify the inverse congruence exactly;
2. enumerate exactly 128 candidate offsets;
3. report the minimum nonzero cyclic distance and its coefficient(s) \(j\);
4. report at most the ten smallest distinct cyclic distances with their \(j\).

Execution ceiling:
- one CPU process;
- exactly 128 candidate coefficients;
- integers below 48 bits;
- no recursion, no external files or dependencies;
- memory below 1 MB for result data;
- intended runtime below one second;
- no domain extension or repeated randomized trials.

Environment/command:
Python standard-library integer arithmetic only, equivalent to a single loop
over the declared 128 coefficients.

Intended evidence:
calibration of the already proved symbolic finite offset set (L10.3). The run
does not prove target existence, corridor compatibility or exclusion.


### R1 outcome

Status: completed exactly within preregistered limits.

Checks:
- inverse congruence: passed;
- candidate coefficients visited: 128 exactly;
- no domain extension, randomness or dependency use.

Result:
- minimum cyclic distance: \(397573379\);
- minimizing coefficients: \(j=\pm21\).

Ten smallest distinct cyclic distances:

| Rank | Distance | Coefficients |
|---|---:|---|
| 1 | 397573379 | ±21 |
| 2 | 795146758 | ±42 |
| 3 | 1192720137 | ±63 |
| 4 | 5394098533 | ±61 |
| 5 | 5791671912 | ±40 |
| 6 | 6189245291 | ±19 |
| 7 | 6586818670 | ±2 |
| 8 | 6984392049 | ±23 |
| 9 | 7381965428 | ±44 |
| 10 | 11980917203 | ±59 |

The checker and compact output are stored in the matching code/outcomes
directories. This run calibrates L10 only; it does not assert existence of a
K9 branch.


## R2 — six-case same-root corridor intersection

Status before execution: preregistered, not yet run.

Purpose:
test the six L15 phase/height configurations against the strict same-root
corridors and the exact K9 spacing \(M=2\cdot3^{60}\). This is not a state
enumeration and does not vary the six analytically derived cases.

Fixed row:
\[
(n,u,z)=(217976794617,137528045312,80448749305).
\]
For a phase \(t\) with height \(L\), use
\[
\log_2 A_t
=
L+\frac{[tn]_u}{u}-\frac{t\varepsilon}{u},
\qquad
\varepsilon=n-u\log_2 3.
\]
A state in that phase satisfies
\[
A_tx<X_t<2^\varepsilon A_tx.
\]

For each L15 case, numerical order is
\[
X_c=R,\quad X_b=R+M,\quad X_a=R+2M.
\]
For each adjacent pair of numerical states, derive the open root interval
necessary for two numbers separated by \(M\) to lie in their two strict
corridors. Intersect the two pair intervals and the frozen root window
\[
2^{71}\le x<2^{75}.
\]

Implementation:
Python standard library \`decimal\` only, at least 80 decimal digits.
Compute \(\ln 2,\ln3\) with Decimal methods, then \(\varepsilon\),
the six symbolic-log corridor scales, and outwardly report margins far from
the interval endpoints. The calculation must also directly verify the six
phase residues \([tn]_u\), heights and numerical ordering before using them.

Domain/limits:
- exactly 6 configurations;
- 2 adjacent-pair inequalities per configuration;
- no state/root enumeration;
- no adaptive extension;
- one CPU process, standard library only;
- fewer than 100 scalar high-precision operations;
- negligible memory and no external dependencies/network.

Outcome classification for each case:
- empty before root window;
- empty after root-window intersection; or
- surviving open interval, reported by \(\log_2 x\) endpoints and a
  conservative positive width.

This run is evidence only for the finite corridor-intersection test. It does
not certify incoming-word equality, product, or existence of an R1/M witness.
