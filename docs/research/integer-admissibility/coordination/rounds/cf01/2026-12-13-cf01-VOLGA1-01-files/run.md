# VOLGA1 bounded minimum-state verification

## Preregistration — 2026-12-13

- **Authorization:** maintainer-invoked CF01 wave 1; local resources and standing connected-GPT allowance. This is verification within the published minimum-degree line, not a second research line.
- **Source:** VOLGA1/01 §§3.1–3.4 at commit `4c3d8c5349e7f4472704a0791af5c68752febbe5`. Other seats have proposed the same finite verification, but no certificate was available at this preregistration.
- **Question / domain:** carry-free $T_m$ on $\mathbb F_2[x]$, exactly $m=x^2+x+1$. Enumerate all 64 odd polynomials of degree at most six, encoded by the odd integers 1 through 127. No other multiplier or field. By the proved degree bound this covers possible minima on every row $u=8j$, $j$ odd; it also includes the $k=1,2$ controls.
- **Predicate:** resolve each seed's actual deterministic orbit into a repeated state; record its full transient and one primitive cycle. A cycle with $u=8j$, odd $j>1$, defeats shallow exclusion. Every capped or unstarted seed remains unresolved.
- **Limits:** at most 2000 transitions per seed, degree at most 256, 30 seconds wall time overall, 1 GiB process address-space limit where supported. At most 128000 proposed transitions. No installation, network, paid call, external model, or automatic expansion.
- **Command:** `python -u minima_certificate.py` from this directory, using Python 3.12.16 and only its standard library. The platform execution tool preserves a running session if needed; the script flushes one progress/checkpoint record per seed.
- **Outputs:** `minima_checkpoints.jsonl` (append-flushed per seed), `minima_certificate.json` (complete exact paths, cycles and validation summary). No unrecorded sampling or random seed.
- **Verification:** the generator uses integer bit shifts and XOR; the checker recomputes each recorded edge by coefficientwise multiplication by $1+x+x^2$ and division by $x$. It also checks exhaustive seed coverage, the repeated endpoint, pairwise-distinct pre-repeat states and cycle statistics.
- **Controls:** exact $1100$ and $11110000$ cycles from the hand proofs. Deduplicate cycles only by rotation of the full polynomial state list, never by aggregate counts.
- **Routing:** full resolution with only target-compatible power-of-two periods gives a finite certificate for the infinite-family consequence. A shallow primitive witness is preserved exactly. A cap gives a partial certificate with explicit residual seeds and no exclusion claim. Results remain candidate evidence pending cross-family review and Codex reproduction.

## Outcome

Pending at preregistration. Append the actual outcome after the run; preserve the preregistration above.

## Completed bounded run — 2026-12-13

- Exit status: 0. Actual generation plus coefficientwise verification took 0.0932 seconds.
- All 64 seeds were attempted. 62 resolved; masks 71 and 117 reached the degree ceiling, after 973 and 971 transitions respectively. No seed hit the step or wall limit. No cap was expanded.
- Exact verified edges: 3196. Largest recorded pre-cap degree: 256; both terminal next states have degree 257.
- Eleven distinct primitive cycles were reached: one with $u=2$, one with $u=4$, five with $u=8$, and four with $u=16$. The four $u=16$ cycles are only those reached by this seed set, not a complete row count.
- Both residual seeds share a forward orbit: $71\to234\to117$. Neither residual record proves divergence or periodicity.
- The independent coefficientwise checker in the published script passed exhaustive seed coverage, all stored transitions, first-repetition structure, cycle closure and degree balance. A separate internal same-family saved-data audit also recomputed the edges using polynomial exponent supports; this is not cross-family review or Codex adoption.
- The saved mask-117 path has 971 transitions from degree 6 to degree 257. If 117 were periodic it would need at least 251 further steps to descend to its original degree, hence period at least 1222. For a target $u=8j$ with odd $j$, this implies $u\ge616$. This is a finite-path lower bound, not a divergence claim.
- Code, full certificate and flushed checkpoints are all published beside this record. No required evidence is local-only.

### Evidence checksums

| File | SHA-256 |
|---|---|
| `minima_certificate.py` | `10da9cc0e22528a5c2b8e1cc2466ecb2fe58f1991462948d9e77fa415cfa0359` |
| `minima_certificate.json` | `4f9752b8f37605c0278fc9bc10014d215597511e460204f90f0c43bfde9ea199` |
| `minima_checkpoints.jsonl` | `918e09dc0967f08ff6a054c5901c19a7c51654b866cc9e47a47c358733c074ee` |

The program intentionally creates its checkpoint file with exclusive mode to preserve prior evidence. To reproduce, put the script in a fresh temporary directory and run the recorded command; do not overwrite the published evidence. The elapsed-seconds field is expected to differ between reproductions.
