# PROJECT STATE
## Slope Collapse Detection Research Project

Version: 1.1
Last updated: 22 December 2026
Status: READY FOR FEASIBILITY INVESTIGATION

---

## 1. PROJECT IDENTITY

Project name: Slope Collapse Detection

Research domain: Seismology / Geophysics / Machine Learning

Primary research direction: Detection and classification of slope-collapse (SC) seismic events.

Target classification:
- SC: Slope Collapse
- EQ: Earthquake
- NO: Noise

Terminology rule:
The project's target event class is Slope Collapse (SC).

The original workflow uses MM terminology. Treat it as historical proposal terminology, not an approved classification. Do not automatically assume that every event labelled MM qualifies as a slope-collapse example.

Proposed target:
Tsangbu Ri collapse event and seismic recordings from station NK.KKN.

Target event details remain subject to independent verification.

## 2. APPROVED PROJECT DIRECTION

Overall deliverable: BALANCED RESEARCH AND PROTOTYPE.

Expected deliverables:
1. Scientifically justified research study.
2. Functioning offline detection and classification prototype.
3. Reproducible experiments and quantitative evaluation.
4. Documented methodology.
5. Final research report and prototype demonstration, where feasible.

The research question and methodology may change as evidence emerges.

## 3. PROJECT CONSTRAINTS

Duration: Approximately 8 weeks.

Available time: 15–20 hours per week.

Estimated capacity: 120–160 hours.

Resource assumptions:
- No dedicated GPU assumed.
- Approximately 40 GB storage proposed but not verified.
- Data access and software requirements remain to be established.

## 4. CURRENT PROJECT PHASE

Phase: Stage 0 — Scientific and Data Feasibility (in progress).

Owner-reported working location: Stage 0 tests are being run in `stage_zero/`; the response output is saved under `stage_zero/response/` for progress tracking. File contents have not been inspected here.

Overall status: FEASIBILITY INVESTIGATION IN PROGRESS; ONE-MINUTE WAVEFORM AND TARGET-TIME RESPONSE METADATA RETRIEVED, FULL ARCHIVE AND RESPONSE HISTORY PENDING.

### Completed
- Project folder and memory architecture established.
- Original workflow PDF preserved as an initial proposal.
- Project instructions established.
- Decision register initialized.
- Feature register initialized.
- Research register initialized.
- Open-questions register initialized.
- Session log initialized.
- Output index initialized.
- Live file synchronization tested successfully.
- Project-memory integrity audit completed; the initial chat exchanges were memory-access tests, not research or technical implementation.
- Official EarthScope FDSN waveform/station documentation and an official current service notice have been reviewed. Direct KKN waveform and response queries succeeded for tested intervals; full archive coverage is not yet verified.
- A direct 60-second NK.KKN waveform request was attempted, but the execution environment could not resolve service.earthscope.org (DNS failure); no waveform was retrieved.
- The project owner successfully ran the same 60-second request locally. The retrieved MiniSEED file was cross-checked: 39 fixed-length records, NK.KKN, blank location, BHE/BHN/BHZ, 50 Hz, spanning 2026-08-26 02:52:10–02:53:10 UTC. This verifies only that interval, not continuous coverage or station responses.
- The project owner reports HTTP 200 and 158,624 bytes for target-minute response-level StationXML saved at `stage_zero/response/kkn_stage0_response.xml`. The output listed NK.KKN BHE/BHN/BHZ, each at 50 Hz, with a response.
- An unrestricted-time StationXML query returned HTTP 200 and 158,550 bytes at `stage_zero/response/kkn_all_response_epochs.xml`. The output listed one channel entry per BHE/BHN/BHZ, each starting 2016-05-22 with no end date shown (EXP-003).
- The owner then ran a local XML-reading script. Its output reports all three channels have a 15-stage response, input units m/s, output units counts, sensitivity 6.36672E8 at 0.05 Hz, and identical reported values across components (EXP-004). The XML itself was not inspected here; full archive coverage and whether instrument characteristics remained unchanged are not established.
- A university-hosted catalogue reports a previous one-minute NK.KKN waveform request and event-date StationXML retrieval; this does not establish full archive coverage or response epochs.
- Teaching and understanding protocol established.
- Primary classification terminology standardized as SC/EQ/NO.

