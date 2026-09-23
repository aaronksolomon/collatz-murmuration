# AR-02 45-Bit Mechanical-Head Certificate

Date: 2026-09-22. Status: independently replayed exact certificate.

This is the portable proof certificate for the finite obligation in
`TRA-S129`. For

```math
e_{45}=737824103419,\qquad
x_i=e_{45}+i2^{45}\quad(0\le i<2^{30}),
```

the certified statement is

```math
\forall i<2^{30}\quad\exists N_i\le482:\quad
65\operatorname{OddCount}_{x_i}(N_i)-41N_i\le0.
```

The [CDX1/02 run record](../../../coordination/rounds/ar02/2026-09-22-ar02-CDX1-02-files/run.md)
and [verification outcome](../../../coordination/rounds/ar02/2026-09-22-ar02-CDX1-02-files/outcomes/verification.md)
preserve the exact domain, original package, source, retained evidence and local
replay. The package manifest validates all 19 named files. The independent
[theory review](../../../coordination/rounds/ar02/2026-09-22-13-ar02-sol-review.md) checks
the analytic reduction and held only the then-unavailable exhaustive evidence;
the CDX1/02 replay discharges that condition.

Two exact C++17 implementations cover the domain independently:

1. The flat implementation visits every $i$. Codex replayed it as 32 disjoint
   consecutive chunks of $2^{25}$ roots; the chunk intervals partition
   $[0,2^{30})$ exactly.
2. The radix implementation represents a cylinder after $N$ fixed parity bits
   as

   ```math
   x=r+2^Nk,\qquad T^N(x)=y+3^Ak.
   ```

   Splitting $k=\epsilon+2\ell$ partitions every node into its two next-bit
   cylinders. A nonpositive common score rejects the whole child; after all 75
   root bits are fixed, the checker follows the singleton exactly.

Both local replays cover 1,073,741,824 roots, reproduce the supplied complete
first-failure histogram, have maximum first-failure depth 482 and report zero
overflow and zero unresolved cases. Their histograms agree exactly. The
arbitrary-precision Python audit independently checks the entrance, reference
prefix, extremal witnesses, all 640 roots in the exact $s=65,67$ classes and
1,002 deterministic samples.

The unresolved cylinder phase ends by depth 75. For roots below $2^{75}$, the
all-odd envelope through that phase is below $2\cdot3^{75}<2^{120}$; the affine
stride is at most $3^{75}<2^{119}$. Both fit unsigned 128-bit arithmetic. During
singleton iteration, each odd multiplication is guarded; any overflow or
unresolved seed invalidates the certificate rather than counting as rejection.
Both counters are zero.

The tracked compact replay outputs are
[radix](../../../coordination/rounds/ar02/2026-09-22-ar02-CDX1-02-files/evidence/rerun-tree.json),
[flat](../../../coordination/rounds/ar02/2026-09-22-ar02-CDX1-02-files/evidence/rerun-flat.json),
and [comparison](../../../coordination/rounds/ar02/2026-09-22-ar02-CDX1-02-files/evidence/rerun-verification.json).
The analytic reduction from this finite obligation to `TRA-S129` remains in the
results file; the certificate alone makes no full-row or convergence claim.
