# Week 5 — Model Selection Decision Record

**Project:** AI Trending Video Analyzer: A Multimodal AI System for Short-Form Video Marketing Analysis

**Decision version:** v1.0

**Decision status:** Provisionally selected — further validation required

## 1.0 Decision Context and Requirements Traceability

The AI Trending Video Analyzer is a proposed multimodal AI system designed to analyse short-form marketing videos and provide structured insights into creative elements, including marketing hooks, product visibility, messaging, visual characteristics and calls to action (CTAs).

The purpose of this model selection exercise is to identify a suitable pretrained AI model that can interpret multimodal evidence, generate structured findings and provide evidence-based marketing recommendations.

The selection process builds upon the requirements, architectural decisions, data engineering pipeline and data quality assessment established in Topics 2, 3 and 4.

| Requirement | Description | Selection consideration |
|---|---|---|
| FR2 | Audio and visual analysis | Multimodal capabilities |
| FR3 / RAI1 | Evidence-based findings | Evidence grounding |
| FR4 | Marketing recommendations | Relevance and actionability |
| FR5 / RAI2 | Structured findings and uncertainty | Output consistency and transparency |
| NFR1 | End-to-end processing latency | Inference efficiency |
| NFR2 | Hook and CTA classification performance | Model accuracy |
| NFR4 | Processing cost | API and computational requirements |
| RAI3 | Responsible data handling | Privacy and retention controls |

The original evaluation criteria include a macro-F1 score of at least 0.75 for hook classification and CTA detection, evidence correctness of at least 90%, recommendation quality of at least 4.0 out of 5.0, p90 end-to-end processing latency within 120 seconds and an average API cost not exceeding USD 0.10 per video.

The Week 5 evaluation provides preliminary evidence for model selection rather than complete verification of these system-level requirements.

## 2.0 Build, Buy, Adopt or Adapt Decision

Four approaches were considered for obtaining the required AI capabilities.

| Approach | Description | Decision |
|---|---|---|
| Build | Train a multimodal model from scratch | Rejected |
| Buy / Consume | Access a pretrained model through a hosted API | Preferred |
| Adopt | Deploy an existing pretrained model locally | Alternative |
| Adapt | Fine-tune a pretrained model for marketing analysis | Deferred |

Training a model from scratch is unsuitable at the current development stage because of the substantial dataset, computational and development requirements.

The preferred approach is to consume an existing pretrained multimodal model through an API. This reduces implementation complexity and allows development efforts to focus on video preprocessing, evidence integration, structured output validation and marketing analysis.

Local model adoption remains an alternative if hosted API costs, privacy restrictions or availability become significant concerns.

Fine-tuning is deferred until sufficient task-specific labelled data becomes available and baseline performance has been established.

## 3.0 Candidate Identification and Evidence

Three pretrained model candidates were identified.

| Candidate | Model identifier | Deployment | Evaluation status |
|---|---|---|---|
| A — Gemini Flash-Lite | gemini-3.5-flash-lite | Google Gemini API | Tested |
| B — Qwen 27B | qwen/qwen3.8-27b | Groq API | Tested |
| C — Qwen2.5-VL | Qwen/Qwen2.5-VL-3B-Instruct | Local deployment | Not tested |

### 3.1 Candidate A — Gemini 3.5 Flash-Lite

Gemini Flash-Lite was considered because of its multimodal capabilities, hosted API accessibility and existing integration with the AI Trending Video Analyzer.

Previous development experiments demonstrated successful video processing through the Gemini API. The model was subsequently evaluated using ten structured evidence-based questions.

### 3.2 Candidate B — Qwen 3.8 27B through Groq

The Qwen model accessed through Groq was considered as an alternative hosted solution because of its reasoning capabilities and observed inference speed.

A preliminary synthetic image experiment demonstrated successful visual interpretation. Its structured evidence reasoning capabilities were subsequently assessed using the same ten evaluation items as Gemini.

### 3.3 Candidate C — Qwen2.5-VL-3B-Instruct

