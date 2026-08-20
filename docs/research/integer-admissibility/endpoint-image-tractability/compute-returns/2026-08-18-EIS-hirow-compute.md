# EIS High-Row Local-Target Compute Return

Date: 2026-08-18

Status: completed sampled probe outcomes with exact retained witnesses;
factual return only; no interpretation or promotion

- **Scope.** A six-row pilot and an independently seeded 24-row expansion used
  $30$ run-row records on $24$ distinct coprime positive rows at
  $n\in\{101,127,191,255,1001,1023,1535,2047\}$. Exact local moduli were
  $q^e\in\{5,7,17,23,29,31,49,125\}$ with $q^e\parallel D$. The pilot and
  expansion completed in $26.5152$ and $152.5235$ seconds.

- **Uniform controls.** The runs drew $150{,}000$ exact-uniform legal ideals,
  $5{,}000$ per run-row, and observed $16{,}522$ local-target hits. The
  calibration $1/q^e$ lay inside the rowwise $95\%$ Wilson interval on $5/6$
  pilot rows and $22/24$ expansion rows. The three outside cases were pilot
  $(n,u,z,q^e)=(1023,619,404,29)$ below calibration and expansion
  $(191,116,75,23)$ and $(255,157,98,23)$ above calibration.

- **Meet/join trials.** From the sampled target pools, the runs tested
  $284{,}852$ unordered pair trials. Both meet and join missed the target in
  $250{,}849$ trials ($88.0629\%$); both remained in the target in $34{,}003$
  trials; no one-sided outcome occurred. Every run-row retained independently
  reconstructed meet- and join-failure witnesses. Trials were sampled with
  replacement above the fixed budget; smaller pair universes were exhaustive.

- **Maximal chains.** The runs generated $600$ complete reproducible random
  maximal chains, visited $70{,}303{,}720$ chain states, and recorded
  $7{,}540{,}771$ target states. Every chain retained an independently
  reconstructed order/chain-convexity witness: $120/120$ in the pilot and
  $480/480$ in the expansion. This includes $60/60$ chains at each of
  $n=1001,1023,1535,2047$ in the expansion.

- **Witness positions.** Expansion witnesses had upper target position from
  $3$ through $604$, median $16$, and endpoint separation from $2$ through
  $257$ chain steps, median $6$. On $(n,u,z,q^e)=(2047,1226,821,49)$, one
  retained witness occurred at positions $(26,27,34)$ with verified endpoints
  $(0,46,0)$. On $(2047,1234,813,17)$, one occurred at $(15,16,47)$ with
  verified endpoints $(0,2,0)$.

- **Complete small target pools.** On $(191,113,78,125)$ the sampled target
  pool had $37$ ideals, so all $666$ pairs were tested: $662$ missed under
  both meet and join and $4$ passed both. On $(2047,1226,821,49)$ the pool had
  $92$ ideals, so all $4{,}186$ pairs were tested: $4{,}105$ missed under both
  operations and $81$ passed both.

- **Artifacts.** Combined operational manifest:
  `working_data/endpoint-image-tractability/EIS-hirow-summary.md`. Raw prefixes:
  `working_data/endpoint-image-tractability/EIS-hirow-01` and
  `working_data/endpoint-image-tractability/EIS-hirow-02`. Each contains
  profiles, pair trials, chain summaries, complete witness bridges, row
  summaries, events, checkpoint, summary, and log. Exact definitions and
  scope boundaries are in
  [`2026-08-18-EIS-hirow-prereg.md`](../preregistrations/2026-08-18-EIS-hirow-prereg.md) and
  [`2026-08-18-EIS-hirow-full-prereg.md`](../preregistrations/2026-08-18-EIS-hirow-full-prereg.md).
  Exact replay and recurrence statistics for all $600$ chain witnesses are in
  the companion
  [`2026-08-18-EIS-witsig-compute.md`](./2026-08-18-EIS-witsig-compute.md).

- **Boundary.** Uniform profiles support rowwise sampling statements. Pair and
  chain frequencies are discovery statistics unless a complete pair universe
  is stated. Each retained witness proves failure only on its displayed row;
  no infinite witness family, eventual-row statement, or cycle exclusion is
  claimed.
