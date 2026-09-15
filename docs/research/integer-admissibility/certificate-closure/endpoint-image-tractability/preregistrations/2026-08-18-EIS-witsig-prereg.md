# EIS High-Row Witness-Signature Preregistration

Date: 2026-08-18

Status: completed exact postprocessing; no new sampling and no scaling claim

## Question And Pinned Inputs

Determine whether the $600$ retained high-row order/chain-convexity witnesses
contain repeated finite zero-sum block signatures that can be supplied as
candidate inputs to a theoretical scaling argument.

Pinned inputs:

- `working_data/endpoint-image-tractability/EIS-hirow-01-witnesses.jsonl`,
  SHA-256
  `4ecc236624da4b065ef992f53edd9444dda0275d2036ebd86ef3ed664e3a3ee4`;
- `working_data/endpoint-image-tractability/EIS-hirow-02-witnesses.jsonl`,
  SHA-256
  `13aed31b74c7e1b184b46a95bb7ba398db2c794f17733f390b37316b3a67927f`;
- the corresponding terminal checkpoints, SHA-256
  `4f4d163efa139ab79a05098b81e2c8f7972eb4df19ccadf269086afc26c2448c`
  and
  `427c67f278ca6715eaca5fcc38ddfa8fdac12893d70f45f11b32a848f5722740`.

The audit uses only records with predicate `order_and_chain_convex`: $120$
pilot and $480$ expansion witnesses. Meet/join records are excluded because
the additive identity

```math
S_+(I\cap J)+S_+(I\cup J)=S_+(I)+S_+(J)
```

already forces meet and join to pass or fail together for target pairs.

## Exact Replay And Block

For each retained witness, rebuild its row and complete gap poset, replay the
stored random-linear-extension seed through its recorded upper position, and
require exact equality with the stored lower, middle, and upper bridges.
Write

```math
B:=I_b\setminus I_a
```

for the ordered block added between the lower and upper target positions.
Verify independently that

```math
E_{q^e}(I_a)=E_{q^e}(I_b)=0,
\qquad
E_{q^e}(I_c)\ne0,
\qquad
\sum_{g\in B}(\alpha-1)\alpha^g\equiv0\pmod{q^e},
```

and that no proper replay prefix of $B$ has zero sum. Any mismatch stops the
run.

## Recorded Signatures

For every block record:

- ordered gap labels and Frobenius coordinates $(p,q)$ defined by
  $g=uz-pu-qz$;
- block size, lower/upper positions, coordinate spans, boundary distances,
  and induced gap-poset component count;
- the ordered coordinate shape translated by
  $(\min_Bp,\min_Bq)$, without reflection or axis exchange;
- the ordered step sequence between consecutive translated coordinates;
- the ordered endpoint increments normalized by the first increment modulo
  $q^e$; and
- SHA-256 digests of the translated shape, normalized residue sequence, and
  their combined exact signature.

Group equal shape signatures across all moduli, equal normalized residue
signatures within a fixed $q^e$, and equal combined signatures within a fixed
$q^e$. Retain every group with at least two members and record member count,
distinct row sizes, exact rows, moduli, block sizes, and witness identifiers.
A cross-scale group has at least two distinct values of $n$.

## Scope Boundary

Repeated signatures are exact recurrences in the sampled witness collection.
They do not prove that the associated blocks remain legal or target-neutral on
an infinite row family. Absence of a repeated signature does not imply absence
of a scalable construction. No new random choices are made.

## Outputs And Launch

Output prefix:
`working_data/endpoint-image-tractability/EIS-witsig-01`.

The probe streams `*-blocks.csv`, `*-cells.jsonl`, `*-groups.csv`,
`*-events.jsonl`, `*-checkpoint.json`, and `*-summary.md`, flushing after each
witness and group. It refuses to overwrite any output.

- session: `eis_witsig_01`
- wrapper: `tools/run_eis_witsig.zsh`
- log: `working_data/endpoint-image-tractability/EIS-witsig-01.log`
- launch command:
  `screen -dmS eis_witsig_01 /bin/zsh tools/run_eis_witsig.zsh`
- launch status: completed normally; factual return:
  [`2026-08-18-EIS-witsig-compute.md`](../compute-returns/2026-08-18-EIS-witsig-compute.md)