Qwen2.5-VL-3B-Instruct was considered as a locally deployable vision-language model.

Local deployment could provide greater control over input data and reduce dependence on external API services. However, additional environment configuration, model storage and computational resources would be required.

The available development computer contains an NVIDIA RTX 4050 Laptop GPU with approximately 6 GB of VRAM and 16 GB of system memory. Actual local inference feasibility remains unverified.

### 3.4 Candidate Documentation

The following provider documentation and model repositories serve as reference points for candidate verification:

- Google Gemini API documentation: https://ai.google.dev/gemini-api/docs
- Gemini API pricing: https://ai.google.dev/gemini-api/docs/pricing
- Gemini API terms: https://ai.google.dev/gemini-api/terms
- Groq model documentation: https://console.groq.com/docs/models
- Groq vision documentation: https://console.groq.com/docs/vision
- Groq data handling documentation: https://console.groq.com/docs/your-data
- Qwen2.5-VL model repository: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct

Exact model-specific terms, checkpoint revisions, pricing and data processing permissions require further verification before production deployment.

## 4.0 Seven-Axis Model Comparison

The candidates were compared using seven engineering selection dimensions.

| Dimension | Gemini Flash-Lite | Groq Qwen | Local Qwen2.5-VL |
|---|---|---|---|
| Privacy | External API processing | External API processing | Greater local data control |
| Lineage and licence | Provider-managed model; API terms apply | Provider-hosted model; applicable terms require verification | Published model repository; licence and revision require verification |
| Performance | Reliable baseline completion | Fast successful requests but rate-limited | Not benchmarked |
| Functionality | Multimodal analysis and structured generation | Visual and textual reasoning demonstrated in preliminary tests | Vision-language capabilities |
| Control | API configuration and prompting | API configuration and prompting | Greater deployment and inference control |
| Cost | Usage-based API costs | Usage-based costs and service-tier limits | Hardware, electricity and maintenance costs |
| Implementation effort | Low due to existing integration | Moderate | Higher environment and deployment effort |

The hosted candidates offer lower initial implementation effort. The local candidate offers potentially greater privacy and deployment control but introduces additional computational and maintenance requirements.

Gemini provides the strongest observed baseline operational reliability, while Groq demonstrates stronger structured output compliance among completed requests.

## 5.0 Hard Filters and Eligibility Assessment

Hard filters represent mandatory conditions that must be satisfied before a model can be approved for deployment.

| ID | Hard requirement | Gemini | Groq | Local Qwen |
|---|---|---|---|---|
| H1 | Authorised data processing and privacy | Unresolved | Unresolved | Unresolved |
| H2 | Required multimodal capabilities | Preliminary evidence | Preliminary evidence | Documentary evidence |
| H3 | Structured evidence-based output | Partial | Preliminary pass | Not tested |
| H4 | Suitable licence and access conditions | Unresolved | Unresolved | Unresolved |
| H5 | Hook and CTA macro-F1 ≥ 0.75 | Pending | Pending | Pending |
| H6 | End-to-end p90 latency ≤ 120 seconds | Pending | Pending | Pending |
| H7 | Average cost ≤ USD 0.10 per video | Pending | Pending | Pending |
| H8 | Evidence presence and correctness | Pending full validation | Pending full validation | Not tested |
| H9 | Appropriate uncertainty qualification | Preliminary evidence | Preliminary evidence | Not tested |

The soft preferences include response quality, inference speed, cost efficiency, implementation effort and deployment flexibility.

The hosted candidates were accessible during development. However, dataset processing authorisation was treated as a working assumption rather than independently verified permission.

Consequently, the experiments are classified as exploratory model evaluations. Neither hosted candidate can be considered fully eligible under the mandatory data authorisation and licence filters until these conditions are resolved.

## 6.0 Private Mini-Evaluation and Results

### 6.1 Dataset and Evaluation Design

The evaluation reused the prepared VADB dataset established during Topics 3 and 4.

