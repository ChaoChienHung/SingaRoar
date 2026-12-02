# SingaRoar

**SingaRoar** analyzes posts and comments from the Singapore subreddit (`r/singapore`) to surface public opinions, trending topics, emotion patterns, and searchable discussions. The name combines *Singa* (Malay for "lion," echoing Singapore, the Lion City) with *Roar*—capturing the collective voice, sentiment, and buzz of the local online community.

Raw social media text flows through a multi-stage NLP and Information Retrieval pipeline—covering scraping, Singlish normalization, emotion inference, topic clustering, and document search—served through a modular Flask API and an interactive React dashboard.

## Quick start

1. Install Python 3 (with [`uv`](https://docs.astral.sh/uv/) or `pip`) and Node.js, then install dependencies:

   ```bash
   make install
   ```

   Or install each side manually:

   ```bash
   # Backend (using uv or pip)
   cd backend && uv sync
   # or: python3 -m pip install -r backend/requirements.txt

   # Frontend
   cd frontend && npm install
   ```

2. Run backend and frontend together:

   ```bash
   make dev
   ```

3. Open the dashboard:
   - **Backend API**: `http://127.0.0.1:5000` (health check: `GET /api/health`)
   - **Frontend UI**: `http://localhost:5173` (Vite proxies `/api` to port `5000`)

You can also start them in separate terminals with `make backend` and `make frontend`.

## Terminology

- **PostVault**: The cleaned post dataset `data/processed/PostVault.csv`; columns in [docs/specs/system-spec.md](docs/specs/system-spec.md#datasets).
- **Topic / cluster**: One of 20 TF-IDF + K-Means clusters (`tfidf_cluster`), labelled in `backend/config.py`.
- **Emotion**: The 7-class transformer prediction (`predicted_emotion` + `prob_*` columns) produced by `scripts/emotion_inference.py`.
- **Singlish normalization**: Pipeline Stages 3–5 that standardize Singlish and convert it to English using `data/dictionaries/` lexicons.
- **Search methods**: `bm25` (full text), `bm25_hybrid` (0.6 body + 0.4 title BM25), and `tfidf` (cosine similarity), served by `/api/search`.
- **Stage**: One step of the notebook pipeline (`notebooks/Stage_*`); Stage 7 is the emotion inference script.

## Repository Map

```text
SingaRoar/
├── backend/                     # Modular Flask API + serialized search models
│   ├── app.py                   # Flask app factory and REST endpoints
│   ├── config.py                # Paths, topic/emotion labels, and color palettes
│   ├── services/                # analytics.py, emotion.py, search.py (BM25, BM25 Hybrid, TF-IDF)
│   ├── models/                  # Saved BM25 and TF-IDF artifacts (.joblib)
│   ├── tests/                   # pytest suite (`make test`)
│   ├── pyproject.toml           # Python project metadata (uv)
│   └── requirements.txt         # Python dependencies (pip)
├── frontend/                    # React + Vite + Chakra UI interactive dashboard
│   └── src/                     # Overview, Timeline, Sentiment, Search, Recommendations
├── data/                        # Shared pipeline datasets and NLP lexicons
│   ├── dictionaries/            # Singlish & slang lexicons (JSON, regex, CSV)
│   └── processed/               # Cleaned posts and emotion-labelled CSV datasets
├── notebooks/                   # Stage 0–9 + Appendix Jupyter notebooks (see notebooks/README.md)
├── scripts/                     # CLI pipeline scripts (scraping, emotion inference, plotting)
├── streamlit/                   # Standalone Streamlit emotion dashboard (dashboard.py)
├── utilities/                   # Reusable text preprocessing module (pp_class.py)
├── outputs/
│   └── emotion_plots/           # Generated static emotion analysis figures (.png)
├── docs/                        # specs/, workflows/, tech/, agents/
│   ├── agents/                  # Portable agent pack: guardrails, failure log, Evals, workflows
│   └── README.md                # docs/ classification, placement rules, and feature navigation
├── Makefile                     # Unified dev, build, test, and lint commands
├── AGENTS.md                    # Root agent instructions and repo-wide invariants
├── HANDOFF.md                   # Latest stopping point for agent handoff
├── TODO.md                      # Unfinished and long-term tasks
├── REVIEW.md                    # Completed work awaiting human review
└── README.md                    # Project entry point and everyday workflow
```

## Everyday workflow

1. Edit backend services, frontend pages, or pipeline scripts/notebooks.
2. Run `make test` for backend changes and `make lint && make build` for frontend changes.
3. Run `make dev` and verify the affected dashboard route.

### Common commands

```bash
make install    # Install backend and frontend dependencies
make dev        # Start backend (5000) and frontend (5173) together
make backend    # Start only the Flask backend
make frontend   # Start only the Vite frontend
make test       # Run backend pytest suite
make lint       # Run frontend ESLint checks
make build      # Production frontend build
```

### API overview

| Endpoint | Description |
|---|---|
| `GET /api/health` | Service status, loaded post count, and topic count |
| `GET /api/all` | Full dashboard payload (topics, timeline, emotion, engagement) |
| `GET /api/topics` / `/api/topics/<id>` | Topic cluster summaries, top keywords, and representative posts |
| `GET /api/timeline` | Monthly topic volume and dominant topic breakdowns |
| `GET /api/emotion` | Emotion distributions, temporal trends, confidence, and sample posts |
| `GET /api/search?q=<query>&method=<bm25\|bm25_hybrid\|tfidf>&k=20` | Real-time document retrieval with BM25, title-boosted BM25 Hybrid, or TF-IDF |

The full endpoint list, architecture, and dataset schemas are in [docs/specs/system-spec.md](docs/specs/system-spec.md).

### Data & NLP pipeline

Large raw intermediate files are excluded from Git. To reproduce the pipeline from scratch (scraping with Arctic Shift / PRAW, Stage 1–9 notebooks, emotion inference, clustering, and search models), follow [docs/workflows/data-pipeline-workflow.md](docs/workflows/data-pipeline-workflow.md); the notebook index is [notebooks/README.md](notebooks/README.md).

## Documentation ownership

This is the only full map of which file owns what; other files link here in one line instead of copying it. `docs/` internal classification lives in [docs/README.md](docs/README.md).

- **Project and documentation entry points**
  - `README.md`: Shared entry point (quick start, terminology, repository map, everyday workflow, this map).
  - [docs/README.md](docs/README.md): `docs/` classification, placement rules, and feature-to-doc navigation.
  - [notebooks/README.md](notebooks/README.md): Stage-by-stage notebook index.
  - `frontend/README.md`: Vite scaffold notes for the frontend.

- **Agent guidance and detailed docs**
  - `AGENTS.md`: Agent essentials, repo-wide invariants, and entry points.
  - `docs/agents/`: Portable agent pack (guardrails, provenance, Evals, workflows).
  - `docs/specs/`, `docs/workflows/`, `docs/tech/`: Exact system spec (architecture, API, routes, datasets), step-by-step procedures (data pipeline), and tech stack.

- **Work tracking**
  - `HANDOFF.md`: Latest stopping point.
  - `TODO.md`: Unfinished and long-term tasks.
  - `REVIEW.md`: Completed work awaiting human review.
