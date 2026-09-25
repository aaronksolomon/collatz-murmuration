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
