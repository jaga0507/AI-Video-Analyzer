# Week 4 — Data Quality and Bias Audit Report

## 1. Project and Data Overview

**Project:** AI Trending Video Analyzer  
**Project title:** *AI Trending Video Analyzer: A Multimodal AI System for Short-Form Video Marketing Analysis*  
**Purpose:** The system is intended to help marketers, content creators, and small businesses understand creative characteristics in short-form marketing videos. The planned application will analyse visual content, audio, hooks, messaging, video structure, and calls to action (CTAs).

**Audited dataset:** Video Aesthetics Database (VADB)  
**Dataset source:** https://huggingface.co/datasets/BestiVictoryLab/VADB  
**Selected pathway:** Pathway B — CSV/Excel  
**Audited output:** `data/pipeline_v1/tabular/prepared_table.csv`  
**Matching manifest:** `data/pipeline_v1/tabular/pipeline_manifest.json`

The Week 3 pipeline inspected 10,488 records and 17 source columns. It produced a prepared table containing the same 10,488 records and 13 expected annotation columns. Four additional `Unnamed` columns were excluded because they were outside the expected VADB annotation schema. Source inspection recorded three of these columns as entirely missing and one (`Unnamed: 16`) as containing one non-missing value. No records were removed.

The pipeline preserved the original missing values in the four visual attributes rather than imputing or deleting them. This was an intentional preparation decision: it keeps source information unchanged and makes missingness visible for downstream analysis.

Two project requirements are relevant:
- **O1 / FR2 — Multimodal analysis:** the complete application needs video frames, visual information, audio, and speech information.
- **O3 / NFR2 — Detection accuracy:** evaluation requires labelled examples containing relevant features and target labels.

**Scope limitation:** VADB provides annotated tabular metadata, not the original video and audio content. It does not provide speech, hook, or CTA labels. Therefore, it can support exploratory analysis and development involving the available visual metadata, but it cannot by itself evaluate the complete multimodal application.

## 2. Five-Dimension Quality Scorecard

| Dimension | Project-specific finding | Assessment |
|---|---|---|
| Completeness | `expression`, `movement`, `costume`, and `makeup` each have 2,355 missing values (approximately 22.45%). | Warning |
| Consistency | The prepared table has the expected 13 columns and appropriate basic data types. A source-level label whitespace inconsistency remains. | Pass with documented limitation |
| Accuracy | All 20 sampled records matched their corresponding source values. The factual accuracy of the original annotations was not independently verified. | Pass for sample-level preservation only |
| Timeliness | The exact source version, collection date, and update frequency have not been verified. | Not verified |
| Uniqueness | No exact duplicate rows were detected in the original inspection or prepared output. Duplicate underlying videos were not independently checked. | Pass for exact row duplicates only |

### Completeness

Each of the four visual attributes has 2,355 missing values out of 10,488 records, approximately 22.45%. The pipeline retained these missing values. It did not fill them with replacement values or remove affected records. Therefore, the preparation pipeline handled missingness transparently, but the source-data completeness issue remains unresolved.

### Consistency

The prepared output contains exactly the 13 expected columns. However, the source contains two label strings that differ by leading whitespace: `' Character(News)'` and `'Character(News)'`. These were preserved during preparation. The labels should not be merged automatically without confirming that they represent the same category.

### Accuracy

A deterministic sample of 20 records was compared with the corresponding source records. All sampled values matched. This demonstrates that the preparation process preserved the sampled source values; it does not establish that the original VADB annotations are factually correct.

### Timeliness

The pipeline manifest records the source version as **Not verified**. The collection date and update frequency have also not been verified.

### Uniqueness

The original inspection and prepared-output check both recorded zero exact duplicate rows. This does not rule out different rows referring to the same underlying video, which was not independently checked.

## 3. Validation Findings

Two validation rules were applied to the prepared output.

### Rule 1 — Required Column Validation

**Condition:** The prepared CSV must contain exactly the 13 expected columns.

**Observed evidence:**
- Expected columns: 13
- Actual columns: 13
- Column structure matches: `True`

**Result:** PASS.

**Action if failed:** Stop processing and investigate missing, unexpected, or incorrectly named columns.

### Rule 2 — Missing-Value Reporting

**Condition:** Missing values in the four visual attributes must be counted and reported without silently removing or replacing them.

| Field | Missing values |
|---|---:|
| `expression` | 2,355 |
| `movement` | 2,355 |
| `costume` | 2,355 |
| `makeup` | 2,355 |

**Result:** PASS.

**Action if failed:** Stop processing and investigate unexpected changes to missing-value counts. Do not automatically remove or impute records without justification.

Both validation rules passed. This means the pipeline met its stated validation conditions. It does **not** mean that the underlying missing-value issue has been resolved. The distinction is important: the data-processing checks passed, while the source dataset still has a completeness limitation.

## 4. Duplicate, Anomaly and Coverage Findings

### Duplicate findings

The original dataset inspection and prepared output both recorded zero exact duplicate rows. Different records may still refer to the same underlying video; this was not independently checked.

### Coverage findings

The records were grouped according to whether all four visual attributes (`expression`, `movement`, `costume`, and `makeup`) were available.

| Group | Number of records |
|---|---:|
| Complete visual records | 8,133 |
| Records with missing visual attributes | 2,355 |
| **Total** | **10,488** |

The category distribution shows that missingness is concentrated in particular labels.

**Complete visual records:**
- Characters (Film and Television): 4,148
- Character (Variety): 1,491
- Character (Random Shots): 1,263
- Character (News): 1,230
- Character (News) with a leading space: 1

**Records with missing visual attributes:**
- Landscape: 1,228
- Architecture: 916
- Food: 211

