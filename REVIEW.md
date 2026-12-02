# REVIEW

## Awaiting review

- [ ] Repository reorganization into SingaRoar (commits `65857f1`, `76a7d55`)
  - **Delivered:** Repository renamed from `CS5246-Text-Mining` to `SingaRoar` and cloned standalone. All 10 notebooks moved into `notebooks/` with a `notebooks/README.md` index. `dashboard-ui/` split into top-level `backend/` and `frontend/`, with root `Makefile`, `.gitignore`, and `README.md`. Shared datasets consolidated into `data/processed/`, Singlish/slang lexicons into `data/dictionaries/`, CLI scripts (`scrape.py`, `scrape_incremental.py`, `emotion_inference.py`, `plot_emotion_summary.py`) into `scripts/`, emotion figures into `outputs/emotion_plots/`, and the Streamlit viewer into `streamlit/dashboard.py`; default paths in `backend/config.py` and scripts resolve relative to the repo root.
  - **Evidence:** Backend tests and frontend lint/build pass (see items below).
  - **Review focus:** Directory layout and naming.

- [ ] Backend modularization and hardening (commits `65857f1`, `7f7bac0`)
  - **Delivered:** Monolithic `app.py` refactored into `backend/config.py` + `backend/services/{analytics,emotion,search}.py` + `backend/app.py` (`create_app()`, `/api/health`, single-pass aggregations, vectorized emotion heatmap). Previously unused `bm25_titles_model.joblib` activated as `bm25_hybrid` (0.6 body + 0.4 title) in `/api/search` and `DocumentSearch.jsx`. `/api/search` validates `k` and `method` and returns `400` on invalid input. TF-IDF model rebuilt; pytest suite added.
  - **Evidence:** `backend/.venv/bin/python -m pytest -v backend/tests` passes 7/7 (synthetic fixtures + live integration on 31,957 posts / 20 topics / 31,957 emotion records with zero scikit-learn `InconsistentVersionWarning`).
  - **Review focus:** Hybrid weighting (0.6 / 0.4) and API error messages.

- [ ] Frontend rebrand, cleanup, and code splitting (commits `65857f1`, `4885695`)
  - **Delivered:** Frontend rebranded to SingaRoar; 4 dead files removed (`mockData.js`, `BM25DeepDive.jsx`, `DataInsights.jsx`, `MethodComparison.jsx`); ESLint errors fixed in `WordCloud.jsx`, `EmotionAnalysis.jsx`, `api.jsx`. `React.lazy` route splitting, vendor chunks (`react-vendor`, `ui-vendor`, `charts-vendor`), and a custom SingaRoar SVG favicon added.
  - **Evidence:** `npm run lint` 0 errors / 0 warnings; `npm run build` succeeds in <1s with zero chunk size warnings.
  - **Review focus:** Visual QA is still open in `TODO.md`.

- [ ] Notebook path normalization (commit `38c4d50`)
  - **Delivered:** All 10 notebooks auto-detect the repo root (`data/processed/`, `data/dictionaries/`, `backend/models/`); Colab `drive.mount` guarded with `try/except ImportError`; `Stage_8_Clustering_and_Visualization.ipynb` trimmed from ~19.4 MB to ~522 KB by stripping 59 oversized embedded PNG outputs.
  - **Evidence:** Notebook file sizes and path cells inspected at commit time.
  - **Review focus:** Whether stripped Stage 8 figures need regenerating for presentation.

- [ ] Documentation restructured to the portable documentation paradigm
  - **Delivered:** Root `AGENTS.md`, `README.md`, `HANDOFF.md` restructured from the Toolkit templates; `TODO.md`, `REVIEW.md`, `docs/README.md`, `docs/agents/`, `docs/tech/tech-stack.md`, `docs/workflows/data-pipeline-workflow.md` created; `backend/documentation.md` moved to `docs/specs/system-spec.md` and refreshed for the modular layout (removed pages kept under "Removed or renamed").
  - **Evidence:** backend pytest 7/7 (via `backend/.venv`), `make lint` clean, `make build` succeeds; internal Markdown links checked.
  - **Review focus:** Whether the refreshed spec matches intent, and the Terminology list in `README.md`.
