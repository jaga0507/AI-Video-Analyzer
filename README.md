# AI Trending Video Analyzer

A Multimodal AI System for Short-Form Video Marketing Analysis

## Project Overview

The AI Trending Video Analyzer is a proposed multimodal AI system designed to analyse uploaded short-form marketing videos and identify the marketing techniques used within them.

The system combines audio transcription, visual analysis, optical character recognition (OCR) and multimodal AI to generate structured, evidence-based marketing insights.

**Current status:** Under development. The structured AI integration component has been implemented and provisionally evaluated.

## Problem Statement

Small businesses, marketers and content creators find it difficult to systematically analyse marketing techniques in short-form videos. Identifying hooks, messaging, emotional appeals, video structure and calls to action (CTAs) manually can be time-consuming and subjective.

Existing marketing guidelines provide useful creative principles but require users to apply these principles manually when evaluating individual videos.

This project addresses the engineering gap by proposing an automated multimodal analysis system that identifies marketing elements and provides supporting evidence.

## Related Work

| Reference | Relevance |
|---|---|
| [Short-form video advertising research](https://www.sciencedirect.com/science/article/pii/S0969698922002636) | Relationship between advertising content attributes and consumer engagement |
| [TikTok Creative Codes](https://ads.tiktok.com/business/en-US/creative-codes) | Creative principles covering attention, structure, sound and advertising techniques |
| [Google ABCDs of Effective Video Ads](https://services.google.com/fh/files/misc/formarketingshortsabcdsonesheeters.pdf) | Creative principles for effective video advertising |

Unlike guideline-based resources, the proposed system aims to automatically analyse uploaded videos and generate evidence-based insights.

## Project Objectives

- **O1:** To design a multimodal AI pipeline for extracting and processing audio and visual data from uploaded short-form videos.
- **O2:** To develop an AI-based system for detecting hooks, messages, emotional appeals, video structures and CTAs.
- **O3:** To evaluate the system's accuracy, evidence, latency and cost using manually labelled short-form videos.

## Target Users

- Small business owners
- Digital marketers
- Content creators

## Proposed System Architecture

    Video Upload
         |
         v
    Video Preprocessing
         |
         +-- Audio Extraction and Transcription
         +-- Shot Detection and Frame Extraction
         +-- Optical Character Recognition
         |
         v
    Multimodal AI Analysis
         |
         v
    Evidence and Marketing Insight Generation
         |
         v
    Structured Output Validation and Guardrails
         |
         v
    Analysis Results and Review Interface

The architecture represents the proposed complete system. The coursework repository currently contains data engineering, evaluation and structured AI integration components.

## Technology Stack

| Component | Technology |
|---|---|
| Programming language | Python |
| Video and audio processing | FFmpeg, OpenCV |
| Shot detection | PySceneDetect |
| Speech recognition | Whisper |
| Optical character recognition | PaddleOCR |
| Primary AI model | Gemini 3.5 Flash-Lite (provisional) |
| Structured outputs | JSON and schema validation |
| Security | Input and output guardrails |
| Version control | Git and GitHub |

## Data Sources and Attribution

### Primary Dataset

**VADB (Video Aesthetics Database)**

- Provider: BestiVictoryLab
- Source: https://huggingface.co/datasets/BestiVictoryLab/VADB
- Recorded licence: CC BY-NC 4.0
- Prepared records: 10,488
- Prepared attributes: 13 columns
- Modifications: Four unintended columns were removed. Original records and missing values were preserved.

The canonical prepared dataset is located at:

`data/pipeline_v1/tabular/prepared_table.csv`

The dataset supports structured visual attribute analysis but does not provide sufficient ground truth for complete hook, CTA or marketing performance evaluation.

External processing authorisation remains unresolved. Week 6 API evaluation was therefore restricted to independently generated synthetic practice data.

### Supporting and Potential Sources

- [TikTok Creative Codes](https://ads.tiktok.com/business/library/TikTok_CreativeCodes_May2023.pdf)
- [Pitt Ads Dataset](https://people.cs.pitt.edu/~kovashka/ads/)
- [TikTok Creative Center](https://ads.tiktok.com/business/creativecenter/)

These resources provide marketing guidance or potential evaluation material. Their use remains subject to applicable access and licensing conditions.

## Responsible AI Considerations

| Risk | Mitigation |
|---|---|
| AI hallucination | Supporting evidence, timestamps and uncertainty reporting |
| Incorrect or biased interpretation | Clear classification criteria and manual evaluation |
| Prompt injection | Input validation and untrusted evidence handling |
| Invalid model outputs | Structured output validation |
| Privacy and unauthorised processing | Source checks and restricted evaluation scope |
| API failures | Controlled failure responses and recorded errors |

Private evaluation inputs, raw model responses and API credentials are excluded from the public repository.

## Repository Structure

    AI-Video-Analyzer/
    |
    |-- config/       Context, model, schema and guardrail configurations
    |-- data/         Prepared datasets and pipeline manifests
    |-- docs/         Weekly coursework documentation
    |-- evaluation/   Evaluation scripts and recorded results
    |-- notebooks/    Data engineering notebook
    |-- prompts/      Versioned prompt configurations
    |-- src/          Reusable AI integration service
    |-- README.md
    |-- .gitignore

## Weekly Coursework Progress

| Week | Focus | Status |
|---|---|---|
| 1 | Project scoping and problem definition | Completed |
| 2 | Requirements and system architecture | Completed |
| 3 | Data engineering and preparation | Completed |
| 4 | Data quality assessment | GO WITH CONDITIONS |
| 5 | Model selection and evaluation | Provisional selection |
| 6 | AI integration, prompt engineering and guardrails | Provisional practice implementation |

### Week 1 - Project Scoping

Defined the project problem, objectives, target users and initial system scope.

**Deliverables:**

- [Project Scope](docs/week1_project_scope.md)
- [Observation Sheet](docs/week1_observation_sheet.md)
- [System Map](docs/week1_system_map.png)

### Week 2 - Requirements and Architecture

Defined functional and non-functional requirements, evaluation criteria and system architecture.

**Deliverables:**

- [Requirements](docs/docs_week2_requirements.md)
- [Evaluation Criteria](docs/week2_evaluation_criteria.md)
- [Architecture Decisions](docs/week2_architecture_decisions.md)
- [System Architecture](docs/week2_architecture_v1.png)

### Week 3 - Data Engineering

Prepared the VADB dataset and established a reproducible data preparation pipeline.

**Results:**

- Original dataset: 10,488 records and 17 columns
- Prepared dataset: 10,488 records and 13 columns
- Four unintended columns removed
- Missing values preserved

**Deliverables:**

- [Data Inventory](docs/week3_data_inventory.md)
- [Pipeline Decisions](docs/week3_pipeline_decisions.md)
- [Pipeline Diagram](docs/week3_pipeline_diagram.png)
- [Pipeline Notebook](notebooks/week3_pipeline.ipynb)
- [Prepared Dataset](data/pipeline_v1/tabular/prepared_table.csv)
- [Pipeline Manifest](data/pipeline_v1/tabular/pipeline_manifest.json)
- [Historical Week 3 Manifest](data/week3_manifest.json)

### Week 4 - Data Quality Assessment

Evaluated dataset completeness, consistency, validity and suitability.

**Quality gate:** GO WITH CONDITIONS

The dataset contains missing visual attributes and requires explicit missing-value handling. It is suitable for limited structured visual analysis but insufficient for complete multimodal marketing evaluation.

**Deliverable:**

- [Data Quality Report](docs/week4_data_quality_report.md)

### Week 5 - Model Selection and Evaluation

Compared pretrained AI models through structured evidence reasoning tasks.

| Candidate | Decision |
|---|---|
| Gemini 3.5 Flash-Lite | Provisionally selected |
| Qwen 3.8 27B through Groq | Alternative hosted model |
| Qwen2.5-VL-3B-Instruct | Deferred local candidate |

**Evaluation results:**

| Metric | Gemini | Groq |
|---|---:|---:|
| Baseline completion | 100% | 60% |
| Completion after recovery | 100% | 100% |
| Primary answer correctness after recovery | 100% | 100% |
| Schema compliance after recovery | 60% | 100% |

Gemini was provisionally selected based on baseline operational reliability, evidence reasoning and existing integration requirements.

The evaluation measures structured evidence reasoning rather than complete multimodal video analysis. Processing authorisation remains unverified.

**Deliverables:**

- [Model Selection Decision Record](docs/week5_model_selection_decision_record.md)
- [Evaluation Results](evaluation/week5_evaluation_results.csv)
- [Evaluation Scripts](evaluation/)

### Week 6 - AI Integration, Prompt Engineering and Guardrails

Implemented a reusable AI integration service with context preparation, prompt configuration management, structured output validation and security guardrails.

**Configuration:**

| Component | Selected Version |
|---|---|
| Model | gemini-3.5-flash-lite |
| Prompt configuration | V2 Explicit |
| Context policy | v1.0 |
| Response schema | v1.0 |
| Guardrails | v1.1 |
| Release status | PROVISIONAL_PRACTICE_ONLY |

**Evaluation results:**

| Evaluation | Result |
|---|---|
| V1 synthetic task success | 8/10 |
| V2 synthetic task success | 9/10 |
| V3 synthetic task success | 9/10 |
| Integrated security tests | 8/8 passed |
| Integrated synthetic evaluation | 8/10 passed |
| Original VADB comparison | 30 not tested |
| Original VADB integration | 10 not tested |

The three-configuration comparison used guardrails v1.0, while integrated regression used v1.1. The full configuration comparison under v1.1 remains outstanding.

Two synthetic integration cases encountered API errors. Original VADB evaluation remains blocked because external processing authorisation is unresolved.

**Deliverables:**

- [Integration Report](docs/week6_integration_report.md)
- [Reusable AI Service](src/ai_service.py)
- [Context Policy](config/context_policy_v1.json)
- [Prompt Configurations](config/integration_configs_v1.json)
- [Response Schema](config/response_schema_v1.json)
- [Guardrail Policy](config/guardrail_policy_v1.json)
- [Original Comparison Record](evaluation/week6_prompt_context_comparison.csv)
- [Synthetic Comparison Results](evaluation/week6_synthetic_comparison.csv)
- [Initial Security Attempts](evaluation/week6_security_initial_attempts.csv)
- [Security Test Results](evaluation/week6_security_tests.csv)
- [Integration Regression Results](evaluation/week6_integration_results.csv)
- [Integration Version Bundle](config/integration_bundle_v1.json)

## Application Development Roadmap

| Phase | Development Task |
|---|---|
| 1 | Video validation and preprocessing |
| 2 | Audio transcription, frame extraction and OCR |
| 3 | Multimodal marketing element detection |
| 4 | Evidence timeline and uncertainty handling |
| 5 | Structured output and security integration |
| 6 | Review interface and complete pipeline integration |
| 7 | Accuracy, latency, cost and reliability evaluation |

## Next Steps

- Resolve outstanding dataset processing authorisation.
- Repeat affected prompt comparisons under guardrails v1.1.
- Improve actionable marketing recommendations.
- Address API availability limitations.
- Integrate the structured AI service with the complete video processing pipeline.
- Evaluate hook classification, CTA detection and evidence correctness using authorised videos.
- Measure end-to-end latency and API costs.

## Project Status

This project is currently under development for academic purposes. Existing evaluation results are preliminary and do not establish final acceptance of the complete multimodal system.
