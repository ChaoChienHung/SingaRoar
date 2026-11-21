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

- **Backend** (`backend/.venv` installed locally, gitignored): verified live startup on 31,957 posts / 20 topics / 31,957 emotion records; `/api/health`, `/api/global-stats`, `/api/all` (16 keys), `/api/search` (`bm25`, `bm25_hybrid`, `tfidf`) all return `200`; invalid `k` returns `400`.
- **Frontend** (`frontend/node_modules` installed locally, gitignored): `npm run lint` passes with **0 errors, 0 warnings**; `npm run build` succeeds (`dist/` built in ~1s).

## Next Steps (Priority Order)

1. **Live UI review & frontend polish**:
   - Run `make dev` and inspect all routes (`/`, `/topics/:id`, `/timeline`, `/emotions`, `/search`, `/recommendations`) in the browser.
   - Check remaining pages (`Recommendations.jsx`, `Timeline.jsx`, `TopicDeepDive.jsx`) for visual consistency, SingaRoar copy, and responsive layout.
   - Add route-level code splitting (`React.lazy` / `Suspense`) to address Vite's >500 kB chunk warning (`index-*.js` is ~948 kB).
   - Replace default Vite favicon with a custom SingaRoar icon.
2. **Backend hardening & tests**:
   - Address `scikit-learn` `InconsistentVersionWarning` (`1.6.1` → `1.9.1`) when loading `tfidf_posts_vectorizer.joblib` (either pin `scikit-learn` or rebuild/re-save the vectorizer from `PostVault.csv`).
   - Add unit/API tests (`backend/tests/`) covering `SearchEngine`, `build_post_analytics`, `build_emotion_analytics`, and Flask endpoints.
   - Check `Recommendations.jsx` to see if it should be backed by a real `/api/recommend` endpoint (e.g., content/topic similarity or heuristic ranking from Stage 9).
3. **Notebooks cleanup**:
   - Audit relative file paths in `notebooks/Stage_*.ipynb` (e.g., references to `utilities/` or `data/`) now that notebooks live inside `notebooks/`.
   - Trim oversized embedded cell outputs in `notebooks/Stage_8_Clustering_and_Visualization.ipynb` (~19.8 MB) while preserving key plots or saving them cleanly.