All 8,133 complete records belong to character-related categories, while all 2,355 records with missing visual attributes belong to landscape, architecture, or food categories. This is a clear category-related coverage difference in the audited table.

### Additional anomaly — Label whitespace inconsistency

The source dataset contains two separate values: `' Character(News)'` (1,230 records) and `'Character(News)'` (1 record). The prepared CSV contains the same values and counts. This confirms that the leading whitespace originated in the source and was preserved during preparation.

The two strings may be treated as separate categories during grouping, counting, or model evaluation. This is a source-level consistency issue. The labels were not automatically merged because their equivalence should be verified first.

## 5. Bias Assessment

**Identified risk category:** Data representation and missingness-related bias risk.

The missing values are not evenly distributed across the label categories. All records in the landscape, architecture, and food categories have missing values in the four visual attributes, while the character-related records have complete values for those attributes.

If records with missing values are excluded from analysis, character-related categories could become overrepresented. Analysis that relies on the four affected attributes may therefore describe character-related content more completely than landscape, architecture, or food content.

This is an **identified data coverage risk**, not proof that the complete AI system is biased or unfair. The effect on the accuracy or fairness of the complete application has not been measured. The current VADB table is supporting structured metadata, not the complete multimodal application dataset.

**Control measures:**
1. Preserve all original records during preparation.
2. Report missingness by category before analysis.
3. Avoid silently removing records with missing attributes.
4. Compare results across complete and incomplete groups where appropriate.
5. Investigate the original annotation process to understand the missingness pattern.

## 6. Privacy, Rights and Governance

### Provenance and version

The dataset source, preparation process, output path, and SHA-256 output hash are recorded in the pipeline manifest. The exact upstream dataset version and collection date have not been verified.

### Rights and permissions

The dataset is identified as licensed under **CC BY-NC 4.0**. Use must retain appropriate attribution and comply with the non-commercial conditions. Commercial use should not be assumed to be permitted.

### Privacy and sensitive data

The audited prepared CSV contains tabular annotations and metadata rather than raw video or audio recordings. The original video materials may contain identifiable people. Original videos, extracted faces, audio recordings, or other identifiable media should not be uploaded to a public repository unless their use and sharing are explicitly permitted.

### Consent and collection basis

The original collection and consent basis for the underlying video material have not been independently verified.

### Ongoing maintenance

Pipeline provenance and output integrity information are recorded. The original dataset's update schedule has not been verified. Dataset relevance, provenance, and permissions should be reviewed before final model evaluation or any wider use.

## 7. Mitigation and Impact on Requirements

| Issue | Proposed mitigation | Requirement impact |
|---|---|---|
| Missing visual attributes | Preserve records and investigate missingness by category. Do not claim the source completeness issue is fixed by the pipeline checks. | May limit feature availability for O3 / NFR2 evaluation. |
| Category coverage difference | Report category-level coverage and avoid comparisons that ignore missingness. | Helps prevent misleading evaluation results. |
| Label whitespace inconsistency | Inspect source labels and document any justified standardisation. | Improves category grouping and data consistency. |
| Unverified source version | Verify the dataset release and collection information. | Improves reproducibility and provenance. |
| Limited data type | Obtain suitable video and audio samples with relevant annotations. | Necessary for complete O1 / FR2 evaluation. |
| Unverified collection basis | Review available dataset documentation and permissions. | Supports responsible academic data use. |

The Week 3 data-engineering pipeline successfully produced a prepared table with the required schema, preserved all 10,488 records, retained source missingness for reporting, and recorded provenance and output integrity information. These are completed processing outcomes.

However, the source missingness and category coverage difference remain. In addition, VADB does not contain the original video/audio material or the task-specific speech, hook, and CTA labels required to evaluate the complete multimodal application. Further suitable video and audio data will be needed for that evaluation.

## 8. Quality-Gate Decision

# Final decision: GO WITH CONDITIONS

The prepared VADB table is suitable for continued non-commercial academic data preparation and exploratory analysis. This decision is supported by the successful required-column validation, preservation of all 10,488 records, successful 20-record source-to-output comparison, reporting of missing-value counts, zero detected exact duplicate rows, and recorded pipeline provenance/output hash.

The decision is conditional because the dataset has unresolved limitations and is not sufficient to evaluate the complete AI Trending Video Analyzer.

### Evidence supporting the decision

1. The required 13-column structure passed validation.
2. All 10,488 records were preserved during preparation.
3. All 20 sampled records matched their corresponding source values.
4. Missing-value counts were detected and reported without silent removal or imputation.
5. No exact duplicate rows were detected.
6. The coverage analysis identified a clear relationship between missing visual attributes and label categories.
7. Dataset provenance and the prepared output hash are recorded in the pipeline manifest.

### Priority unresolved actions

1. Investigate the missing-value and category-coverage differences.
2. Investigate the leading-whitespace label inconsistency before any standardisation.
3. Verify the source version, collection information, and applicable permissions.
4. Obtain suitable video and audio data with relevant annotations for complete multimodal evaluation.

### Residual risks

- Missing visual attributes remain in the source-derived prepared table.
- Original annotation accuracy has not been independently verified.
- Source version, collection date, and collection basis remain unverified.
- The dataset does not contain all data required for multimodal evaluation.
- The effect of the observed coverage difference on the complete AI system has not been measured.

### Re-review triggers

The quality gate should be reviewed when missingness and label consistency have been investigated, provenance and permissions have been verified, or suitable video and audio datasets have been introduced.

**Conclusion:** The Week 3 preparation process passed its defined structural and preservation checks. The prepared VADB table receives **GO WITH CONDITIONS** for continued non-commercial academic preparation and exploratory analysis. The remaining conditions relate to limitations in the source data and its suitability for full multimodal evaluation, not a failure of the completed preparation pipeline.
