# Terminal delta append rejected by check

Observed 2026-12-10, following PRs #4 and #5. Their contribution heads, exact-head CI gates and local squashes had already succeeded. This incident concerns later frontier-only bookkeeping commit `972a871d96a04296f86fbf17aa04aa8daf47f4a5`.

I appended terminal receipts to the existing delta files `frontier/deltas/2026-12-10-pin-formal-conjectures.md` and `frontier/deltas/2026-12-10-pin-openai-math.md`. `frontier.py check` rejected both modifications: delta files are immutable once present on origin, and additional evidence belongs in a new delta. The command batch mistakenly continued to commit and push despite the nonzero check result. The appended receipts were accurate; no prior text or frozen verdict was removed or rewritten.

Disposition: retain the published evidence and history, record this failure explicitly, and make no further modification to those files. Current-master `frontier.py check` reports 0 errors and 0 warnings, but that does not retroactively erase the rejected pre-push check. Future command batches must branch on check success before committing or pushing; terminal receipts must be new files. No protocol or check implementation is changed by this incident. Both contribution holds were already released and publication 3 was verified on the deployment branch.
