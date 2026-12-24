# FEATURE REGISTER
## Slope Collapse Detection Research Project

Version: 1.0
Status: Active
Last updated: 22 December 2026

---

## 1. PURPOSE

This register tracks all proposed, investigated, tested, accepted, modified, rejected and deferred technical features.

It serves as the authoritative record of the project's technical capabilities and implementation scope.

The original workflow PDF is a source of candidate features, not an approved implementation specification.

No feature becomes ACCEPTED without explicit project-owner approval.

---

## 2. FEATURE LIFECYCLE

- PROPOSED: Identified as a potentially useful feature.
- UNDER_INVESTIGATION: Scientific or technical suitability is being studied.
- TESTING: An experimental implementation is being evaluated.
- ACCEPTED: Approved by the project owner for inclusion.
- MODIFIED: Changed following investigation or testing.
- REJECTED: Declined with documented reasoning.
- DEFERRED: Postponed because of time, resources or dependencies.
- SUPERSEDED: Replaced by another feature or approach.

---

## 3. FEATURE RECORD TEMPLATE

### FEATURE ID: F-XXX

Name:

Category:

Status:

Origin:
Original workflow / Literature / Experimental discovery / Other

### Purpose
What problem does this feature address?

### Scientific justification
What evidence or physical reasoning supports it?

### Proposed implementation
How might it work?

### Alternatives
What other methods could accomplish the same objective?

### Dependencies
What data, tools or other features are required?

### Evaluation criteria
How will its usefulness be measured?

### Limitations and risks
What could make this feature ineffective?

### Related records
- Decision IDs:
- Research IDs:
- Open question IDs:

### Project owner approval
Approval status:

### Final outcome
To be completed after investigation or testing.

---

## 4. CANDIDATE FEATURES FROM THE ORIGINAL WORKFLOW

All entries below are PROPOSED.

They have not been approved for implementation.

### F-001: Continuous waveform data acquisition

Category: Data infrastructure

Status: PROPOSED

Purpose:
Acquire continuous seismic recordings from station NK.KKN.

Proposed source:
EarthScope FDSN waveform services.

Investigation requirements:
- Actual data availability.
- Recording continuity.
- Sampling rate.
- Data gaps.
- Instrument metadata.
- Download limitations.

Dependencies:
Data access and station metadata.

---

### F-002: Instrument response correction

Category: Signal preprocessing

Status: PROPOSED

Purpose:
Account for instrument response so that waveform measurements are physically interpretable and comparable where possible.

Proposed approach:
Instrument response removal or a justified alternative when response metadata are unavailable.

Investigation requirements:
- Response metadata availability.
- Instrument epochs.
- Unit consistency.
- Processing stability.

---

### F-003: Signal preprocessing pipeline

Category: Signal processing

Status: PROPOSED

Purpose:
Prepare seismic recordings for subsequent detection and classification.

Candidate operations:
- Data quality checks.
- Gap handling.
- Filtering.
- Resampling where justified.
- Component handling.
- Signal normalization where appropriate.

The final preprocessing sequence remains undecided.

---

### F-004: STA/LTA candidate detector

Category: Event detection

Status: PROPOSED

Purpose:
Identify potential seismic events within continuous recordings.

Original workflow proposal:
Three-component STA/LTA detection.

Proposed configuration:
- 1–8 Hz band.
- 1-second STA.
- 30-second LTA.
- Trigger thresholds of 3.0 and 1.5.
- Candidate merging.
- Minimum duration criterion.

All parameters require investigation and empirical validation.

---

### F-005: Physical signal feature extraction

Category: Feature engineering

Status: PROPOSED

Purpose:
Extract interpretable measurements that may help distinguish slope collapse, earthquakes and background noise.

Candidate measurements:
- Signal duration.
- Frequency-band energy ratios.
- Spectral centroid.
- Envelope evolution.
- Rise and decay characteristics.
- Spectral bandwidth.
- Signal-to-noise ratio.
- Cross-component relationships.

Individual features must be evaluated before adoption.

---

### F-006: Three-class classification

Category: Machine learning

Status: PROPOSED

Purpose:
Distinguish between:

- Slope Collapse (SC).
- Earthquake (EQ).
- Noise (NO).

