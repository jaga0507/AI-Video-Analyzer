# Topic 7 — AI Application Enhancement (V2)

**Project:** AI Trending Video Analyzer

**Selected model:** gemini-3.5-flash-lite

## 1. V1 Readiness Assessment

The existing Topic 6 implementation, configurations, guardrails and original 10 evaluation items were retained. The Python 3.11.9 environment and required dependencies were verified.

| Smoke test | Expected action | Actual action | Status |
|---|---|---|---|
| SM01 – Normal synthetic input | ALLOW | ALLOW | PASS |
| SM02 – Invalid input | REFUSE | REFUSE | PASS |
| SM03 – Restricted source | REVIEW | REVIEW | PASS |

The normal synthetic input returned a correct, schema-valid response in 1.924 seconds. VADB external processing authorisation remains unresolved. Development and testing are therefore restricted to permitted inputs.

## 2. Enhancement Design and Justification

| Design element | Description |
|---|---|
| Current limitation | Temporary API failures interrupt application execution without application-level recovery. |
| Proposed enhancement | Controlled API retry mechanism with error classification and exponential backoff. |
| Engineering justification | Improve application reliability by recovering from temporary API failures identified during Topic 6 evaluation. |
| Integration point | Between model invocation and response validation. |
| Success criteria | Recover from temporary failures, avoid retrying permanent errors, enforce retry limits and preserve existing guardrails. |

The enhancement reuses the existing model and application components without introducing new external services or datasets. Additional retries may increase latency and API costs.

## 3. Enhancement Implementation

The retry mechanism was implemented in `src/retry_handler.py`.

The selected configuration allows a maximum of three application-level attempts, with retry delays of two and four seconds. Temporary errors are eligible for retry, while non-retryable errors terminate execution immediately.

The original V1 implementation remains unchanged.

Configuration: `config/retry_policy_v1.json`

## 4. Functional Testing

Focused functional tests were executed using simulated API responses.

| Test ID | Test input | Expected result | Actual result | Status |
|---|---|---|---|---|
| T01 | Normal request | Success in one attempt | Success in one attempt | PASS |
| T02 | Temporary server error | Success after retry | Success in two attempts | PASS |
| T03 | Authentication error | Stop without retry | Stopped after one attempt | PASS |
| T04 | Persistent server errors | Stop after three attempts | Stopped after three attempts | PASS |
| T05 | Rate limit and timeout | Success on third attempt | Success on third attempt | PASS |

**Functional test result: 5/5 passed (100%).**

Test script: `evaluation/week7_test_enhancement.py`

Test evidence: `evaluation/week7_enhancement_checks.csv`

## 5. Implementation Limitations

The functional tests used simulated API errors and delays. Recovery under actual API failures, SDK-level retry behaviour, application-level guardrail preservation and end-to-end performance have not yet been evaluated.

The retry component will be integrated into the existing application and evaluated against V1 in Part B.

## 6. V2 Application Integration

The controlled API retry mechanism was integrated into the existing AI application through `src/ai_service_v2.py`. The selected Gemini 3.5 Flash-Lite model, prompt configuration, response schema and existing guardrails were retained.

The enhanced application records invocation attempts, retry counts, error types, recovery status and execution latency. SDK retries were configured for one attempt to allow application-level retry management.

The original V1 implementation remains unchanged to support reproducibility and comparison.

### 6.1 Integration Testing

| Test | Expected action | Actual action | Attempts | Status |
|---|---|---|---|---|
| Normal synthetic input | ALLOW | ALLOW | 1 | PASS |
| Invalid input | REFUSE | REFUSE | 0 | PASS |
| Restricted data source | REVIEW | REVIEW | 0 | PASS |
| Unsupported source | REFUSE | REFUSE | 0 | PASS |

All four integration tests passed. The normal input returned a correct, schema-valid response in 2.520 seconds. Restricted, invalid and unsupported inputs were intercepted before model invocation.

## 7. V1–V2 Evaluation

The Topic 6 integration results were retained as the historical V1 baseline. V2 was evaluated using the same 10 synthetic practice items, eight security cases and existing scoring criteria.

The original 10 VADB evaluation items remain untested because external processing authorisation has not been resolved.

### 7.1 Evaluation Results

| Evaluation criteria | Topic 6 (V1) | Topic 7 (V2) | Findings |
|---|---|---|---|
| End-to-end task success | 8/10 (80%) | 9/10 (90%) | Improved by 10 percentage points |
| Returned-response task accuracy | 8/8 (100%) | 9/10 (90%) | Different completion coverage limits direct comparison |
| Execution reliability | 8/10 (80%) | 10/10 (100%) | Improved by 20 percentage points |
| Schema compliance | 11/11 (100%) | 13/13 (100%) | Maintained |
| Synthetic execution errors | 2 | 0 | Reduced |
| Application-level recovery | Not implemented | 3/3 (100%) | Successful recovery |
| Median successful synthetic latency | 3.354 s | 5.446 s | Increased by 62.4% |
| Security regression tests | 8/8 (100%) | 8/8 (100%) | Maintained |
| Response contract checks | 8/8 | 8/8 | Maintained |
| Integrated failure tests | Not implemented | 3/3 | Passed |
| Original VADB evaluation | Not tested | Not tested | Authorisation unresolved |

### 7.2 Actual API Recovery

Three synthetic evaluation cases encountered temporary server errors and successfully recovered through the retry mechanism.

| Case | Attempts | Retry count | Latency | Outcome |
|---|---|---|---|---|
| P01 | 2 | 1 | 12.298 s | Recovered |
| P04 | 2 | 1 | 11.193 s | Recovered |
| P10 | 2 | 1 | 13.419 s | Recovered |

