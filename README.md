# Meaning-Typed Programming for Structured Incident Summarization

**An empirical software engineering comparison of OpenAI SDK integration and byLLM.**  
**Author:** Jeremiah Briggs · **Language:** Python · **Research artifact:** Completed

## Overview

This project evaluates whether **Meaning-Typed Programming (MTP)**, implemented using **byLLM**, reduces the developer effort needed to integrate large language models into structured applications. A reusable incident-report summarization system serves as the comparison task. The study contrasts an explicit, manually engineered OpenAI SDK pipeline with two typed-function byLLM implementations.

Each implementation receives an incident report (`CaseFile`) and returns a structured summary (`CaseSummary`) containing a narrative summary, key facts, a recommended action, and a model-reported confidence value. The project focuses on **software integration effort**, not the comparative intelligence of the language models.

> The evaluation uses 60 manually constructed IT, security, operations, and domain-edge incident reports. The corpus is experimental, not a collection of production or real legal case records.

## Research question

> How does the Lines of Code (LOC) and development time compare between applications implemented using byLLM and those implemented using the standard OpenAI SDK?

## Three implementations

| Approach | Entry module | Architecture |
|---|---|---|
| **OpenAI SDK baseline** | `AlertSystemSDK.py` | Explicit prompting, JSON extraction and validation, normalization, corrective retry handling |
| **byLLM/MTP v1** | `AlertSystemMTP.py` | Minimal decorated typed function for structured summarization |
| **byLLM/MTP v2** | `AlertSystemMTP_v2.py` | Same abstraction, with richer semantic type documentation and function instructions |

The corresponding batch runners are `run_demo.py`, `run_demo_mtp.py`, and `run_demo_mtp_v2.py`. All three consume `test_cases.py`, a shared 60-case evaluation corpus.

## Recorded experimental results

The completed study reported the following results for the **60-case evaluation**:

| Measurement | OpenAI SDK | MTP v1 | MTP v2 |
|---|---:|---:|---:|
| LLM-integration LOC | 129 | 10 | 10 |
| Implementation development time | 22 h | 3 h | 3 h |
| Cases evaluated | 60 | 60 | 60 |
| Successful structured summaries | 60 | 60 | 60 |
| Observed success rate | 100% | 100% | 100% |
| Mean model-reported confidence | 0.817 | 0.860 | 0.822 |
| Minimum confidence | 0.500 | 0.700 | 0.600 |
| Maximum confidence | 0.950 | 0.950 | 0.900 |
| Confidence standard deviation | 0.110 | 0.050 | 0.079 |
| Outputs below 0.7 confidence | 6 | 0 | 2 |

**Under the study's integration-only LOC counting convention**, MTP reduced measured integration LOC by **92.25% (129 → 10)** and initial implementation development time by **86.36% (22 → 3 hours)** relative to the SDK baseline. Shared development of the incident test corpus took approximately **12 additional hours** and was accounted for separately. The v2 refinement itself took an additional 3 hours.

These are the **original recorded findings**, not results of a new run performed during repository preparation. They are scoped to the evaluated application and implementation process; see [methodology and limitations](docs/methodology.md).

### Research visualizations

![LLM integration LOC by implementation](figures/metrics/Figure7_LOC.png)

![Implementation development time](figures/metrics/Figure8_DevTime.png)

![Model-reported confidence](figures/metrics/Figure9_Confidence.png)

![Low-confidence case counts](figures/metrics/Figure10_LowConfidence.png)

## Project structure

```text
llm-incident-summarization-mtp/
├── AlertSystemSDK.py           # Conventional OpenAI SDK implementation
├── AlertSystemMTP.py           # Original byLLM typed-function implementation
├── AlertSystemMTP_v2.py        # Semantically refined byLLM version
├── test_cases.py               # Shared 60-incident test corpus
├── run_demo.py                 # SDK batch evaluator
├── run_demo_mtp.py             # MTP v1 batch evaluator
├── run_demo_mtp_v2.py          # MTP v2 batch evaluator
├── docs/
│   ├── Original_Research_Report.docx
│   ├── methodology.md
│   └── results.md
├── results/
│   ├── initial_comparison.csv
│   └── extended_comparison.csv
├── figures/
│   ├── metrics/               # Original recorded charts and comparison tables
│   └── archival_code_figures/ # Original figures retained for historical context
├── requirements.txt
├── .env.example
├── .gitignore
└── LICENSE
```

## Setup and running (Windows PowerShell)

Python **3.13.2** and the installed package versions recorded in the original Windows virtual environment are documented in `requirements.txt`. The archived virtual environment is intentionally excluded, as it is machine-specific.

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
$env:OPENAI_API_KEY = "YOUR_OPENAI_API_KEY"
```

Run each of the three comparative implementations from the repository root:

```powershell
python run_demo.py
python run_demo_mtp.py
python run_demo_mtp_v2.py
```

Each runner executes the 60-case corpus by default. **These commands invoke an external LLM API and may incur usage charges.** A valid API key and working provider access are required. The source files have not been changed for publication, and API-backed experiments were **not rerun** during packaging. Different runs may produce different outputs because LLM behavior and external services can vary.

Do not commit your API key or `.env` file. The original SDK module constructs an API client during import, so configure `OPENAI_API_KEY` before running these scripts.

## Results and interpretation

The findings demonstrate substantially less **application-level integration code** and shorter **recorded initial development time** for the typed abstraction in this experimental setting, while all three implementations generated structured summaries for all 60 evaluated cases. The confidence statistics characterize **model-reported confidence**, not independently verified factual accuracy or calibration.

Internal retries performed by byLLM were not instrumented; the MTP wrappers' `attempts_used=1` is a wrapper-level value, **not evidence that byLLM made only one underlying model call**. See [the results explanation](docs/results.md).

## Research and artifact provenance

- [Methodology, metric definitions and limitations](docs/methodology.md)
- [Initial and extended experimental results](docs/results.md)
- [Original completed research report](docs/Original_Research_Report.docx)
- [Repository preparation notes](REPOSITORY_RELEASE_NOTES.md)

The original Python scripts, visualizations, and research report were copied **byte-for-byte** from the completed project archive. Supporting Markdown, CSV summaries, metadata, and packaging instructions were created for presentation; they do not alter the completed experiment.

## License

The original project Python code and repository documentation are released under the [MIT License](LICENSE) by Jeremiah Briggs. Third-party libraries (OpenAI SDK, byLLM and their dependencies) retain their respective licenses and are **not redistributed** in this repository.
