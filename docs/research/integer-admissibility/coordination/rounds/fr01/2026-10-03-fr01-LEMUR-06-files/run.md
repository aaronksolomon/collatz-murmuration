# LEMUR/06 bounded run register

## R1 — exact calibration of the L10 finite offset sieve

Status before execution: preregistered, not yet run.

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
