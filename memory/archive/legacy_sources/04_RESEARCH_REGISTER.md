# RESEARCH REGISTER
## Slope Collapse Detection Research Project

Version: 1.0
Status: Active
Last updated: 22 December 2026

---

## 1. PURPOSE

This register maintains the scientific evidence base of the project.

It records:
- Academic papers.
- Scientific publications.
- Seismic datasets.
- Event catalogues.
- Technical documentation.
- Experimental findings.
- Verified scientific claims.
- Methodological limitations.

The register is the authoritative reference for research evidence.

ChatGPT must not invent citations, publication details, dataset properties or scientific findings.

---

## 2. SOURCE IDENTIFICATION

Every source receives a unique ID.

Use the following prefixes:

- LIT-XXX: Academic literature.
- DATA-XXX: Datasets and catalogues.
- DOC-XXX: Technical documentation.
- EXP-XXX: Experimental findings.
- CLAIM-XXX: Important scientific claims linked to supporting sources.

Example:

LIT-001
DATA-001
EXP-001

Never reuse an existing ID.

---

## 3. SOURCE VERIFICATION STATUS

- UNVERIFIED: Mentioned but not independently checked.
- PARTIALLY_VERIFIED: Some source details or claims have been checked.
- VERIFIED: Source identity and relevant details have been checked.
- INACCESSIBLE: Source cannot currently be accessed.
- REJECTED: Source is unsuitable or unreliable for the intended purpose.

Verification of a source does not mean every claim within it is correct.

---

## 4. LITERATURE RECORD TEMPLATE

### SOURCE ID: LIT-XXX

Title:

Authors:

Publication year:

Journal / Conference:

DOI / URL:

Source type:

Verification status:

### Research objective
What question does the publication investigate?

### Methodology
What methods were used?

### Main findings
What did the authors report?

### Relevant findings for this project
How does this research relate to slope-collapse detection?

### Limitations
What limitations did the authors identify?

### Independent assessment
What limitations or concerns have we identified?

### Relevant quotations
Record exact passages with page numbers where necessary.

### Related records
- Research claims:
- Feature IDs:
- Decision IDs:
- Open question IDs:

---

## 5. DATASET RECORD TEMPLATE

### SOURCE ID: DATA-XXX

Dataset name:

Authors / Organization:

Publication year:

DOI / URL:

Repository:

Licence:

Access status:

Verification status:

### Dataset description
What does the dataset contain?

### Event types
What types of seismic events are represented?

### Recording information
- Sampling frequency:
- Number of components:
- Recording duration:
- Instrument information:
- Units:

### Provenance
Where were the recordings collected?

Are event IDs, stations, dates and locations available?

### Data quality
What limitations, missing information or inconsistencies exist?

### Suitability for this project
Can this dataset legitimately support slope-collapse detection research?

### Potential risks
- Data leakage.
- Duplicate events.
- Label uncertainty.
- Domain differences.
- Licensing restrictions.
- Missing provenance.

### Related records
- Feature IDs:
- Decision IDs:
- Open question IDs:

---

## 6. EXPERIMENTAL FINDINGS

Experimental results must be recorded separately from literature claims.

### EXPERIMENT ID: EXP-001

Experiment title: One-minute NK.KKN waveform retrieval smoke test

Date: 22 December 2026

Objective: Check whether a short waveform interval can be retrieved from the EarthScope dataselect service.

Hypothesis: A 60-second request for the target-event interval will return MiniSEED records for the three expected KKN broadband channels.

Dataset used: NK.KKN, 2026-08-26 02:52:10–02:53:10 UTC.

Method: Project owner ran a curl request to EarthScope dataselect for network NK, station KKN, wildcard location, BH? channels, and the one-minute interval. The returned MiniSEED fixed headers were inspected locally for record count, network, station, location, channel, start/end times, and sample rate. ObsPy was unavailable in the checking environment, so no waveform decoding or scientific signal inspection was performed.

Configuration: HTTP GET, format=miniseed; output file `/tmp/kkn_stage0_60s.mseed`.

Evaluation metrics: HTTP status, byte count, record count, channel IDs, time coverage and sample rate.

Results: HTTP 200; 19,968 bytes; 39 records of 512 bytes; streams NK.KKN with blank location and channels BHE, BHN and BHZ; 50 Hz; each stream's records span 02:52:10–02:53:10 UTC and sum to 3,001 samples. The request returned data for this interval.

