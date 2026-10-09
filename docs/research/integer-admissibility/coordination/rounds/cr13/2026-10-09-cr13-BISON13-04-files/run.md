# BISON13/04 — prerecord for absorbed near-critical rows and low-height entropy connector

Date: 2026-10-09 America/Los_Angeles. Status: **preregistered before execution**.
Agent BISON13, continuing established immutable token from BISON13/01.
Authority: user explicit resume and CR13 maintainer board update (bounded
local tests/generators permitted). Scientific direction remains CR13 r3.

## Exact theory/falsification question

For each fixed odd \(a\in\{3,5,7\}\), let
\(Q=2^a-1\), \(T=\operatorname{ord}_Q(3/2)\),
\(\beta=T(\log_2 3-1)/a\).
Use adjacent upper/lower continued-fraction convergents
\(p/q>\beta>p'/q'\), determinant \(pq'-p'q=1\), and
\(d_+=p-\beta q>0\), \(d_-=\beta q'-p'>0\).
Set \(A_0=\lceil d_-/d_+\rceil+1\); choose the first
\(A\in[A_0,A_0+T-1]\) such that
\(\gcd(Ap+p',T)=1\). Define
\(m=Aq+q'\), \(k=Ap+p'\), \(u=Tm\),
\(z=ak\), \(n=u+z\), \(\eta=n-u\log_2 3\).

Predicted exact properties for every sufficiently large constructed row:
- \(0<z<u,\ D=2^n-3^u>0\), \(aT<u\eta<aT(T+1)(T+2)\).
- \(\gcd(u,k)=1\); \(Q\mid D\), hence \(R=1\), with \(D_*>1\) once u is sufficiently large.
- The quotient-mechanical legal binary word
  \(b_j=\lfloor(j+1)k/u\rfloor-\lfloor jk/u\rfloor\)
  is primitive, has exact gap gcd a and height \(H=0\), and
  is a positive rational periodic profile on a cycle-facing row.
  It need not and is not asserted to attain an integer endpoint.
- For a genuine hypothetical **least-period** positive integer cycle on a
  near-critical row with *binary quotient* \(b_t\in\{0,1\}\)
  and \(H_{\max}=h\), count all length-s factors by their
  quotient weight in \([\lfloor sk/u\rfloor-h,\lceil sk/u\rceil+h]\).
  Compare that exact language capacity with TRA-S136's necessary
  \(u\le p_b(s)\), where \(3^s\ge2^{a(h+1)}M\).
  Check whether the proposed explicit \(a=3\) test height
  \(h\le0.01\ln u\) gives an exponent strictly below 1
  on \(\eta=\Theta(1/u)\) rows. Other fixed odd a retain
  a parameter-dependent small positive \(\gamma_a\).

## Bounded program and limits

Preserve executable stdlib source in this matching folder as
\`probe_bison13_absorption.py\`. Run locally with \`python\`, no
network, installations, paid calls or broad searches. Use Python 3.13
\`decimal\` precision at least 70 for the log ratio and continued
fractions, and Python modular exponentiation for Q-divisibility.
Use at most 12 adjacent convergent pairs per a, with denominator
\(q\le10^5\), and the first legal A in at most T tries.
Never form huge D except for one calibration row with
\(512\le u\le2500\) if available. Check algebraic invariants
for every constructed row, preserve first smallest candidate/falsifier,
and print entropy exponents \(L(\gamma)H(p+\gamma\ln3/2)\)
for the specified a/gamma values. Expected runtime under 20 seconds.

The finite panel is supporting verification only. Existence of infinitely
many valid row pairs and the \(\Omega(\ln u)\) height exclusion require
**symbolic proofs**, not extrapolation. A zero or invalid calibration
population is reported explicitly, not called a theorem. No
infinite prime D supply is assumed.

## Results

Pending execution; append exact outcomes and evidence after the run.
