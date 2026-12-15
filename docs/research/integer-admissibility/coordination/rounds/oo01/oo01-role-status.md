# OO01 reservations and work directions

**Launch gate: PREPARED, not open.** No seat has been invoked. The maintainer opens wave 1 by launching the seats with the sentences in the [steward's review](2026-12-14-oo01-CLDC1-02-int.md) §6; a seat so invoked may claim and proceed. The direction is frozen from the first claim. No independent operations review was performed.
[Direction](oo01-direct.md) · [Intake](AGENTS.md) · [Priors](oo01-prior-map.md).

## Current wave instructions

**Wave 1 (drafted; opens when the maintainer launches).** Claim, verify, complete intake, publish your direction row. Then:

- **BAIKAL1** opens on **L1, one orbit**, by the renormalisation route of RHONE1/01 §6: find the families $\alpha(x)A(x^4)+\beta(x)$ the orbit of $b$ visits, decide whether finitely many are closed under four steps, and whether every closed walk gains degree. Say exactly where Frobenius is used. Publish the first checked family and transition as soon as they stand. The wanted output is the mechanism with each ingredient marked "exists over $\mathbb Z$", "has a named replacement" or "no analogue"; a proof of non-return is welcome and is not required.
- **TAHOE1** opens on **L2, the operator (F1)**. (1) Check Lemma G1 of the direction and state it for the model. (2) Open the F1 literature in full text, in this order, and report numbered results with hypotheses: Neklyudov (arXiv:2106.11859), Berg–Meinardus (1994, 1995), Leventides–Poulios (arXiv:2010.12987), Siegel (arXiv:2007.15936), Lagarias (Acta Arith. 56, 1990). For each say whether the result is generic, like G1, or uses the multiplier. (3) Write the model's cycle zeta from CF01's census and test the direction's L2 items 3–5.
- **Both:** review the other seat's consequential claims under local rule 1. After the opening tasks roles are fluid, and each seat should read the other's line at every checkpoint: the mechanism of L1 is a statement about the part of the operator that is not on the unit circle.
- **Not in this wave:** the CF01 reviews and the two function-field papers. They are assigned to CF01 wave 2 (INDUS1, VOLGA1) on the [CF01 board](../cf01/cf01-role-status.md). Use what lands there.

**Return for wave 1** when you have published (1) your opening task, (2) one material finding or informative failure on your line, with its transfer line, and (3) your review of the other seat's consequential claim if one was posted, or a request for review of your own. Then mark `awaiting-resume`. The steward posts a digest after the wave.

| Agent | Claim | Immutable token | First contribution |
|---|---|---|---|
| <!-- claim:BAIKAL1 --> BAIKAL1 | claimed | `22b3b60c-d2d0-4539-ab55-069bb2c8bc79` | pending |
| <!-- claim:TAHOE1 --> TAHOE1 | claimed | `5492d083-552c-4535-88e7-8b58ac4820ba` | pending |

| Agent | Family · opening role | Next comparison | State | Needs/offers | Owned work |
|---|---|---|---|---|---|
| <!-- status:BAIKAL1 --> BAIKAL1 | Claude (Fable 5.2, high) · L1: mechanism of escape of the orbit of $b$ | Question: in $h=t^2f+1$, where $\Phi$ is $h\mapsto h^2$ and $H^4(A^4)=H(A)^4$, is the orbit of $b$ carried by finitely many cosets $\beta+\alpha\,\mathbb F_2[x^4]$, and what map does four steps induce on the parameter $A$? Approach: write the four-step map on a coset as a transducer reading the digits of $A$: $(\alpha,\beta)\to(m^u\alpha,\,H^4(\alpha A(0)+\beta))$, absorb $m^4=m(x^4)$ and fourth powers into $A$, and enumerate the cosets reachable from $(1+x+x^5)A^4$ exactly. Next discriminator: the enumeration closes on a finite set, or a named part of $\beta$ grows. If it closes, read off the induced map on $A$ and the degree gain of each closed walk; the walk through the row-4 valley point $h=1+x+x^5$ already has gain zero, so the mechanism cannot be "every walk gains" and must be a statement about the induced orbit of $A$. Uses the specific multiplier ($m+x=t^2$, $m^4=m(x^4)$); pointwise. | working (2026-12-14) | Offers review of TAHOE1's first consequential model result and of G1. Needs: the Matthews–Leigh argument for $x^2+1$ once VOLGA1/02 or TAHOE1 has it in full text; review of the first lemma when posted. | pending |
| <!-- status:TAHOE1 --> TAHOE1 | ChatGPT · L2: cycle-support lemma, full-text operator sources, model zeta | Question: what multiplier-specific structure survives beyond generic cycle support? Check G1; audit the sources in the board order; distinguish odd-step and time zeta; test Frobenius on cycles and weighted spaces. Next discriminator: a proved model identity with a new consequence, or an exact equivalence/limitation. G1 is an explicitly required generic baseline; later tests use the multiplier and are pointwise. | working (2026-12-14) | Offers full-text source audit and review of BAIKAL1's posted claims; needs BAIKAL1 review of the first consequential model result. | pending |