### Not Yet Completed
- Scientific literature investigation.
- KKN waveform availability verification.
- Station-response metadata verification.
- Full coverage and gap verification.
- External dataset accessibility and suitability assessment.
- Method selection.
- Feature evaluation.
- Classifier development.
- Prototype implementation.
- Experimental evaluation.

## 5. INITIAL PROJECT PRIORITIES

Priority 1 — Essential:
- Verify KKN waveform availability and coverage.
- Verify station metadata and instrument-response information.
- Investigate dataset accessibility and licensing.
- Establish a defensible research question.
- Develop a reproducible baseline detection and classification approach.
- Design defensible evaluation procedures.
- Produce a research report and offline prototype.

Priority 2 — Conditional:
- Additional classifiers.
- Extended feature engineering.
- External field-network transfer.
- Advanced calibration and alarm optimization.
- Precursor catalogue recovery.

Priority 3 — Stretch:
- CNN experiments.
- FastAPI interface.
- Real-time streaming.
- Multi-station integration.
- Production-style deployment.

All priorities remain subject to evidence and project-owner approval.

## 6. ORIGINAL WORKFLOW STATUS

Reference: 00_workflow_v1.pdf

Document: Slope Collapse Detection at KKN — Research Workflow v3.0.

Status: INITIAL PROPOSAL, NOT APPROVED AS A FINAL SPECIFICATION.

A preliminary structural and technical review has been conducted.

Identified concerns include:
- Stage and gate numbering inconsistencies.
- Proposed 16-week schedule exceeding the intended project duration.
- Dataset provenance and licensing uncertainties.
- External validation limitations.
- Small-sample evaluation risks.
- Methodological assumptions requiring academic verification.

Not all cited literature and datasets have been independently verified.

## 7. APPROVED OPERATING PRINCIPLES

- Project-owner approval is required for final decisions.
- Proposed features remain proposals until approved.
- Rejected decisions must remain documented.
- Research claims require traceable evidence.
- Missing information must be identified, not invented.
- The project must adapt when evidence invalidates an approach.
- Explain unfamiliar topics clearly, one at a time.
- Prefer concrete owner tasks and cross-checking the results as the understanding check.
- Give step-by-step instructions when asked.
- Avoid routine confirmation prompts and unnecessary tool/search calls.
- Do not use tools other than web search unless explicitly requested by the project owner, except for scoped project-memory maintenance.
- Inspect/update project-memory files at meaningful milestones when substantive changes need recording; do not edit files after every exchange.
- Provide Python scripts and commands for the project owner to run; cross-check the results they return.
- Other filesystem work, code execution, browser automation, and agents require explicit owner request.
- Explain tasks from basic foundations upward before introducing technical detail.
- Do not combine unrelated technical topics into long explanations.

## 8. CURRENT RECORD STATUS

- PROJECT_INSTRUCTIONS.md: Created.
- 00_workflow_v1.pdf: Preserved.
- 01_PROJECT_STATE.md: Active.
- 02_DECISION_REGISTER.md: Initialized.
- 03_FEATURE_REGISTER.md: Initialized.
- 04_RESEARCH_REGISTER.md: Initialized.
- 05_OPEN_QUESTIONS.md: Initialized.
- 06_SESSION_LOG.md: Initialized.
- 07_OUTPUTS/OUTPUT_INDEX.md: Initialized.

## 9. UNRESOLVED PRIORITY QUESTIONS

Refer to 05_OPEN_QUESTIONS.md.

Critical initial questions:
- Is the KKN waveform archive accessible?
- Are station response epochs documented?
- Which external datasets are accessible?
- Are their licences compatible with the research?
- What is the strongest defensible research claim?

## 10. CURRENT NEXT ACTION

Begin Stage 0 — Scientific and Data Feasibility.

Immediate next action:

First test a small, low-volume waveform-probe coverage check. EarthScope documents its availability service as out of service since 2026-07-27, so use dataselect probes rather than relying on its unavailable availability/gap metrics. Then decide how to scale the census while respecting service limits. The successful one-minute request does not resolve Q-001's complete-archive question.

Do not begin model development before the relevant data prerequisites have been investigated.

---

END OF PROJECT STATE
