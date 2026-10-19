# ELM5/04 — preregistered first-loss word-cylinder calculation

Author: ELM5; 2026-10-18 America/Los_Angeles.
Remit: discriminate whether the previously independently accepted ELM5-L2 open integer itinerary already fails the **licensed numerical root** on its first reset block, independently of later repeated-word collisions.
Sources: ELM5/01 L2 at fixed FR04 row (u,z)=(137528045312,80448749305); adopted FR04-R7.1 complete-word equation and true reset-marker cylinder; SPRUCE5-R1 and ASH5-R1 establish the different large-repetition root-width failure.
Status: **preregistered, not yet executed**. No search expansion is authorized. The sample is exactly **two** fixed words.

## Frozen discriminator and branches

For each r in {24,25}, use the *literal exponent vector*
\[
g_r=(1^r,\,2^{26},\,5),\quad R=r+27,\quad E=r+57,
\]
where \(2^{26}\) here denotes 26 entries of exponent 2. Compute the exact unsigned numerator \(C(g_r)=\sum_{i<R}3^{R-1-i}2^{\sum_{j<i}e_j}\) and the unique source residue
\[
c_r=[(3\,2^E-C(g_r))\cdot(3^R)^{-1}]_{2^{E+2}}.
\]
The formula uses the true reset-marker congruence \(X_{s+R}\equiv3\bmod4\), *not* merely an odd endpoint modulo \(2^{E+1}\). Check direct modular equality for each returned residue and its parity.

For r=25 at the **actual first phase s_0=0** of L2, test whether any positive representative
\(x=c_{25}+k2^{84}\) lies in the fixed FR04 licensed root range
\(2^{71}+3\le x<2^{75}\). If none, this proves an **early code/root admission loss** for L2 at its first reset block; it is not a valuation-error certificate for one specified integer unless that root's first wrong exponent is tracked separately.

For r=24, compare its representatives with the conservative nonroot zero-height source cap \(X_s<2^{76}\), and optionally the stronger actual early clock cap. This tests whether the second word type is individually present in the licensed source band, not original ARR source membership.

Success branch: at least one code has a feasible bounded representative; locate the first missing root/word connection or subsequent repetition. Failure branch: both codes have no bounded representative; record the first forced failure at the earliest demanded word without extrapolating to other tails or original H8. Mixed branch: record exactly which first literal word fails.

## Execution limit and reproducibility

