# TRA-S128 Source Audit

Date: 2026-09-21. Reviewer: Codex. Status: local source reconciliation passed;
independent theory audit of the broader CE-a–CE-d return remains pending.

## Scope

This audit covers only CE-e: exclusion of
$\mathcal H=\{L:r=43,\ L_{44}=0\}$ on the `TRA-HC` domain. It compares the
returned reduction with `TRA-S113`, `TRA-S116`, and `TRA-S127` and replays the
finite evidence independently. It does not adopt CE-a–CE-d.

## Checks

1. The S113 reference physical word is `1101101101011011010`. Positions
   67–69 are `011`, and its first 70 bits have 45 ones.
2. For $r=43$ and $L_{44}=0$, the first legal departure changes that block to
   `101`, preserving the 70-bit weight. The numerator change is
   $3\,2^{67}-3\,2^{68}=-3\,2^{67}$.
3. S116 gives the unswapped entrance
   $(7005\,2^{70}-1568693)/7153$. Affine inversion through the remaining 44
   odd steps changes the entrance by
   $3^{-44}2^{67}\equiv2^{67}\pmod {2^{70}}$. Reduction gives
   $e=(5969\,2^{67}-1568693)/7153$, agreeing exactly with direct repository
   reconstruction.
4. Since $0<e<2^{70}$, the roots below $2^{75}$ are precisely
   $e+i2^{70}$ for $0\le i<32$.
5. The run's independent checker replayed the raw transition streams. The
   portable tracked checker separately reconstructs all roots and all first
   witnesses from the certificate; both accept 32 roots and 2,514 transitions.
6. `TRA-S127.4`–`.5` gives $65A_N-41N>0$ for every physical prefix of a legal
   zero on `TRA-HC`, contradicting each certified witness.

## Verdict

The narrow CE-e implication is promoted as `TRA-S128`. The result supplies an
exceptional-head exclusion only. It does not prove uniform early admission,
later persistence, a neutral child, MCC, or full-row exclusion. CE-a–CE-d need
their own dependency-closed review before promotion.
