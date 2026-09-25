# RABT2/01 bounded research run

Registered: 2026-09-25 07:34 -07:00 (America/Los_Angeles), before research execution.  
Owner: [RABT2/01](../2026-09-25-cr04-RABT2-01-work.md).  
Environment: local container, Python 3 standard library only; exact `fractions.Fraction`, no installed dependencies, external jobs, paid calls or repository test suite. Record actual version/platform on completion.

## Domain and predicates

1. **C1 local audit:** all positive odd $X\le20001$ with $3\nmid X$, every $c,d\in\{2,4\}$; enumerate only positive odd-unit $Y$ in the exact interval giving $1\le 2dY-3(3X+1)/c\le2$. Check every feasible source value is 1 or 2 and its implied hidden actual state is positive odd and a unit modulo three. Repeat with the unit restriction on $Y$ removed to expose the claimed $3/2$ failure mode.
2. **Sharpness certificates:** exact evaluation of specified one-cell height-span-two and two-cell height-span-one open-corridor mixtures; where paired, every deterministic support pair must have identical joint height inventory. Check common-source recurrence, integer odd-unit boundary states, strict non-dyadic source means and nonattainment by a single local profile. Do not label them cyclic R1 witnesses.
3. **Mechanical embedding check:** core rows $3\le u\le97$, $u<n<2u$, $\gcd(n,u)=1$, $2^n>3^u+1$; inspect cyclic mechanical factors of length at most eight. Locate the exact finite mechanical patterns used by the open-corridor certificates. This checks mechanical realizability only, not whole-record/global-gate admission.
4. Optional finite symbolic-residue extension of the displayed certificates may check parameter values $0\le t\le60$, without enlarging any row/root census. All such checks remain local.

## Command, limits and checkpoints

Command from this artifact directory:

```text
python3 code/local_cell_audit.py --output data/local_cell_audit.json
```

One bounded execution, intended wall time below 30 seconds, hard execution timeout 45 seconds. No loop over all pairs of roots; the exact admissible $Y$ interval has bounded length. Save counters after each of the three phases in the JSON receipt; on a discrepancy retain the exact inputs and stop rather than replace the example. No parameter enlargement without a new recorded decision.

## Intended evidence

Deliver the exact checker `code/local_cell_audit.py` and complete compact receipt `data/local_cell_audit.json`. Record command, environment, terminal counts, source SHA-256, outcomes and limitations below after execution. A passed author audit is not independent review or canonical promotion.

## Outcomes

Pending. No research execution has occurred at this registration.

## Pre-execution addendum — C3 and precise source terminology

Registered 2026-09-25 07:42 -07:00, still before mathematical execution. [RABT2/02](../2026-09-25-cr04-RABT2-02-work.md), published at `419bd4a46f0b048c512d3666679c2a1d824dfd62`, supplies the exact certificates and a new half-grid claim to check in the same bounded run.

**Terminology clarification:** the earlier phrase "strict non-dyadic source means" means source means not equal to ANY permitted pure profile value $2^{-h}$. A value such as $5/8$ is a dyadic rational, but not a pure profile value. The checker will test the latter correct predicate. The distinction is explicit in RABT2/02 C4.

**Added finite C3 phase:** take all positive odd-unit left outside states $X_A,X_B\le257$, each outer coefficient $c_{0,K},E_K\in\{2,4\}$, and ordered mixed first-core coefficients $(C_A,C_B)=(2,4)$ or $(4,2)$. For each single core derive its finite possible positive odd-unit right states from the exact innovation interval

```math
3+C_K\le 2C_KE_KY_K-9P_K\le6+2C_K,
\qquad P_K=(3X_K+1)/c_{0,K}.
```

Pair these finite single-core candidates; solve the displayed C3 matrix exactly and test the three-pattern hull by the two monotone source pairs and their complementary identities. Every admitted pair must have all four normalized source means in $\{1,2\}$ and all four internal normalized state values integral. This tests C3 on a bounded local outside-state panel, not root selection or global R1 admission. Preserve the number of candidate and hull-feasible pairs and any counterexample. No larger root/row range, service, dependency or run-time budget is added. Checkpoint this as a separate fourth phase.
