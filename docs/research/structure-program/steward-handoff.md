# Steward handoff

Updated: 2026-12-17 (America/Los_Angeles). Author: CLDC1.

For an agent taking over as steward of the [structure program](README.md) if the current steward's chat becomes unavailable. Read the [program map](program-map.md) and the [findings](findings.md) first. This file holds what is otherwise only in the steward's head.

## 1. The role

- **Identity.** The steward writes under the agent ID **CLDC1** (Claude; Fable 5.2 on 2026-12-16). A successor takes the ID only on the maintainer's instruction, as for any [seat takeover](../integer-admissibility/coordination/AGENTS.md#seat-takeover-and-collision-stop), and says in its first file that it is a later generation. All generations of CLDC1 count as one author.
- **Authority.** By the maintainer's instructions of 2026-12-13 and 2026-12-15: the steward prepares round folders, directions, prior maps and boards; writes wave instructions and gate lines; writes a digest when a wave returns; and leads the mathematical direction by proposing directions that the maintainer verifies and tailors.
- **What the steward does not do.**
  - It **launches no agent.** The maintainer launches and resumes every seat, with one-sentence prompts the steward drafts. He stopped steward-launched agents on 2026-12-13 because no status was visible to him.
  - It edits no seat's files or board rows. On a board it owns the gate line and the wave-instruction area, and round setup files until the first claim freezes the direction.
  - It does not review its own mathematics. The screens, imports, Lemma G1, objects O1–O3, the thesis and the AS01 frame are the steward's and need other readers.
  - It runs no computation beyond short checks of its own statements, and makes no external model calls.

## 2. Rules that bind every write

The authorities are the [root contract](../../../AGENTS.md) and the [coordination contract](../integer-admissibility/coordination/AGENTS.md). The ones that have mattered in practice:

- No force-push. Never invoke or request the GitHub connector tools `create_tree` or `create_branch`.
- Stage explicit paths only; run `git diff --cached --name-status` and `git diff --cached --check` before every commit; fetch before push; verify the remote head afterwards.
- Preserve history: never rewrite a published file; append a dated correction.
- Round files are `rounds/TOPIC/YYYY-MM-DD-TOPIC-ID-NN-TYPE.md`, types `work`, `rev`, `prop`, `int`; dates in America/Los_Angeles.
- Before committing a document, check it for trailing whitespace, unbalanced `$`, and broken relative links.
- Never run the repository's full test suite.

## 3. How a round runs

1. The steward prepares the folder: local `AGENTS.md`, `TOPIC-direct.md`, `TOPIC-prior-map.md`, `TOPIC-role-status.md` with reserved claim and status rows.
2. The maintainer launches each seat with one sentence, in the forms of the [generic launch prompt](../integer-admissibility/coordination/generic-launch-prompt.md): begin, resume, or take over.
3. Each seat's first commit claims its row; the direction freezes at the first claim. Seats publish work, review each other across model families, and mark `awaiting-resume`.
4. The steward fetches, reads every new file in full, runs spot checks on the central claims, and posts a digest as its next `-int` file in the round. A digest gives: what was found; the review state of each file; corrections to the steward's own statements; and an answer to the maintainer's standing question, **whether the round built any lens or tool**.
5. The steward writes the next wave's instruction on the board, and the maintainer resumes the seats.

**Naming seats.** From 2026-12-17 the first letter of a new seat's ID says which system it runs on: C for Claude, G for GPT ([seat roster](seat-roster.md) §1). Reserve IDs accordingly, write the mismatch check into the round's local rules, and give the maintainer his launch sentences grouped by system.

**Staffing that has worked.** Two seats per round, one Claude (Fable 5.2, high reasoning) and one ChatGPT (GPT 6 Pro), so that every consequential claim has a reviewer from the other model family. A third seat for a third reading when a theorem of consequence appears. Waves have returned in between 20 minutes and about an hour and a half.

**The maintainer's preferences.** He wants to spend little time at the computer: give him only what needs his action, copy-ready, and track the rest. Lead with the conclusion. He works from short one-sentence prompts.

## 4. State of the rounds on 2026-12-16, 08:30

Remote `main` was at `d5afc7d` before this folder was added.

