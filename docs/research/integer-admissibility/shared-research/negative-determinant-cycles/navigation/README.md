# Negative-Determinant Cycles

Status: contained contrast and direct-obstruction thread; second research
round complete

Opened: 2026-07-30

This workspace studies integer cycles on rows

```math
D=2^n-3^u<0
```

as exact countermodels and sign audits for the positive integer-admissibility
program. It does not propose negative-cycle classification as a new IA
direction.

## Documents

- [`negative-determinant-cycles-work.md`](../work/negative-determinant-cycles-work.md)
  — append-only seed and research ledger.
- [`negative-determinant-cycles-results.md`](../results/negative-determinant-cycles-results.md)
  — standalone proved/imported NDC-R1--NDC-R10c results.
- [`negative-determinant-ctf-sign-audit.md`](../archive/audits/negative-determinant-ctf-sign-audit.md)
  — hypothesis-exact audit through the structural CTF-R15--CTF-R17 layer.
- [`brox_direct_n20_20260731_summary.md`](../../../../../../working_data/negative_determinant_cycles/brox_direct_n20_20260731_summary.md)
  — exact finite size-versus-residue census with raw-data and log links.
- [`negative-direct-obstruction-snapshot-2026-07-31.md`](../prompts/negative-direct-obstruction-snapshot-2026-07-31.md)
  — compact self-contained theory-agent handoff; prepared, not submitted.
- [`negative-direct-obstruction-snapshot-2026-07-31-provenance.md`](../prompts/negative-direct-obstruction-snapshot-2026-07-31-provenance.md)
  — local audit links for that handoff; not part of the submission.

## Completed Outcome

The thread establishes:

1. the bridge Green inverse has the coordinatewise sign of $D$ on every
   nonzero nonnegative source;
2. negative cycle magnitudes solve
   $\mathsf A_a^{\mathrm{br}}\mu=-v^{\mathrm{temp}}(L)$;
3. cap descent survives after this source orientation;
4. after negating the literal signed-peel states, the first-return circuit
   becomes an exact negative-source circuit with reversed pins and extremal
   inequalities;
5. the magnitude digit alphabet is $[-4,2]$, while the unsigned positive
   source has the universal debt $-\mathsf A_a^{\mathrm{br}}\mathbf1$; and
6. the $-5$ and $-17$ cycles provide exact height-zero and cap-primitive
   certificates, while the two proper $-17$ cap classes have maximal
   additive order and exact dyadic shadow period $138$;
7. the signed odd-gap and descent-compressed source models give a complete
   cap-free candidate language and a direct size/residue obstruction;
8. classical low-descent results leave only $-1,-5,-17$ for
   $\delta\le2$, so every new negative cycle must have at least three
   positive-gap sites; and
9. the exact census through binary length $20$ size-excludes $13{,}769$ of
   $16{,}100$ primitive negative necklaces and retains only those three
   cycles after exact source divisibility.

The unresolved core is now precise: prove high-descent source nonattainment
by forcing some descent source below $|D|$, forcing a nonzero residue modulo
$|D|$, or excluding the resulting integral quotient dynamics. The same
cap-free residual language transfers to positive cycles, but no uniform
high-descent theorem is currently proved.

The subsequent
[`signed-descent-polygon`](../../../descent-completion/signed-descent-polygon/navigation/README.md) workspace
proves that this descent source, the lifted-height character, the bridge
character, and the Knight boundary are unit-equivalent coprime
presentations. It also closes the full primitive negative height-zero branch;
this workspace remains the source authority for the negative sign audit and
specimens.
