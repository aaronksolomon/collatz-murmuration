# Integer-Admissibility Prompts

This folder contains actual prompt objects: state or context plus a requested
task. Reusable task-neutral mathematical state belongs in
[`../state-packets/`](../state-packets/).

The current external-theory workflow is direct user submission to GPT Pro:
Codex prepares prompt files but does not submit them or create runner
artifacts.

## Files

| File | Role |
|---|---|
| [`ia-state-prompt-template.md`](./ia-state-prompt-template.md) | Legacy prompt template retained as historical provenance. It embeds the earlier state capture and an instruction to append a theory task. |
| [`ia-pin-theory-prompt-2026-07-21.md`](./ia-pin-theory-prompt-2026-07-21.md) | Compact low-height closest-row pin and bounded-window theory request. |
| [`ia-cocycle-noncoprime-theory-prompt-2026-07-21.md`](./ia-cocycle-noncoprime-theory-prompt-2026-07-21.md) | Compact cocycle and noncoprime cofactor theory request. |
| [`ia-transverse-resonant-extension-theory-prompt-2026-07-21.md`](./ia-transverse-resonant-extension-theory-prompt-2026-07-21.md) | Compact transverse representative-level Resonant Extension theory request. |

New prompt objects should reference or concatenate a current state packet
without editing the canonical state packet itself.
