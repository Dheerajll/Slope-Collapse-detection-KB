# Slope Collapse Detection - project memory

## Protocol
- This file is loaded memory. Open nothing else until the task needs it.
- Look up before asking or guessing: `python3 kb.py find <words>` | `get <ID>` | `ls [D|F|Q|E|X]`. Never read ledger.tsv, notes/, docs/, archive/ or kb.py whole.
- Save the moment it happens: `add D "text" -s proposed` | `set D-001 accepted` | `note E-001 "detail"`.
- Prefixes: D decision, F feature, Q question, E evidence, X dead end (what failed and why), L milestone (`-s log`).
- Skip chatter and what project files already show. Never save secrets.
- Give numbers, units, paths and who verified; unchecked = "unverified".
- Only the owner makes a record `accepted`. Never delete: `set <ID> superseded`.
- After a finished task: `now next "..."` (also goal, phase, task, blocker).
- Handoff: `brief` (small) or `pack` (exact).
- No shell: append `ID<TAB>status<TAB>date<TAB>text` to memory/ledger.tsv; last line per ID wins.

## Now
- goal: balanced research + offline prototype detecting SC (slope collapse) vs EQ and NO at NK.KKN
- phase: Stage 2 synthetic parameter screening results review
- task: Owner-run recording_preparation.py passed on one D-024 interval: 00:08–00:22 UTC with 480 s padding, returning 42000 finite 50 Hz samples per channel. Day-start timestamp included; adjacent-day join untested.
- blocker: Cross-midnight padded reads would extend beyond D-024's four approved half-hour windows; obtain explicit owner approval before any such read. Owner output review did not independently validate corrected waveform values.
- next: Ask owner whether to authorize one exact adjacent-day calibration interval for guarded boundary testing or defer cross-midnight testing; then provide owner-run instructions within that scope.

## Rules
- Owner approves every decision; discussion or a good result is not approval.
- Terms: SC/EQ/NO. MM is old proposal wording; an MM label is not automatically SC.
- Workflow PDF (00_workflow_v1.pdf, internally "v3.0") is a proposal, not the spec.
- ~8 weeks, 15-20 h/week. No GPU assumed; ~40 GB storage unverified.
- Tools: web search when needed + this memory. Anything else only if the owner asks; give scripts the owner runs, then cross-check output (D-009).
- Teach bottom-up, one concept at a time, tied to the project; check by practical tasks, no routine "is that clear?" (D-008).
- Separate verified fact / reported claim / hypothesis / inference. Never invent sources or results.
- Flag conflicts between records; never pick silently. Prefer simple baselines.
- Write memory at substantive changes, not after every exchange. Full policy: memory/docs/.

## Facts
- EarthScope availability service out of service since 2026-07-27 (DOC-003); use dataselect probes.
- Only tested intervals retrieved so far; full coverage NOT established (Q-001 open).
- Target minute 2026-08-26 02:52:10-02:53:10 UTC: waveform retrieved (EXP-001).
- Owner's outputs live in stage_zero/response/ on the owner's computer.
