# Recorded results

## Initial 16-case evaluation

| Metric                               | SDK baseline | MTP v1           |
| ------------------------------------ | ------------:| ----------------:|
| Integration-only LOC                 | 129          | 10               |
| Implementation time (hours)          | 22           | 3                |
| Cases                                | 16           | 16               |
| Structured summaries                 | 16           | 16               |
| Failures                             | 0            | 0                |
| SDK cases requiring corrective retry | 0            | Not instrumented |

## Extended 60-case evaluation

| Metric                                  | SDK baseline | MTP v1 | MTP v2 |
| --------------------------------------- | ------------:| ------:| ------:|
| Integration-only LOC                    | 129          | 10     | 10     |
| Initial implementation/refinement hours | 22           | 3      | 3      |
| Total cases                             | 60           | 60     | 60     |
| Successful summaries                    | 60           | 60     | 60     |
| Failures                                | 0            | 0      | 0      |
| Success rate                            | 100%         | 100%   | 100%   |
| Mean confidence                         | 0.817        | 0.860  | 0.822  |
| Min confidence                          | 0.500        | 0.700  | 0.600  |
| Max confidence                          | 0.950        | 0.950  | 0.900  |
| Population std. dev.                    | 0.110        | 0.050  | 0.079  |
| Confidence below 0.7                    | 6            | 0      | 2      |

The byLLM wrappers return metadata with `attempts_used=1`, but this **is not a measure of internal byLLM API attempts**. The SDK baseline observed no application-level corrective retries. Comparison of internal retry counts was not part of the completed evaluation.

## Key results

- 129 → 10 measured integration LOC: a 92.25% reduction under the original LOC convention.
- 22 → 3 recorded initial implementation hours: an 86.36% reduction.
- All three implementations returned 60 structured summaries in the 60-case evaluation.
- Shared corpus creation took 12 hours separately; the additional MTP v2 refinement took 3 hours.
- Model-reported confidence differed among implementations, with v1 having the highest mean and lowest spread, without independent evidence of superior factual correctness.

The original final paper is available in `docs/Original_Research_Report.docx`.
