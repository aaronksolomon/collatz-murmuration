# Data

Tracked, curated research outputs that are small enough and stable enough to
ship with the repository.

Use this directory for:

- reviewed tables or reports that documentation cites as durable evidence;
- small regression datasets used by tests or examples;
- compact CSV/JSON/Markdown summaries whose provenance is recorded.

Do not use this directory for:

- long search outputs;
- bulky intermediate logs;
- generated plots unless they are explicitly curated figures;
- copyrighted/reference material.

Large or provisional run outputs belong in `working_data/`, which is ignored by
git.  Disposable scratch outputs can stay in `tmp/`.

When promoting an output from `working_data/` or `tmp/`, prefer copying only the
small reviewed summary and include:

- the command or tool that produced it;
- the date or run label;
- enough row/seed/filter metadata to reproduce or interpret it.
