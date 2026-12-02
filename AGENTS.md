# AGENTS

Root instructions and **repo-wide non-regression invariants** for SingaRoar (Python 3 Flask API + React 19 / Vite / Chakra UI v3 dashboard + Jupyter NLP pipeline), a Singapore Reddit (`r/singapore`) text-mining, sentiment/emotion analysis, topic clustering, and document search application. Shared terminology, repository map, everyday workflows, and the only full documentation-ownership map live in `README.md`; `docs/` classification and feature-to-doc routes live in `docs/README.md`.

## Commands

Run the smallest relevant check first; run the full gate before handoff or cross-module changes:

```bash
backend/.venv/bin/python -m pytest -v backend/tests -k <name>   # Single backend test (or: cd backend && uv run pytest -k <name>)
make lint                                                       # Frontend ESLint (cd frontend && npm run lint)
make build                                                      # Frontend production build (cd frontend && npm run build)
make test && make lint && make build                            # Full gate
```

## Boundaries

### Always

- Read `README.md` (Terminology, Repository Map, Documentation ownership) and `docs/README.md` (feature navigation) before editing; check `HANDOFF.md` and `git status --short` when resuming work.
- Resolve all data and model paths relative to `backend/config.py` (`BASE_DIR`); never rely on the current working directory.
- Keep route handlers thin in `backend/app.py`; place data loading, aggregation, emotion analytics, and retrieval logic in `backend/services/`.
- Validate query parameters (e.g., `/api/search` `k`, `method`) and return clean `4xx` JSON errors rather than unhandled exceptions.
- Verify backend changes with the Flask test client / `pytest` using `backend/.venv/bin/python` (or `uv run`).
- Follow React Rules of Hooks and purity rules (no `Math.random()` in render, no hooks after conditional early returns); run `npm run lint` and `npm run build` in `frontend/` after UI edits — both must pass with zero errors.
- Keep documentation coherent as a whole: read surrounding sections before editing a doc to prevent contradictions or duplication. Update `README.md` when setup commands, endpoints, or directory structure change, and `docs/specs/system-spec.md` when endpoints, response schemas, routes, or datasets change.
- Review your diff, relevant tests, and user-visible behavior (desktop and mobile when UI changes) before finishing; report what was verified and what was not.
- Update `HANDOFF.md` when in-progress state changes or when no work remains (target <= 2,000 tokens, hard limit 6 KiB UTF-8); never copy the backlog from `TODO.md`.

### Ask first

- Installing new dependencies, deleting data, rebuilding committed datasets/models, pushing, or deploying (unless already authorized by the task).
- When a contract is ambiguous or a fix would cross subsystem boundaries into a large refactor: report verified facts and the smallest workable option, then ask for the missing decision.

### Never

- Commit secrets (`.env`, Reddit API credentials, tokens) or URLs containing sensitive parameters.
- Commit `.venv/`, `node_modules/`, `dist/`, `.ipynb_checkpoints/`, or large intermediate arrays (`*.npy`, `*.npz`).
- Hand-edit `backend/models/*.joblib`, `data/processed/` CSVs, or `outputs/emotion_plots/` figures; regenerate them via `docs/workflows/data-pipeline-workflow.md`.
- Treat unassigned items in `TODO.md` or `REVIEW.md` as active work to resume.
- Push to remote unless the user explicitly asks.

## Documentation & Skills

`docs/` contains the system spec (`specs/`), repo procedures (`workflows/`), tech stack (`tech/`), and the portable agent pack (`agents/`). Use `docs/README.md` to find the relevant documents before editing; the notebook stage index lives in `notebooks/README.md`. This repo has no `skills/` folder.

## Repo-wide non-regression invariants

- **API contract**: Preserve existing `/api/*` response schemas unless `frontend/src/data/api.jsx`, the consuming pages, and `docs/specs/system-spec.md` are updated in the same change.
- **Single source of truth**: Datasets live in `data/processed/` and lexicons in `data/dictionaries/`; retrieval models in `backend/models/` are reproducible from the pipeline.
- **Branding**: Keep SingaRoar branding consistent across `frontend/index.html`, `Navbar.jsx`, and page headers.
- **Notebook hygiene**: Keep all Jupyter notebooks under `notebooks/` with clean filenames (no spaces or parentheses), repo-root auto-detection, and no oversized embedded outputs.
- **Minimal toolchain**: `make install`, `make dev`, `make test`, `make lint`, `make build` remain the single entry points for local development.

## Engineering discipline & tracking

- **Turn repeated mistakes into executable constraints**: Reproduce recurring bugs or review findings, add a targeted test in `backend/tests/` (or a lint rule), and log the pitfall in `docs/agents/provenance.md`. Reserve prose rules for judgments that cannot be checked reliably.
- **Documentation ownership**: `README.md` (Documentation ownership) is the only full map of which file owns what; elsewhere, link to it in one line. Update `docs/README.md` when routing changes and the `README.md` Repository Map only when a folder's responsibility changes.
