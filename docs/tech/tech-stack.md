# Tech Stack

Technologies SingaRoar uses today. Declared minimums live in `backend/pyproject.toml` / `backend/requirements.txt` and `frontend/package.json`; those files win if this page drifts. How the pieces fit together is in [../specs/system-spec.md](../specs/system-spec.md).

## Backend (`backend/`)

Python project managed with `uv` (`pyproject.toml`, `uv.lock`) or `pip` (`requirements.txt`).

| Dependency | Version | Purpose |
|---|---|---|
| Flask | >=3.0 | HTTP server |
| Flask-CORS | >=4.0 | Cross-origin support |
| Pandas | >=2.2 | Data loading and aggregation |
| NumPy | >=1.26 | Numerical operations |
| scikit-learn | >=1.4 | TF-IDF vectorizer (pre-trained) and cosine similarity |
| rank-bm25 | >=0.2.2 | BM25 ranking algorithm |
| joblib | >=1.3 | Model deserialization |
| SciPy | >=1.13 | Sparse matrices / cosine similarity |
| pytest | dev | Backend test suite (`backend/tests/`) |

## Frontend (`frontend/`)

React 19 + Vite app. Production builds use `React.lazy` route splitting and vendor chunks (`react-vendor`, `ui-vendor`, `charts-vendor`).

| Dependency | Version | Purpose |
|---|---|---|
| React | 19.2.4 | UI framework |
| Vite | 8.0.1 | Build tool + dev server (`/api` proxy to port 5000) |
| React Router | 7.13.2 | Client-side routing |
| Chakra UI | 3.34.0 | Component library |
| Emotion | — | CSS-in-JS (Chakra peer dep) |
| Recharts | 3.8.1 | Bar, pie, line, area charts |
| Plotly.js / react-plotly.js | 3.4.0 / 2.6.0 | Interactive plots |
| Framer Motion | 12.38.0 | Animations |
| d3-cloud | 1.2.9 | Word cloud layout |
| react-icons | 5.6.0 | Feather icon set |
| ESLint | dev | `npm run lint` |

## Pipeline and analysis

- Jupyter notebooks (`notebooks/`) for Stage 0–9 processing; transformer-based emotion classification in `scripts/emotion_inference.py`.
- Reddit scraping via the Arctic Shift API (`scripts/scrape.py`) and PRAW (`scripts/scrape_incremental.py`).
- Streamlit for the standalone emotion viewer (`streamlit/dashboard.py`).
