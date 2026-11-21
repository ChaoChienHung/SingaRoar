# SingaRoar repository conventions

SingaRoar is a full-stack Singapore Reddit (`r/singapore`) text-mining, sentiment/emotion analysis, topic clustering, and document search application. Read `README.md` and `HANDOFF.md` before making changes.

## Repository layout

- `backend/`: Modular Flask API (`app.py`, `config.py`, `services/{analytics,emotion,search}.py`) and serialized retrieval models (`models/`).
- `frontend/`: React 19 + Vite + Chakra UI v3 dashboard (`index.html`, `src/components/`, `src/pages/`, `src/data/api.jsx`). Vite proxies `/api` to `http://127.0.0.1:5000`.
- `data/`: Shared datasets (`data/processed/` cleaned & emotion-labelled CSVs) and Singlish/slang lexicons (`data/dictionaries/`).
- `notebooks/`: Stage 0–9 and Appendix Jupyter notebooks (`notebooks/README.md` indexes execution order).
- `scripts/`: Runnable CLI pipeline scripts (`scrape.py`, `scrape_incremental.py`, `emotion_inference.py`, `plot_emotion_summary.py`).
- `streamlit/`: Standalone Streamlit emotion analysis dashboard (`dashboard.py`).
- `utilities/`: Reusable Python preprocessing module (`pp_class.py`).
- `outputs/`: Generated static analysis artifacts (`outputs/emotion_plots/*.png`).
- `Makefile`: Unified local dev commands (`make install`, `make backend`, `make frontend`, `make dev`, `make build`, `make lint`).

## Backend conventions

- Resolve all data and model paths relative to `backend/config.py` (`BASE_DIR`); never rely on the current working directory.
- Keep route handlers thin in `backend/app.py` and place data loading, aggregation, emotion analytics, and retrieval logic in `backend/services/`.
- Preserve existing `/api/*` response schemas unless updating `frontend/src/data/api.jsx` and consuming pages in the same change.
- Validate query parameters (e.g., `/api/search` `k`, `method`) and return clean `4xx` JSON errors rather than unhandled exceptions.
- Verify backend changes against the Flask test client (or `pytest` once added) using `backend/.venv/bin/python` (or `uv run python`).

## Frontend conventions

- Keep SingaRoar branding consistent across `frontend/index.html`, `Navbar.jsx`, and page headers.
- Follow React Rules of Hooks and purity rules (no `Math.random()` in render, no hooks after conditional early returns).
- Run `npm run lint` and `npm run build` in `frontend/` after UI edits; both must pass with zero errors.

## Notebooks, data, and Git hygiene

- Keep all Jupyter notebooks under `notebooks/` with clean filenames (no spaces or parentheses).
- Keep `.env`, credentials, `.venv/`, `node_modules/`, `dist/`, `.ipynb_checkpoints/`, and large intermediate arrays (`*.npy`, `*.npz`) out of Git.
- Update `README.md` when setup commands, endpoints, or directory structure change, and update `HANDOFF.md` when milestones, known issues, or next steps change.
- Do not push to remote unless the user explicitly asks.