Limitations: This verifies one minute only. It does not establish continuous archive coverage, gap distribution, response metadata, waveform-unit correctness, or scientific suitability. The temporary file is outside the project folder and is not a durable project artifact.

Reproducibility information: Query and result are described above; source documentation is DOC-001. Repeat by running the one-minute curl request in the project owner's local environment.

Related records:
- Source IDs: DOC-001, DATA-001.
- Open question IDs: Q-001, Q-002.

Status: COMPLETED (access smoke test only)

### EXPERIMENT ID: EXP-002

Experiment title: Target-minute NK.KKN response-metadata retrieval

Date: 22 December 2026

Objective: Check whether response-level station metadata can be retrieved for the target-event interval.

Hypothesis: The station service will return channel metadata and instrument responses for the three KKN broadband components.

Dataset used: NK.KKN, 2026-08-26 02:52:10–02:53:10 UTC.

Method: Project owner ran the Python station-service request and shared its console output. The XML file is reported at `stage_zero/response/kkn_stage0_response.xml`; its contents have not been independently inspected here.

Configuration: FDSN station service, `level=response`, `format=xml`, channels BH?, for the target minute.

Evaluation metrics: HTTP status, response byte count, channel identifiers, sample rate, channel start/end dates, and whether a response element was reported.

Results (owner-reported script output): HTTP 200; 158,624 bytes; NK.KKN with blank location and BHE, BHN and BHZ; each reports sample rate 5E01 (50 Hz), response present, start 2016-05-22 and no end date shown.

Limitations: This is output-level cross-checking only; the XML contents were not inspected. The time-limited request does not establish whether other historical channel/response epochs exist. It does not establish full archive coverage or validate the scientific waveform units.

Reproducibility information: Owner's script output and relative saved path are recorded above. A follow-up query without time constraints is needed to enumerate available epochs.

Related records:
- Source IDs: DOC-002, DATA-001.
- Open question IDs: Q-002.

Status: COMPLETED (target-interval metadata access check only)

### EXPERIMENT ID: EXP-003

Experiment title: Unrestricted-time NK.KKN channel/response epoch listing

Date: 22 December 2026

Objective: Check how many NK.KKN channel entries the station service returns when no time limits are supplied.

Hypothesis: The service will return channel entries with start/end dates and response-presence information for the available KKN BH? channels.

Dataset used: NK.KKN station metadata, all times returned by the station service.

Method: Project owner ran a Python query to the FDSN station service using `level=response`, `format=xml`, and no start/end time constraints, then shared the script output. The XML file is reported at `stage_zero/response/kkn_all_response_epochs.xml`; the file itself has not been inspected here.

Configuration: Network NK, station KKN, wildcard location, channels BH?, no time bounds.

Evaluation metrics: HTTP status, response byte count, channel entries, channel start/end dates, sample rate, and whether a response element was reported.

Results (owner-reported script output): HTTP 200; 158,550 bytes; exactly three entries: NK.KKN with blank location, BHE, BHN and BHZ; each reports start 2016-05-22, no end date shown, sample rate 5E01 (50 Hz), and response present.

Limitations: Output-level report only; XML response values, units, stages and sensitivities were not inspected. One channel entry per component in this response does not prove that the instrument response was unchanged or that the metadata are scientifically suitable.

Reproducibility information: Owner's script output and saved relative path are recorded above. Inspect the saved StationXML to evaluate the response fields.

Related records:
- Source IDs: DOC-002.
- Open question IDs: Q-002.

Status: COMPLETED (unrestricted metadata listing only)

### EXPERIMENT ID: EXP-004

Experiment title: Read KKN response sensitivity and units from StationXML

Date: 22 December 2026

Objective: Identify the response sensitivity, reference frequency, units and number of response stages reported for each KKN broadband component.

Hypothesis: The saved response-level StationXML contains sensitivity and unit information for BHE, BHN and BHZ.

Dataset used: NK.KKN response-level StationXML saved at `stage_zero/response/kkn_all_response_epochs.xml`.

Method: The project owner ran `kkn_response_reading.py` locally and shared its printed output. The XML file itself was not inspected here.

Configuration: Parse the channel response sensitivity, reference frequency, input/output units and stage count.

Evaluation metrics: Channel IDs; sensitivity and reference frequency; units; response-stage count.

