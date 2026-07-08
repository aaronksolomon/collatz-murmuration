# Priority Packet Work Checklist

Date: 2026-07-07

This file tracks internal preparation work for
`priority_packet_20260707/`.  It is intentionally outside the packet so the
packet itself remains a clean timestamp/provenance snapshot.

## Packet Review

- Replace draft phrasing in the packet with author-reviewed claim language.
- Add a short map from each theorem claim to the exact source document section
  if needed for witness review.
- Decide which working-data outputs are essential enough to keep in the packet
  versus only referenced by hash/path.
- Add witness email text once the final packet commit and signed tag exist.

## Provenance Steps

Suggested timestamp flow:

1. Review and edit the top-level packet documents.
2. Commit this packet in the main research repository.
3. Create a signed tag on that commit, for example:

   ```bash
   git tag -s priority-20260707 -m "Priority packet 2026-07-07"
   ```

4. Push the commit and tag to a private remote.
5. Create a repository archive from the tagged commit and SHA256 hash it.
6. Email the packet summary, commit hash, signed tag, and hashes to yourself and
   one or two trusted witnesses.

Do not use this packet as a public disclosure without a separate decision.

Checklist:

- Commit this packet.
- Create a signed tag on the packet commit.
- Push the packet commit and signed tag to a private remote.
- Create a repository archive from the signed tag and record its SHA256 hash.
- Hash any PDFs or exported manuscripts intended for witness sharing.
- Email yourself and trusted witnesses the packet, commit hash, signed tag, and
  SHA256 hashes.
- Consider later notarized timestamping, OSF, or Zenodo only after deciding
  disclosure posture.
