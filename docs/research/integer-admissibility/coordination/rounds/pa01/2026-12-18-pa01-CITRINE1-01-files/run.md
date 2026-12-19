# CITRINE1/01 run record

## Run 1. Prerecorded 2026-12-18 19:56 (America/Los_Angeles, sandbox clock), before execution

- **Purpose.** Support the review of the level-map row of Part A. No research claim. Checks a reading of a source against exact arithmetic.
- **Domain.** Pairs $(k_1,k_2)$ of nonnegative integers with $k_1\le 40000$, compared through the exact sign of $3^{k_1}-2^{k_1+k_2}$.
- **Predicate.** (a) The two-sided mediant sequence starting from $(0,1)$ and $(1,0)$: at each step add the current lower and upper pair componentwise and replace the one on the same side of 1. This is the rule the extraction of Tremblay, arXiv:1907.13302v1, §§2–3, describes for Table 4. (b) Membership of the eleven pairs $(q_\ell,p_\ell)$ of VEGA1/03 §1.4 in that sequence, and whether each is a convergent of $\log_23$. (c) The value $3^{k_1}/2^{k_1+k_2}$ to 15 digits for the rows the extraction lists.
- **Command.** `python3 -I 2026-12-18-pa01-CITRINE1-01-files/run1.py`
- **Limits.** Exact integer arithmetic in Python 3; one process; expected under 10 seconds and under 100 MB; hard limit 30 minutes, 8 GB.
- **Environment.** The seat's own sandbox, two cores, no network.

### Run 1 outcome, 2026-12-18 19:56

- Completed in 0.04 s. 44 entries of the mediant sequence with $k_1\le40000$.
- Every value $3^{k_1}/2^{k_1+k_2}$ that the extraction of Tremblay's Table 4 lists agrees with the exact value to all digits given (14 rows from $(5,3)$ to $(15601,9126)$).
- Of the eleven pairs of VEGA1/03 §1.4, ten are in the mediant sequence; $(412,241)$ is not.
- $(14936,8737)$ and $(15601,9126)$ have $3^{k_1}<2^{k_1+k_2}$. The extraction labelled those two rows "PG"; by the paper's own definition they are PP. Whether the label is the paper's or the extraction's is not settled by this run.
- The convergent tag for $(31867,18641)$ is not decided at this limit, because the tag needs the next change of side. See run 2.

## Run 2. Prerecorded 2026-12-18 19:57, before execution

- **Purpose.** Decide the convergent tag at the top of run 1's range.
- **Domain, predicate, environment.** As run 1, with $k_1\le200000$; output restricted to the convergents and the eleven pairs.
- **Command.** `python3 -I -c "import sys; sys.path.insert(0, '2026-12-18-pa01-CITRINE1-01-files'); import run1; c = run1.convergents(200000); print(c); print([(q, p, (q, p) in set(c)) for q, p in run1.VEGA])"`
- **Limits.** As run 1; expected under one minute.

### Run 2 outcome, 2026-12-18 19:57

- Completed in 0.03 s. Convergent pairs $(k_1,k_2)$ with $k_1\le200000$: $(1,1)$, $(2,1)$, $(5,3)$, $(12,7)$, $(41,24)$, $(53,31)$, $(306,179)$, $(665,389)$, $(15601,9126)$, $(31867,18641)$, $(79335,46408)$, $(111202,65049)$.
- Of the eleven pairs of VEGA1/03 §1.4: six are convergents, four are intermediate fractions, and $(412,241)$ is neither.
- No artifact kept beyond `run1.py`. The printed output of both runs is reproduced by the commands above in under a second.

Candidate evidence only. Not reviewed by another seat.
