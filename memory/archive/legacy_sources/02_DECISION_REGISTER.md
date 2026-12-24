# DECISION REGISTER
## Slope Collapse Detection Research Project

Version: 1.0
Status: Active
Last updated: 22 December 2026

---

## 1. PURPOSE

This register maintains the permanent history of important project decisions.

It records what was proposed, investigated, accepted, modified, rejected or deferred, together with the reasoning and supporting evidence.

Discussion does not constitute approval.

Only explicit approval from the project owner changes a decision to ACCEPTED.

Rejected and superseded decisions must never be deleted.

---

## 2. DECISION STATUS DEFINITIONS

- PROPOSED: Suggested but not yet investigated sufficiently.
- UNDER_INVESTIGATION: Currently being evaluated.
- TESTING: Being experimentally tested.
- ACCEPTED: Explicitly approved by the project owner.
- MODIFIED: An existing decision has been changed.
- REJECTED: Explicitly declined.
- DEFERRED: Postponed for a specific reason.
- SUPERSEDED: Replaced by a newer decision.

---

## 3. DECISION RECORD TEMPLATE

Use this template for every significant decision.

### DECISION ID: D-XXX

Title:

Date proposed:

Status:

### Context
What problem or requirement led to this decision?

### Proposed decision
What approach or direction is being considered?

### Alternatives
What other approaches were considered?

### Supporting evidence
Which research sources, experiments or observations support it?

### Contradicting evidence and limitations
What weaknesses, risks or uncertainties exist?

### Reasoning
Why is this approach preferable, if applicable?

### Project owner approval
- Approval status:
- Approval date:

### Related records
- Research IDs:
- Feature IDs:
- Open question IDs:
- Related decisions:

### Outcome
What happened after investigation or testing?

### Superseding decision
If applicable, provide the replacement decision ID.

---

## 4. INITIAL PROJECT DECISIONS

### D-001: Overall project deliverable

Date proposed: 22 December 2026

Status: ACCEPTED

Context:
The project requires a balanced outcome combining academic research and practical implementation.

Decision:
The primary deliverable will consist of balanced research and a functioning prototype.

Expected outcomes:
- Scientifically justified research.
- Offline detection and classification prototype.
- Reproducible experiments.
- Quantitative evaluation.
- Research report.
- Demonstration where feasible.

Reasoning:
A research-only outcome would not sufficiently demonstrate implementation, while a prototype-only outcome would not establish scientific validity.

Project owner approval: EXPLICITLY APPROVED.

Related records:
- PROJECT_STATE.md

---

### D-002: Project working-time constraint

Date proposed: 22 December 2026

Status: ACCEPTED

Decision:
Use 15–20 hours per week as the working-time planning constraint.

Planning horizon:
Approximately eight weeks.

Estimated total working capacity:
120–160 hours.

Reasoning:
The project must balance research, implementation, evaluation and documentation within a realistic timeframe.

Project owner approval: EXPLICITLY APPROVED.

---

### D-003: Adaptive research workflow

Date proposed: 22 December 2026

Status: ACCEPTED

Decision:
The original workflow PDF will be treated as an initial proposal rather than a fixed specification.

Reasoning:
Research findings, feasibility constraints and experimental results may require changes to the original methodology.

The project may add, modify, defer or reject proposed components as evidence emerges.

Project owner approval: EXPLICITLY APPROVED.

---

### D-004: Persistent project-memory architecture

Date proposed: 22 December 2026

Status: ACCEPTED

Decision:
Use the following persistent project records:

- PROJECT_INSTRUCTIONS.md
- 01_PROJECT_STATE.md
- 02_DECISION_REGISTER.md
- 03_FEATURE_REGISTER.md
- 04_RESEARCH_REGISTER.md
- 05_OPEN_QUESTIONS.md
- 06_SESSION_LOG.md
- 07_OUTPUTS/

Reasoning:
Separate operating instructions, project status, decisions, features, research evidence, unresolved questions and session history to reduce context loss and decision drift.

Project owner approval: EXPLICITLY APPROVED.

---

### D-005: Teaching and understanding protocol

Date proposed: 22 December 2026

Status: MODIFIED (see D-006)

Decision:
ChatGPT must explain unfamiliar concepts clearly, one main topic at a time, and pause at important understanding checkpoints.

The project must not advance through major learning steps merely because an explanation was provided.

Project owner approval: EXPLICITLY APPROVED.

Outcome:
The owner later refined the working style to use concrete tasks and cross-checks as the default learning check, without routine confirmation prompts. The one-topic-at-a-time and clear-explanation principles remain; the old mandatory pause-and-confirm behavior is replaced by D-006.

Superseding decision: D-006 (refines this protocol).

---

### D-006: Task-first and efficient research collaboration

Date proposed: 22 December 2026

Status: MODIFIED (see D-007)

Context:
The owner wants project sessions to advance research while learning, and wants to conserve usage for useful work.

Decision:
Use concrete tasks for the project owner and cross-check the results. Give step-by-step instructions when asked how to complete a task. Explain one main concept at a time in simple language, but do not routinely ask for confirmation or pause for a comprehension check. Ask only when the answer affects a project decision, approval, missing information or the next action. (Tool-use policy was later tightened by D-007.)

Alternatives:
Routine comprehension confirmation after each explanation; broad searches or tool calls without a clear need.

