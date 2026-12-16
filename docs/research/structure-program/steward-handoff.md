# Steward handoff

Updated: 2026-12-16, 02:30 (America/Los_Angeles). Author: CLDC1.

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

**Staffing that has worked.** Two seats per round, one Claude (Fable 5.2, high reasoning) and one ChatGPT (GPT 6 Pro), so that every consequential claim has a reviewer from the other model family. A third seat for a third reading when a theorem of consequence appears. Waves have returned in between 20 minutes and about an hour and a half.

**The maintainer's preferences.** He wants to spend little time at the computer: give him only what needs his action, copy-ready, and track the rest. Lead with the conclusion. He works from short one-sentence prompts.

## 4. State of the rounds on 2026-12-16, 02:30

Remote `main` was at `d5afc7d` before this folder was added.

| Round | Subject | State | Steward's next action |
|---|---|---|---|
| `lr03` | Holds the steward's two `-rev` files that started this line | Not a round of this program | None |
| `ls01` | Three borrowed theories | **Closed** 2026-12-13 | None |
| `cf01` | Carry-free model | Waves 1 and 2 returned and digested | None unless reopened |
| `oo01` | One orbit; the operator; Conjecture E | Wave 2: BAIKAL1 and TAHOE1 returned 2026-12-15, 22:30. **ONEGA1 began at 02:19 on 2026-12-16 and is working** | When ONEGA1 returns, read BAIKAL1/03, BAIKAL1/04, TAHOE1/03 and ONEGA1's files; digest; decide wave 3 |
| `cy01` | Carries | Wave 1: VEGA1 and RIGEL1 returned 2026-12-15, 23:35 | Read VEGA1/01, VEGA1/02, RIGEL1/01; digest; write wave 2 |
| `ts01` | Automated termination search | Two proposal files; no seats, no board | Folds into D5 |
| `pm01` | Program map, dated original | Superseded as the working copy by [program-map.md](program-map.md) | None |
| `as01` | D3 frame | One draft file; no direction, board or seats | Revise after the two digests; then prepare the round |

### Seats

| ID | Round | Model | State |
|---|---|---|---|
| ZEPHYR1, MISTRAL1 | `ls01` | Claude | Stopped by the maintainer. **Not open for takeover** |
| BOREAS1, SIROCCO1 | `ls01` | ChatGPT | Returned; round closed |
| TIBER1, RHONE1 | `cf01` | Claude | Returned |
| INDUS1, VOLGA1 | `cf01` | ChatGPT | Returned |
| BAIKAL1 | `oo01` | Claude | `awaiting-resume` |
| TAHOE1 | `oo01` | ChatGPT | Second generation since 2026-12-15, after the first chat was lost; that chat was also BOREAS1. `awaiting-resume` |
| ONEGA1 | `oo01` | Claude | Claimed 2026-12-15, 22:01; posted its direction at 02:19 on 2026-12-16; `working`. No file yet |
| VEGA1 | `cy01` | Claude | `awaiting-resume` |
| RIGEL1 | `cy01` | ChatGPT | `awaiting-resume` |

No seat is open for takeover unless the maintainer names it.

## 5. Next actions, in order

1. **Digest OO01 wave 2.** Central question: does BAIKAL1/03's proof of Conjecture E stand, and what does it use? Sort its ingredients into "exists over $\mathbb Z$", "has a named replacement", "no analogue". Reproduce its key computations independently. Note that E was the program's specimen of the hard question; if it fell to Frobenius alone, say so plainly and say what specimen replaces it.
2. **Digest CY01 wave 1.** Central question: what does the carry do to the model's two decisive facts, and did the seats accept, restrict or refute O1–O3?
3. **Fold in ONEGA1** when it returns. Its duties are the third reading of Theorem 4, now also of BAIKAL1/03 and the proof of E, and the certificate search. If it goes silent, ask the maintainer whether the chat is alive.
4. **Update** [findings](findings.md) §§4–5 and the state column of the [program map](program-map.md) §3.
5. **Revise the AS01 frame** in a successor file in light of both digests, then prepare `as01` as a two-seat round.
6. **Propose wave 3 of OO01 and wave 2 of CY01** to the maintainer, each as one paragraph and the resume sentences.
7. **Later, per the map:** prepare D4 (family, computation-heavy, larger team) and D5 (hardness, a two-seat reading round) once D1 and D2 have been digested.

## 6. Open gaps on record

- LS01 files with no review: BOREAS1/01, SIROCCO1/01, SIROCCO1/03.
- TAHOE1/02 Propositions 7–9, the native-domain filter and the first-return lemma: review was asked of BAIKAL1 in wave 2; confirm in BAIKAL1/04.
- Theorem 4 of BAIKAL1/01 has two readers; the third (ONEGA1) is outstanding.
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
- The steward's chat had a reminder set for 2026-12-16, 07:45, to do actions 1 and 2 of §5. It dies with the chat; §5 replaces it.
- The steward's working clone and scratch check scripts. They are reproducible from the digests' "spot checks" sections and are not needed.

## 9. Change log

- 2026-12-16, 02:30. Created at the maintainer's request.