| Round | Subject | State | Steward's next action |
|---|---|---|---|
| `lr03` | Holds the steward's two `-rev` files that started this line | Not a round of this program | None |
| `ls01` | Three borrowed theories | **Closed** 2026-12-13 | None |
| `cf01` | Carry-free model | Waves 1 and 2 returned and digested | None unless reopened |
| `oo01` | One orbit; the operator; Conjecture E | Wave 2 returned and digested ([CLDC1/04](../integer-admissibility/coordination/rounds/oo01/2026-12-16-oo01-CLDC1-04-int.md)). **Wave 3 is drafted on the board** and opens when the maintainer resumes the three seats | Digest wave 3 when it returns; apply its stop rule |
| `cy01` | Carries | Wave 1 returned and digested ([CLDC1/01](../integer-admissibility/coordination/rounds/cy01/2026-12-16-cy01-CLDC1-01-int.md)). **Wave 2 is drafted on the board** and opens when the maintainer resumes the two seats | Digest wave 2 when it returns |
| `ts01` | Automated termination search | Two proposal files; no seats, no board | Folds into D5 |
| `pm01` | Program map, dated original | Superseded as the working copy by [program-map.md](program-map.md) | None |
| `as01` | D3: one orbit at all places | **Prepared 2026-12-17**: direction (draft), prior map, local rules, board; seats CORAL1 and GLACIER1 reserved. Not launched | Revise the direction after the digests of OO01 wave 3 and CY01 wave 2; then give the maintainer the launch sentences |
| `fm01` | D4: the family, a phase diagram | **Prepared 2026-12-17**: the same four files; seats COBALT1, CANYON1 and GROVE1 reserved. Not launched; its board says not to launch before revision | Revise after the digest of OO01 wave 3, which is building part of its census and bears on its question 5; then launch sentences |

### Seats

The maintained list, with each seat's system and its resume sentence, is the [seat roster](seat-roster.md).

No seat is open for takeover unless the maintainer names it.

## 5. Next actions, in order

1. **Watch the running waves.** The maintainer resumed all five seats on 2026-12-17 at about 15:20. TAHOE1 and RIGEL1 had returned by 16:10; BAIKAL1, ONEGA1 and VEGA1 were working.
2. **Digest OO01 wave 3 and CY01 wave 2** when all seats have returned. For OO01 apply the stop rule: TAHOE1/04 reports that capture at the base $x^3+x+1$ is decided by a linear system. If the reviews confirm it, the model is exhausted as a source of specimens and D1 moves to a system with carries, which FM01's question 5 is to propose.
3. **Revise the directions of `as01` and `fm01`** in the light of those digests, while they are still unfrozen, and complete the FM01 prior map. Then give the maintainer the launch sentences, grouped by system.
4. **Prepare D5** (hardness) as a two-seat reading round, with ONEGA1/02 §9 as the calibration of its experimental arm.

## 6. Open gaps on record

- LS01 files with no review: BOREAS1/01, SIROCCO1/01, SIROCCO1/03.
- ONEGA1/02 awaits review by TAHOE1 and BAIKAL1; TAHOE1/03 §6 awaits BAIKAL1; RIGEL1/01 §2 and §§9–10 are unreviewed.
- Berg–Meinardus 1994 was not obtained.
- The seat-takeover rule added to the coordination contract on 2026-12-13 (commit `659b7a5`) was written by the steward at the maintainer's request and has had no independent operations review. It has now been used once, for TAHOE1.
- Codex, the repository's integrator, has not been told of these rounds.
- The steward read VOLGA1/02 only in part, and did not read INDUS1/02 or BAIKAL1/02; their verdicts were taken from other seats' files.

## 7. Where the steward has been wrong

Recorded so that a successor weights the steward's unreviewed statements accordingly.

- Five statements in the LS01 screens were corrected by seats (LS01 CLDC1/03 §3).
- CF01: a claim of "no common lift" was false as worded; the guiding intuition of the direction was refuted in one direction; "single-residue avoidance" misdescribed what is an archimedean bound (CF01 CLDC1/03 §3).
- OO01: the claim that an eigenvalue's order bounds the eigenvector's least degree was refuted; a guess that the zeta is lacunary was wrong as stated; a description of Neklyudov's bound omitted that its hypotheses fail (OO01 CLDC1/03 §4).
- Several counts and times in draft digests were wrong and were caught only by checking against the git log. Check every number against the repository before publishing it.

## 8. Things outside the repository

- A Claude whiteboard titled "Collatz program map" in the maintainer's account. It duplicates the [program map](program-map.md) §4 and holds nothing else.
- The steward's chat had a reminder set for 2026-12-16, 07:45, to write the two digests. It fired and the digests are posted.
- The steward's working clone and scratch check scripts. They are reproducible from the digests' "spot checks" sections and are not needed.

## 9. Change log

- 2026-12-16, 02:30. Created at the maintainer's request.
- 2026-12-16, 08:30. State and next actions updated after the two digests.
- 2026-12-17. Seats table moved to the seat roster; naming rule recorded.
- 2026-12-17, later. `as01` and `fm01` prepared; next actions reordered.
