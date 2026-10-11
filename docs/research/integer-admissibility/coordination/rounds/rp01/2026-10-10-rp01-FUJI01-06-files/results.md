# FUJI01/06 — bounded analytic-generator audit and exact prefix certificates

- **Status:** completed exact bounded pilot, 2026-10-10 America/Los_Angeles; **unreviewed computational evidence**, not an asymptotic theorem or positive integer-cycle witness.
- **Prior authorization/preregistration:** [run.md](run.md), remotely present and verified before computation. Standard-library Python only; eight predeclared cases (four rows × ascending/descending deterministic gadget placement), no searches, installs or external jobs.
- **Executable source:** [rp01_fuji01_bounded_joint_probe.py](rp01_fuji01_bounded_joint_probe.py); command \`python3 rp01_fuji01_bounded_joint_probe.py\` from this directory writes [results.json](results.json). A portability-only correction changed the output destination from the runtime-specific \`/mnt/data/...\` to the script's own directory, and an exact rerun produced identical parsed data.
- **Hashes of executed portable local source and raw run output:** source SHA-256 \`21372aafb6cc57921d7fcae31bef334ab2160619d83e23ee5ce8541401a30a65\`; raw JSON SHA-256 \`3263aee9b4b5837bcb4f8c48dbb5a7dbd0ae29dec353cb5a31f48cb4faf0f904\`. The published normalized JSON contains the same eight parsed records and may have different whitespace/trailing newline bytes.
- **Evidence checks:** canonical \(Q_L^\mathrm K\) coefficient indexing by \(q_r\) at exponent \(u-r\); the protected two high-depth edges and each gadget depth-one edge; exact legality and cyclic gaps; \(\rho(L)\) and \(\rho_\mathrm{mech}\) as big integers; and an independent \(R_B\equiv \rho(L)D^{-1}\pmod {2^B}\) check for the original word/root.

## Eight exact finite outcomes

All eight cases have legal \(L\), \(g_{\max}=2\), maximum cyclic zero-gap run \(3\), correct protected high-rank coefficients, at least the requested number \(N=\lfloor u/250\rfloor\) of distinct internal \(v_3=1\) nonunit coefficients, and nonzero \(\rho(L)\bmod D\). Both deterministic placement policies passed every geometric assertion and failed the dyadic entrance ceiling.

| \((n,u,z)\) | \(d\) | \(H,\ T,\ U\) | \(N\) | Actual internal \(v_3=1\) count | \(\lfloor m_{\rm mech}\rfloor\) | \(B,\ R_B\) | First strict failure \((b,R_b)\) |
|---|---:|---|---:|---:|---:|---|---|
| (485,306,179) | 53 | 6, 19, 25 | 1 | 20 | 72,058 | 17, 127,471 | **17, 127,471** |
| (1600,1009,591) | 70 | 6, 19, 25 | 4 | 26 | 452 | 9, 495 | **9, 495** |
| (3197,2017,1180) | 935 | 54, 183, 237 | 8 | 172 | 5,356 | 13, 4,591 | **14, 12,783** |
| (4757,3001,1756) | 323 | 18, 60, 78 | 12 | 78 | 1,973 | 11, 495 | **13, 4,591** |

The first strict failure is the least inspected \(b\ge B\) with \(R_b>m_{\rm mech}\); the reported integers \(R_b\) all exceed \(\lfloor m_{\rm mech}\rfloor\), hence exceed the actual real \(m_{\rm mech}\). Exact modular cross-checks passed in all eight cases. The requested gadget count was feasible in all eight cases.

Normalized exact rooted loss \(\Delta/\rho_{\rm mech}\), given as decimal approximations, ranges across the ascending/descending policies as follows: 0.066097–0.066294, 0.018596–0.021559, 0.115356–0.115847 and 0.024804–0.026845 in the table's row order. See JSON for each separate policy and exact recorded decimal. The rows after the first are near-critical **controls**, not claimed upper convergents; these figures establish no asymptotic frequency.

## Stronger post-audit finite consequence: whole fixed-prefix completion classes reject

**FUJI-PFX-finite (exact computer-certified scoped claim).** For **each of the four declared rows**, take the exact initial selective-ascent prefix of the smooth bounded-run high bump, through temporal phase \(T\), with the \(H,T\) values in the table. Then **every positive maximum-root legal continuation of that SAME temporal height prefix** is integer-inadmissible on that row:
\[
\boxed{D\nmid\rho(L')\quad
\text{whenever }L'_0,\ldots,L'_T
\text{ equal this fixed high-bump prefix}.}
\tag{FUJI-PFX-finite}
\]

**Reason.** For the four rows, the displayed first violating physical-prefix lengths are respectively \(b=17,9,14,13\), all strictly less than their corresponding \(T=19,19,183,60\). The first \(T\) temporal heights fix \(g_0,\ldots,g_{T-1}\); hence they fix the original binary parity word at least through physical step \(T\) (actually through \(j_T=T+\sum_{t<T}g_t\ge T\)). Therefore the first \(b\) parity bits and the resulting *same-root* residue \(R_b\) are **identical for every possible later legal completion**, not just the two selected gadget lists.

For a genuinely integer-admissible word, CRF-F2 gives a positive integer entrance \(x_0=\rho(L')/D\) in that parity cylinder, while CRF-R1 gives \(x_0\le \rho_{\rm mech}/D=m_{\rm mech}\). But \(x_0\equiv R_b\pmod{2^b}\) and \(0\le R_b<2^b\) require \(x_0\ge R_b\), contradicting each exact certificate \(R_b>m_{\rm mech}\). No assumption is made about the later gadget placement, the number of later nonunit impulses, or a prime factorization of \(D\). These are four **finite row/prefix class exclusions**, not a uniform asymptotic claim about every bounded-run legal bridge.

**Method implication.** Merely moving or adding late gadgets cannot repair these four fixed early smooth-ascent prefixes. A serious attempt to meet the known small-root cylinder must redesign the **early prefix** itself, preserving the canonical root and distinguished \(D\)-repayment; selecting a different suffix on a fixed invalid prefix is not a stronger test.

## Boundary and continuation

The geometric pilot is successful in all eight declared cases; the exact integer-target/cylinder gate fails in all eight. This is evidence that **bounded odd and even run lengths do not by themselves guarantee dyadic address compatibility**. The analytical infinite-family legality proof remains separate from these four finite computations. The finite class-level rejection is stronger than a zero hit-rate claim, but provides no coverage of other prefix types or unbounded rows.

Priority successor: seek a nonempty family of original canonical legal words with **explicitly bounded dyadic prefix residue** \(R_B\le m_{\rm mech}\) and simultaneously dense nonunit/high-depth signature, then test the full-\(D\) distinguished repayment on that same word. Or prove a uniformly quantified early-address obstruction for a precisely declared generator class. Do not reinterpret eight failures as random independence or generic cycle exclusion.
