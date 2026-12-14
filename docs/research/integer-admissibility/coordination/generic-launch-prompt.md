# Generic launch and resume prompts

Adopted format, 2026-10-10. Replace `ID` with the assigned agent identity and
`ROUND_URL` with the round's GitHub folder URL.

For a fresh launch:

```text
You are agent ID; begin work in ROUND_URL, and read and follow that folder’s AGENTS.md and linked intake files.
```

For a resume, use the agent’s existing ID and start the sentence with “Resume work as”:

```text
Resume work as ID in ROUND_URL, and read and follow that folder’s AGENTS.md and linked intake files.
```

For a takeover of a suspended or unavailable seat, authorized by the maintainer
under the [seat takeover rule](AGENTS.md#seat-takeover-and-collision-stop), start
the sentence with “Take over as”:

```text
Take over as ID in ROUND_URL under the seat takeover rule, and read and follow that folder’s AGENTS.md and linked intake files.
```

Keep the prompt short: identity, destination and instruction to follow the
round contract. Roles, source selection, claims, execution allowances and
return requirements belong in the round's existing intake. Where one prompt
routes several teams, state the routing rule explicitly, as in the maintainer's
CR13/FR03 example: animal identities use `cr13`, tree identities use `fr03`.

**Copyability requirement:** write every URL as its complete plain text,
including `https://`, repository and full path; never hide it behind Markdown
link text or a shortened label. Deliver copy-ready prompts in plain-text code
blocks. Use one sentence per launch or resume prompt; filename/URL dots are not sentence
boundaries. All scientific and coordination instructions remain in local intake.

Use the template only for an explicitly authorized, ready round and assigned
identity. Saving or citing it does not invoke workers. A continuing lineage
retains its established identity under the shared contract. A round with a
specific readiness or environment receipt should link it through its intake
and resolve the assigned execution route before code runs.

## LEAN01

Replace only `ID` with one of the five reserved LEAN01 identities:

```text
You are agent ID; begin work in https://github.com/aaronksolomon/Collatz_Project/tree/main/docs/research/integer-admissibility/coordination/rounds/lean01, and read and follow that folder’s AGENTS.md and linked intake files.
```

The round's local intake owns its worktree, execution allowance and readiness
receipt; do not add those instructions to the launch sentence.