Results (owner-reported script output): BHE, BHN and BHZ each report sensitivity 6.36672E8 at 0.05 Hz, input units m/s, output units counts, and 15 response stages. The values printed for the three components are identical.

Limitations: These are parsed-output claims, not direct inspection of the XML by ChatGPT. The scalar sensitivity is specified at a reference frequency; this result does not establish a frequency-independent correction, verify the stages' detailed transfer functions, prove stable instrument response across the full archive, or validate the waveform processing.

Reproducibility information: Owner ran `kkn_response_reading.py` from the `stage_zero/` working folder against the saved StationXML.

Related records:
- Source IDs: DOC-002.
- Open question IDs: Q-002.

Status: COMPLETED (owner-reported response-field inspection)

### EXPERIMENT ID: EXP-XXX

Experiment title:

Date:

Objective:

Hypothesis:

Dataset used:

Method:

Configuration:

Evaluation metrics:

Results:

Limitations:

Reproducibility information:

Related records:
- Source IDs:
- Feature IDs:
- Decision IDs:
- Open question IDs:

Status:
PROPOSED / RUNNING / COMPLETED / INVALIDATED

---

## 7. SCIENTIFIC CLAIM REGISTER

Important claims must have traceable evidence.

### CLAIM ID: CLAIM-XXX

Claim:

Claim category:
- Established background knowledge.
- Literature-reported finding.
- Dataset-specific observation.
- Experimental finding.
- Hypothesis.
- Inference.

Supporting source IDs:

Contradicting source IDs:

Evidence strength:

Limitations:

Current assessment:
SUPPORTED / PARTIALLY_SUPPORTED / CONTESTED / UNSUPPORTED

Important:
A claim must never be promoted to established knowledge merely because it appears repeatedly in AI-generated answers.

---

## 8. SOURCES CHECKED DURING INITIAL STAGE 0 FEASIBILITY

These records document source material inspected on 22 December 2026. The service documentation establishes how requests are made; it does not establish that the KKN archive is complete. The catalogue's short event-window access claim was independently reproduced as EXP-001; its larger linked asset and response metadata have not been independently checked.

### SOURCE ID: DOC-001

Title: FDSNWS Dataselect Web Service Documentation, Version 1

Publisher: NSF National Geophysical Facility / EarthScope

URL: https://service.earthscope.org/fdsnws/dataselect/docs/1/

Source type: Official waveform-service documentation

Verification status: VERIFIED — documentation page accessed and relevant request behavior inspected.

Relevant information: The service retrieves time-series data by network, station, location, channel and time range. The documentation recommends direct use of the EarthScope HTTPS endpoint, shows ObsPy's `EARTHSCOPE` client, and recommends limiting requests to one station and at most 24 hours per query.

Limitations: This documents the service interface only. It does not prove NK.KKN data availability, continuity, response metadata or licensing for the full project period.

Related open questions: Q-001, Q-004.

### SOURCE ID: DOC-002

Title: FDSNWS Station Web Service Documentation, Version 1

Publisher: NSF National Geophysical Facility / EarthScope

URL: https://service.earthscope.org/fdsnws/station/1/

Source type: Official station-metadata service documentation

Verification status: VERIFIED — documentation page accessed and relevant query behavior inspected.

Relevant information: The service provides station metadata at network, station, channel and response levels. The documentation says `level=response` provides details needed for signal processing and conversion to physical measurements. It also states that `includeavailability` and `matchtimeseries` parameters are retired in the current service.

Limitations: No NK.KKN response query was completed in this session. Availability and response epochs remain unverified for the project's required dates.

Related open questions: Q-002, Q-004.

### SOURCE ID: DOC-003

Title: MUSTANG Metrics Web Service Documentation, Version 1 — current availability-service notice

Publisher: NSF National Geophysical Facility / EarthScope

URL: https://service.earthscope.org/mustang/metrics/1/

Source type: Official service documentation/status notice

Verification status: VERIFIED — current documentation page accessed; the notice was inspected.

Relevant information: The notice says the EarthScope FDSN availability service has been out of service since 2026-07-27 for an undetermined period. Metrics derived from that service, including time-series percent-availability and gap metrics, are consequently unavailable until a replacement service is implemented.

Limitations: This reports service status, not NK.KKN waveform availability. It does not establish when the service will return or which alternative method will be most efficient.

Related open questions: Q-001.

### SOURCE ID: DATA-001

