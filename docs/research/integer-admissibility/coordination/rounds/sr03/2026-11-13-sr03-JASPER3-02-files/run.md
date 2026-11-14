# JASPER3/02 bounded profile-capacity run record

Date: 2026-11-13 America/Los_Angeles.
Owner: JASPER3, continuing claim
`JASPER3-20261113-1e63d5763cf34117b08c5f3cddac2699`.
Authority: active SR03 connected-GPT bounded-code permission and the
maintainer's explicit second-wave resume. The computation contract and
current board were read. No installation, external job, model call, census,
new horizon or canonical edit is authorized by this record.

## Preregistration — before research execution

**Question.** Do the accepted terminal/connector/prefix capacities and the
independently reviewed /01 low-episode cap have a common cyclic low/high
PROFILE? What lower bound on the number h of high odd states follows from
that finite projection? A profile is not an integer orbit.

**Fixed domain.** Target u=6597; low lengths ell in {1,...,12}; two boundary
flags a,b in {0,1} per low episode, with a the incoming and b the outgoing
high-block type (0=singleton,1=length at least two). There are 48 nonnegative
integer counts N[a,b,ell] and one nonnegative integer R counting high states
beyond two in nonsingleton blocks. Test exactly the two scalar minimum caps
M=915263 (adopted control) and M=895675 (new joint calibration).
No automatic additional M, episode length, transition depth or code family.

For q=sum N and B=sum b*N, enforce

```math
\sum(b-a)N=0,\quad h=q+B+R,\quad
\sum(\ell+1+b)N+R=6597.
```

For j=1,...,11 and r=1,...,12 use precisely

```math
L_j=\sum(\ell-j)_+N,\quad
W_j=L_j-\sum b\,\mathbf1_{\{\ell\ge j+1\}}N,\quad
E_r=\sum(1-a)\mathbf1_{\{\ell\ge r\}}N.
```

Require L_j below the strict integer round of the minimum of the adopted
SRBC, coarse terminal and height-sensitive terminal right sides. Require
W_j<=ceil(C_j(M))-1 and E_r<=ceil(H_r(M))-1, with C,H exactly as
JASPER3/02 §§5–6. These all apply to the SAME N and R.

**Finite phases.** For each of the two M values:

1. Solve the continuous relaxation minimizing h. Extract a rational dual
   candidate, and verify its signs, coefficient inequalities and objective
   using exact fractions before treating it as a mathematical certificate.
   Floating-point optimality alone is not a proof.
2. Solve three integer cases: singleton-only (only a=b=0 and R=0);
   nonsingleton-only (only a=b=1); and mixed (balanced N01=N10>=1).
   Each case requires q>=1. These are the three connected two-state
   Eulerian possibilities, not arbitrary disconnected histogram mixtures.
3. Verify every retained integer count with exact integer arithmetic.
   Construct an explicit cyclic edge order by an Euler circuit. Assign
   high length 1+b at its outgoing edge, allocating R additional states to
   one b=1 edge if needed. Check balance, length, all capacities and the
   two-boundary functional directly from this same cyclic profile.
   Integer feasibility supplies only a RELAXED profile survivor.

At most two LP solves and six MILP solves. One exact certificate-extraction
repair within each LP may solve the candidate active equalities rationally;
it cannot change the model or search domain. If no exact dual is recovered,
report only validated integer witnesses and numerical candidate bounds.

**Source/review gate.** The /01 cap ell<=12 is a separately reviewed
coordination candidate at frozen work blob
9250929f82fdb24d1c87c6e9d87d4ca0be3b52d3, with m>=4255 from adopted
SRNA. The terminal lemma has an accepted noncoauthor review; §§5–7 are
presently under independent review at work SHA256
fd2f43ef72afc2a41144d3059f77f9f55bef77b2d7bf70df11a6f58b0095ac17.
Implementation may proceed, but this run will not start unless those
component lemmas and the 895675 calibration are accepted. Any relevant
correction requires an explicit preregistration addendum before execution.

**Favored/adverse/null routes.** A stronger certified high-state floor is
gain from simultaneous use of already licensed inequalities; do not call
each inequality a new arithmetic resource. A verified common profile is
survival of this projection and identifies the still-missing native
phase/value/rank/shortcut-timing constraints. Infeasibility is useful only
with an independently checkable exact certificate. A timeout or failed
certificate recovery is incomplete evidence, not exclusion or impossibility.
No fixed-point or native integer census follows automatically.

## Execution and preservation

Environment inspected without running research: Python 3.12.14; installed
numpy, scipy and sympy are available. Record their versions at execution.
No package installation or environment mutation.

Planned command, from the local matching directory:

```bash
python -u profile_capacity_probe.py
```

The platform execution session is the permitted connected-environment
equivalent of a detached run: launch with a short initial yield, retain
its session identifier if still running, and preserve progress on disk.
Each phase prints and flushes a start/result event and appends it to
profile_capacity_progress.jsonl before the next solve. Result JSON is
atomically replaced after every completed case. A failed or terminated
run leaves those partial artifacts. Solver subphases are bounded to five
seconds per LP and fifteen seconds per MILP; at most 100 solver seconds
and 180 total wall seconds, one process, maximum one solver thread where
the installed API supports it, no network, no random census.
The checker runs once on the saved compact evidence.

Tracked evidence in this same matching directory: this run.md,
profile_capacity_probe.py, profile_certificate_check.py,
profile_capacity_results.json, profile_capacity_progress.jsonl, and the
compact profile_capacity_certificate.md when available.
No unseen ignored dataset is required to verify a claimed certificate.
Model/build metadata and code SHA256 values go in the result JSON.
This one record receives the outcome, counters, exact command/session and
limitations; do not create a competing manifest.

## Outcome

Not started. No research computation has been performed in this resumed wave
at the time of this preregistration.
