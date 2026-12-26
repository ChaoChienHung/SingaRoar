# AGENTS

Root instructions and **repo-wide non-regression invariants** for SingaRoar (Python 3 Flask API + React 19 / Vite / Chakra UI v3 dashboard + Jupyter NLP pipeline), a Singapore Reddit (`r/singapore`) text-mining, sentiment/emotion analysis, topic clustering, and document search application. Shared terminology, repository map, everyday workflows, and the only full documentation-ownership map live in `README.md`; `docs/` classification and feature-to-doc routes live in `docs/README.md`.

## Related

- `README.md`: terminology, repository map, everyday workflow, and the full documentation-ownership map.
- `docs/`: contracts, procedures, guides, and implementation notes; enter through `docs/README.md`.
- `skills/`: portable task procedures (none yet); check triggers as described in Documentation & Skills below.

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

- **Enter through the indexes first (unconditional)**: before any non-trivial task, do both steps in Documentation & Skills (`docs/README.md` routes, `skills/` triggers) and read `README.md` (Terminology, Repository Map, Documentation ownership). When resuming work, read `HANDOFF.md` and check `git status --short`.
- Resolve all data and model paths relative to `backend/config.py` (`BASE_DIR`); never rely on the current working directory.
- Keep route handlers thin in `backend/app.py`; place data loading, aggregation, emotion analytics, and retrieval logic in `backend/services/`.
- Validate query parameters (e.g., `/api/search` `k`, `method`) and return clean `4xx` JSON errors rather than unhandled exceptions.
- Verify backend changes with the Flask test client / `pytest` using `backend/.venv/bin/python` (or `uv run`).
- Follow React Rules of Hooks and purity rules (no `Math.random()` in render, no hooks after conditional early returns); run `npm run lint` and `npm run build` in `frontend/` after UI edits — both must pass with zero errors.
- Keep documentation coherent as a whole: read surrounding sections before editing a doc to prevent contradictions or duplication. Update `README.md` when setup commands, endpoints, or directory structure change, and `docs/specs/system-spec.md` when endpoints, response schemas, routes, or datasets change.
- Review your diff, relevant tests, and user-visible behavior (desktop and mobile when UI changes) before finishing; report what was verified and what was not.
- **Working with the user**: act as an equal collaborator; when you disagree or see a risk, say so and give your reasons. Label guesses as guesses, and ask when the purpose is unclear. When explaining why, go step by step from the facts to the conclusion without skipping steps.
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

This file holds no task-to-document routes: they live in one place so they can grow without growing this file. No agent loads these folders automatically, so before any non-trivial task:

1. **`docs/`**: read `docs/README.md` and open every document it routes the task to. To add a route, edit `docs/README.md`, not this file.
2. **`skills/`**: this repo has none yet. Once added, list triggers with `grep -H '^description:' skills/*/SKILL.md`; when a description's `Use when ...` matches, read that `SKILL.md` in full and follow it.

Repo-specific procedures go in `docs/workflows/`; portable, self-contained ones go in `skills/` (placement rules in `docs/README.md`). The notebook stage index lives in `notebooks/README.md`.

## Repo-wide non-regression invariants

- **API contract**: Preserve existing `/api/*` response schemas unless `frontend/src/data/api.jsx`, the consuming pages, and `docs/specs/system-spec.md` are updated in the same change.
- **Single source of truth**: Datasets live in `data/processed/` and lexicons in `data/dictionaries/`; retrieval models in `backend/models/` are reproducible from the pipeline.
- **Branding**: Keep SingaRoar branding consistent across `frontend/index.html`, `Navbar.jsx`, and page headers.
- **Notebook hygiene**: Keep all Jupyter notebooks under `notebooks/` with clean filenames (no spaces or parentheses), repo-root auto-detection, and no oversized embedded outputs.
- **Minimal toolchain**: `make install`, `make dev`, `make test`, `make lint`, `make build` remain the single entry points for local development.

## Engineering discipline & tracking

- **Turn repeated mistakes into executable constraints**: Reproduce recurring bugs or review findings, add a targeted test in `backend/tests/` (or a lint rule), and log the pitfall in `docs/agents/provenance.md`. Reserve prose rules for judgments that cannot be checked reliably.
- **Documentation ownership**: `README.md` (Documentation ownership) is the only full map of which file owns what; elsewhere, link to it in one line. Update `docs/README.md` when routing changes and the `README.md` Repository Map only when a folder's responsibility changes.