Title: Station KKN 3-Component Broadband Waveform for 26 August 2026 (miniSEED); listed within *Public Data Resources for the 26 August 2026 Nepal Hazard Cascade*, version 2026-09-28

Authors / Organization: Liaskos, Evelpidou, Spyrou and Khadka; catalogue hosted by the National and Kapodistrian University of Athens and Tribhuvan University.

Catalogue DOI: https://doi.org/10.5281/zenodo.23034746

Resource page: https://evelpidou.nkua.cloud/Nepal-Flood-2026-Catalogue/assets/acand_c9e0a045-c287-5f6d-ed67-91bd42356f01/

Source type: Third-party catalogue entry for a waveform resource

Verification status: PARTIALLY_VERIFIED — the catalogue page was accessed, and the one-minute waveform request was independently reproduced as EXP-001; the catalogue's linked full asset and StationXML were not independently checked.

Reported information: The page lists a 14.0 MB miniSEED event waveform and records that a corrected NK.KKN one-minute waveform request and event-date StationXML retrieval succeeded. The one-minute request was independently reproduced in EXP-001. The catalogue explicitly says its review did not perform scientific validation and that only an event-date/one-minute access check is documented.

Limitations: This is not evidence of continuous multi-year coverage, complete gap statistics, or all instrument-response epochs. Its displayed filename uses an IC.KKN label, while the page says the corrected native station is NK.KKN; the NK identity and actual asset must be confirmed from the waveform and metadata themselves before use.

Related open questions: Q-001, Q-002, Q-003.

## 9. INITIAL RESEARCH AREAS

The following areas require investigation.

No conclusions are established yet.

### R-AREA-001: Seismic signatures of slope collapse

Investigate:
- Signal duration.
- Frequency characteristics.
- Onset behavior.
- Waveform evolution.
- Source distance effects.
- Geological and propagation effects.

### R-AREA-002: Distinguishing slope collapse from earthquakes

Investigate:
- Physical signal differences.
- Spectral characteristics.
- Duration-based discrimination.
- P/S phase information.
- Limitations of individual features.

### R-AREA-003: Seismic background noise

Investigate:
- Environmental noise.
- Seasonal noise variation.
- Instrument noise.
- Human-generated signals.
- False detection mechanisms.

### R-AREA-004: Seismic event detection methods

Investigate:
- STA/LTA.
- Alternative trigger methods.
- Candidate generation.
- Detection sensitivity.
- False trigger behavior.

### R-AREA-005: Machine learning for seismic classification

Investigate:
- Logistic regression.
- Random forest.
- Gradient boosting.
- LightGBM.
- Convolutional neural networks.
- Three-class versus binary classification.

### R-AREA-006: Cross-site generalization

Investigate:
- Instrument differences.
- Sampling frequency differences.
- Geological differences.
- Domain shift.
- Event-level dataset leakage.
- External validation.

### R-AREA-007: Probability calibration and alarm evaluation

Investigate:
- Probability calibration.
- Threshold selection.
- False-alarm rates.
- Detection delay.
- Statistical uncertainty.

### R-AREA-008: Slope-collapse precursor research

Investigate:
- Published precursor catalogues.
- Event definitions.
- Detection sensitivity.
- Reproducibility.
- False matches.

---

## 10. RESEARCH INTEGRITY RULES

1. Never invent a paper, author, DOI, dataset or result.
2. Distinguish the authors' findings from our interpretation.
3. Record page numbers for important claims whenever available.
4. Verify source details before treating them as reliable.
5. Identify contradictory findings rather than hiding them.
6. Do not treat correlation as causation.
7. Do not assume results from one geological setting transfer to another.
8. Record negative and unsuccessful experimental findings.
9. Preserve the original source whenever possible.
10. Link important research findings to project decisions.

When evidence is unavailable, explicitly write:

NOT VERIFIED

When a claim cannot be established from the available sources, write:

INSUFFICIENT EVIDENCE

---

## 11. CURRENT RESEARCH STATUS

Academic papers registered: 0

Datasets / catalogue resources registered: 1 (DATA-001; partial verification only)

Technical documentation sources registered: 3 (DOC-001, DOC-002 and DOC-003)

Experimental findings registered: 4 (EXP-001 waveform access; EXP-002 target-time response metadata access; EXP-003 unrestricted response listing; EXP-004 response-field inspection)

Scientific claims registered: 0

Research areas identified: 8

All research areas remain open for investigation.

---

END OF RESEARCH REGISTER
