# ELM5/06 — preregistered bounded variable-tail first/second packet admission test

Author: ELM5, 2026-10-18 America/Los_Angeles.
Status: **pre-execution frozen discriminator**. This is a finite, declared **4060-tail first-packet** test, not an open-ended search, a numerical cycle census, proof of complete H8 coverage or an AI-driven work expansion.
Source: [ELM5/04](../2026-10-18-fr05-ELM5-04-work.md) first-loss and [ELM5/05–06](../2026-10-18-fr05-ELM5-05-work.md) variable-tail/height recharge model and source-cap correction; adopted FR04-C2/C3/C7.
Exact row: \(u=137528045312,z=80448749305\). Phase skeleton \(s_0=0,s_1=\lceil30u/z\rceil=52,s_2=\lceil60u/z\rceil=103\); initial canonical root \(x\in[2^{71}+3,2^{75})\).

## Precommitted question and branches

Vary *only* the first complete outgoing reset packet
\[
g=(1^{25},2+d_1,\ldots,2+d_{27}),
\quad d_i\ge0,\quad 0\le Q=\sum d_i\le3.
\]
This permits \(h_1=3-Q\ge0\) at the first reset image and preserves its original \(R=52\) selected-like reset syntax, total \(\Delta U=30\), numerical root band and exact marker \(X_{52}\equiv3\bmod4\). The source cone is a permitted additional filter, not needed for a rejection in the larger family. The number of weak-composition tails is
\(\sum_{Q=0}^3\binom{26+Q}{Q}=1+27+378+3654=4060\).

For each complete word, compute the unique source residue using the exact \(\bmod2^{E+2}\) reset cylinder and test whether it lies in the licensed numerical root band. The modulus \(2^{E+2}\) is at least \(2^{81}\), so at most **one** such representative exists in the band per tail. Check direct true valuations by actual odd iteration, canonical nonnegative heights \(L_t\ge0\) for \(t\le52\), physical floor and genuine first-reset marker.

For each surviving actual root, iterate its **one deterministic** orbit only through phase103 (at most 103 odd steps, stopping early if a condition fails). Test whether the next source at \(s_1=52\) starts with the compulsory \(r_1=24\) consecutive exact exponent-one edges (equivalently \(X_{52}\equiv-1\bmod2^{25}\)). If it does, also inspect the full next 51-step block: 27 non-one letters \(\ge2\), true next reset marker at \(s_2=103\), the allowed endpoint height \(0\le h_2\le9\), and the actual \(\Delta U=30\) aggregate. Do **not** enumerate possible second tail words or roots separately: the one forward orbit fixes them.

Results branches:
- Empty at the first cylinder: no first packet with \(Q\le3\) admits a root in the necessary band.
- First packet admits some roots, but none admits 24 subsequent one-edges: a *two-packet early-loss* conditional exclusion of this fixed L2 skeleton, with exact first failing phase/valuation bound.
- Both packets admit at least one root: preserve its exact numeric root, words, height/floor and first omitted head/ARR/third-packet/cycle gate as a nonvacuous repair witness.

## Finite limits, implementation and safeguards

Python3 standard library \`math.comb\` and built-in arbitrary-precision integers, modular inverse via \`pow(3**R,-1,mod)\`. Enumerate exactly the 4060 ordered tails (weak compositions), no more. No networking, random sampling, external compute, Lean, root enumeration or source-height search. Explicitly verify generator cardinality, modular identity and each returned root's odd valuation history. Stop at phase103; do not automatically extend the temporal horizon or Q.

Report count by Q of numerical root candidates; count canonical-legal retained candidates, next-run prefix matches and actual second-packet successes. Record at least one nonempty first-cylinder control if one exists. Proof claims from the finite result remain at this precisely declared bounded family; to transfer to original H8 one must prove the *whole original selection* lies within the defined pattern, which is not currently true.
