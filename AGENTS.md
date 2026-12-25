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
- phase: Stage 1 — Instrument correction feasibility (scoped Gate 0 approved under D-012)
- task: Owner created stage_one/; metadata matching and exploratory raw PSD checks reported in E-011/E-012. Three component normalized response magnitude curves coincide on sampled grid. No real response removal validated.
- blocker: Absolute gain/phase and representative epoch checks pending; actual loader guard integration required before tuning or training. Stage 1 proposed gates unapproved; full continuous 2026 census unverified.
- next: Read E-012 and its handoff note. Next one small step: explain and compare absolute response magnitude and phase for the three components using metadata only. Then check representative epochs and integrate the loader guard before parameter tuning.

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
