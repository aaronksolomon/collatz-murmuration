# Public Artifact Register

Status: Zenodo DOI reserved; DOI-bearing upload set verified

This register connects every public claim to exact bytes and stable public
identifiers. Update it at each publication event; do not use it as a task
list.

## Current identities

| Object | Version or revision | Public identifier | File identity | Status |
|---|---|---|---|---|
| Canonical manuscript source | `0.11.2` dated 2026-08-28 | — | `docs/research/integer-admissibility/manuscript-v5/source/manuscript-review.md` | Current local source |
| Public paper repository/site | `0.11.2` dated 2026-08-28; commit `f6f21984dda3f81e11fbe58d2bb5f058f255e2b9` | `https://github.com/aaronksolomon/collatz-boundary` | PDF SHA-256 `d0f85af57613b27fc71a801036d305e1aa2e927e3fb0a1e253fbad5fbf446e81` | Corrected DOI synchronized and pushed to `main` |
| Zenodo manuscript record | `0.11.2` candidate | Draft DOI: `10.5281/zenodo.22220729` | Verified replacement upload set under `output/zenodo/` | Ready for author upload and preview; not published |
| arXiv record | Pending author action | Pending | Verified upload bundle exists locally | Submission candidate ready |
| Lean formalization | Not started | Public repository: pending | Commit: pending | Follows Zenodo baseline |
| Palomar registrations | Not started | Palomar IDs: pending | Comparator paths and commits: pending | Requires completed Lean targets |

## Identity rule

For every published manuscript or formalization snapshot, record:

- the human-facing version;
- the exact filename and SHA-256 digest;
- the source repository and full Git commit when applicable;
- the version-specific DOI or registry identifier;
- the public landing page; and
- the related manuscript, code, arXiv, Zenodo, and Palomar identifiers.

The manuscript DOI, computational companion, and Lean formalization are
distinct research objects. Cross-link them through related identifiers; do not
make one identifier silently stand for all three.

## Zenodo v1 fields

Fill this block as the first deposit is prepared and published.

| Field | Value |
|---|---|
| Record title | *Polynomial Boundary Coordinates for Collatz Cycles* |
| Resource type | Publication / preprint or working paper; confirm in deposit UI |
| Creator | Aaron Kyle Solomon |
| Manuscript version | `0.11.2`, unless canonical source changes before deposit |
| Draft DOI | `10.5281/zenodo.22220729` |
| Publication date | `2026-08-28`, pending author confirmation in Zenodo preview |
| PDF filename | `collatz-boundary-v0.11.2.pdf` |
| PDF SHA-256 | `d0f85af57613b27fc71a801036d305e1aa2e927e3fb0a1e253fbad5fbf446e81` |
| Source archive filename | `collatz-boundary-v0.11.2-source.zip` |
| Source archive SHA-256 | `662eb3a6437f9e0b1deeb60736987a0b9923ca085fee883447366b9696acbf75` |
| Checksum manifest | `collatz-boundary-v0.11.2.sha256` |
| Rights statement or licence | No content licence; **Copyright authors 2026** selected in Zenodo |
| GitHub release/tag and commit | No release/tag requested; `main` commit `f6f21984dda3f81e11fbe58d2bb5f058f255e2b9` |
| Zenodo record URL | `https://doi.org/10.5281/zenodo.22220729` after publication |

The earlier reservation `10.5281/zenodo.22220730` was embedded during draft
preparation but is not assigned to the active Zenodo draft. It is superseded
and must not be cited.
