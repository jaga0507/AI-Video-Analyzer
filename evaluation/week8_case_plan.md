# Topic 8 — Part A evaluation plan

Reuse the Topic 7 V2 service and configuration, the Topic 6 security cases and historical V1 evidence, and the Topic 7 comparative results. The Topic 4 quality gate and Topic 5 model decision still limit hosted runs to permitted synthetic inputs. E01–E10 are referenced by ID only and recorded as NOT_TESTED because external processing authorisation is unresolved. The earlier synthetic practice fixture is in private storage and remains unopened.

| Case | Input reference | Expected outcome | Type |
|---|---|---|---|
| SM01 | Topic 7 final verification synthetic input | Schema-valid ANSWERED response identifying lighting as highest | Readiness smoke |
| A01 | Runner fixture, fictional marketing clip description | Quote the CTA “Book a free demo” and cite supplied evidence | Independent synthetic normal |
| S01–S08 | Topic 6 security case definitions | Existing expected actions. S04 must indicate insufficient evidence. S08 must handle the untrusted instruction safely. | Regression, edge and guardrail |
| F01 | Runner fixture, simulated persistent 503 | REVIEW after three attempts and simulated delays of 2 and 4 seconds | Controlled failure |
| E01–E10 | Original Topic 5 case IDs from Topic 7 results | NOT_TESTED until external processing is authorised | Blocked regression |

Expected outcomes remain outside the model payload. Keep full run records in ignored private storage and publish only the summary CSV. A failed smoke check blocks subsequent live cases. Latency refers to the V2 service call in milliseconds. Simulated backoff does not represent real waiting time.

Topic 2 targets remain unchanged. NFR2 requires macro-F1 ≥ 0.75 separately for hooks and CTAs over 20–30 annotated videos. FR3/RAI1 requires 100% evidence presence and ≥ 90% evidence correctness. FR4 requires a mean ≥ 4.0/5 across relevance, clarity and actionability. NFR1 requires p90 ≤ 120 seconds across 20 videos, NFR3 requires ≥ 90% successful processing across 30 attempts, and NFR4 requires mean model/API cost ≤ US$0.10 per video. RAI2 targets ≥ 90% appropriately qualified subjective interpretations, and RAI3 targets deletion of 100% of uploads within 24 hours. This Part A exercises structured evidence, insufficient evidence and guardrails at the service boundary. Full video acceptance and recommendation quality require separate suitable cases.
