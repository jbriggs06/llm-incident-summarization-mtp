# Research methodology and limitations

## Research objective

Compare the integration-only lines of code (LOC) and recorded development time of a manually engineered OpenAI SDK structured-output implementation with two Meaning-Typed Programming (byLLM) implementations. The target application transforms structured incident reports into typed `CaseSummary` objects.

## Inputs and outputs

`CaseFile` includes `case_id`, `title`, `description`, `date` and `severity`.
`CaseSummary` includes `summary`, `key_facts`, `recommended_action` and `confidence`. `severity` is an **input**, not an independent field in the output schema.

## Study conditions

- Python implementation and shared 60-case corpus (`test_cases.py`): 20 standard, 10 formatting stress, 10 ambiguous, 10 long-form, 10 domain/edge.
- OpenAI SDK baseline (`AlertSystemSDK.py`): explicit prompts and schema, JSON extraction, parsing, validation, normalization and corrective retries.
- MTP v1 (`AlertSystemMTP.py`): typed function decorated with `@by`.
- MTP v2 (`AlertSystemMTP_v2.py`): the same core abstraction with expanded semantic guidance in types and docstrings.
- The experiments used `gpt-4o-mini` as the selected model family.
- Batch runners process the same corpus using `run_batch_demo(60)` and report output success/failure and confidence summaries.

## Measurement definitions

**Integration-only LOC** represents code attributable to LLM integration, rather than entire files or supporting infrastructure. The original study reported 129 lines for the manually engineered SDK baseline and 10 lines for each MTP implementation. This repository preserves those original counts; no independently automated LOC recount was performed for the release.

**Development time** reflects reported implementation/debugging effort: 22 hours for the SDK baseline, 3 for MTP v1, and 3 additional hours for MTP v2; shared 60-case corpus development was measured separately at approximately 12 hours.

**Success** refers to a runner obtaining a structured summary. **Confidence statistics** summarize the model-provided `confidence` field across successful outputs. Standard deviation is the population standard deviation (denominator *n*). A low-confidence case is one with confidence below 0.7.

## Interpretation and limitations

- Results describe a single application, developer and model configuration; they do not establish universal developer-efficiency gains across use cases.
- The SDK baseline was developed first; learning and familiarity can influence comparative development time.
- LOC is scoped to integration code, not total project code or maintainability.
- Internal byLLM retries/model-call counts were not instrumented; a wrapper `attempts_used=1` does not measure the framework's internal calls.
- Model-reported confidence is not an independently validated accuracy or calibrated probability measure. Differences across incident cases are not repeated-run variance.
- All three approaches achieved 100% structured-success rates on this corpus, limiting comparison of this particular measure.
- The evaluation used manually constructed incident cases, not production incident-management or confidential legal records.
- The study is descriptive and did not establish formal hypothesis tests, cross-run reliability or independent human correctness ratings.

For the complete completed-study narrative, refer to `Original_Research_Report.docx`. The original experiment scripts have not been altered or rerun as part of the GitHub release.
