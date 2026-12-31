# Generic launch and resume prompts

The [setup agent](flow-format.md) chooses the sentence and writes it once in
the launch section. The [execution agent](launch-execution.md) copies that
sentence exactly. Replace `ID` with the seat ID and `ROUND_URL` with the full
GitHub folder URL for the round.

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

For a new seat outside a round, put the full remit in the flow. Substitute
the launch ID for `L1` and the full GitHub file URL for `FLOW_URL`.

```text
You are agent ID; carry out launch L1 of the flow at FLOW_URL, following the repository's AGENTS.md and the coordination contract, and post the one return file that the launch section names.
```

Keep the prompt short. Include identity, destination and instruction to follow the
round contract. Roles, source selection, claims, execution allowances and
return requirements belong in the round intake or the independent review remit. Where one prompt
routes several teams, state the routing rule explicitly, as in the maintainer's
CR13/FR03 example: animal identities use `cr13`, tree identities use `fr03`.

**Copyability requirement:** write every URL as its complete plain text,
including `https://`, repository and full path; never hide it behind Markdown
link text or a shortened label. Deliver copy-ready prompts in plain-text code
blocks. Use one sentence per launch or resume prompt; filename/URL dots are not sentence
boundaries. Keep detailed instructions in the cited source.

The maintainer authorizes each launch and sends the message.
Saving or citing a template does not invoke workers. A continuing lineage
retains its established identity under the shared contract. A round with a
specific readiness or environment receipt should link it through its intake
and resolve the assigned execution route before code runs.

## LEAN01

Replace only `ID` with one of the five reserved LEAN01 identities:

```text
You are agent ID; begin work in https://github.com/aaronksolomon/collatz-murmuration/tree/main/docs/research/integer-admissibility/coordination/rounds/lean01, and read and follow that folder’s AGENTS.md and linked intake files.
```

The round's local intake owns its worktree, execution allowance and readiness
receipt; do not add those instructions to the launch sentence.