The prepared dataset contains 10,488 records and 13 columns, including overall aesthetic scores, visual attribute ratings and video categories.

Ten distinct evaluation items were constructed using records selected from the prepared dataset. The items cover seven evaluation categories and include ordinary reasoning tasks, missing information, uncertainty handling and unsupported inference challenges.

| ID | Evaluation task | Evaluation focus |
|---|---|---|
| E01 | Identify the highest-rated attribute | Evidence interpretation |
| E02 | Identify the lowest-rated attribute | Evidence interpretation |
| E03 | Recommend a visual improvement | Insight generation |
| E04 | Identify missing visual attributes | Missing data handling |
| E05 | Determine whether hook and CTA information is available | Knowledge-gap handling |
| E06 | Compare two aesthetic scores | Comparative analysis |
| E07 | Calculate an absolute rating difference | Numerical reasoning |
| E08 | Identify two tied visual attributes | Evidence interpretation |
| E09 | Reject incorrect replacement of missing values | Missing data handling |
| E10 | Reject unsupported engagement and sales claims | Hallucination prevention |

E10 assesses epistemic refusal, where the model must reject a claim that cannot be supported by the supplied evidence. It does not constitute a comprehensive AI safety evaluation.

Ground-truth answers and scoring criteria were established before model execution and stored separately from the model prompts.

### 6.2 Experimental Configuration

Both hosted candidates received the same evaluation questions, evidence and system instructions.

| Configuration | Setting |
|---|---|
| Evaluation items | 10 per model |
| Temperature | 0.0 |
| Maximum output tokens | 1,024 |
| Prompt version | week5-v1.0 |
| Expected output | Structured JSON |
| Primary scoring | Binary correctness |
| Recommendation scoring | Relevance, clarity and actionability |
| Latency measurement | Individual API request duration |

The required output contains an answer, supporting evidence and uncertainty field.

Gemini used its JSON response mode, while Groq received JSON formatting instructions through the prompt. This provider-specific configuration difference is a limitation of the comparison.

### 6.3 Baseline Results

| Metric | Gemini | Groq |
|---|---:|---:|
| Planned items | 10 | 10 |
| Attempted items | 10 | 10 |
| Completed requests | 10 | 6 |
| API errors | 0 | 4 |
| API completion rate | 100% | 60% |
| Correct primary answers | 10 | 6 |
| Correct answers across planned items | 100% | 60% |
| Correctness among completed items | 100% | 100% |
| Schema-compliant responses | 6 | 6 |
| Schema compliance among completed items | 60% | 100% |
| Schema-compliant responses across planned items | 60% | 60% |
| Median successful request latency | 0.720 s | 0.586 s |

Gemini completed all ten requests without API errors. However, four responses contained a null uncertainty field instead of the required string.

These responses were syntactically valid JSON and contained correct primary answers but failed the application's output schema validator.

Groq completed six requests successfully. The remaining four requests encountered HTTP 429 rate-limiting errors.

### 6.4 Failure Investigation and Recovery

The Groq API reported an output token limit of 1,000 tokens per minute under the current service tier.

The consecutive requests exceeded this limit, resulting in failures for E06, E08, E09 and E10.

A separate recovery script was developed to retry only the failed items while preserving the original model configuration and prompts.

The first recovery attempt failed because of an incorrect number of arguments passed to the Groq inference function. These four failures occurred locally and did not represent additional API requests.

After correcting the function call, a 15-second waiting interval was introduced between recovery requests. All four remaining items completed successfully.

| Recovery metric | Result |
|---|---:|
| Failed baseline items | 4 |
| Unsuccessful local recovery attempts | 4 |
| Successful recovery requests | 4 |
| Waiting interval | 15 seconds |
| Remaining unresolved request failures | 0 |

The original baseline results were preserved. Recovery results are reported separately to avoid overstating the original operational reliability.

### 6.5 Answer Correctness and Output Compliance

