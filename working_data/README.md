# Working Data

Persistent local research outputs that should not be tracked by git.

Use this directory instead of `tmp/` when a run result may be useful across
sessions but is not yet curated for the repository.  Examples:

- large search reports;
- repeated seed sweeps;
- local plots and exploratory exports;
- intermediate tables that are still being evaluated.

This directory is ignored by `.gitignore`.  Keep a short README or manifest in
subdirectories when a run is expensive or hard to reconstruct.  Promote only
small reviewed summaries to `data/` when they become part of the durable record.
