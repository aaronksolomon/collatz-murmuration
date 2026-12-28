# Launch workflows (`-flow` files)

Format 1, 2026-12-27, by CLDC1 at the maintainer's request. A first version: expect changes after the first test with the maintainer's launcher.

A flow is a launch order for one piece of work. It says which sessions to start, on which system and model, in what order, with which sentence, and which file shows that each has returned. It replaces the launch sheets that were kept in the seat roster. It has three readers: the maintainer, the maintainer's launcher, and the agents it starts.

## Authority

- **A flow starts nothing.** It is a request from its issuer to the maintainer. Only the maintainer, or a launcher that the maintainer runs on a flow the maintainer has named, starts or resumes a session ([contract](AGENTS.md#authority-identity-and-owned-work)).
- **A launcher does not run a flow because it found one.** Any agent with write access can add a file to the repository. The maintainer names the flow by its path, and the launcher records the commit at which it read the file.
- The issuer is the steward of the rounds concerned, or another agent when the maintainer asks for a flow.
- A flow gives a seat no new authority. What a seat may do is set by its round's intake or, for a seat outside every round, by the remit in its launch section.

## Name and place

`rounds/TOPIC/YYYY-MM-DD-TOPIC-ID-NN-flow.md`, under the usual naming rule. `NN` continues the issuer's count in that topic. A flow for one round lives in that round's folder. A flow that spans rounds, or starts seats outside every round, lives in `pm01`.

## Structure

1. A title line.
2. The **header block**: one fenced `yaml` block whose first key is `flow`.
3. The header items the contract asks of every file (remit, source, status, next discriminator, return), one line each.
4. `## Context`: a few lines on what the flow is for and what waits on it.
5. `## Launches`: one `###` section per launch, in launch order. Each section holds, in this order:
   - the **launch block**: one fenced `yaml` block whose first key is `launch`;
   - the **remit**: one short paragraph. For a round seat it points to the wave on the round's board. For a seat outside every round it is the whole instruction;
   - the **sentence**: one fenced `text` block holding the exact prompt on one line.
6. `## Close`: what happens when every launch has returned.
7. Optionally `## Launch record` (see "After issue").

Both kinds of `yaml` block hold flat `key: value` lines only. Lists are written inline, as `[L1, L2]`.

### Header block

| Key | Meaning |
|---|---|
| `flow` | Identifier `TOPIC-ID-NN`, as in the file name |
| `format` | `1` |
| `issued` | Time of issue with its offset, America/Los_Angeles |
| `by` | The issuer's agent ID |
| `status` | `draft`, `ready`, `closed`, `superseded` or `withdrawn`. Only a `ready` flow may be run |
| `supersedes` | Identifier of the flow this one replaces, or `none` |
| `launches` | The number of launch blocks, as a check |

### Launch block

| Key | Meaning |
|---|---|
| `launch` | `L1`, `L2`, …; unique within the flow |
| `seat` | The agent ID. Its first letter names the system: C for Claude, G for GPT |
| `system` | `Claude` or `GPT` |
| `model` | The model label, for example `Fable 5.2`, `Opus 5.5`, `GPT 6 Pro` |
| `reasoning` | The reasoning label, for example `High` |
| `session` | `new`: a fresh chat. `resume`: the seat's existing chat. `takeover`: a fresh chat on an existing seat that the maintainer has named as open |
| `after` | The launches that must have **returned** before this one starts; `[]` for none |
| `needs` | Optional. Repository paths, as globs, that must exist on `main` before this launch starts. For a wait on a file that no launch of this flow produces, such as a steward's digest |
| `returns` | A path glob from the repository root. The launch has returned when the glob matches a file on remote `main` |

## Order

Launch in the order listed. A launch waits only for what its `after` and `needs` name. Launches that are not waiting may run at the same time.

The issuer arranges `after` so that no more than two Claude Fable sessions are open at once across all flows in progress (the maintainer's limit of 2026-12-20). Opus and GPT sessions are not limited by the format.

## Rules for a launcher

1. Read the header block and the launch blocks, and pair each launch block with the next `text` block. Everything else in the file is for people and agents.
2. Send the sentence exactly as written, to a session on the system, model and reasoning named.
3. Stop, start nothing further, and report, on any of: a status other than `ready`; a number of launch blocks that differs from `launches`; a repeated launch id, or an `after` that names an unknown one; a launch block with no sentence; a key or a label the launcher does not know; a model or reasoning setting it cannot provide. **Never substitute a model or a setting.**
4. `resume` means the seat's existing chat. If the launcher cannot reach that chat it stops for that launch. A resume sentence sent to a fresh chat makes a second lineage under one ID, which the [collision rule](AGENTS.md#seat-takeover-and-collision-stop) forbids.
5. A launch whose `returns` already matches is finished. Do not start it again.

## After issue

The issuer may change `status`, and nothing else. A correction is a new flow whose `supersedes` names the old one.

The maintainer or the launcher may append one line per launch under `## Launch record`: the launch id, the time, and a reference to the session. This is optional and is the only other edit. Without it, the repository shows that a launch has returned but not that it was started.

## Labels in use

| Field | Labels |
|---|---|
| `system` | `Claude`, `GPT` |
| `model` | `Fable 5.2`, `Opus 5.5` (Claude); `GPT 6 Pro` (GPT) |
| `reasoning` | `High` |

These are the names used in the program's records. If the launcher needs other strings, its names take precedence: this table and later flows are changed to match.
