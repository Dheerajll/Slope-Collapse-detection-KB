# OPEN QUESTIONS REGISTER
## Slope Collapse Detection Research Project

Version: 1.0
Status: Active
Last updated: 22 December 2026

---

## 1. PURPOSE

This register tracks unresolved scientific, technical, methodological and project-management questions.

It ensures that uncertainties are not forgotten, ignored or silently converted into assumptions.

Every important unresolved question must have:
- A unique ID.
- A clear description.
- A reason it matters.
- A proposed investigation.
- A priority.
- A status.
- A documented resolution when closed.

---

## 2. QUESTION PRIORITIES

- CRITICAL: Could invalidate the research direction or make the project infeasible.
- HIGH: Important for scientific validity or successful implementation.
- MEDIUM: Relevant but not immediately blocking.
- LOW: Optional improvement or future research opportunity.

---

## 3. QUESTION STATUS

- OPEN: Not yet investigated.
- INVESTIGATING: Currently being researched.
- AWAITING_EVIDENCE: Requires external data or information.
- ANSWERED: Evidence-based answer established.
- CLOSED: Investigation completed and outcome documented.
- DEFERRED: Postponed with justification.

An answered question is not automatically a resolved project decision.

---

## 4. QUESTION RECORD TEMPLATE

### QUESTION ID: Q-XXX

Title:

Date raised:

Priority:

Status:

### Question
What exactly needs to be understood?

### Why it matters
How could the answer affect the project?

### Current understanding
What do we know so far?

### Missing information
What remains uncertain?

### Proposed investigation
How can we resolve the question?

### Evidence required
What sources, data or experiments are needed?

### Findings
What did the investigation establish?

### Resolution
What is the final answer?

### Related records
- Research IDs:
- Decision IDs:
- Feature IDs:
- Other question IDs:

### Closure date:

---

## 5. INITIAL OPEN QUESTIONS

### Q-001: KKN waveform availability

Priority: CRITICAL

Status: OPEN

Question:
Can the complete waveform archive required for the research be accessed?

Investigation:
Check waveform availability, time coverage, missing intervals and download feasibility.

Current evidence note (22 December 2026): Official EarthScope dataselect documentation is available (DOC-001). A third-party catalogue reports a prior one-minute NK.KKN event-waveform request (DATA-001). The owner retrieved a 60-second NK.KKN MiniSEED interval; file headers showed BHE/BHN/BHZ at 50 Hz (EXP-001). Full archive coverage remains unknown. Current EarthScope documentation says the availability service and its dependent gap/percent-availability metrics have been out of service since 2026-07-27 (DOC-003); a dataselect-based probe method is needed. Status remains OPEN.

Why it matters:
The primary research depends on obtaining suitable seismic recordings.

---

### Q-002: Instrument response availability

Priority: HIGH

Status: OPEN

Question:
Are station metadata and instrument response information available for the required recording periods?

Investigation:
Inspect station metadata, response epochs and instrument changes.

Current evidence note (22 December 2026): Official EarthScope station-service documentation describes response-level metadata (DOC-002). Target-minute and unrestricted-time StationXML requests returned HTTP 200 (EXP-002, EXP-003). The owner-run XML reader reports one NK.KKN entry each for BHE/BHN/BHZ, each with a 15-stage response, input units m/s, output units counts, sensitivity 6.36672E8 at 0.05 Hz, and no end date shown (EXP-004). These are owner-reported parsed values; the XML was not inspected here. Full-period waveform coverage and response suitability remain unestablished. Status remains OPEN.

Why it matters:
Inconsistent instrument characteristics could affect signal measurements and comparisons.

---

### Q-003: Target-event verification

Priority: HIGH

Status: OPEN

Question:
Can the target slope-collapse event details, timing, location and published classification be independently verified?

Investigation:
Check authoritative scientific publications, event reports and seismic records.

Why it matters:
The target event forms the central case study.

---

### Q-004: External dataset accessibility

Priority: CRITICAL

Status: OPEN

Question:
Are the proposed external seismic datasets accessible and usable?

Investigation:
Verify repository availability, access conditions, licences and data formats.

Why it matters:
The project needs appropriate examples for model development and evaluation.

---

### Q-005: Dataset suitability for slope-collapse classification

Priority: CRITICAL

Status: OPEN

Question:
Do available datasets contain sufficiently documented and scientifically relevant slope-collapse recordings?

Investigation:
Examine event descriptions, source mechanisms, locations, event IDs and recording conditions.

Why it matters:
Incorrect or ambiguous labels could undermine the classifier.

---

### Q-006: Scientific differences between slope collapse and earthquakes

Priority: HIGH

Status: OPEN

Question:
Which seismic characteristics can reliably distinguish slope-collapse signals from earthquake signals?

Investigation:
Conduct a focused literature review and identify physically justified candidate features.

Why it matters:
This is central to the classification objective.

---

### Q-007: Detection methodology

Priority: HIGH

Status: OPEN

Question:
Which candidate-event detection method provides an appropriate balance between sensitivity and false triggers?

Investigation:
Compare STA/LTA with suitable alternatives using available recordings.

Why it matters:
The classifier cannot evaluate events that the initial detector fails to identify.

---

### Q-008: Classification methodology

Priority: HIGH

Status: OPEN

Question:
Which classification approach is most appropriate given the available data, event counts and computational constraints?

Investigation:
Compare interpretable baselines with more complex models.

Why it matters:
The selected model must be scientifically defensible and practically implementable.

---

### Q-009: Evaluation and data leakage

Priority: CRITICAL

Status: OPEN

Question:
How can training, validation and testing be separated to prevent overlapping events or recordings from producing misleading results?

Investigation:
Review event-level grouping, site independence and dataset provenance.

Why it matters:
Uncontrolled leakage could make reported model performance unreliable.

---

### Q-010: False-alarm measurement

Priority: HIGH

Status: OPEN

Question:
How should false alarms be measured when evaluating a continuous seismic detection system?

Investigation:
Define exposure time, missing-data treatment, seasonal variation and uncertainty.

Why it matters:
High classification accuracy alone does not establish operational usefulness.

---

### Q-011: Detection delay

Priority: HIGH

Status: OPEN

Question:
How should detection delay be defined and measured for the target event?

Investigation:
Define seismic onset, first valid alarm and the timing reference.

Why it matters:
The project must report detection delay without confusing it with prediction or early warning.

---

### Q-012: Eight-week feasibility

Priority: HIGH

Status: OPEN

Question:
Can the original workflow be adapted into a balanced research and prototype deliverable within approximately eight weeks?

Investigation:
Estimate workload, identify dependencies and prioritize essential experiments.

Why it matters:
The project has a working capacity of approximately 120–160 hours.

---

## 6. FUTURE QUESTIONS

Add new questions whenever:
- A scientific assumption becomes uncertain.
- New literature introduces conflicting evidence.
- An experiment produces unexpected results.
- A dataset limitation is discovered.
- A proposed feature requires further justification.
- A project decision depends on unresolved information.

Do not silently discard questions.

If a question becomes irrelevant, close it with an explanation.

---

## 7. CURRENT QUESTION SUMMARY

Total initial questions: 12

Critical: 4

High: 8

Medium: 0

Low: 0

All questions are currently OPEN.

---

END OF OPEN QUESTIONS REGISTER
