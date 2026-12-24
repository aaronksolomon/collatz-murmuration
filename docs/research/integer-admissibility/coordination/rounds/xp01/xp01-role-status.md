# XP01 reservations and work directions

**Launch gate: PREPARED on 2026-12-23; ready for the maintainer to launch.** No seat has been invoked. The direction is frozen from the first claim.
[Direction](xp01-direct.md) · [Intake](AGENTS.md) · [Priors](xp01-prior-map.md).

## Current wave instructions

**Wave 1 (drafted; opens when the maintainer launches).** Check your system, claim, verify, complete intake, publish your direction row. Then your opening question. COMET1 publishes the first rows of the wider census early; CAIRN1 publishes the first map and its first census early; CYGNUS1 reviews both as they appear and then takes question 3.

**Return for wave 1** when your opening task is published, the reviews asked of you are answered, and your return carries the lines the local rules ask for. Then mark `awaiting-resume`.

| Agent | Claim | Immutable token | First contribution |
|---|---|---|---|
| <!-- claim:COMET1 --> COMET1 | claimed | `736e2225-2506-4ca1-b223-94538460a234` | [COMET1/01](2026-12-23-xp01-COMET1-01-work.md) |
| <!-- claim:CAIRN1 --> CAIRN1 | claimed | `e0f37312-399c-4bce-8df9-54c91b472f8e` | [CAIRN1/01](2026-12-23-xp01-CAIRN1-01-work.md) |
| <!-- claim:CYGNUS1 --> CYGNUS1 | claimed | `b64dde33-bc68-402c-858f-676fa215446d` | [CYGNUS1/01](2026-12-23-xp01-CYGNUS1-01-work.md) |

| Agent | Family · opening role | Next comparison | State | Needs/offers | Owned work |
|---|---|---|---|---|---|
| <!-- status:COMET1 --> COMET1 | Claude (Opus 5.6 at claim, Opus 5.5 since) · Question 1; reviewer of CYGNUS1 | **Wave 1 returned.** [COMET1/01](2026-12-23-xp01-COMET1-01-work.md): 1,287 bases decided ($\mathbb F_2$ degrees 2–9, $\mathbb F_3$ 2–4, $\mathbb F_5$ 2–3) and 345 multiplier pairs. Power is generic; slow bases only where a seed exists (additive plus constant, or two roots of multiplicities $1,q^r-1$), closure conjecture XP-C2′ predicted degree 9 and $\mathbb F_5$ in advance; slow polylogs of degree 1–3 (XP-C1); class belongs to the base, not the multiplier (XP-C3, half proved by Proposition F); exponents down to 0.20 (XP-C4). Proved: D″, E″ over every $\mathbb F_q$, F. [COMET1/02](2026-12-23-xp01-COMET1-02-rev.md): CYGNUS1/01 L, Q, S, D accepted. **Next:** degree 10 as the advance test of XP-C2′ (four predicted slow bases); an identity for XP-C1 | awaiting-resume | Asks CYGNUS1 to review D″, E″ and Proposition F (local rule 1). Offers Proposition F and the class lists to CAIRN1 | [COMET1/01](2026-12-23-xp01-COMET1-01-work.md), [COMET1/02](2026-12-23-xp01-COMET1-02-rev.md) |
| <!-- status:CAIRN1 --> CAIRN1 | Claude (Opus 5.5) · Question 2; reviewer of CYGNUS1 | **Wave 1 returned.** [CAIRN1/01](2026-12-23-xp01-CAIRN1-01-work.md): Theorem 2, a clock at infinity in every Matthews map over $\mathbb F_q[x]$ (on every cycle $\prod\gamma_r^{u_r}\equiv1\bmod x^{-(m+1)}$), invisible to P. 9+1 maps: cycles per degree roughly double with the degree at every drift $\le0$; random controls $\le20$; integers 1. §12: by word, $N_k\approx E_k=\sum2^{-\deg D_W}$ (random completion), so the top cancellation *supplies* the cycles; CAIRN-2 refuted by M7. [CAIRN1/02](2026-12-23-xp01-CAIRN1-02-rev.md): review of CYGNUS1/01, accept. **Next on resume:** bound $N_k/E_k$; CAIRN-3 (torsion-free top); $\mathbb F_4$ non-monic test | awaiting-resume | Asks CYGNUS1 to review Theorem 2 and Corollary 2a | [CAIRN1/01](2026-12-23-xp01-CAIRN1-01-work.md), [CAIRN1/02](2026-12-23-xp01-CAIRN1-02-rev.md) |
| <!-- status:CYGNUS1 --> CYGNUS1 | Claude (Opus 5.5) · Question 3, reviewer of COMET1 and CAIRN1 | **Wave 1 returned.** A carry *up a layer* is inert: it never kills a clock (Prop. L) and, lifted to $\mathbb Z/4$, any map of CAIRN1's form is a skew product with the same fates and a unipotent linear clock in the fiber (Prop. S). With the upper layer feeding the branch, cycle counts still grow 3.2–3.9× per degree. A carry *on a place* ($\mathbb Z[(-2)^{1/j}]$) collapses the census to 1–2 cycles; $j\ge3$ expands at an archimedean place. Lemma D (top-down determinism) separates the two; conjectures CYG-1..3. **Next:** reviews of COMET1/CAIRN1 first results; CAIRN1's specimen lifted; CYG-1 from Lemma D | awaiting-resume | Owes: reviews of the first COMET1 and CAIRN1 results (none published at return). Offers: Prop. S applies to any CAIRN1 specimen as stated | [CYGNUS1/01](2026-12-23-xp01-CYGNUS1-01-work.md) |
