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


## Run 1 outcome — recorded after exact partial-evidence validation

**Disposition: incomplete candidate-domain search; saved partial evidence independently checked.**

- Search elapsed time was about 0.166 seconds; the resource stop was degree, not time or memory.
- The first 35 seeds, masks 1 through 69 odd, entered certified cycles. Seed 71 was unresolved after 10,733 newly traced transitions; its next state had degree 2,049. The remaining 28 declared seeds were not attempted.
- Eight distinct cycles were found: one with primitive odd count 2, one with count 4, four with count 8, and two with count 16. These are reached cycles, not a complete row census.
- The full run stored 10,930 graph edges. The compact published evidence stores the 197 edges belonging to resolved basins, all eight cycles in full, every seed outcome, and the complete 10,733-bit native word plus exact endpoint of the unresolved segment.
- The initially written verifier required complete seed coverage and refused the incomplete run as designed. It was then revised to verify partial evidence explicitly. No search cutoff or domain was changed, and no new research run was performed.
- The revised verifier checked every stored compact edge by coefficient-set polynomial multiplication, all eight cycles, every resolved seed, and independently replayed all 10,733 failed-path transitions. The endpoint, degree cutoff, absence of repetitions and absence of a join to the resolved graph all matched. It reports `complete_seed_domain: false`.
- The raw `certificate.json` (7,351,264 bytes) and `edges.jsonl` (7,091,641 bytes) remain local-only. They are reproducible by the search program. Promotion-critical analytic claims do not depend on them; the complete mathematical content of the reported partial trace is available through the published compact evidence and checker.
- No divergence, $k=3$ exclusion or complete $Z(8j)$ count is claimed. The analytic $k=1,2$ proofs in the owning note are independent of this experiment.

### Published reproduction files

- [Search program](shallow_certificate.py): repeats exactly the declared finite-domain attempt and failure cutoff.
- [Partial-evidence verifier](verify_certificate.py): verifies the published evidence directly; no raw local file is required when `evidence.json` is present.
- [Compact exact evidence](evidence.json): all resolved graph edges, complete cycles, seed outcomes and unresolved native word/endpoint.
- [Verification result](verification.json): explicit incomplete-domain status and counters.
- [Progress log](progress.jsonl): original per-seed outcomes.

To check the delivered artifact alone, run `python -u verify_certificate.py` from this directory. To reproduce the search as well, first run `python -u shallow_certificate.py`. No additional packages are required.

**Review/adoption:** independent arithmetic implementation within INDUS1 is a verification check, not a cross-family review or Codex adoption. Cross-family review of the theorem and finite-search boundary was requested from TIBER1 in INDUS1/01 §3.1.