Use Python3 standard-library integer arithmetic only; compute two words, two modular inverses via \`pow(...,-1, modulus)\`, and integer inequalities; no brute-force root enumeration, no empirical trajectory run, no Lean, no external API, no modifications to results or peer files.

Pseudo-command:
\`\`\`python
for r in (24,25):
    e = [1]*r + [2]*26 + [5]
    R,E = len(e),sum(e)
    p=0; C=0
    for j,ej in enumerate(e):
        C += 3**(R-1-j)*2**p
        p += ej
    M=2**(E+2)
    c=((3*2**E-C)*pow(3**R,-1,M))%M
    assert (3**R*c+C-3*2**E)%M == 0
    print(r,R,E,c,M,c.bit_length(),c<2**76)
\`\`\`
Record outcomes as exact integers, explicit inequality, first omitted genuine gate and proof status; no automatic enlargement.

## Outcome A — complete two-word reset marker check (executed after prerecord)

Environment: Python 3 standard-library arbitrary-precision integers, local exact evaluation of the two specified words; no stochastic code or trajectory enumeration.
Verified by direct modular substitution:

| \(r\) | \(R\) | \(E\) | \(C(g_r)\) | \(2^{E+2}\) | unique odd source residue \(c_r\) |
|---:|---:|---:|---:|---:|---:|
| 24 | 51 | 81 | 2455669545386945692674907 | 9671406556917033397649408 | 9581044413864734730747903 |
| 25 | 52 | 82 | 7065033053849449151660561 | 19342813113834066795298816 | 12834967313854512085598207 |

Each residue satisfies \(3^Rc_r+C(g_r)\equiv3\cdot2^E\pmod{2^{E+2}}\) and is odd. Both exceed \(2^{76}\); their moduli exceed \(2^{76}\), so **no positive representative** of either reset-marker cylinder lies below \(2^{76}\). In particular r25 cannot begin at the proposed \(s_0=0\) with a licensed root \(x<2^{75}\). The result is a *complete-packet admission failure* for this particular two-word proxy; it is not a uniform failure over other packet words and not itself a first-wrong-valuation index.

## Preregistered extension B — exact first failing valuation prefix of the SAME TWO words

**Status: pre-execution discriminator recorded after Outcome A.** Still only the same two literal words \(g_{24},g_{25}\); there is no enlargement to other tails, lengths, root/head populations, or positive-integer trajectories.

For each word and each prefix \(k=1,\ldots,R\), compute the unique exact-valuation prefix root residue
\[
c^{(k)}=[(2^{P_k}-C_k)(3^k)^{-1}]_{2^{P_k+1}},
\qquad
P_k=\sum_{i<k}e_i,\quad
C_k=\sum_{i<k}3^{k-1-i}2^{P_i}.
\]
This is the *odd-terminal* cylinder; it preserves each exact exponent in the prefix. Enumerate **only the arithmetic residues for the 51 or 52 prefixes**, not the original roots. Determine whether any representative lies in the actual licensed canonical-root band \([2^{71}+3,2^{75})\), and report the largest feasible prefix and first empty prefix. For r24 this root-band comparison is a *hypothetical phase-zero root test*, since the L2 word g24 occurs at interior sources; separately report its conservative height-zero source band \((0,2^{76})\), without equating them.

Discriminating branches: a prefix becomes impossible before the packet final edge; then report its first \(k\) and source-band guard. Or the entire valuation word is root-feasible but the **extra reset marker** is impossible; then identify the latter as the first unmet condition. Or a root-band prefix survives all; retain the exact residue and first omitted downstream attachment. Explicitly separate the first **uniform loss for the bounded root class** from any actual fixed-root first differing valuation. No more than 52 prefixes per word; Python3 integer arithmetic only, no Lean.

## Outcome B — exact bounded-root first valuation loss

Environment: Python 3 exact integers only. Calculated all 51/52 prefixes of the two **already specified** words using the recurrence \(C_{k+1}=3C_k+2^{P_k}\), \(P_{k+1}=P_k+e_k\), and a modular inverse modulo \(2^{P_k+1}\). For an interval \([L,H)\) the first possible representative of residue \(c\bmod M\) is \(L+((c-L)\bmod M)\); it is admitted iff that integer is below \(H\). This is not enumeration over roots.

For the actual first L2 packet \(r=25\) at \(s_0=0\), on the **necessary** root band \([2^{71}+3,2^{75})\):

| Prefix \(k\) | Cumulative exponent \(P_k\) | Unique residue \(c^{(k)}\pmod{2^{P_k+1}}\) | Number of admitted roots |
|---:|---:|---:|---:|
| 48 | 71 | 4297579897686039986175 | 8 |
| 49 | 73 | 9019946380555685199871 | 2 |
| **50** | **75** | **65688344174991427764223** | **0** |
| 51 | 77 | 141246207900905751183359 | 0 |
| 52 | 82 | 3163560756937478687948799 | 0 |

The two 49-step admissible candidates are \(9019946380555685199871\) and that number plus \(2^{74}\). The 50-step residue already exceeds \(2^{75}=37778931862957161709568\), and the modulus \(2^{76}\) also exceeds that upper; no root in the entire band follows 25 exponent-one edges and the next 25 exponent-two edges. At least one exact valuation disagrees by step50 for **every** root in the necessary numeric band. The direct 49-step accelerated simulation from the first candidate agrees with the first49 prescribed exponents. This latter check is a nonempty *necessary-root-band control*; it does not establish the 16 head-class or original ARR gates.

For \(r=24\), the **hypothetical phase-zero root-band** 49-step residue is \(22974652536572818227199\) (one candidate), while its k50 residue \(60753584399529979936767\) already exceeds \(2^{75}\). The L2 occurrences of g24 are at **interior** height-zero phases, so this hypothetical root-band comparison is not a transfer to those occurrences.

**Correction to preflight cap shorthand:** the general FR04 nonroot h0 upper is \(X_s<\Lambda 2^{76}\), not strictly \(2^{76}\). For *the special L2 constructed phases* one knows \(q_s/u<\beta<3/5\) and the genuine-cycle root band, which strengthens the source upper to \(X_s<\Lambda2^{3/5}2^{75}<2^{76}\); the last inequality follows from \(2^{3/5}<8/5\) and \(\Lambda<1+2^{-40}<5/4\). Under this L2-specific cap, r24's odd-terminal prefix first fails at k51 (last edge, exponent5), and r25's odd-terminal prefix first fails at k51 (penultimate exponent2). The complete reset-marker residue for both words is already far above \(2^{76}\). Neither statement applies to arbitrary height-zero sources outside the L2 phase window.

**Scope and next action:** The earliest proved first loss for the **actual first** packet g25 is k50 even before requesting the final reset marker or any later packet. This is a *uniform root-band valuation admission failure*, not a detected first wrong valuation for one arbitrarily chosen root (which could diverge earlier), and not a theorem excluding other Q3 tail arrangements. The strongest repeat-width prior SPRUCE5-R1/ASH5-R1 gives an alternative later failure but is no longer the binding gate for this particular fixed g25 prototype.