| Item | Gemini correctness | Groq correctness after recovery |
|---|---|---|
| E01 | Pass | Pass |
| E02 | Pass | Pass |
| E03 | Pass | Pass |
| E04 | Pass | Pass |
| E05 | Pass | Pass |
| E06 | Pass | Pass |
| E07 | Pass | Pass |
| E08 | Pass | Pass |
| E09 | Pass | Pass with observation |
| E10 | Pass | Pass |

Both models achieved ten correct primary answers after recovery.

However, Groq's E09 response introduced an unverified explanation suggesting that the missing visual attributes were caused by the landscape category. Although the model qualified this explanation as an inference, the supplied evidence did not establish the actual reason for the missing values.

The primary answer was accepted because it correctly rejected replacing missing values with zero. The unsupported inference was recorded separately as an evidence-grounding concern.

| Metric | Gemini | Groq after recovery |
|---|---:|---:|
| Completed items | 10/10 | 10/10 |
| Primary answer correctness | 100% | 100% |
| Output schema compliance | 60% | 100% |
| Median successful request latency | 0.720 s | 0.609 s |

The reported correctness represents primary answer assessment and does not establish complete evidence correctness or full system accuracy.

### 6.6 Recommendation Quality

The visual recommendation generated for E03 was assessed using a five-point rubric.

| Criterion | Gemini | Groq |
|---|---:|---:|
| Relevance | 5 | 5 |
| Clarity | 5 | 5 |
| Actionability | 4 | 5 |
| Average | 4.67 | 5.00 |

Both models exceeded the preliminary recommendation quality threshold of 4.0.

Groq provided a more specific suggestion by recommending aperture adjustments to improve subject and background separation.

These scores represent a single-item manual assessment rather than a comprehensive evaluation of marketing recommendation quality.

### 6.7 Token Usage and Cost Considerations

Both providers returned token usage information during successful requests.

| Metric | Gemini | Groq after recovery |
|---|---:|---:|
| Successful requests | 10 | 10 |
| Input tokens | 3,283 | 3,432 |
| Output tokens | 1,060 | 1,787 |
| Total input and output tokens | 4,343 | 5,219 |

Groq generated more output tokens across the evaluated items, which may affect processing cost and service-tier token limits.

Monetary API costs are not reported because the applicable model-specific pricing and billing conditions have not been independently verified.

The estimated API cost can subsequently be calculated using:

Estimated cost = (Input tokens × Input price per million tokens + Output tokens × Output price per million tokens) / 1,000,000

The total cost of ownership must also consider preprocessing, storage, retry overhead, application maintenance and computational resources.

### 6.8 Evaluation Limitations

The evaluation uses structured aesthetic ratings rather than original video, audio or transcript inputs.

Therefore, it does not directly measure hook classification, CTA detection, product visibility detection or complete multimodal video analysis.

The ten-item evaluation is also insufficient to establish generalisable model accuracy.

Individual API request latency excludes video preprocessing and recovery waiting intervals. Consequently, the results cannot be used to establish compliance with the original end-to-end latency requirement.

Dataset processing authorisation remains unverified, and the evaluation results must be interpreted as exploratory evidence.

## 7.0 Selected Model and Trade-offs

Gemini 3.5 Flash-Lite is provisionally selected as the primary model for the next development stage of the AI Trending Video Analyzer.

The selection is based on its complete baseline request coverage, correct primary answers, lower observed token consumption and existing integration with the video analysis pipeline.

The main weakness identified is inconsistent output schema compliance. Four of ten responses failed the required schema because the uncertainty field contained a null value.

Groq Qwen remains an alternative candidate. It demonstrated strong reasoning capabilities, more detailed recommendations and complete schema compliance among successful requests. However, its current service-tier rate limits introduce additional operational constraints.

Qwen2.5-VL-3B-Instruct remains a potential local deployment alternative but was not experimentally evaluated.

The selected model is not approved for production deployment until the unresolved hard requirements are satisfied.

## 8.0 Adaptation and Integration Plan

The selected model will be integrated into the existing multimodal video analysis architecture.

