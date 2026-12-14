# Repository release notes

The original research project has been packaged for publication without modifying the completed implementations, metrics, figures or report.

## Copied unchanged from the supplied project ZIP

- Seven source `.py` files at the repository root.
- Six original quantitative/comparison images in `figures/metrics/`.
- Six original historical code figure images in `figures/archival_code_figures/`.
- Original research document at `docs/Original_Research_Report.docx`.

Source file checksums were computed before and after packaging; see `docs/source_checksums.sha256`.

## New presentation-only files

- `README.md`, `docs/methodology.md`, `docs/results.md`, two result CSV transcriptions, `.gitignore`, `.env.example`, pinned requirements from archived Windows environment metadata, and MIT license.

## Publication omissions

- The original `.venv` (machine-specific, includes downloaded third-party libraries and binaries).
- `.git`, `.idea`, local IDE metadata, caches, and compiled bytecode.
- No API credentials or local execution logs are included; none were required for the provided research source.

## Figure provenance

The six original `fig1_full.png`–`fig6_full.png` images are kept under `figures/archival_code_figures/` as part of the historical project. Some earlier figure images were reconstructed and may abbreviate or differ from exact source code. **Inspect the preserved `.py` files as the authoritative implementation**. They are not used as proof of code behavior in the README.

## Verification performed for publication

- Checked Python syntax for all seven source files without executing API-dependent modules.
- Statically counted 60 `CaseFile(...)` definitions in `test_cases.py`.
- Compared archived package metadata for Python 3.13.2, `openai==2.24.0`, and `byllm==0.5.1`.
- Confirmed no `.venv`, `.git`, `.idea`, `.env`, executable binaries, or `.pyc` files entered the release archive.
- No live OpenAI/byLLM API calls or reproduction of original experimental measurements was performed.


