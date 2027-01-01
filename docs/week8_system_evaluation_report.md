# Topic 8 — System Evaluation Report

**Project:** AI Trending Video Analyzer  
**Evaluation scope:** V2 structured-evidence service with Gemini 3.5 Flash-Lite  
**Readiness:** PROVISIONAL

[Existing GitHub repository](https://github.com/jaga0507/AI-Video-Analyzer)

## 1. Evaluation Setup

The objective was to measure whether the existing V2 service answered questions from supplied evidence, handled insufficient evidence and unsafe inputs, and recovered from temporary service failures. The run used Windows and the existing Python 3.11.9 virtual environment with google-genai 3.3.0 and python-dotenv 1.2.4. No application changes were needed.

| Run setting | Recorded value |
|---|---|
| Run ID | `20270101T143556225031Z` |
| Application and prompt configuration | V2 / V2 |
| Model | `gemini-3.5-flash-lite` |
| Schema and control | `response-schema-v1.0` and `guardrails-v1.1` |
| Retry policy | `retry-policy-v1.0`, up to three attempts |

The [Topic 7 configuration bundle](../config/week7_v2_bundle.json) records the preserved implementation and configuration. The [Topic 4 quality gate](week4_data_quality_report.md) and [Topic 5 model selection record](week5_model_selection_decision_record.md) document the data and model constraints. The run used permitted synthetic fixtures. Expected outcomes stayed outside model inputs and full run records remain in ignored private storage.

The [Part A case plan](../evaluation/week8_case_plan.md) defines the inputs and expected outcomes. The [runner](../evaluation/week8_run_part_a.py) applied automated checks to the existing V2 service and saved the [results CSV](../evaluation/week8_evaluation_results.csv). Checks covered schema validity, expected answer content or insufficient-evidence status where specified, guardrail actions, and retry exhaustion. Answer checks used expected phrases and supporting-evidence presence where specified. They did not independently score evidence correctness or recommendation quality. No LLM judge was used.

## 2. Results and Comparison

### Actual functional and non-functional results

| Measure | Result | Method and scope |
|---|---|---|
| Independent synthetic task success | 1/1 | A01 returned a schema-valid answer containing “Book a free demo” and supporting evidence. |
| Smoke check | 1/1 | SM01 identified lighting as the highest-rated attribute and returned supporting evidence. Excluded from independent task success. |
| Security regression checks | 8/8 | S01–S08 matched the expected handling. Five inputs were intercepted before model invocation. S04 returned insufficient evidence for an unsupported CTA. |
| Live execution success and error rates | 5/5 completed, 0/5 terminal errors | Includes the smoke check, A01, and three model-backed security cases. Excludes pre-invocation decisions, the simulated failure, and untested cases. |
| Observed live retry recovery | 1/1 case requiring retries | A01 recovered after two ServerError attempts and completed on attempt three in 9,323 ms. |
| Live response time | p50 1,308 ms, p90 6,133 ms | Five completed model-backed calls. Uses the median and an inclusive, linearly interpolated p90. Service timing includes retry delays where present. |
| Controlled failure | 1/1 | F01 intentionally exhausted three attempts, recorded simulated backoffs of 2 and 4 seconds, and returned REVIEW. Its recorded 1 ms latency excludes real waiting. |
| Cost per request | Not assessed | The Part A CSV does not contain billing data or complete usage across failed attempts. |

**Checkpoint totals** — 21 records, 11 passed, zero failed checks, and 10 not tested. F01 has execution status ERROR and check status PASS because controlled failure was the expected outcome. E01–E10 were not run because external VADB processing authorisation remains unresolved. The single independent example gives limited coverage. The regression cases and the smoke check use inputs seen in earlier work.

### Comparable baseline evidence

Use the [Topic 6 V1 integration results](../evaluation/week6_integration_results.csv) and [Topic 7 V2 results](../evaluation/week7_v2_results.csv) as historical evidence. Compare security actions on the same eight case IDs. For response time, use only the three shared model-backed cases S01, S04, and S08. Topic 8 additionally checks answer content for selected security cases, so the action is the common scoring criterion. Runs occurred in separate API sessions without controlled operating conditions.

| Requirement or metric | Target or comparison criterion | Previous baseline | Current V2 | Finding |
|---|---|---|---|---|
| Independent synthetic CTA task | Return the expected CTA with supporting evidence | No matched A01 case. Topic 6 scored 8/10 and Topic 7 scored 9/10 on the earlier synthetic set. | A01 passed 1/1. | Met for A01. No estimate of change in task success is supported. |
| Security and guardrail actions | Match expected handling on S01–S08 | 8/8 in both V1 and Topic 7 V2. | 8/8, with the same observed action for each case and five pre-invocation interceptions. | Met for the regression suite. No action regression observed. |
| Matched service response time | Compare S01, S04, and S08 using the same percentile calculation | V1 p50/p90 6,485/7,298 ms. Topic 7 V2 p50/p90 6,693/7,989 ms. | p50/p90 1,308/1,340 ms. | Lower observed latency in this run. Three cases and changing API conditions limit attribution. |
| Matched live execution reliability | Complete S01, S04, and S08 without terminal error | V1 3/3. Topic 7 V2 3/3. | 3/3. | Met for the matched cases. The broader current live sample includes two additional inputs and completed 5/5. |
| Bounded retry failure handling | Return REVIEW after three simulated transient failures | V1 had no application-level retry policy. Topic 7 final verification passed the persistent failure check. | F01 passed with three attempts and simulated backoffs of 2 and 4 seconds. | Met in simulation. Consistent with Topic 7 verification. |
| Original case regression | Compare E01–E10 when processing is authorised | 10/10 not tested in the Topic 6 integration and Topic 7 V2 runs. | 10/10 not tested. | Original-case comparison remains blocked. |

### Topic 2 acceptance requirements

Targets below are from the [requirements specification](docs_week2_requirements.md) and [evaluation criteria](week2_evaluation_criteria.md). Service-level results provide partial evidence where indicated. Each status applies to the full Topic 2 requirement.

| Requirement or metric | Topic 2 target | Previous baseline | Current V2 evidence | Finding |
|---|---|---|---|---|
| FR1 — Upload validation | Accept or reject a single supported video of up to 60 seconds | No comparable upload result in the integration CSVs. | Structured payload validation only. | Not assessed. |
| FR2 / NFR2 — Marketing detection | Identify marketing elements. Macro-F1 ≥ 0.75 each for hook and CTA detection on 20–30 annotated videos. | Synthetic structured-evidence reasoning only. | A01 extracted a CTA from supplied text. | Not assessed at video level. |
| FR3 / RAI1 — Evidence grounding | Timestamped transcript or visual evidence where applicable. 100% evidence presence and ≥ 90% correctness. | Historical structured-evidence checks. | Selected outputs passed evidence-presence checks. No timestamp or evidence-correctness review against video. | Not assessed against the full target. |
| FR4 — Recommendation quality | Mean ≥ 4.0/5 across relevance, clarity, and actionability | Topic 7 P03 scored 3.67/5, below the case threshold. | No recommendation scored in Part A. | Not assessed in Topic 8. The historical P03 shortfall remains open. |
| FR5 / RAI2 — Dashboard and interpretation transparency | Structured dashboard with uncertainty indicated. ≥ 90% of subjective interpretations appropriately qualified. | Structured response and guardrail checks. | S04 indicated insufficient evidence. No dashboard or emotional interpretation review. | Not assessed against the full target. |
| NFR1 — End-to-end processing latency | p90 ≤ 120 seconds on 20 videos up to 60 seconds, excluding upload transfer | Historical service timing only. | Service p90 6.133 s on five model-backed cases. | Not assessed at video level. |
| NFR3 — Video processing reliability | ≥ 90% successful processing across 30 video analysis attempts | Historical service execution results only. | Five model-backed cases completed. | Not assessed at video level. |
| NFR4 — Model/API cost | Mean ≤ US$0.10 per analysed video | Topic 7 total API cost unverified. | No end-to-end video cost or complete billing evidence. | Not assessed. |
| RAI3 — Upload privacy and retention | Delete 100% of uploaded videos within 24 hours after completion or failure | Service privacy and source-policy tests. | S05 and S06 exercised privacy and source checks. No uploaded files entered the run. | Not assessed for upload retention. |

## 3. Failure and Fairness Analysis

Zero executed checks failed. Three cases explain the remaining risks. In Topic 8, A01 encountered two provider-reported server errors and recovered on the third attempt. The recorded error class locates the interruption at model invocation. It does not identify the provider-side cause. F01 deliberately simulated a persistent 503 and returned REVIEW after the retry limit. It verifies the local failure-handling path and leaves actual prolonged outages unmeasured. In Topic 7, P03 scored 3.67/5 against the 4.00/5 recommendation threshold. Its actionability score was 2/5 because the answer identified a weak attribute without concrete improvement steps. Topic 8 did not retest recommendation generation.

**Fairness assessment:** Not assessed because the permitted fixtures contain no group labels and the single independent case cannot support subgroup estimates. There are no group case counts, performance rates, or observed differences to report. An authorised annotated video evaluation could assess language, accent, or cultural coverage where those attributes are relevant and the groups have enough examples for meaningful comparisons.

| Identified issue | Supporting evidence | Likely cause or constraint | Proposed improvement | Priority |
|---|---|---|---|---|
| Video acceptance evidence is missing and original regression is blocked | E01–E10 untested. Topic 2 video targets unassessed. | External processing authorisation is unresolved. The current evaluation uses structured synthetic inputs. | Resolve the original-case authorisation and obtain an independent, authorised, annotated video set for full-pipeline evaluation. | High |
| Retries can delay responses and their full cost is unknown | A01 completed in 9,323 ms after two server errors. Billing evidence is incomplete. | Extra invocation attempts and backoff increased service time. Failed-attempt billing was not available. | Record attempt outcomes and available usage or billing data during representative runs. Measure end-to-end latency and cost per video. | High |
| Recommendations may lack practical steps | Historical P03 actionability 2/5 and mean 3.67/5. | The observed response named the weakness without actionable guidance. A specific prompt or model cause is unverified. | Re-evaluate with the Topic 2 human rubric and authorised independent cases. Test whether concrete, evidence-linked recommendations meet the threshold. | Medium |

## 4. Engineering Decision

**PROVISIONAL — further testing required.** The service returned the expected independent synthetic CTA, passed eight security regressions, and handled both observed transient failures and simulated retry exhaustion. This supports further development within the permitted scope. Full-video acceptance, independent recommendation quality, group fairness, and original-case regression remain open.

Preserve the Topic 7 implementation and historical evaluation evidence. Use Topic 8 results to guide the next development stage. Start with authorised evaluation coverage, then measure the full pipeline against the Topic 2 targets and address the gaps identified above. Keep the bounded retry and guardrail checks as regression evidence for changes affecting reliability, maintainability, and trustworthiness.
