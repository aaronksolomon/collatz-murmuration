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
