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
