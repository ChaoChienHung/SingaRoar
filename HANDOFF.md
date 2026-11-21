# SingaRoar Handoff

Last updated: 2026-11-21

## Current State

- Repository renamed from `CS5246-Text-Mining` to **`SingaRoar`** (`https://github.com/ChaoChienHung/SingaRoar.git`) and cloned standalone at `/Users/ludwigchao/Desktop/Ludwig/Projects/SingaRoar`.
- Latest pushed commit on `main`: `65857f1` (*Reorganize SingaRoar into backend, frontend, and notebooks; modularize API and polish UI*).
- Completed in the initial reorganization:
  - Moved all 10 notebooks into `notebooks/` with `notebooks/README.md` index.
  - Split `dashboard-ui/` into top-level `backend/` and `frontend/`, with root `Makefile`, `.gitignore`, and portfolio-grade `README.md`.
  - Refactored monolithic `app.py` into `backend/config.py` + `backend/services/{analytics,emotion,search}.py` + `backend/app.py` (`create_app()`, `/api/health`, single-pass aggregations, vectorized emotion heatmap).
  - Activated the previously unused `bm25_titles_model.joblib` as `bm25_hybrid` (0.6 body + 0.4 title) in both backend `/api/search` and frontend `DocumentSearch.jsx`.
  - Rebranded frontend to **SingaRoar**, removed 4 dead files (`mockData.js`, `BM25DeepDive.jsx`, `DataInsights.jsx`, `MethodComparison.jsx`), and fixed ESLint errors in `WordCloud.jsx`, `EmotionAnalysis.jsx`, and `api.jsx`.
  - Reorganized top-level pipeline directories: consolidated shared datasets into `data/processed/` and Singlish/slang lexicons into `data/dictionaries/`, moved CLI scripts (`scrape.py`, `scrape_incremental.py`, `emotion_inference.py`, `plot_emotion_summary.py`) into `scripts/`, static emotion figures into `outputs/emotion_plots/`, and the standalone Streamlit viewer into `streamlit/dashboard.py`; updated default paths in `backend/config.py` and scripts to resolve relative to repo root.

## Verification Status

- **Backend** (`backend/.venv` installed locally, gitignored): `backend/.venv/bin/python -m pytest -v backend/tests` passes **7/7 tests** (unit tests on synthetic fixtures + live integration test on 31,957 posts / 20 topics / 31,957 emotion records with **zero** `scikit-learn` `InconsistentVersionWarning` warnings); `/api/search` validates `k` and `method` and returns `400` on invalid input.
- **Frontend** (`frontend/node_modules` installed locally, gitignored): `npm run lint` passes with **0 errors, 0 warnings**; `npm run build` succeeds in <1s with **zero** chunk size warnings (`React.lazy` route splitting + vendor chunks `react-vendor`, `ui-vendor`, `charts-vendor`, custom SingaRoar SVG favicon).
- **Notebooks**: All 10 notebooks updated to auto-detect repo root (`data/processed/`, `data/dictionaries/`, `backend/models/`), Colab `drive.mount` guarded with `try/except ImportError`, and `Stage_8_Clustering_and_Visualization.ipynb` trimmed from ~19.4 MB to ~522 KB by stripping 59 oversized embedded PNG outputs.

## Next Steps (Priority Order)

1. **Interactive browser QA**:
   - Run `make dev` and visually walk through all routes (`/`, `/topics/:id`, `/timeline`, `/emotions`, `/search`, `/recommendations`) on desktop and mobile viewports.
2. **Recommendations backend integration (optional)**:
   - Evaluate wiring `Recommendations.jsx` to a dedicated `/api/recommend` endpoint (e.g., cosine/topic similarity or Stage 9 heuristic ranking) if deeper recommendation logic is desired.
3. **Deployment / CI (optional)**:
   - Add a GitHub Actions workflow running `make test`, `make lint`, and `make build` on push/PR.
