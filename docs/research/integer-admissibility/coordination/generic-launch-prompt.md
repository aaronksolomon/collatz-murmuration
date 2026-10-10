# Generic launch prompt

Adopted format, 2026-10-10. Replace `ID` with the assigned agent identity and
`ROUND_URL` with the round's GitHub folder URL.

```text
You are agent ID. Begin work in ROUND_URL, and read and follow that folder’s AGENTS.md and linked intake files.
```

Keep the prompt short: identity, destination and instruction to follow the
round contract. Roles, source selection, claims, execution allowances and
return requirements belong in the round's existing intake. Where one prompt
routes several teams, state the routing rule explicitly, as in the maintainer's
CR13/FR03 example: animal identities use `cr13`, tree identities use `fr03`.

Use the template only for an explicitly authorized, ready round and assigned
identity. Saving or citing it does not invoke workers. A continuing lineage
retains its established identity under the shared contract. A round with a
specific readiness or environment receipt should link it through its intake
and resolve the assigned execution route before code runs.

## LEAN01

Replace only `ID` with one of the five reserved LEAN01 identities:

> You are agent ID. Begin work in [LEAN01](https://github.com/aaronksolomon/Collatz_Project/tree/main/docs/research/integer-admissibility/coordination/rounds/lean01), and read and follow that folder’s AGENTS.md and linked intake files. Start your assigned role using the worktree and execution allowance in the linked [readiness receipt](https://github.com/aaronksolomon/Collatz_Project/blob/main/docs/research/integer-admissibility/coordination/rounds/lean01/2026-10-10-lean01-LCR1-03-int.md).
