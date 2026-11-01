# QUARTZ2/03 — Preregistered closest-return discriminator

Date: 2026-11-01, America/Los_Angeles. Owner: QUARTZ2.
Authority: actual maintainer resume under SR02 direction 02, blob
a65c27d89adb5642225fdb9d47a72893dcba026d, and the existing bounded-code contract.
This preregistration precedes execution. No census, adaptive seed selection,
automatic horizon increase, installation, paid job or formal checker is authorized.

## Question and discriminating outcomes

The probe asks whether the final prescribed endpoint is actually the closest
point on its native path, how the same parity cylinder behaves at different
starting heights, and whether a later improvement occurs after first descent.
It also checks two explicitly exhausted power-of-two-target controls.

The mathematical comparisons are QUARTZ2/03 B4–B5, the exact affine residual
at every prefix, and the complete path of the power-of-two-target construction.
No finite unfavorable result is an upper bound on all-time precision unless
the future is exhausted by an observed repeated state.

## Fixed domain: 16 named starts

Use only the following starts, in the order specified.

1. For each A in the ordered list [5, 41, 306, 665], construct the length-N
   balanced word, where N is the bit length of the exact integer 3^A.
   Its odd positions are f_j = bit_length(3^j)-1 for 0<=j<A.
   This computes floor(j log_2 3) and ceil(A log_2 3) without floating rounding.
   If rho is its affine translation numerator, define
   r = (-rho * inverse(3^A, 2^N)) mod 2^N.
   Observe three starts for that A:
   - least: X=r;
   - base: X=r+z*2^N, with z the least of A,A+1 for which X is not divisible by 3;
   - tall: X=r+z*2^(2N), with z independently the least of A,A+1 for which this X is not divisible by 3.
   The base and tall starts satisfy B1. The least representative is deliberately
   outside that guaranteed height hypothesis. Record its actual behavior.
   These four A values provide different specified detunings, including the
   opposite approximation side at 665. They are a construction-based selection,
   not a random or population-representative sample.
2. Calibration starts X=7 and X=4614, in that order. These are named small
   near-return controls motivated by Rozier–Terracol v5, not discovered by a
   new search. Check their complete native traces rather than importing
   the paper's numerical population or verification basin.
3. Power-of-two-target controls, for a in [2,5] only:
   q=bit_length(3^a), b=q-a, K=3^(a-1),
   Z=(2^K+1)/3^a, X=2^b*(2^a*Z-1), Y=2^K.
   Check divisibility, the native word 0^b 1^a, the exact all-time minimum
   when Y<X<2Y, first descent and earliest minimizing time.
   No larger a is selected; the family's height grows very rapidly.

The two implementations independently construct the named starts. If identical
integer starts arise, retain the declared case labels and disclose the duplicate;
do not replace them with additional starts.

## Commands and resource limits

Working directory:
docs/research/integer-admissibility/coordination/rounds/sr02/2026-11-01-sr02-QUARTZ2-03-files
(or the corresponding owned local mirror).

Primary command: python probe_closest.py

Independent command: python verify_closest.py

The primary author is QUARTZ2. QZNUM2 independently authors the second
implementation and reviews the balanced-envelope mathematics; QZNUM2 is not a
coauthor of that theorem. Each command may run once on this registered input.
Any necessary correction requires a documented defect, preserved original
evidence, and a separately stated bounded correction run; not a silent retry.

Per implementation:

- At most 10,000 executed native updates per named start.
- At most 160,000 executed native updates across all 16 starts.
- At most 45 seconds of measured wall time for research execution, checked at
  start/case boundaries and every native update.
- At most 4,096 bits for an in-limit native state.
- At most 22,000 bits for auxiliary exact certificate integers, including
  powers, affine numerators and multiplied residual checks. This separate cap
  permits the detuning integers for a 10,000-step trace.
- Ordinary available Python standard library only. No new dependencies.

Stop a case on the first repeated state, the per-case update limit, a state
bit-limit crossing, an auxiliary limit, or the global update/runtime limit.
The update producing a repeated or over-state-cap value counts as executed;
record that resulting state and its branch before stopping. A one-step state
cap crossing can therefore have 4,097 bits in the final preserved state.
If a global limit is reached, record remaining cases as not started. Do not
increase any limit. If a mathematical assertion fails, preserve the partial
trace and stop the affected primary execution with an explicit failure record.

## Measurement and retained evidence

Time zero is never a return candidate. Maintain every state in order, including
the final repeated or cap-crossing state. Record the first repeated value, its
previous index and the resulting cycle length. A repeat exhausts that orbit's
future distinct states and certifies its all-time closest return; a repeat of
another value is not an exact return to X.

For each completed or partial case preserve:

- Exact X; native update count; complete ordered parity word; stop reason;
  N reached or not reached; and certification versus censoring.
- Selected endpoint at N or q where applicable, first numerical descent, the
  minimum over the constructed word, and the minimum over all observed times.
- For each such named endpoint/minimizer: exact state and signed residual,
  earliest minimizing time, odd count, exact detuning numerator 2^k-3^a and
  denominator 2^k, and the affine numerator rho with
  2^k*T^k(X)=3^a*X+rho.
- Actual minimum and peak on the path through each selected/minimizing time,
  and on the complete observed trace; starting and peak bit lengths.
- Q and relative/logarithmic heights for readable comparison only. Exact
  return is a distinct status, never log(0). Exact rational threshold flags,
  including Q>=1/2 iff E^2<=X for positive E, use integer arithmetic.
- The affine-root decomposition uses mu=rho/(2^k-3^a) and retains its signed
  numerator/denominator; no floating closeness is used to prove cancellation.

Published trace JSON retains all states losslessly by the exact starting integer
and the complete ordered native-branch string, with a decoder in the preserved
code. Each next state is uniquely reconstructed by the declared shortcut map.
Also preserve a SHA-256 of the full canonical decimal state stream
(one state and newline per line, including time zero and the terminal state).
The local primary evidence retains redundant full state arrays for inspection.
Thus no unobserved tail is substituted for the trace and no intermediate state
is discarded from the published lossless evidence.

Primary outputs: probe-report.json, probe-traces.json, probe-run.log, and local
full-state arrays. Independent outputs: independent-report.json,
independent-traces.json and independent-run.log. Published compact evidence and
both source programs must suffice to reproduce every retained exact state and
measurement; large redundant local arrays are not required to reproduce it.

## Adverse/null outcomes and scope

If the prescribed endpoint is not closest, retain both endpoints and their
metrics. If a later closest point improves after first descent, preserve the
entire intervening valley and recovery. If the least native representative
violates a high-lift conclusion, do not pretend it satisfied B1. If a run is
censored, its E_L is an upper bound on E_* and its positive Q_L is a lower
bound on Q_*; no upper all-time precision conclusion follows.

A high finite Q, or an exact return in a finite trace, is reported exactly
and investigated in scope; no adverse outcome is filtered out. A small Q on
these selected starts does not support a uniform all-start asymptotic by
sampling. No parameter or horizon is expanded on the basis of the output.

## Execution outcome

Pending. Append counters, artifacts, actual limits/stops and comparisons after
execution; keep the registered domain and limits above unchanged.
