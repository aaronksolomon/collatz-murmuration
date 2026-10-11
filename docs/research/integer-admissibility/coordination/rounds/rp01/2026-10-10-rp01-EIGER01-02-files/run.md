# EIGER01 RP01/02 — preregistered bounded legal nonunit probe

- Date/time: 2026-10-10, America/Los_Angeles; explicitly invoked researcher with remotely verified claim.
- Question: On legally realized nonzero bridges, does the coefficientwise (3)-unit count satisfy a three-unit placement law? Do small dense/nonunit bridges defeat the isolated (3)-unit-sentinel 3-adic gap selector?
- Domain: Coprime rows `(u,z)=(8,5),(13,8),(21,13)`, (n=u+z), (D=2^n-3^u>1); maximum-root legal temporal height arrays (L_0=L_u=0), (L_t\ge0), (L_{t+1}\le L_t+a_t), and (max_t L_t\le2).
- Enumeration: Lexicographic depth-first of legal arrays; cap 50,000 *completed* legal arrays per row, and 200,000 visited DFS nodes per row; reject paths with end-condition or negative heights. No stochastic sampling, no noncoprime or negative rows.
- Predicates: Reconstruct Knight heights using (r_t=tz\bmod u); (v_r=2^{M-L_r^K}); (q_0=2v_0-v_{u-1}), (q_r=v_r-v_{r-1}). Check (i) (\#\{r:q_r\ne0,3\nmid q_r\}\ge3), at least two units in (1\le r\le z), at least one in (r=0) or (r>z); (ii) existence of nonunit impulses with just three units; (iii) maximum zero-only run immediately before a unit impulse in temporal/Knight order and graded delay (3-adic divisibility (3^{j+1}\mid q_{t-j}) for (j\le k)); (iv) bridge legality. Compute (ho(L)=\sum_t\omega_t2^{-L_t}) exactly to check arithmetic phase only on displayed examples, not to claim general zero exclusion.
- Execution: `python3 eiger01_probe.py` (Python 3 standard library). Maximum 3 rows, 50,000 accepted states/row and 200,000 DFS nodes/row, height 2; stop on limits. No installed packages, downloads, remote jobs or extensions.
- Evidence: Publish the exact executed script and `results.json` under this matching files directory, append actual counts, witnesses, limits and anomalies here. Status candidate computation only, not reviewed proof.
- Branches: (a) three-unit placement false: save first minimal legal counterexample and retract lemma; (b) it holds but selector always fires: report tested domain and larger-domain debt; (c) same-bridge nonunit witness with selector (k=0): report exact missing primitive; (d) no such witness: delimit finite nonfinding and pursue analytic nonunit construction.


## Executed outcome (append-only, 2026-10-10)

- Environment: Python 3.13.5, standard library, no package installation/network.
- Executed original source SHA256: 3eac5ba279fed0778e167556398c698b113d996b09e6f6c2d7471bbf9a26e84c. Exact script behavior is preserved in eiger01_probe.py; repository copy adds a non-executable warning in its docstring.
- Original raw results.json SHA256: 42aaa093f8ebf51850ff580523d548ef99746b7749886e4aff2dcb86568c0681; 20,998 bytes, currently local-only, downloadable from the associated conversation artifacts.
- (u,z)=(8,5): 146 DFS nodes, 81 complete bridges (exhaustive for M<=2), 80 nonzero, 56 with nonunits, 35 with exactly three 3-units and nonunits, 24 mixed nonunit/provisional depth zero.
- (13,8): 7,337 DFS nodes, 4,113 complete bridges (exhaustive M<=2), 4,112 nonzero, 3,471 nonunit, 386 mixed three-unit, 356 mixed/provisional depth zero.
- (21,13): 89,194 DFS nodes, 50,000 completed, **capped/nonexhaustive**, 49,999 nonzero, 46,809 nonunit, 288 mixed three-unit, 820 mixed/provisional depth zero.
- All enumerated nonzero legal bridges obey the 3-unit placement conjecture; this finite check is independent neither of source IA-R2.26 nor FUJI01's overlapping proof.
- **Anomaly/disposition:** The originally executed program computed the provisional selector on plateau-indexed q_{r_t}, whereas RBN-R8 requires the coefficient at actual exponent r_t, i.e. c_{r_t}=q_{u-r_t} for nonzero r_t. Therefore all provisional depth counts are noncanonical diagnostics and **MUST NOT** be cited as C2/RBN-activation evidence. The repaired source-consistent audit is preregistered separately as EIGER01/03 and its results are in the matching 03-files. No alteration was made to the original executed source/output.
