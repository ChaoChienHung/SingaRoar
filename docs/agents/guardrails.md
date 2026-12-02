# Agent Guardrails

This document complements [AGENTS.md](../../AGENTS.md) with tool-agnostic boundaries across any AI coding agent (Antigravity, Claude Code, Codex, Cursor, etc.).

## Soft Rules vs. Hard Guardrails

Keep judgment-based preferences in Markdown prose; enforce non-negotiable invariants with deterministic scripts, schemas, hooks, or automated tests.

| Layer | Purpose | Where it lives in SingaRoar |
| --- | --- | --- |
| **Soft Rules (Prose)** | Branding consistency, doc ownership, review habits | `AGENTS.md`, `README.md` (Documentation ownership), `docs/README.md` |
| **Hard Guardrails (Deterministic)** | Catch API schema drift, invalid query handling, model/library mismatches, lint and build regressions | `make test` (`backend/tests/test_api.py`), `make lint`, `make build`, `.gitignore` |

## Non-Negotiable Boundaries

Repo-wide invariants live in [AGENTS.md](../../AGENTS.md#repo-wide-non-regression-invariants); only agent-collaboration boundaries are added here.

- **Committed data & models**: `data/processed/`, `data/dictionaries/`, and `backend/models/*.joblib` are shared inputs; rebuild them only through [../workflows/data-pipeline-workflow.md](../workflows/data-pipeline-workflow.md), never hand-edit them.
- **Secrets**: Reddit credentials live only in the untracked root `.env`; agents never print, copy, or commit them.
- **Local environments**: `backend/.venv/` and `frontend/node_modules/` are local and gitignored; installing new dependencies needs the user's OK.