The three-class approach must be compared with simpler alternatives.

---

### F-007: Logistic regression baseline

Category: Machine learning

Status: PROPOSED

Purpose:
Establish an interpretable baseline classifier.

Potential advantages:
- Simplicity.
- Interpretability.
- Low computational requirements.

---

### F-008: LightGBM classifier

Category: Machine learning

Status: PROPOSED

Purpose:
Investigate gradient-boosted decision trees for classifying seismic event features.

The workflow proposes LightGBM as its primary classifier, but this preference is not yet approved.

---

### F-009: Random forest comparison

Category: Machine learning

Status: PROPOSED

Purpose:
Provide an alternative tree-based classifier for comparative evaluation.

---

### F-010: CNN classifier

Category: Deep learning

Status: PROPOSED

Purpose:
Investigate whether a one-dimensional convolutional neural network provides useful improvements over conventional feature-based classification.

Implementation is conditional on time, data availability and baseline results.

---

### F-011: Probability calibration

Category: Model reliability

Status: PROPOSED

Purpose:
Investigate whether model probabilities correspond to observed class frequencies.

Candidate methods:
- Isotonic regression.
- Alternative calibration approaches.

Evaluation requirements:
- Brier score.
- Expected calibration error.
- Independent calibration data.

---

### F-012: Alarm decision mechanism

Category: Operational logic

Status: PROPOSED

Purpose:
Convert model predictions into an operational alarm decision.

Candidate mechanisms:
- Probability threshold.
- Consecutive-window persistence.
- N-of-M voting.

False alarms and detection delay must be evaluated together.

---

### F-013: False-alarm evaluation

Category: Evaluation

Status: PROPOSED

Purpose:
Measure how frequently the system generates alarms when no target event is present.

Evaluation should consider:
- False alarms per unit of exposure.
- Seasonal variation.
- Missing data.
- Background seismic activity.
- Uncertainty in estimated rates.

---

### F-014: External dataset validation

Category: Generalization

Status: PROPOSED

Purpose:
Investigate whether the approach transfers to seismic recordings from independent locations and networks.

Requirements:
- Source provenance.
- Licensing.
- Event-level independence.
- Consistent evaluation.
- Domain differences.

---

### F-015: Negative-control experiments

Category: Scientific validation

Status: PROPOSED

Purpose:
Test whether the system incorrectly identifies unrelated seismic or environmental signals as target events.

Negative controls must be defined before final evaluation.

---

### F-016: Timed target-event replay

Category: Evaluation

Status: PROPOSED

Purpose:
Evaluate the frozen detection pipeline against the target event recording.

Potential measurements:
- Detection delay.
- Alarm score.
- Classification output.
- False-alarm context.

This is a case-study evaluation, not a substitute for independent generalization testing.

---

### F-017: Precursor catalogue recovery

Category: Extended research

Status: PROPOSED

Purpose:
Investigate the recovery of previously catalogued precursor events.

This is a separate sensitivity and event-recovery objective.

Its inclusion in the final scope depends on feasibility and available time.

---

### F-018: FastAPI demonstration interface

Category: Prototype interface

Status: PROPOSED

Purpose:
Expose the detection pipeline through a simple API.

This is optional and subordinate to the scientific research and offline prototype.

---

## 5. ALTERNATIVE FEATURES DISCOVERED DURING RESEARCH

No additional features registered yet.

New approaches discovered during literature review or experimentation should be added here before they are treated as project components.

---

## 6. REJECTED FEATURES

No features rejected yet.

Rejected features must remain documented with their reasons and relevant decision IDs.

---

## 7. CURRENT FEATURE SUMMARY

Total candidate features: 18

Accepted: 0

Under investigation: 0

Testing: 0

Rejected: 0

Deferred: 0

All 18 features are currently PROPOSED.

---

## 8. FEATURE APPROVAL POLICY

Before approving a feature, evaluate:

1. Scientific justification.
2. Relevance to the primary research objective.
3. Evidence from relevant literature.
4. Data and implementation feasibility.
5. Computational cost.
6. Evaluation requirements.
7. Contribution to the final deliverable.
8. Opportunity cost within the eight-week schedule.

A feature should not be added simply because it is technically interesting.

---

END OF FEATURE REGISTER
