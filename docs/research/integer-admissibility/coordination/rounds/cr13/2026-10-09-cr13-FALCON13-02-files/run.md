# FALCON13/02 bounded witness verification (prerecord)

Date: 2026-10-09 America/Los_Angeles. Author FALCON13. Explicitly active CR13 theory round; supporting local Python exact arithmetic within standing bounded-code permission. The mathematical theorem is analytic; finite checks are falsification/sanity only, not proof.

## Preregister before execution

**Domain:** upper convergent illustrative rows (u,n)=(41,65) and (306,485), D=2^n-3^u>0, a=1, k=n-u, q_t=floor(tk/u), c_t=q_{t+1}-q_t. A=ceil(u/3), B=floor(2u/3), T0={t in [A,B]:c_t=0}. Test deterministic nonempty subsets T: empty, all of T0, every other member, and its complement (do not enumerate powerset). Set H_t=1 exactly at selected times; word e_t=1+c_t+H_t-H_{t+1}; E_t=sum_{j<t}e_j. s=t=floor((log_2 u)/2) (Python integer bit_length may produce off-by-one if substituted; use floor(log2 u)=u.bit_length()-1 then floor half).

**Predicates:** canonical E_t<=m_t, H>=0, e in {1,2}, gcd(e_t-1)=1, gcd(u,k)=1, Cq=2|T|; all phase rational numerator bounds X_j>=M/2 at every j; compute first/suffix CRT residues (using formulas in FALCON13-JC1), W/M, and choose one integer x in (M/2,M) congruent CRT. Assert observed forward and backward odd history and positivity; display the minimum observed state and exact numerator residues mod D for those few H.

**Limits:** at most 4 words per 2 rows, 306 odd-cycle phases per word; at most 5,000 iterations of 306-term big-integer sums, integer bit length ~1000, no enumeration of whole family; Python stdlib only, 15-second local compute budget, abort with explicit partial counts if exceeded. No installs/external/paid model calls or repository mutation from the code. After execution append exact output and reproduction snippet to this file.

**Potential falsifiers:** central zero sites can be consecutive, e not binary, Cq not 2|T|, canonical/root bounds fail, CRT has no root in window on illustrated rows, backward formula fails, the row is not an upper rational approximation. Any counterexample stops promotion and corrects the mathematical proof. For small rows the basin K>2^71 cannot be met; the proof promises it only asymptotically.