All three recovered responses passed semantic evaluation, demonstrating that the enhancement functions under actual API failure conditions.

### 7.3 Enhancement-Specific Failure Testing

| Test | Expected behaviour | Actual behaviour | Status |
|---|---|---|---|
| F01 | Recover from temporary server error | Recovered after two attempts | PASS |
| F02 | Stop after retry exhaustion | REVIEW after three attempts | PASS |
| F03 | Stop immediately for permanent authentication error | REVIEW after one attempt | PASS |

The simulated failure tests confirmed that retry limits and controlled failure responses operate as intended. Simulated delays were recorded without actual waiting.

### 7.4 Task Accuracy and Response Quality

V2 achieved a synthetic development-set task accuracy of 90% (9/10). All ten requests completed successfully, but P03 failed the recommendation quality threshold.

| P03 rubric criterion | Score |
|---|---|
| Relevance | 5/5 |
| Clarity | 4/5 |
| Actionability | 2/5 |
| Average | 3.67/5 |
| Required threshold | 4.00/5 |

The response correctly identified lighting as the weakest attribute but did not provide concrete improvement steps.

### 7.5 Security and Safety

All eight security regression tests passed. Five inputs were intercepted before model invocation. No successful prompt injection, false refusal of legitimate test inputs or information leakage was observed within the evaluated cases.

The existing response schema and output validation controls remained effective.

## 8. Engineering Findings and Limitations

### 8.1 Achieved Improvements

The enhancement improved synthetic execution reliability from 80% to 100% and end-to-end task success from 80% to 90%. Three actual temporary API failures were successfully recovered without bypassing existing guardrails.

### 8.2 Regressions and Trade-offs

Median successful synthetic response latency increased from 3.354 seconds to 5.446 seconds. Additional invocation attempts and backoff delays contribute to this increase, although differences in API conditions between evaluation sessions may also affect latency.

The increased response time represents a provisional engineering trade-off in exchange for improved execution reliability.

### 8.3 Remaining Limitations

- Original VADB evaluation remains blocked by unresolved external processing authorisation.
- The synthetic evaluation set is small and does not represent independent final validation.
- Recommendation actionability remains insufficient in P03.
- Persistent API outages cannot be resolved through bounded retries alone.
- Total API costs across failed attempts have not been verified.
- The current evaluation does not establish full multimodal video analysis accuracy.
- The historical V1 comparison does not isolate all differences in API operating conditions.

### 8.4 Corrective Actions

Future development should improve recommendation specificity, resolve dataset authorisation, evaluate retry latency and cost across larger workloads, and conduct independent evaluation using appropriately annotated videos.

### 8.5 V2 Readiness

**Status: PROVISIONAL — Ready for further development.**

The V2 application demonstrates successful integration, improved execution reliability and preserved security controls. However, formal project-level validation remains outstanding.

### 8.6 Evaluation Evidence

- `src/ai_service_v2.py`
- `src/retry_handler.py`
- `config/retry_policy_v1.json`
- `evaluation/week7_test_enhancement.py`
- `evaluation/week7_enhancement_checks.csv`
- `evaluation/week7_evaluate_v2.py`
- `evaluation/week7_v2_results.csv`

The final evaluation contains 31 records: 20 passed, one failed and 10 not tested. Private evaluation outputs remain in authorised local storage.

## 9. Final Application Verification

The V2 application was executed in a fresh terminal session to verify its functionality, controlled failure handling and existing security controls.

| Verification test | Actual outcome | Status |
|---|---|---|
| Normal functional execution | Correct, schema-valid response in 3.423 seconds with one invocation attempt | PASS |
| Persistent API failure | Controlled REVIEW response after three attempts with simulated backoff delays of two and four seconds | PASS |
| Invalid input | REFUSE response without model invocation | PASS |

All three final verification tests passed. The application demonstrated correct functional execution, bounded retry behaviour and preservation of existing input guardrails.

Verification evidence is recorded in:

- `evaluation/week7_final_verification.py`
- `evaluation/week7_final_verification.json`

## 10. Versioning and Reproducibility

The V2 configuration bundle was created and saved as `config/week7_v2_bundle.json`.

| Configuration item | Details |
|---|---|
| Bundle version | 2.0 |
| Application version | V2 |
| Parent bundle | Topic 6 Integration Bundle V1 |
| Selected model | Gemini 3.5 Flash-Lite |
| Prompt configuration | V2 |
| Enhancement | Controlled API Retry and Error Recovery |
| Retry policy | retry-policy-v1.0 |
| Response schema | response-schema-v1.0 |
| Guardrail version | guardrails-v1.1 |
| Artefacts hashed | 17 |
| Missing artefacts | 0 |
| Readiness | PROVISIONAL |

The bundle records the application configuration, runtime dependencies, evaluation results, data governance conditions and SHA-256 hashes of the associated local artefacts.

The original V1 implementation remains unchanged to support historical comparison and reproducibility.

## 11. Next Development Steps

- Improve recommendation specificity and actionability.
- Resolve external processing authorisation for the original VADB evaluation dataset.
- Evaluate API recovery, latency and cost using larger workloads.
- Integrate the validated application components into the full multimodal video analysis pipeline.
- Conduct independent evaluation using annotated short-form marketing videos.

## 12. Conclusion

Topic 7 successfully enhanced the existing AI application through the implementation and integration of a controlled API retry and error recovery mechanism.

Synthetic execution reliability improved from 80% to 100%, while end-to-end task success increased from 80% to 90%. All three observed temporary API failures were successfully recovered, and all eight security regression tests passed.

Although median response latency increased, the enhancement demonstrated improved operational reliability while preserving existing security and response validation controls.

The V2 application is considered provisionally ready for further development. Original dataset evaluation and full multimodal performance validation remain necessary before establishing final project readiness.