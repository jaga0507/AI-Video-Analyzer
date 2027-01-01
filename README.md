## Problem Statement

Small businesses, marketers, and content creators find it difficult to systematically analyze marketing techniques in short-form videos. Identifying hooks, messaging, emotions, video structure, and CTAs manually can be time-consuming and subjective.

This project aims to develop a multimodal AI system that analyzes uploaded short-form videos using speech recognition, visual analysis, and LLMs.

## Evidence of the Problem

- Short-form video advertising research shows that content attributes such as entertainment and advertising strategies are linked to consumer engagement — *Journal of Retailing and Consumer Services*. [https://www.sciencedirect.com/science/article/pii/S0969698922002636](https://www.sciencedirect.com/science/article/pii/S0969698922002636)
- TikTok Creative Codes highlights video structure, attention, sound, and other creative principles as important factors in short-form advertising. [https://ads.tiktok.com/business/en-US/creative-codes](https://ads.tiktok.com/business/en-US/creative-codes)

## Initial Related Work / Existing Solutions

- **TikTok Creative Codes** provides guidelines for attention, video structure, sound, and creative techniques. **Limitation:** requires users to manually apply these principles when evaluating videos. [https://ads.tiktok.com/business/en-US/creative-codes](https://ads.tiktok.com/business/en-US/creative-codes)
- **Google ABCDs of Effective Video Ads** provides creative principles for effective video advertising. **Limitation:** does not automatically analyze uploaded videos. [https://services.google.com/fh/files/misc/formarketingshortsabcdsonesheeters.pdf](https://services.google.com/fh/files/misc/formarketingshortsabcdsonesheeters.pdf)

## Engineering Gap / Limitation

Existing marketing guidelines provide useful principles for creating short-form videos, but applying these principles to individual videos remains largely manual. This creates a need for an automated system combining **audio transcription, visual analysis, and multimodal AI** to identify and explain marketing techniques.

## Project Objectives

- **O1:** To design a multimodal AI pipeline for extracting and processing audio and visual data from uploaded short-form videos.
- **O2:** To develop an AI-based system for detecting hooks, messages, emotional appeals, video structures, and CTAs.
- **O3:** To evaluate the system's accuracy, evidence, latency, and cost using manually labelled short-form videos.

## Target Users

Small business owners, digital marketers, and content creators who want to analyze short-form promotional videos and understand their marketing techniques.

## Data Sources

- **TikTok Creative Codes** — Marketing guidelines covering hooks, video structure, sound, and creative techniques. [https://ads.tiktok.com/business/library/TikTok_CreativeCodes_May2023.pdf](https://ads.tiktok.com/business/library/TikTok_CreativeCodes_May2023.pdf)
- **Pitt Ads Dataset (Hussain et al., CVPR 2017)** — 3,477 video advertisements with annotations for topics, sentiments, and persuasive messages. [https://people.cs.pitt.edu/~kovashka/ads/](https://people.cs.pitt.edu/~kovashka/ads/)
- **TikTok Creative Center — Top Ads** — Public collection of high-performing TikTok advertisements for potential testing. [https://ads.tiktok.com/business/creativecenter/](https://ads.tiktok.com/business/creativecenter/)

## Dataset Attribution

This project uses the VADB (Video Aesthetics Database) dataset by BestiVictoryLab.

- **Source:** https://huggingface.co/datasets/BestiVictoryLab/VADB
- **Licence:** CC BY-NC 4.0
- **Prepared dataset:** [prepared_table.csv](data/pipeline_v1/tabular/prepared_table.csv)
- **Prepared dataset:** [prepared_table.csv](data/pipeline_v1/tabular/prepared_table.csv)
- **Modifications:** Four unintended columns were excluded during data preparation. Original records and missing values were preserved.

The dataset is used for non-commercial academic and research purposes. Original dataset rights and licence conditions remain applicable.

## Different from EduAdvisor

While EduAdvisor extracts information from academic resources to answer student queries, the AI Trending Video Analyzer analyzes **multimodal video content**, including frames and speech transcriptions, to identify marketing techniques.

## Responsible AI Risks

- **AI Hallucination:** The AI may detect marketing elements that are not present. **Solution:** Provide timestamps, supporting evidence, and uncertain classifications.
- **Wrong or Biased Interpretation:** The AI may misunderstand emotional, cultural, or marketing aspects. **Solution:** Use clear classification instructions, annotated examples, and explanations for results.

## Weekly Progress

| **Week** | **Focus** | **Deliverable** | **Status** |
|---|---|---|---|
| W1 | Project scope and problem definition | Project scope, problem evidence and initial research | ✅ |
| W2 | Requirements and system architecture | Functional and non-functional requirements, evaluation criteria and architecture decisions | ✅ |
| W3 | Data sources and dataset preparation | VADB dataset preparation and reproducible data pipeline | ✅ |
| W4 | Data quality and video extraction pipeline | Data quality assessment, video metadata, shot detection, frame extraction and speech transcription | ✅ |
| W5 | Model selection and multimodal analysis | Candidate comparison, controlled model evaluation, provisional model selection and OCR integration | ✅ |
| W6 | AI integration, prompt engineering and guardrails | Prompt comparison, structured output validation, security testing and reusable AI service | 🟡 |
| W7 | AI application enhancement (V2) | Controlled API retries, V1–V2 comparison, final verification and configuration bundle | ✅ |
| W8 | System evaluation | V2 execution evidence, baseline comparison, failure analysis and priority improvements | ✅ |
| W9 | Model and performance evaluation | Task-specific accuracy, latency, API cost and operational reliability | ⬜ |
| W10 | System integration | Integrated video analysis pipeline and application interface | ⬜ |
| W11 | Testing and refinement | Error analysis, output validation and system improvements | ⬜ |
| W12 | Final evaluation and documentation | Final results, README, report and demonstration | ⬜ |

**Status:** ✅ Completed | 🟡 Provisional | 🔄 In progress | ⬜ Planned


## Week 5 — Model Selection and Evaluation

### Objective

Evaluate and select a suitable pretrained AI model for the AI Trending Video Analyzer through a controlled comparison of model capabilities, performance, operational reliability and engineering trade-offs.

### Model Selection

Three candidates were considered:

- Gemini 3.5 Flash-Lite — provisionally selected primary model.
- Qwen 3.8 27B through Groq — alternative hosted model.
- Qwen2.5-VL-3B-Instruct — deferred local deployment candidate.

### Evaluation Results

Ten evaluation items were prepared using structured records from the VADB dataset.

| Metric | Gemini | Groq |
|---|---:|---:|
| Baseline completion rate | 100% | 60% |
| Completion after recovery | 100% | 100% |
| Primary answer correctness after recovery | 100% | 100% |
| Schema compliance after recovery | 60% | 100% |

Gemini was provisionally selected based on baseline operational reliability, evidence-based reasoning and existing system integration.

Groq demonstrated strong structured output compliance but encountered rate-limiting failures that required controlled recovery.

### Deliverables

- [Model Selection Decision Record](docs/week5_model_selection_decision_record.md)
- [Evaluation Results](evaluation/week5_evaluation_results.csv)
- [Evaluation Sample Selection](evaluation/week5_select_vadb_samples.py)
- [Evaluation Preparation](evaluation/week5_prepare_eval.py)
- [Evaluation Extension](evaluation/week5_extend_eval.py)
- [Evaluation Runner](evaluation/week5_run_eval.py)
- [Recovery Script](evaluation/week5_retry_failed.py)
- [Results Consolidation Script](evaluation/week5_generate_results.py)

### Responsible AI and Evaluation Limitations

The evaluation measures structured evidence reasoning rather than complete multimodal video analysis. Dataset processing authorisation and applicable model-specific terms require further verification.

Private evaluation inputs, raw model responses and API credentials are excluded from the public repository.

### Next Steps

- Resolve outstanding data processing and licensing requirements.
- Improve structured output schema compliance.
- Implement controlled API retry handling.
- Evaluate hook classification, CTA detection and evidence correctness using authorised marketing videos.
- Measure end-to-end processing latency and API costs.

## Week 6 - AI Integration, Prompt Engineering and Guardrails

### Objectives

- Implement context preparation and prompt configuration management.
- Compare three prompt configurations using controlled evaluation.
- Implement structured output validation and security guardrails.
- Develop a reusable AI integration service.
- Record integration regression results and version information.

### Implementation

- Model: gemini-3.5-flash-lite
- Selected configuration: V2 Explicit
- Context policy: v1.0
- Response schema: v1.0
- Guardrails: v1.1
- Release status: PROVISIONAL_PRACTICE_ONLY

### Evaluation Results

| Evaluation | Result |
|---|---|
| V1 synthetic task success | 8/10 |
| V2 synthetic task success | 9/10 |
| V3 synthetic task success | 9/10 |
| Integrated security tests | 8/8 passed |
| Integrated synthetic evaluation | 8/10 passed |
| Original VADB comparison | 30 not tested |
| Original VADB integration evaluation | 10 not tested |

The original VADB evaluation remains blocked because external processing authorisation is unresolved. Synthetic practice results are reported separately and do not establish final project acceptance. Two integrated synthetic cases encountered API errors. Repeating the prompt configuration comparison under guardrails v1.1 remains outstanding. Two integrated synthetic cases encountered API errors. Repeating the prompt configuration comparison under guardrails v1.1 remains outstanding.

### Deliverables

- [Integration Report](docs/week6_integration_report.md)
- [AI Service](src/ai_service.py)
- [Context Policy](config/context_policy_v1.json)
- [Prompt Configurations](config/integration_configs_v1.json)
- [Response Schema](config/response_schema_v1.json)
- [Guardrail Policy](config/guardrail_policy_v1.json)
- [Original Comparison Record](evaluation/week6_prompt_context_comparison.csv)
- [Synthetic Comparison Results](evaluation/week6_synthetic_comparison.csv)
- [Security Test Results](evaluation/week6_security_tests.csv)
- [Integration Regression Results](evaluation/week6_integration_results.csv)
- [Integration Version Bundle](config/integration_bundle_v1.json)

### Next Steps

Resolve data processing authorisation, improve actionable recommendation generation, address API availability limitations and integrate the service with the complete multimodal video analysis pipeline.

## Week 7 — AI Application Enhancement (V2)

### Objective

Improve the reliability of the Gemini 3.5 Flash-Lite integration by recovering from temporary API failures while preserving the existing guardrails and response validation.

### Implementation

V2 adds bounded retries with exponential backoff. Temporary failures can trigger up to two retries, for a maximum of three attempts. If recovery is unsuccessful, the service returns a controlled `REVIEW` response.

### Evaluation Results

| Evaluation | Result |
|---|---|
| Synthetic task accuracy | 90% (9/10) |
| Synthetic execution reliability | 100% (10/10) |
| Security regression tests | 8/8 passed |
| Observed API failure recovery | 3/3 recovered |
| Final application verification | 3/3 passed |
| Evaluation records | 31 total, 20 passed, 1 failed and 10 not tested |
| Configuration bundle | 17 artefacts hashed, zero missing |

Readiness remains **PROVISIONAL**. The original VADB cases were not run because external processing authorisation remains unresolved. These results apply to the structured-evidence service; full multimodal video performance remains unverified.

### Deliverables

- [V2 Enhancement Report](docs/week7_v2_report.md)
- [V2 AI Service](src/ai_service_v2.py)
- [Retry Handler](src/retry_handler.py)
- [Retry Policy](config/retry_policy_v1.json)
- [Enhancement Checks](evaluation/week7_enhancement_checks.csv)
- [V2 Evaluation Results](evaluation/week7_v2_results.csv)
- [Final Verification Evidence](evaluation/week7_final_verification.json)
- [V2 Configuration Bundle](config/week7_v2_bundle.json)

## Week 8 — System Evaluation

### Objective

Evaluate the existing V2 service using permitted synthetic inputs, compare matched results with historical baselines and assess coverage of the Topic 2 requirements.

### Evaluation Results

| Evaluation | Result |
|---|---|
| Independent synthetic CTA case | 1/1 passed |
| Security regression tests | 8/8 passed |
| Live executions | 5/5 completed |
| Live service latency | p50 1.308 s, p90 6.133 s |
| Controlled failure | REVIEW after three simulated failed attempts |
| Original VADB cases | 10 not tested |

Readiness remains **PROVISIONAL**. The full-video acceptance targets require authorised evaluation cases and end-to-end runs.

### Deliverables

- [System Evaluation Report](docs/week8_system_evaluation_report.md)
- [Evaluation Case Plan](evaluation/week8_case_plan.md)
- [Evaluation Runner](evaluation/week8_run_part_a.py)
- [Evaluation Results](evaluation/week8_evaluation_results.csv)



