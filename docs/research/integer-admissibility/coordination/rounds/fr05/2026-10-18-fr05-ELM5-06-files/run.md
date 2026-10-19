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

## Outcome — bounded exact computation completed after prerecord

Environment: Python3 standard library, arbitrary-precision integers; no external inputs. Executed the exact finite 4,060-tail enumeration and deterministic accelerated-map prefix check. Program and bounded authoritative reproduction: [two_packet_probe_v2.py](two_packet_probe_v2.py), SHA-256 \`a9c7081e2e26a98c4d3d11b22ae29e73eb96b2f32d6de67e7b955a510b307acc\`. Complete stdout SHA-256 \`690847ec388c83e0cbb288ddfa057f1f1065207145711d5ef07d6a3ec0f3f66a\`.

The initial prototype script [two_packet_probe.py](two_packet_probe.py) accidentally evaluated one *unused* additional odd step through phase104 while its return guards read only through phase103. Version 2 changes that call to exactly 103 steps, matching the preregistered horizon; the complete numerical outcomes are unchanged. Preserve both files for provenance; use **v2** for replication and review.

| First packet \(Q\) | Distinct tails | Root-band source candidates | Height-legal and physical-floor-positive first resets | Image permits the next 24 exponent-one edges |
|---:|---:|---:|---:|---:|
| 0 | 1 | 0 | 0 | 0 |
| 1 | 27 | 0 | 0 | 0 |
| 2 | 378 | 4 | 4 | 0 |
| 3 | 3654 | 4 | 4 | 0 |
| **Total** | **4060** | **8** | **8** | **0** |

Each admitted first source is the **unique** positive representative of its reset-marker congruence in \([2^{71}+3,2^{75})\). Each admitted first packet was independently replayed by actual integer valuation, every checked canonical height \(L_0,\ldots,L_{52}\) was nonnegative, and all actual odd states through the first reset exceeded \(2^{71}\). Hence the nonempty first-packet branch is genuine within the declared relaxed root-band/open-prefix class.

All eight cases, with *0-based tail positions* indexed \(0,\ldots,26\) (repeated positions would mean several units on the same letter):

| \(Q\) | Tail excess positions | Numerical root \(x\) | \((X_{52}+1)\bmod2^{25}\) | Exact initial run of 1-edges after phase52 | First incorrect exponent phase |
|---:|---|---:|---:|---:|---:|
| 2 | (3,6) | 8042546428630509027327 | 25258520 | 2 | 54 (actual \(e_{54}=5\)) |
| 2 | (11,14) | 33272980480700645900287 | 21866124 | 1 | 53 (actual \(e_{53}=2\)) |
| 2 | (12,19) | 28496774027235739828223 | 4541072 | 3 | 55 (actual \(e_{55}=4\)) |
| 2 | (17,26) | 15925946193150698586111 | 17863452 | 1 | 53 (actual \(e_{53}=2\)) |
| 3 | (1,19,21) | 12995789906232379179007 | 14768200 | 2 | 54 (actual \(e_{54}=2\)) |
| 3 | (6,8,17) | 24636285137464716165119 | 23282652 | 1 | 53 (actual \(e_{53}=2\)) |
| 3 | (7,16,25) | 21623492397541619662847 | 20373312 | 5 | 57 (actual \(e_{57}=3\)) |
| 3 | (11,20,25) | 9442020922883080978431 | 6891892 | 1 | 53 (actual \(e_{53}=3\)) |

The necessary and sufficient condition for the *second* packet's prescribed initial 24 exponent-one edges is
\(X_{52}\equiv-1\pmod{2^{25}}\), equivalently \((X_{52}+1)\bmod2^{25}=0\).
All eight checked residues are **nonzero**. Therefore the second prescribed run fails before its tail is even reached. No Q3/height0 subclass, incoming54 repetition, R9 same-cell condition, original ARR selection or root/head special class is required to obtain this **conditional fixed-skeleton exclusion**; imposing those additional original-cycle conditions would only remove candidate roots. The conclusion does **not** apply to other reset-phase skeletons, 1–44 selected-length alternatives, or arbitrary heterogeneous source repertoires.

### Certificate interpretation and proof status

The table is a finite **exact computation**, not a purely symbolic uniform theorem or independent review. Exhaustiveness is by the weak-composition generator \`combinations_with_replacement(range(27),q)\` and the assertions of 1,27,378,3654 tails. Completeness of each source candidate is the accepted odd-terminal/reset-cylinder congruence modulo \(2^{E+2}>2^{75}\), giving at most one root-band representative. The 8 candidates are then verified by a distinct direct accelerated-map valuation calculation. The second-run contradiction is an exact modular check on **one same numerical root and its actual first image**, not a fictitious pair of independently viable packets.

The earliest possible second-run divergence among these eight occurs at phase53; the latest is phase57. The original unmodified L2 first packet fails already at valuation index50 by ELM5/04. Thus tail relocation repairs the *first* packet but **does not repair the demanded adjacent physical connector** in the finite two-packet class.

Next: obtain an independent noncoauthor audit of the 4,060-tail exhaustive generator, complete-marker modulus, first-image residues, and canonical legality. Any move to additional source locations/tails, broader root choices, or a third packet requires a new independently justified discriminator and prerecord; no such expansion has been executed.
