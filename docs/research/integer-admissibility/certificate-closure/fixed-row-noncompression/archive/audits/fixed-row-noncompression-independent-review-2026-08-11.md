# Fixed-Row Noncompression Independent Review

Date: 2026-08-11

Status: completed theorem-scope and computational reproducibility audit

## Scope

This review checks the Direction 10 noncompression boundary against
`IA-R1.3`, `IA-R2.27`, `SDP-R18.9`, `SDP-R18.13`, `SSR-R1`--`SSR-R5`,
`SSR-E1`, and `SZA-E1`. It does not reassess every historical IA theorem or
claim an impossibility theorem for fixed-row analysis.

## Theorem Findings

1. `SSR-R4` is correct in its stated coprime positive-row context. Since
   $D=2^n-3^u$ is odd, multiplication by every power of $2$ is an
   automorphism of $G\cong\mathbb Z/D\mathbb Z$, so a tower cut preserves
   additive order. This excludes cokernel-order descent only; it does not
   exclude induction using legal tail geometry.
2. `SSR-R5` is correct. The coarea identity gives

   ```math
   B(L)=2\operatorname{rise}(L),
   ```

   and a rooted legal bridge reaching height $H$ requires at least $H$ unit
   rises. Hence $B(L)\ge2H$ and every activity set
   $X\subseteq\{1,\ldots,H\}$ has $|X|-B(L)\le-H<0$. This closes the declared
   ordinary unit-capacity one-event-per-level charge, not every weighted,
   multiplicity-bearing, or terminal-only charge.
3. The mask-chain and flat-core zero-fiber statements are compatible:
   `SSR-R3.4` and `SDP-R18.13` give equivalent closure tests for the same
   legal bridge in their common coprime positive-row scope.
4. One scope correction was required. `IA-R1.3` proves that the transfer
   cokernel is cyclic. Therefore an additive modular observable which is
   unchanged by adding transfer-image elements factors through that cyclic
   cokernel. It does not follow that every additive or local bridge statistic
   factors through the endpoint class. Direction 10, the 2026-08-10 claim
   audit, State Packet 12, and the active $10^{20}$-bound prompt now state
   the transfer-invariance hypothesis explicitly.

No other theorem-level error was found in the claims used directly by
Direction 10.

## Computational Verification

The focused tests completed successfully:

- `uv run pytest tests/test_probe_ssr_quick_fail.py -v`: $3$ passed;
- `uv run pytest tests/test_probe_sza_fourier_inverse_envelope.py -v`: $4$
  passed.

Two clean detached reruns were made without overwriting the original data.
The rerun SSR bridge, row, QF0-witness, and QF1-worst CSVs are byte-identical
to the promoted 2026-08-09 files. The rerun SZA calibration and held-out
frontier, envelope, and row CSVs, together with the calibration selection
JSON, are also byte-identical to the promoted files.

The SZA rerun used the following immutable input hashes:

| Input | SHA-256 |
|---|---|
| pilot bridges | `3999663639f23b148032517314f5f174063afbc38f2602e102f9107f9911ab6c` |
| pilot spectrum | `ecf49c3969ad870a400a3450e385c7e7f1fa5bb0afc1c15635116b6ec46a7428` |
| $(18,11)$ bridges | `92dbfac7fc49f1d0aa38e4ed8bb3857e27c184238dc087d0289a5ce0b1043d05` |
| $(18,11)$ spectrum | `abd9ba122a7ee2c34236fd6f8e68b9ba4147cbf6333db97c152d262fca104b64` |
| $(21,13)$ bridges | `a35ca8475543e5824a4302bff6bd762a56a270c58f9945eef005bc645c641cc5` |
| $(21,13)$ spectrum | `3a1810e9c942d5583347ad78425d8536f3733b2b7e311755f8abd38320c7e8f3` |

The exact rerun artifacts and commands are indexed in
`working_data/fixed-row-noncompression/noncompression-verification-summary-2026-08-11.md`.

## Remaining Evidence Boundary

The reruns verify reproducibility of the promoted finite outcomes under the
reviewed implementations and source inputs. They do not independently prove
the implementations correct in a formal-verification sense, and the finite
panels do not support asymptotic extrapolation. Direction 10 correctly treats
the broader closure as a strategic stopping decision rather than a theorem
that all fixed-row or Fourier proofs are impossible.
