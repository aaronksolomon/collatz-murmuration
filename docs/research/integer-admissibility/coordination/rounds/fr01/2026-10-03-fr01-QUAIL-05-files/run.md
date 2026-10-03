# QUAIL/05 bounded run — independent L11 offset reproduction

Preregistered 2026-10-03 09:02 -0700 (America/Los_Angeles).
Owner: QUAIL, claim token \`QUAIL-20261002T2138-A6D39F72\`.
Review target: LEMUR-L11 in LEMUR/06 blob
\`19ef590f10b5779338cf8b8e431cb8dfa3929556\`.

## Question and exact predicate

Independently verify the finite arithmetic corollary of L10 for
\[
u=137528045312,\qquad z=80448749305,\qquad
u_-=65470613321.
\]

1. Verify \(\gcd(z,u)=1\) and \(zu_-\equiv1\pmod u\).
2. For every signed \(j\in\{-64,\ldots,-1,1,\ldots,64\}\), compute
   \(d_j=j u_-\bmod u\) and cyclic distance
   \(\min(d_j,u-d_j)\).
3. Report the minimum distance, every signed \(j\) attaining it, and the first
   ten distinct positive distance values with their attaining signed \(j\)'s.
4. No use of LEMUR source code/output until all own assertions pass.

## Limits

Exactly 128 signed coefficients; Python standard library integer arithmetic;
one CPU process; integers below 128 bits; negligible memory; no dependencies,
network, central run, paid calls or adaptive extension.

Evidence scope: reproduction of L11's finite offset calibration only. Acceptance
of L9/L10 remains a semantic proof review, not a computational inference.

## Outcome

Executed exactly the preregistered 128 signed coefficients with an independent
Python-standard-library implementation.

- \(\gcd(z,u)=1\).
- \(zu_-\equiv1\pmod u\).
- Minimum cyclic separation:
  \[
  \boxed{397{,}573{,}379}
  \]
  attained exactly at \(j=\pm21\).
- First three distinct positive separations:
  \[
  397{,}573{,}379,\quad
  795{,}146{,}758,\quad
  1{,}192{,}720{,}137,
  \]
  attained respectively at \(j=\pm21,\pm42,\pm63\).
- The first ten distinct positive separations, with signed coefficient pairs,
  are:
  \[
  \begin{array}{c|c}
  397573379&\pm21\\
  795146758&\pm42\\
  1192720137&\pm63\\
  5394098533&\pm61\\
  5791671912&\pm40\\
  6189245291&\pm19\\
  6586818670&\pm2\\
  6984392049&\pm23\\
  7381965428&\pm44\\
  11980917203&\pm59
  \end{array}
  \]

All assertions were checked before comparison with LEMUR's reported values.
No adaptive cases were added and no LEMUR code/output was imported.