Reasoning:
Task-based learning advances the project and lets the owner demonstrate understanding through their work, while reducing interruptions and avoidable usage.

Project owner approval: Explicitly approved in chat on 22 December 2026 by the instruction to remember and save this working preference.

Related records:
- Decision IDs: D-005.
- Project instructions: Section 12 and Section 13.

Outcome:
Apply this protocol in future project sessions. Preserve essential clarification and approval checks where they affect correctness or authority.

Superseding decision: D-007 (adds explicit owner control over tool use, task execution and memory edits).

---

### D-007: Owner-controlled tools and task execution

Date proposed: 22 December 2026

Status: MODIFIED (see D-009)

Context:
The owner wants to perform project tasks personally, learn through the work, and control usage of tools and research actions.

Decision:
ChatGPT must not use tools other than web search unless the owner explicitly requests them, except that it may inspect and update project-memory files at meaningful milestones when substantive changes need recording. It must not edit those files after every exchange or use filesystem access for unrelated purposes without explicit request. Web search may be used when needed for current information or source verification. ChatGPT should provide runnable Python scripts and commands for the owner to execute, then explain and cross-check returned output. It must not autonomously execute the next project task.

Reasoning:
The owner wants ChatGPT to act as a conversational research partner and tutor, while retaining control of task execution, tool use and persistent memory.

Project owner approval: Explicitly approved in chat on 22 December 2026 by the instruction to remember and save this rule.

Related records:
- Decision IDs: D-005, D-006.
- Project instructions: Sections 10, 12 and 13.

Outcome:
Follow this rule in all future project sessions. The owner may explicitly authorize a specific tool action when wanted. D-009 adds a scoped standing permission for project-memory maintenance.

Superseding decision: D-009 (scoped project-memory file maintenance).

---

### D-008: Bottom-up explanations

Date proposed: 22 December 2026

Status: ACCEPTED

Context:
The owner wants to understand the foundations of the work, not only receive technical instructions or conclusions.

Decision:
Explain each concept and task from the bottom up. Begin with the basic idea in simple language, explain why it matters to this project, and then build toward the method, technical terminology and details. Give examples or runnable Python instructions where useful. The owner performs tasks and shares results for cross-checking.

Tool boundary:
Web search is allowed when needed. All other tools require the owner's explicit request under D-007.

Project owner approval: Explicitly approved in chat on 22 December 2026 by the instruction to add and remember this rule.

Related records:
- Decision IDs: D-005, D-007.
- Project instructions: Sections 10, 12 and 13.

Outcome:
Apply this explanation style in future project sessions without routine confirmation prompts.

---

### D-009: Periodic project-memory maintenance

Date proposed: 22 December 2026

Status: ACCEPTED

Context:
The owner wants persistent memory maintained across the project, while avoiding file edits after every chat exchange.

Decision:
ChatGPT may inspect and update project-memory files at meaningful milestones when substantive project changes need to be recorded. This standing permission is limited to project-memory maintenance; it does not authorize unrelated filesystem work or other tools. Do not make updates after every exchange. Web search may be used when needed; other tools remain subject to D-007's explicit-request rule.

Project owner approval: Explicitly approved in chat on 22 December 2026.

Related records:
- Decision IDs: D-007, D-008.
- Project instructions: Sections 10 and 13.

Outcome:
Maintain memory at appropriate project milestones and verify relevant edits.

---

## 5. TECHNICAL DECISIONS

No technical methodology has been formally approved yet.

The following remain open for investigation:

- Waveform preprocessing methodology.
- Candidate-event detection method.
- Feature selection.
- Classification architecture.
- Dataset selection.
- Validation strategy.
- Probability calibration.
- Alarm threshold and persistence logic.
- External validation.
- Precursor recovery.
- Prototype architecture.

Technical decisions must be recorded here only after sufficient investigation and explicit project-owner approval.

---

## 6. REJECTED AND SUPERSEDED DECISIONS

No technical decisions have been rejected or superseded yet.

Preserve all future rejected and superseded records in this register.

Never remove historical decisions.

---

## 7. DECISION CHANGE POLICY

Whenever an existing decision is reconsidered:

1. Identify the original decision ID.
2. Explain what new evidence or circumstances justify reconsideration.
3. Record the proposed change.
4. Compare the new approach with the existing decision.
5. Obtain explicit project-owner approval.
6. Update the decision status.
7. Preserve the original record.
8. Link the new decision to the old one.

A previously rejected approach may be reconsidered only when there is a meaningful new justification.

---

## 8. CURRENT DECISION SUMMARY

| ID | Decision | Status |
|---|---|---|
| D-001 | Balanced research and prototype | ACCEPTED |
| D-002 | 15–20 hours per week | ACCEPTED |
| D-003 | Adaptive research workflow | ACCEPTED |
| D-004 | Persistent memory architecture | ACCEPTED |
| D-005 | Teaching and understanding protocol | MODIFIED — refined by D-006 |
| D-006 | Task-first and efficient research collaboration | MODIFIED — refined by D-007 |
| D-007 | Owner-controlled tools and task execution | MODIFIED — refined by D-009 |
| D-008 | Bottom-up explanations | ACCEPTED |
| D-009 | Periodic project-memory maintenance | ACCEPTED |

---

END OF DECISION REGISTER
