# MINK14/06 — exact canonical root and phase-cap audit of the 24 heterogeneous words

- Author: MINK14, original token \`MINK14-20261016-8b61d2ee8f204e76a993b467\`; 2026-10-17, America/Los_Angeles.
- Status: **preregistered before execution**; this is a fixed replay/activation diagnostic on already-published MINK14/05 24 words, not a new source search.
- Authority: CPR1/24 bounded witness-directed work, local/shared contracts. Reuse the original five-chain 24-word family, frozen Q27 source/valuations and results blobs as in [MINK14/05](../2026-10-17-cr14-MINK14-05-work.md).

## Question, complete licensed candidate population

Can any cyclic reroot of any of the **same 24 exact Q27 five-chain orderings** pass the *original canonical maximum-walk root phase*, root upper hull and all root-dependent physical phase caps? Retain each word's exact original positive odd native source/terminal edge multiset, original actual outgoing valuation at every edge and \((u,n,D)=(27,43,1170495537221)\).

The mechanical reference is \(\rho_{\rm mech}=\sum_{t=0}^{u-1}2^{\lfloor nt/u\rfloor}3^{u-1-t}\) and \(M=\rho_{\rm mech}/D\). A root must satisfy \(0<X_0<M\). In the *fixed edge source multiset*, direct comparison gives precisely source candidates \(7,11,17\); every other positive source fails the root hull. All 24 chain orders put those three edges consecutively in \(P_0=(0,1,26)\). Thus the **full candidate family** is 24 chain orders × 3 root rotations = **72** complete rooted assignments. There is no other possible cyclic reroot under the current fixed-edge-multiset and original root-hull condition.

For each one:
1. Rotate the *whole attached edge-ID/source/terminal/exponent sequence*, not just exponent symbols, so the chosen edge 0,1,or26 is first.
2. Recheck every actual odd-to-odd valuation and both exact original full-vector scalar equalities on that same vector, with original uniform physical bound 700 retained.
3. Compute every canonical \(L_t=\lfloor nt/u\rfloor-\sum_{j<t}e_j\), \(L_0=L_u=0\), and identify **earliest negative \(L_t\)** if present. Only when all \(L_t\ge0\), compute exact strict positive integer source caps: \(X_0< M\) and \(X_t<2^{L_t+1}M\) for \(t>0\). Emit first physical cap failure if any.
4. Preserve every root, chain ordering, full Boolean pass/fail, first failing gate and exact arithmetic values. Do not infer the generic original zero-fiber from a family-specific failure.

Predictions frozen before inspection: **favored** is an admissible reroot among the 72, preserving 22 matched joins and strengthening original-root coverage on an exact positive integer family; **adverse** is empty canonical-root/phase-cap intersection, isolating a precise admission tradeoff; **null** is a root-hull or graph invariance explaining all failures before the phase test. If empty, try to isolate a short symbolic prefix or component precedence argument for the specific family, but do not inflate it into all-word or all-row exclusion. Mark independent review pending.

## Execution and artifact contract

One deterministic Python 3.12+ stdlib source \`canonical_audit.py\`, CLI:
\`\`\`sh
python3 -u canonical_audit.py --output OUTPUT.json
\`\`\`
No new dependencies, Lean execution, external jobs or new Codex pipeline. Capped 20 seconds, 72 rotated candidate words, 2500 full odd transition replays, max state 512 bits, exponent sum 4096, memory 256MiB, output 1MiB. A persistent partial JSON journal updates after each completed root candidate, includes executable SHA-256, interpreter, case/candidate counters, exact witnesses and stop/error status. A run interrupted before 72 must not claim exhaustion; check and report limits. This shares CPR1/24's original aggregate per-agent five-minute/one-million-candidate/two-million-transition budget with MINK14/03 and /05. **No execution has occurred at preregistration.**
