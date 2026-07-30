---
key: ia_v2_snf_cokernel_primer_20260729
name: IA V2 SNF and Cokernel Primer Pilot
version: "1.0.1"
description: Drafts an independent candidate for the first foundational primer in the IA V2 explainer
role: drafting
required_variables: []
optional_variables: []
inputs: []
tags:
  - mathematics
  - explanation
  - smith-normal-form
  - pilot
default_model: gpt-5
output_contract:
  mode: text
output_mode: text
safety_level: safe
schema_version: "1.0"
---

Draft a complete replacement for §2 of the IA V2 explainer from the
self-contained state packet supplied as the input.

The draft must be independent. Do not refer to another draft, an editor, a
repository, or unavailable context.

Audience and register:

- The reader knows ordinary matrix algebra, determinants, bases, linear
  systems over the reals or rationals, and only the basic ideas of groups and
  rings.
- The reader does not know integer lattices, unimodular transformations,
  Smith normal form, invariant factors, cokernels, or extension theory.
- Write for a professional colleague. Be patient and complete without using
  classroom exercises, encouragement, decorative analogies, checkmarks, or
  phrases such as “it is easy,” “just think of,” or “the whole story.”
- Match the cadence described in the state packet: object before notation,
  reason before theorem, visible derivation, exact example, and a closing
  statement of scope.

Content:

- Produce 1,700–2,100 words of polished Markdown.
- Begin with the supplied section title and status statement.
- Explain the difference between rational and integral solvability.
- Introduce image lattices, unimodular row and column operations, Smith normal
  form, invariant factors, determinant/index, and cokernels before applying
  them to the Collatz operator.
- Work the supplied $2\times2$ matrix all the way to Smith form using the
  exact legal operations in the packet.
- Use that model to explain the five cosets and the scalar coordinate
  $\lambda(x,y)=x-y\bmod5$.
- State explicitly that determinant alone does not normally determine the
  cokernel, using the supplied determinant-$4$ comparison.
- Introduce the actual cyclic operator $A_w$, ML-R4, the obstruction class,
  the scalar character $\overline\lambda_w$, the carry class, and the
  $(5,3)$ worked example with their exact hypotheses.
- Include a concise figure callout and caption specification for
  `figures/fig_snf_steps.png`. The prose must remain intelligible without the
  figure.
- End by explaining exactly what §2 has achieved and what it has not: the
  construction organizes the complete integral lattice obstruction as one
  congruence; it does not supply a new cycle exclusion.

Accuracy constraints:

- Preserve every formula, sign, scope condition, and status statement in the
  packet.
- Do not infer Smith form from determinant alone.
- Do not call the cokernel a vector space.
- Do not say that rational solvability implies integral solvability.
- Do not identify the toy matrix with the physical Collatz operator.
- Do not claim that a nonzero class rules out every word on the row.
- Do not broaden RE-R1 beyond positive-$D$ rooted words with
  $1\leq u<n$.

Return only the candidate Markdown section. Do not add a preface, review
notes, citations, or a provenance block.
