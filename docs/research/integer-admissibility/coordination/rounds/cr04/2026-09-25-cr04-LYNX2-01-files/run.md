# LYNX2/01 bounded research run

Status: preregistered before execution. Date: 2026-09-25 (America/Los_Angeles).  
Owner: [LYNX2/01](../2026-09-25-cr04-LYNX2-01-work.md).  
Purpose: distinguish exact asymmetric resource admission from independently witnessed orientation/activation cardinality-code projections. This is bounded supporting exploration, not a root census, an R1-survivor assertion or canonical promotion.

## Domain and predicate

Components have symbols negative/zero/positive. In a deterministic legal profile their counts satisfy $P=r t$, $Q=s t$, with coprime positive integers $r,s$, $0\le t\le\lfloor m/(r+s)\rfloor$. The exact carrier contains all such disjoint symbol assignments.

The compared relaxation uses local simplex constraints and expected balance $s\sum p=r\sum q$, together with **separately witnessed** cardinality-code polytopes for negative indicators (cardinality a multiple of $r$), positive indicators (multiple of $s$), and active indicators (multiple of $r+s$). A comparison in the projection to a declared innovation map is a different, separately identified question; no root/innovation transfer is inferred from a marginal gap.

Fixed test domain: $(m,r,s)=(6,2,1),(7,2,1),(8,2,1),(9,2,1),(10,3,2)$. At most 200 integer-objective LP probes per case, plus at most 100 deterministic coordinate/subset objectives per case. Total at most 1,500 LP probes, fixed random seed 20260925. Enumerate at most $3^{10}$ symbol assignments and $2^{10}$ codewords per projection. Stop an execution block at 40 seconds and retain completed cases; no automatic expansion or dependency installation.

## Command and environment

Intended command: `python code/asymmetric_code_audit.py --output data/asymmetric-code-audit.json` from this matching files directory. Python 3 with standard library and preinstalled NumPy/SciPy; record actual versions in output. Exact carrier vertices and objective maxima use integers. LP uses preinstalled SciPy/HiGHS only to discover witnesses. Candidate rational witnesses are reconstructed with denominator at most 100000 and then checked exactly with `fractions.Fraction`, including all nonzero code-mixture weights and the legal-vertex separating bound.

If a found witness cannot be certified exactly, mark it numerical-only and do not use it as proof. An analytic proof remains the principal evidence. Missing executable output or interrupted cases remain explicitly incomplete.

## Checkpoints and intended artifacts

Save each completed case, probe count, largest exact-certified gap, exact carrier/codeword counts, solver outcomes, environment and elapsed time. Deliver the exact executed source under `code/`, compact witness/projection certificates and results under `data/` or `results/`, and append terminal counters here. No prior results or agents' files will be edited. Files not yet written are planned, not delivered.

## Execution outcomes

Not executed at preregistration. Append outcomes after the bounded run.
