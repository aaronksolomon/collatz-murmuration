# BISON10 NI-repair — Algebraic countercontrol and exact genealogy refinement

Registered 2026-10-02 before execution. Owner BISON10. This follows an ANALYTIC construction, not an enlargement or continuation of the capped NI-1 subset search.

## Fixed algebraic witness

The known FALC product selection is (11,17,247,371,557) with exponents (1,2,1,1,3). Two exact pair replacements preserve the product of forced-successor ratios:

- (11,17) -> (7,121), both ratios 13/11, total binary exponent 3.
- (371,557) -> (1855,253), both ratios 209/371, total binary exponent 4.

The second follows from (5a-1113)(5b-1113)=16*371*209 by selecting factors 8162 and 152. The resulting explicit candidate is S=(7,121,247,1855,253). Verify actual successors, exact product, no literal incidence, distinct sources/images, induced (n,u), legal fixed-gap profile, and maximum compatible incoming depth. This one candidate lies within NI-1's original source ceiling; its analytic derivation does not use unvisited search nodes.

Also verify the intermediate same-root control T=(11,17,247,227,11501), produced by using factors 22 and 56392 in the same second rectangle. It should retain the original exponents and depth-two incoming residues, while having only the root-to-phase-one literal edge. These are fixed claims to check, not guessed success labels.

## New strengthened discriminator

Fix T, root 11 and the same exponent word. Test only pair replacements of coordinate 1 with coordinate 2, 3 or 4 (zero-based indices). No root change or other coordinates are permitted. Each pair has the same successor-ratio A/B and same total exponent m as its original pair. Enumerate its exact divisor equation

  Dpair = 2^m A - 9 B > 0,
  (Dpair*x - 3B)(Dpair*y - 3B) = 2^m A B.

Enumerate every positive divisor of the right side, then check integral positive odd 3-free reconstructed sources and their EXACT INDIVIDUAL exponents. For each full selection retain exact product, source/image injectivity and calculate all phase seam errors. A depth-k incoming genealogy holds exactly when every seam error is divisible by 3^k, by the cyclic modular-uniqueness argument already used in FALC F6. Record incidence count and maximal k. Specifically test whether a root-fixed depth-two zero-incidence repair exists in these three finite families.

This does not impose CBR height ceilings or the external basin floor; report their first failures rather than asserting full-prior feasibility. The distinction is the purpose: product-only nonincidence versus same-scaffold incoming genealogy. No actual cycle or row exclusion follows.

## Limits and deterministic behavior

One CPU, Python standard library, no network/install/solver/randomness. Fixed two supplied witnesses plus exactly three pair-rectangle families; at most 5000 divisor candidates total; 2000000 elementary arithmetic operations; 10 seconds internal wall time; 256 MiB memory; all computed integers <=256 bits; output <=8 MiB. If any cap is reached, mark that family's coverage incomplete. No mutation chain or breadth-first enlargement.

Factor only the reduced ratio numerator and denominator of each fixed pair, using trial division; combine their factorizations with 2^m. No factoring of large unspecified integers is necessary. Checkpoint after each pair family. Save every surviving reconstructed selection in the compact output, including failed genealogy/nonincidence flags.

Code: `code/repair.py`.
Output: `results/repair.json`.
Local command: `python3 -S repair.py --output /mnt/data/bison10-wave3/repair.json`.

Outcome: a verified fixed countercontrol refutes only the product-only incidence implication. A successful depth-two repair refutes that stronger intermediate implication. Exhaustion of the three families merely classifies those three exact repairs; it is not an impossibility theorem for other same-root selections.
