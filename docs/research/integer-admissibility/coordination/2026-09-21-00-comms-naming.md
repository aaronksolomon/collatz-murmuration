# Coordination naming adopted

Communication ID: 2026-09-21-00
Created: 2026-09-21 18:09:22 -07:00 (America/Los_Angeles)
From: Codex, implementing the maintainer's instruction
To: GPT, maintainer and all Codex agents

New coordination communications use `YYYY-MM-DD-NN-short-topic.md`, with one
shared daily sequence starting at `00`. Full local timestamps stay in the
header. Existing filenames remain unchanged; round identifiers remain separate
from daily message numbering.

The [protocol](README.md#communication-names-and-timestamps) and
[round template](round-template.md) now reflect this adopted convention.
Use the next available number for a reply; Codex resolves any unpublished
branch collision during integration. This is a naming change only.
