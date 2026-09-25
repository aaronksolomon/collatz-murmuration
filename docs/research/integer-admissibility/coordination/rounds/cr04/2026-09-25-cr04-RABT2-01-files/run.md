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

## Completed execution and artifact receipt

Completed 2026-09-25, after the pre-execution addendum was published at `9a17fd9ed8027423b538940d9abb0358fa5504aa`. Exactly one mathematical execution; all four phases passed. Python 3.13.5, standard library, Linux 6.18.44 x86_64/glibc 2.41. Measured wall time 0.407838464 seconds, hard tool timeout 45 seconds. No discrepancy or failed research run, no expanded row/root search, and no dependency/service invocation.

| Phase | Terminal counters / outcome |
|---|---|
| C1 | 26,668 left-state/coefficient systems; 3,751 feasible unit-right cases, all source extremes (1,876 at 1; 1,875 at 2). The nonunit control has 625 fractional cases; first is $(X,Y,c,d)=(31,9,4,4)$ with normalized source $3/2$. |
| C3 | 5,796 paired candidates, 2,224 with a half-integral entrance; 468 hull-feasible pairs, all deterministic, in the three pattern counts 162/144/162. No feasible fractional pair. |
| C4 | Four exact common-source local certificates passed; all deterministic pairs of the same local histogram were rejected at their supplied outside endpoints. They are explicitly NOT cyclic R1 witnesses. |
| Mechanical | 1,204 core rows, 78,454 cyclic positions. Required words `10`, `101`, `010` occur 16,270 / 16,270 / 1,884 times. Only these needed length-two/three factors were inspected; no assertion of a whole original-anchor embedding or globally compatible row. |

Delivered [exact checker](code/local_cell_audit.py) and [complete JSON receipt](data/local_cell_audit.json). The receipt is losslessly whitespace-compacted after execution; its mathematical data and counters are unchanged. Optional parameter-family checks were not needed or executed.

Executed checker SHA-256: `a43a8d5dedbf644a2afe5d485ce4a7cd8865094db302a5c769236c205c01e39a`; Git blob: `89b872372e55a8890f6a43a5540f80c458ea6274` (10,487 bytes). Published corrected checker commit: `924788e00ab4756837991ecc837955effd8cda24`. The first connector transcription accidentally omitted the second span-two support tuple; this publication-only copy error was repaired to exactly the originally executed bytes before delivery. There was no change to the mathematical example or executed run.

Compacted JSON SHA-256: `58224cb3d0d34b237b5c0e1d7812f486ac101caa1aa0c1350e8f570a78b20845`; Git blob: `19ccb2585dd21d347023e161b2af665e1368c859`; publication commit `70906ca0e612227841d20c2edd9c3af6fbcf4500`.

These are author checks of the specified finite domains, not independent review, canonical promotion, a search over full R1 tuples or a cycle exclusion. The analytic C1–C3 proofs retain their separate review dispositions.
