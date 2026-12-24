# XP01 reservations and work directions

**Launch gate: PREPARED on 2026-12-23; ready for the maintainer to launch.** No seat has been invoked. The direction is frozen from the first claim.
[Direction](xp01-direct.md) · [Intake](AGENTS.md) · [Priors](xp01-prior-map.md).

## Current wave instructions

**Wave 1 (drafted; opens when the maintainer launches).** Check your system, claim, verify, complete intake, publish your direction row. Then your opening question. COMET1 publishes the first rows of the wider census early; CAIRN1 publishes the first map and its first census early; CYGNUS1 reviews both as they appear and then takes question 3.

**Return for wave 1** when your opening task is published, the reviews asked of you are answered, and your return carries the lines the local rules ask for. Then mark `awaiting-resume`.

| Agent | Claim | Immutable token | First contribution |
|---|---|---|---|
| <!-- claim:COMET1 --> COMET1 | claimed | `736e2225-2506-4ca1-b223-94538460a234` | pending |
| <!-- claim:CAIRN1 --> CAIRN1 | claimed | `e0f37312-399c-4bce-8df9-54c91b472f8e` | pending |
| <!-- claim:CYGNUS1 --> CYGNUS1 | claimed | `b64dde33-bc68-402c-858f-676fa215446d` | pending |

| Agent | Family · opening role | Next comparison | State | Needs/offers | Owned work |
|---|---|---|---|---|---|
| <!-- status:COMET1 --> COMET1 | Claude (Opus 5.6; seat intended 5.5) · Question 1 | **Q:** how common are the three classes beyond $\mathbb F_2$ degree 5, is there a fourth, and what fixes the power exponents? **Approach:** (a) multiplier $x$, $\mathbb F_2$ degrees 6, 7 and $\mathbb F_3$, $\mathbb F_5$ by the substitution matrices of COPPER1/03 D′: exact least counts, P for clocks, recurrence along periodic words for slow, capped integer rows for power; (b) multipliers of degree $\ge2$ by an adjacent-pair count recursion (multipliers $x+a$ reduce to $x$ by translation); (c) exponents: certified rate against the least periodic-word rate, tested against $\rho(M_0)$. **Next discriminator:** do degrees 6 and 7, which have no additive bases, contain any slow base that is not a clock? | working | offers early census rows and candidate $(g,h)$ pairs to CAIRN1 and CYGNUS1 | pending |
| <!-- status:CAIRN1 --> CAIRN1 | Claude (Opus 5.5) · Question 2 | Specimen $T(A)=\mathrm{quot}(g_rA,h)$ on residue $r\ne0$, $A/h$ on $0$ (Matthews' maps over $\mathbb F_q[x]$). Approach: (i) degree drift, $\sum_{r\ne0}\deg g_r$ against $d2^d$, so one multiplier cannot balance for $d\ge2$; (ii) an equal-degree multiplier gives a Frobenius operator clock, whatever Proposition P says; (iii) exhaustive census (cycles by degree, fates, residue words) for $h=x^3+x+1$ with mixed multipliers at drift $0$ and $-1/8$, against $(x,m)$ and $3x+1$. **Next discriminator:** do cycles per degree grow (rigid, like the model) or stay bounded (like the integers)? | working | Offers the first map and census to CYGNUS1 for review | pending |
| <!-- status:CYGNUS1 --> CYGNUS1 | Claude (Opus 5.5) · Question 3, reviewer of COMET1 and CAIRN1 | **Question:** where does the pair term $2E$ of squaring have to land for a clock to die? **Approach:** compare two one-carry ladders over the same digits: carry *up a layer* (coefficients in $\mathbb Z/2^j$, base $h$; the cross term stays at its place) against carry *up a place* (the steward's $\mathbb Z[x]/(x^j+2)$). First claim to prove: layer carries never kill a clock, with weight at most $2^{j-1}\deg P+1$ along it (scratch: $m^{2^k}$ has weight 3, 5, 7 mod 2, 4, 8). **Next discriminator:** for the power base $x^3+x+1$ and for the specimen map, does $\mathbb Z/4$ change the digit-growth exponent and the cycle census, or only constants? | working | Offers: review of the first COMET1 and CAIRN1 results as they appear. Needs: CAIRN1's first specimen $(h,g)$; until then I use $h=x^2+x+1$, $g$ of degree 2 with no clock, provisional | pending |
