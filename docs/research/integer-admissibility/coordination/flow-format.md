# Set up a launch workflow

**Format 2 · 2026-12-27.** The steward or another setup agent designated by
the maintainer writes a dated `-flow.md` file on `main`. The maintainer
chooses which launches to run and gives the path to the
[execution agent](launch-execution.md). Setup and execution usually belong
to different agents. A ready file grants no permission to start a chat.

The flow is their handoff. It tells the execution agent what to draft and
what to check. It tells each researcher where to find the assignment. The
[coordination contract](AGENTS.md) governs identity, authority and publication.

## Plan the launches

1. Check the [seat roster](../../structure-program/seat-roster.md), the relevant
   boards and the latest files on remote `main`. Reserve each fresh ID. For a
   resume, identify the continuing seat and its next contribution number.
   For a [takeover](AGENTS.md#seat-takeover-and-collision-stop), record the
   maintainer's authority and the predecessor's generation.
2. Choose the app, model and reasoning for each seat. Use the
   [launcher labels](#labels) exactly. Give the work to the researcher in
   the round intake or in the launch remit. Explain any change in reasoning
   since the last wave in the remit. Keep the prompt to one sentence.
3. Keep each wave's launches together in file order. Identify the round,
   wave and launch IDs in the handoff. Successive waves may run concurrently
   once their prompts are sent. Use `after` only for a required return and
   `needs` for other required files. Independent seats can use `after: []`.
   Allow at most two live Fable seats across all flows in addition to the
   steward CLDC1. GPT and Opus have no such cap.
4. Choose a specific `returns` pattern for each seat's next publication.
   Check that it cannot match another seat, an earlier file or an artifact.
   State the follow-up work in `Close`.

## Write the file

Use `rounds/TOPIC/YYYY-MM-DD-TOPIC-ID-NN-flow.md` under this folder. Use the
round's topic for one round and `pm01` for several rounds or independent
reviews outside a round. Use Los Angeles dates and the issuer's next number
in that topic across all file types.

Write a title, then one fenced `yaml` header. Follow it with the five header
items required by the contract (remit, source, status, next discriminator
and return). Use `## Context` for common instructions and `## Launches` for
the seats. End with `## Close` and, optionally, `## Launch record`.

Start the header with `flow` and each launch block with `launch`.
Use flat `key: value` lines. Write lists inline, for example `[L1, L2]`.
Use only the keys below. These examples show the launch order at issue in
[PM01 CLDC1/05](rounds/pm01/2026-12-27-pm01-CLDC1-05-flow.md), now closed
after all three reviews returned.

### Header block

```yaml
flow: pm01-CLDC1-05
format: 2
issued: 2026-12-27T17:45-08:00
by: CLDC1
status: ready
supersedes: pm01-CLDC1-04
launches: 3
```

- `flow` is `TOPIC-ID-NN` from the filename. `by` is the issuer's ID.
  Include the America/Los_Angeles offset in `issued`.
- `status` is `draft`, `ready`, `closed`, `superseded` or `withdrawn`.
  Only `ready` is eligible for execution.
- `supersedes` names the prior flow or `none`. Only a superseded file has
  `superseded_by`, which names its replacement.
- `launches` counts the launch blocks.

### Launch block

Give each launch a heading such as `### L1 · GCR2 · GPT; 6.3 Astra; Pro`.
Follow the block with its remit and exactly one fenced `text`
block. Use the [prompt templates](generic-launch-prompt.md). For a round
seat, point to its wave on the board. A later board addendum governs the
assignment if it differs from the flow remit. For a seat outside a round,
give the complete remit and return filename in its section.

```yaml
launch: L1
seat: GCR2
app: chatgpt
action: draft-new
model: 6.3 Astra
reasoning: Pro
after: []
returns: docs/research/integer-admissibility/coordination/rounds/pm01/*-pm01-GCR2-01-rev.md
```

| Field | How to fill it |
|---|---|
| `launch` | Unique ID in file order, `L1`, `L2` and so on |
| `seat` | Reserved or continuing agent ID. New GPT IDs start with G and Claude IDs with C. Check older IDs against the roster. |
| `app` | `chatgpt` or `claude` |
| `action` | `draft-new` for a fresh seat or takeover, `draft-existing` for a resume |
| `title` | Resume only. Quote the exact seat ID, for example `title: "GEODE1"`. Omit for a new chat. |
| `rename_predecessor` | Optional on a takeover only. Quote the prior generation’s new title, for example `"CINDER1 g1"`. |
| `model` and `reasoning` | Supply both, including on resumes. Omit both only for a resume explicitly issued to keep current settings. |
| `after` | IDs of launches in this flow whose returns must exist first. Use `[]` for none. |
| `needs` | Optional list of repository-relative globs for other prerequisites on remote `main` |
| `returns` | One repository-relative glob for the seat's next file on remote `main` |

See [PM01 CLDC1/06](rounds/pm01/2026-12-27-pm01-CLDC1-06-flow.md) for
resumes and [PM01 CLDC1/08](rounds/pm01/2026-12-27-pm01-CLDC1-08-flow.md)
for a takeover. The launch block governs machine input. Correct mismatched
headings or sentences before issue.

## Labels

| App | Model | Reasoning |
|---|---|---|
| `chatgpt` | `6.3 Astra` | Light, Medium, High, Extra High, Pro |
| `chatgpt` | `6.2 Sol` | Instant, Medium, High, Extra High, Pro |
| `claude` | `Fable 5.2`, `Opus 5.6` or `Opus 5.5` | Low, Medium, High, Extra, Max where available |

The program's usual GPT pair is `6.3 Astra` with `Pro`. Older records call
it GPT 6 Pro. Use the launcher's current names when preparing a new flow.
For example, older Opus 5.5 assignments need an explicit supported choice
for the next wave. Never silently substitute a model or level.

**Opus seats always run on the latest Opus model the launcher offers**
(the maintainer, 2026-12-27). Today that is `Opus 5.6`. Write the model
by name in each launch block, as for any other seat.

Expect Opus seats of this program to answer on Opus 5.5 in practice. The
safeguards of Opus 5.6 flag most research in number theory and hand the
request to Opus 5.5, and the chat then stays on that model (the
maintainer's report of the app's notice, 2026-12-27; the six Opus seats of
flow CLDC1/08 report the same). Each seat records in its header the model
its session reports.

**From 2026-12-29 (the maintainer, 19:05): write `Opus 5.5` in each Opus
launch block.** The Claude interface now refuses this program's work on
Opus 5.6 under its cryptography safeguard, and the seats of flow CLDC1/19
were sent on Opus 5.5. The maintainer will test Opus 5.6 again in about a
week. Until he reports that it works, the rule of the latest Opus is
suspended.

## Validate and hand off

Read the file back as the execution agent will. Check the whole file before
marking it ready.

- Check the header, filename, count, allowed keys, unique launch IDs, app,
  action, title, predecessor generation if applicable and model pair.
  Check each seat against its reservation.
- Pair each launch block with the next single-line `text` block in its
  section. Verify the seat, opening words, full URL and any launch ID.
- Resolve every `after` reference. Reject cycles. Verify the paths and test
  each return pattern against remote `main`. Explain any unmet prerequisite.
- Check that each remit, or the board paragraph it points to, passes on the
  [public-content rule](../../../../AGENTS.md#public-content), and that the flow
  itself holds no local path, private link or account detail.
- Complete applicable round readiness and review checks. Publish the flow,
  verify its bytes on remote `main` and give the maintainer its path, commit,
  launch IDs grouped by wave and outstanding dependencies.

**Setup ends here.** The maintainer names the flow and authorized scope in
the execution conversation. The [execution guide](launch-execution.md)
covers drafting, manual sends, chat names, sidebar grouping and returns.

## After issue

The issuer may update `status` and add `superseded_by` when replacing a flow.
For any correction to the instructions, issue a new flow with `supersedes`.
The maintainer or execution agent may append a line per launch under
`## Launch record` with the launch ID, draft placement time and whether it
was sent. Keep private chat IDs and approval details out of the repository.

When the returns arrive, the steward follows `Close` and updates the status.
Preserve the issued launch blocks and prompts.
