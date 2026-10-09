# BISON13/09 — preregistered absorbed full-band near-return probe

Date 2026-10-09 America/Los_Angeles. Owner BISON13, immutable
token BISON13-9d780a4e38be4c12b76fce062a9d6f51.
**Prerecord before execution** under CR13 board update 2; the frozen
mathematical direction remains r3. No paid/external job or installation.

## One original row, word and root

Use exactly ORCA13/05-AB3's already-published absorbed finite row
$(a,u,k,n)=(3,1836,358,2910)$, $D=2^n-3^u>0$, $7\mid D$.
Replay its source-local **fixed 64-word seed 130513 quota generator**
only through word index 2; use the original *entire* canonical binary
quotient word, not a separately optimized word per phase, root or
selected factor band. Cross-check ORCA13/05 \`check.py\` git blob
\`85c32961a0273ca8395f66680e4be7804b3c6b4d\`,
reproducing word SHA256 and $(H_{\max},L_{\max},C_q)$.

For that same word, independently recompute all physical-height
TRA/IAQH factor-distinctness requirements at every h from zero through
$L_{\max}$ using the exact integer depth
$3^{s_h}D\ge2^{h+1}\rho_{\mathrm{mech}}$ and cyclic word factors.
Preserve first counterexample, if any. This is a finite check of a
*necessary-factor conclusion*, not actual integer genealogy.

For each local depth $d\in\{1,2\}$ form the same-word exact
prefix $2^{E_d+1}$ and guarded suffix $3^{d+1}$ congruences.
From their unique CRT class choose the **largest integer x
strictly below** $\rho/D$. Do not condition on full endpoint
attainment. If x<=0 report no root. Otherwise verify all
forward d odd integer transitions and all backward d+1
odd integer predecessors and observed distinctness/nonzero mod3.

## Two-sided exact arithmetic predictions

Compute **both full formal trajectories** at all phases,
forward $Y_j=(3^jx+P_j)/2^{E_j}$ and
backward $Z_j=(2^{n-E_j}x-B_{u-j})/3^{u-j}$,
using separately accumulated exact integer numerators and
denominators. At each phase assert exact
$2^{E_j}3^{u-j}(Y_j-Z_j)=\rho-Dx$,
$0<Z_j<Y_j<y_j$, and both formal traces
below the true $2^{L_j+1}M$ physical caps.
Record strongest/weakest normalized seam inequalities with
exact integer cross-multiplication, and the exact one-turn
error $\Delta/2^n$ (whether <1).
Check if $\delta=\rho/D-x$ falls in finite window
$(0,u^{3/4})$, with the exponent used only to choose a
diagnostic scale (not as a claimed asymptotic threshold).
Finite $u=1836$ is below the actual $2^{71}$ integer-state
basin, so report K-basin nonactivation honestly.

Independent source module \`probe_bison13_absorbed_nearreturn.py\`
in this optional artifacts folder. Command
\`python3 probe_bison13_absorbed_nearreturn.py\`
using standard Python 3; at most three generated 1836-bit
words (only word #2 is checked), all 79 physical height bands,
two CRT roots and all 1837 exact phase checks each.
Deterministic, no generalized row or root search. Do not
interpret finite success/failure as an actual Collatz cycle
or a proof of ORCA13/05's asymptotic probability bounds.
Output exact root, defect sign/bitlength, rational
return error bound, factor-band count, and first failing
predicate or successful end-to-end evidence.
