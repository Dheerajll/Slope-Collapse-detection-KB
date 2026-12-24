# Project bookkeeping

Read `state.kv` first; use only relevant `index/*.tsv` rows and their `records/<type>/<ID>.md` details. Policies are in `docs/policy/`; templates are in `templates/`.

Use tools only when the owner explicitly asks, except needed web search and authorized project-memory maintenance; provide commands/scripts for owner-run tasks. Explain bottom-up, one concept at a time, and cross-check owner-run results. The project owner approves all decisions. Proposed features remain proposed until explicit approval. Preserve rejected and superseded decisions. Treat the original workflow PDF as an initial proposal. Target classification is SC; comparisons are EQ and NO. Distinguish evidence, hypotheses, inferences, recommendations, and uncertainty; never invent citations. Teach bottom-up, one concept at a time, with project relevance and examples.

Milestone = feature complete, test suite green, release/tag, or issue closed. Not a file edit, not a commit, not session end.

- read state.kv first, then only the index rows you need, then only the detail file for that record
- indexes are row-edited, never regenerated; detail files are written once and appended to
- logs/sessions.tsv is append-only; never rewrite a row
- output deltas only — no file dumps, no prose recaps
- bookkeeping ONLY at a milestone: one pass, log row then status rows then rotate, then stop
- never read a whole index or a whole policy file; grep it

Scripts: `scripts/log.sh` appends a session row; `scripts/new_record.sh` creates a record; `scripts/set_status.sh` row-edits status; `scripts/set_key.sh` updates/clears state fields; `scripts/rotate.sh` archives aged records.
