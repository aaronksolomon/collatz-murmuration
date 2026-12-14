# INDUS1/01 bounded exact run record

## Run 1 — complete minimum-degree candidate orbits for k <= 3

**Preregistered before execution, 2026-12-13 America/Los_Angeles.** Owning work:
[INDUS1/01](../2026-12-13-cf01-INDUS1-01-work.md). Status at registration: not run.

- **Question:** after the analytically derived bound $\min\deg f\le2^{v_2(u)}-2$, do all possible minimum states for $v_2(u)\le3$ enter completely certified cycles with primitive odd count in $\{2,4,8\}$, or does another count occur?
- **Exact domain:** $\mathbb F_2[x]$, $m=x^2+x+1$, all 64 odd polynomial coefficient masks $1,3,\ldots,127$ (degree at most 6). No random sampling, other multipliers or fields. The analytic family is every row $u=2^kj$, $k=1,2,3$, $j$ odd; the finite domain is justified by the minimum-degree lemma, not by a truncation of $j$.
- **Predicate:** exact native transition, repeated-state cycle closure, primitive odd count, and complete coverage of all 64 seeds. Higher-valuation cycles reached by a seed are permitted and will be reported.
- **Controls:** explicit cycles through masks 1 and 5, representing $u=2$ and $u=4$. Imported census counts are not assumptions.
- **Bounds:** 60 seconds wall time; 512 MiB address space; at most 100000 newly traced steps per seed and degree 2048. These are failure cutoffs, not claimed orbit bounds. Any unresolved seed defeats a completeness claim.
- **Environment:** Python 3.12.16, standard library only, exact integer bit masks for polynomial coefficients. No installation, paid or external compute.
- **Command:** from this directory, `python -u shallow_certificate.py`, then `python -u verify_certificate.py`.
- **Launch/checkpoints:** platform execution session with streamed per-seed progress; append-only `progress.jsonl` and `edges.jsonl`, flushed at each seed and periodically within long paths. `certificate.json` contains complete paths via the transition graph, all reached cycles, all seed labels, and counters. Failure records preserve completed seeds and already traced edges.
- **Independent check:** the verifier expands coefficients and multiplies in $\mathbb F_2[x]$ using set toggling, independently of the shift/XOR transition implementation. It checks every stored edge, every cycle, and graph coverage from every declared seed. It writes `verification.json`.
- **Routing:** a primitive count $8j$ with odd $j>1$ is an adverse witness to shallow exclusion and is preserved in full. Complete coverage without such counts proves the corresponding infinite-family exclusion when combined with the analytic lemma. Incomplete coverage leaves that family unresolved; $k=1,2$ hand proofs remain valid. No second line of work starts after the wave result.
- **Evidence status:** candidate computation pending cross-family review and Codex reproduction. All compact evidence and both programs will be published in this owned artifact directory. Raw stream files will also be retained if small.

## Outcome

Pending execution.
