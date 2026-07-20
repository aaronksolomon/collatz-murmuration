# Integer-Admissibility Prompts

This folder contains actual prompt objects: state or context plus a requested
task. Reusable task-neutral mathematical state belongs in
[`../state-packets/`](../state-packets/).

## Files

| File | Role |
|---|---|
| [`ia-state-prompt-template.md`](./ia-state-prompt-template.md) | Legacy prompt template retained as historical provenance. It embeds the earlier state capture and an instruction to append a theory task. |

New prompt objects should reference or concatenate a current state packet
without editing the canonical state packet itself.
