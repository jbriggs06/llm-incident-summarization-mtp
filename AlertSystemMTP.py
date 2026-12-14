from __future__ import annotations
from AlertSystemSDK import CaseFile, CaseSummary, RunMeta
from byllm.lib import Model, by

llm = Model(model_name="gpt-4o-mini")


@by(llm)
def _summarize(case: CaseFile) -> CaseSummary:
    """Summarize an incident report into the CaseSummary schema."""
    ...


def summarize_case_mtp(case: CaseFile, *, return_meta: bool = False):
    summary = _summarize(case)
    if return_meta:
        return summary, RunMeta(attempts_used=1)
    return summary