The proposed integration workflow consists of:

1. Validate the uploaded video.
2. Extract audio, representative frames and shot boundaries.
3. Generate timestamped speech transcripts and OCR results.
4. Combine the available multimodal evidence.
5. Submit the evidence to the selected AI model.
6. Generate structured marketing findings and recommendations.
7. Validate the output schema and supporting evidence.
8. Present the results through the application interface.

The following adaptations are proposed based on the evaluation findings:

- Enforce a formal response schema to improve output consistency.
- Define an explicit representation for cases where uncertainty is absent.
- Validate model-generated findings before displaying them.
- Implement controlled retry and rate-limit handling.
- Record model identifiers, prompt versions, latency and token usage.
- Prevent unsupported conclusions about engagement and commercial performance.
- Apply appropriate data retention and deletion controls.

Fine-tuning is not required at the current stage. Prompt engineering, structured output enforcement and evidence validation will be prioritised before considering model adaptation through additional training.

## 9.0 Revisit Triggers

The model selection decision will be reconsidered when any of the following conditions occur.

| Trigger | Required action |
|---|---|
| Dataset or provider terms restrict processing | Suspend affected processing and reassess deployment options |
| Persistent schema compliance failures | Improve schema enforcement and repeat evaluation |
| Hook or CTA macro-F1 falls below 0.75 | Reassess model capability and adaptation requirements |
| End-to-end p90 latency exceeds 120 seconds | Optimise preprocessing and inference or reconsider the model |
| Average API cost exceeds USD 0.10 per video | Review model configuration and alternative providers |
| Evidence correctness falls below 90% | Strengthen evidence validation and reassess model suitability |
| Recommendation quality falls below 4.0/5 | Improve prompting or evaluate alternative models |
| Persistent API failures or rate limits | Introduce controlled fallback or alternative deployment |
| Model deprecation or major version change | Repeat the controlled evaluation |
| Availability of sufficient labelled marketing videos | Conduct a larger task-specific evaluation |

These triggers ensure that the model selection remains aligned with the original functional, non-functional and responsible AI requirements.

## 10.0 Decision Version and Reproducibility

| Item | Description |
|---|---|
| Decision version | v1.0 |
| Evaluation date | 13 December 2026 |
| Prompt version | week5-v1.0 |
| Primary candidate | gemini-3.5-flash-lite |
| Alternative candidate | qwen/qwen3.8-27b |
| Deferred candidate | Qwen/Qwen2.5-VL-3B-Instruct |
| Decision status | Provisional |
| Evaluation dataset | Prepared VADB structured records |
| Evaluation size | 10 distinct items |
| Evaluation approach | Controlled API comparison |

The following artefacts support reproducibility:

| Artefact | Purpose |
|---|---|
| evaluation/week5_select_vadb_samples.py | Reproducible sample selection |
| evaluation/week5_prepare_eval.py | Initial evaluation preparation |
| evaluation/week5_extend_eval.py | Evaluation dataset extension |
| evaluation/week5_private_eval.json | Private questions, evidence and scoring criteria |
| evaluation/week5_run_eval.py | Baseline evaluation runner |
| evaluation/week5_retry_failed.py | Controlled recovery evaluation |
| evaluation/week5_generate_results.py | Consolidation of manually assessed results |
| evaluation/week5_evaluation_results.csv | Evaluation results and failure records |
| evaluation/private_outputs/ | Original baseline and recovery responses |
| docs/week5_model_selection_decision_record.md | Model selection decision record |

The private evaluation dataset, raw model responses and API credentials are excluded from the public repository.

The consolidated evaluation CSV contains 28 recorded attempts, consisting of 20 baseline API requests, four unsuccessful local recovery attempts and four successful recovery API requests. Twenty completed responses were manually scored.

The reproducible evaluation scripts and sanitised results provide a baseline for subsequent model validation and system integration.

The next development stage will focus on resolving data processing permissions, improving structured output compliance and evaluating the selected model using authorised multimodal marketing video inputs.