# FALC7/02 bounded run — future-11 CRT offset scan

**Preregistered:** 2026-09-29 18:36 -07:00.  
**Owner:** FALC7/02.  
**Purpose:** test whether F4's exact least-positive CRT offsets across binary incoming factors preceding a fixed future \(11\) show a useful aggregate capacity pattern beyond the scalar transported-P5 threshold. This is exploratory evidence only.

## Domain and predicate

For each \(0\le k\le14\), enumerate all \(\alpha\in\{0,1\}^k\).

1. Compute the exact CBR-R20.5 endpoint residue \(a_\alpha\bmod 3^k\) from the fixed incoming exponent word.
2. Combine it by CRT with the exact future-\(11\) center condition \(x_t\equiv1\pmod{32}\).
3. Record the least positive representative \(c_\alpha\) modulo
   \[
   Q_k=32\cdot3^k.
   \]
4. Check whether the \(2^k\) residues are injective.
5. Record coarse offset distribution and the exact aggregate number of positive state slots below common ceilings
   \[
   B/Q_k\in\{1,1.1,1.25,1.5,1.75,2\}.
   \]

The scan does **not** enumerate Collatz zeros, claim legal realization, or vary a root to satisfy independent gates.

## Command / limits / environment

Run the exact script \`code/future11_offset_scan.py\` under CPython 3 with standard-library exact integers only.

Limits: \(k\le14\), at most \(2^{14}=16384\) words at one depth and fewer than \(32768\) total words. No network, dependency installation, randomness, paid service, or external model call.

## Intended evidence

Use the output only to choose or falsify a prospective analytic aggregate-offset lemma. Any retained mathematical claim must subsequently be proved symbolically. A finite pattern is not promoted to a theorem.

## Outcome

Completed successfully. Terminal count: \(32767\) binary words through \(k=14\); all injectivity assertions passed. Compact output is preserved in [outcomes/future11-offset-summary.md](outcomes/future11-offset-summary.md).

The scan showed broad offset spread and motivated the exact-capacity formulation F5. It is calibration only; F5.1–F5.14 are proved symbolically and do not rely on the finite pattern.
