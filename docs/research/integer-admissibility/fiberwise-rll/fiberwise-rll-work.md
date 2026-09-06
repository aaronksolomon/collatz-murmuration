# Fiberwise RLL — Work Ledger

Date opened: 2026-09-05

Status: active append-only local research ledger

## Seed Context

This workspace studies the interaction between the proved coprime
$\rho$-local-ladder ascent graph and canonical bridge endpoint fibers. The
primary domain is $0<z<u$, $\gcd(u,z)=1$, and $D=2^{u+z}-3^u>1$.

Imported facts are `RLL-R2`, `RLL-R3`, and `RLL-R5`, the canonical endpoint
coordinates $\operatorname{EndRes}_D(L)$ and $\operatorname{Zero}_D(L)$,
`EIS-R35`--`EIS-R36`, and the reviewed finite control `CTF-E22`. An RLL path
is an ambient comparison path; its intermediate words are not assumed
integer-admissible.

Current direction:
[`fiberwise-rll-directions.md`](./fiberwise-rll-directions.md).
Current compute companion:
[`FRLL-CDIR-01`](./compute-directions/FRLL-CDIR-01.md).

## Entry 1: Coprime Graph And Endpoint-Return Scope Adopted

**Date:** 2026-09-05

**Status:** user-authorized workspace repair and compute-program design; no
probe outcome

The initial direction was repaired around the theorem actually available in
the primary domain. `RLL-R5` already gives an improving unit transfer from
every nonmechanical coprime necklace; strict $\rho_{\min}$ ascent and the
unique mechanical maximum therefore define a finite directed acyclic graph
with one sink. The open object is quantitative rank and endpoint-fiber
coupling, not coprime total ascent.

Rooted-word, necklace, bridge, and endpoint types were separated. In a common
root, one RLL unit transfer changes the numerator by a signed
$\{2,3\}$-unit $\pm2^a3^b$. Since $\gcd(D,6)=1$, a single RLL edge cannot
join two full-zero vertices. The local meaning of *fiberwise* is consequently
a path of length at least two whose endpoints have the same canonical
endpoint residue while intermediate vertices may leave that fiber.

The canonical rooted residue $\operatorname{EndRes}_D(L)$ and the flat ideal
endpoint $E_D(I(L))$ were retained as distinct labels. `EIS-R6` makes them
fixed-unit equivalent on each row, so their zero sets and equality-fiber
partitions agree. This permits the established flat-endpoint collision
catalogs to serve as exact RLL return controls without identifying the two
coordinate values.

The repaired outcome tree treats directed return, chainwise transversality,
ideal containment, target aliases, transcript reconstruction, non-firing
zero calibrations, and conditional severity as distinct branches. Severity
now opens only after a proved zero-inclusion statement. Program-level debt
names and active-epoch pointers were removed from the constituent workspace.

`FRLL-CDIR-01` records the first adversarial compute sequence: audit the
smallest certified prime repeated-endpoint row, then conditionally audit the
first certified row with comparable repeated endpoints. Concrete runs remain
unauthorized until their local preregistrations are reviewed.

## Entry 2: Prime Control Contains An Incomparable RLL Return

**Date:** 2026-09-05

**Status:** completed exact probe outcome; dispositions `FRLL-C0P`,
`FRLL-C1R`, `FRLL-C1DX`, and `FRLL-C1GA`

The complete row $(n,u,z,D)=(21,13,8,502829)$ contains $9690$ vertices,
$50388$ legal oriented transfers, and $41546$ improving RLL edges. All
representation, row-unit endpoint, `RLL-R3`, signed-monomial, acyclicity, and
unique-mechanical-sink checks passed.

One of the two certified equal-endpoint pairs has the shortest directed path

```math
[w_{902}]\longrightarrow_{\mathrm{RLL}}^{15}[w_{5900}],
```

with

```math
\rho(w_{5900})-\rho(w_{902})=4D,\qquad
\operatorname{EndRes}_D(L_{902})
=\operatorname{EndRes}_D(L_{5900})=309022,\qquad
E_D(I_{902})=E_D(I_{5900})=1898.
```

The endpoint ideals have cardinalities $19$ and $5$ and are incomparable.
Thus (FRLL-DIR.11) and return-alone containment both fail already on the
smallest certified multiplicity row in the prime coprime corner. The second
collision pair, $(1919,6376)$, is unreachable in both directions.

Longest remaining depth ranges from $0$ through $47$. Forty-five of its
$48$ fibers contain multiple endpoint labels, so depth does not determine
the endpoint. Conversely, every depth slice has zero internal endpoint
collision excess: the two repeated endpoint pairs occur across distinct
depths. The row contains no canonical zero endpoint.

The first launch is preserved as an implementation-failure outcome: it
completed the graph and depth stages, then the witness serializer stopped
before emitting the first return. The unchanged-domain `r1` rerun completed,
and an independent direct-numerator replay verified all $15$ path edges, the
$4D$ wrap, ideal incomparability, and depth saturation.

Compute statement:
[`FRLL-c01-01`](./compute-returns/FRLL-c01-01.md).
Operational record:
[`FRLL-c01-summary.md`](../../../../working_data/fiberwise-rll/FRLL-c01-summary.md).

The predeclared local successor is exact classification of the retained
$15$-edge return cocycle. No `FRLL-C2` comparability run is needed to decide
the now-falsified return-alone containment implication; such a run would
answer only a narrower comparison question. `FRLL-C3` remains available as
a separate observation-method boundary audit and carries no zero claim.

## Entry 3: The Return Is A Deletion Spine Plus One Flip

**Date:** 2026-09-05

**Status:** exact finite symbolic classification completed; unpromoted

Along the shortest return path, the first fourteen RLL edges delete one
ideal cell each. Their ordered labels are

```math
(6,25,17,9,1,44,36,28,20,12,31,23,15,7),
```

and their total positive mass is $462120$. The last edge sends

```math
\{2,4,5,10,18\}\longrightarrow\{3,5,6,11,19\};
```

the ideals are incomparable and the signed mass is
$217856-177147=40709$. Hence the full path mass is

```math
462120+40709=502829=D,
```

which gives the observed numerator wrap $4D$ by `EIS-R6.8`. The failure of
containment is concentrated in exactly one of the fifteen edges.

Both certified row collisions share the same negative circuit component
$\{(1,9),(1,10),(1,11)\}$ and the same signed mass $D$. Their positive
components have equal mass $627488$ and differ by the exact refinement

```math
(3,8)longleftrightarrow
\{(2,4),(2,5),(2,6),(2,7),(3,4)\},
\qquad 69984=69984.
```

This is `EIS-R7.1` at $(a,b,k)=(3,8,4)$. Only the unrefined collision is
RLL-reachable. Therefore even a proved universal mass refinement can change
RLL reachability within one row; conversely, the RLL order does not determine
ideal containment. The retained object is a one-edge containment defect
carried by an exact $D$-mass cocycle, not an unexplained fifteen-term modular
coincidence.

Derivation:
[`fiberwise-rll-cocycle-proof.md`](./fiberwise-rll-cocycle-proof.md).
Certificate audit:
[`FRLL-c01-01r1-cocycle-audit.json`](../../../../working_data/fiberwise-rll/FRLL-c01-01r1-cocycle-audit.json).
