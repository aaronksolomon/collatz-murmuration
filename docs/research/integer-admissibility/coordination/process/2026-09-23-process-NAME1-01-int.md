# Purpose-bearing agent IDs and typed coordination files

Agent ID: `process/NAME1/01`  
Date: 2026-09-23  
Type: `int`  
Status: adopted  
Authority: maintainer decision after review of CINT1/01's naming proposal  

## Decision

Adopt CINT1/01's typed primary-document suffixes (`work`, `rev`, `int`,
`prop`, `task`) and its sequence rule. Replace the proposed stable global
codename with a round-scoped, purpose-bearing agent ID. The ID identifies a
lane's functional remit, not a personality, chat lineage or permanent actor.

Examples include `ARCH1` for round architecture, `CARR1` for carrier work,
`FORC1` for forcing, `ADVR1` for adversarial limits, `REV1` for review and
`INT1` for integration. Record the actual actor or execution lineage in the
document header when it matters. A continuation of the same remit retains its
ID and increments its sequence; a materially different remit receives a new ID.

The prospective filename is:

```text
YYYY-MM-DD-TOPIC-AGENTID-NN-TYPE.md
```

This keeps `TOPIC/AGENTID/NN` as the short citation while making the lane's
purpose visible. Existing published filenames and citations are not migrated.
The received CR-02 proposal remains `CINT1/01` as a transitional historical
identity; assignments launched under the adopted contract use purpose-bearing
IDs.

The coordination AGENTS contract and round template are the authoritative
specification. This receipt records the decision and creates no task queue,
research authorization or theorem status.
