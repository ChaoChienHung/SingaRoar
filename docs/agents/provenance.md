# Provenance & Failure Log

Record recurring agent pitfalls, failed prompts/experiments, and the durable guardrails created in response. Append-only.

| Date | Workflow / Change | What was tried / failed | Durable fix / Guardrail |
| --- | --- | --- | --- |
| 2026-11 | TF-IDF model loading | Pickled `tfidf_posts_vectorizer.joblib` raised scikit-learn `InconsistentVersionWarning` against the installed version | Rebuilt the TF-IDF model; `test_live_app_loads_without_sklearn_warning` fails on any recurrence |
| 2026-11 | `/api/search` input handling | Invalid `k` / `method` raised unhandled exceptions | Validation returns `400` JSON; covered by `test_search_validation_and_methods` |
| 2026-11 | Notebook commits | `Stage_8_Clustering_and_Visualization.ipynb` reached ~19.4 MB from 59 embedded PNG outputs | Outputs stripped (~522 KB); strip-before-commit step in [../workflows/data-pipeline-workflow.md](../workflows/data-pipeline-workflow.md) |
| 2026-12-02 | Documentation | Legacy `backend/documentation.md` drifted from the modular backend (old paths, removed pages, missing endpoints) | Moved to `docs/specs/system-spec.md` and refreshed; `AGENTS.md` requires spec updates alongside API/route changes |

<!-- Append new rows above as workflows evolve. -->
