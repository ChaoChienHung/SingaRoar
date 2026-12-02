# Agent Evals

Explicit acceptance criteria and verification gates for agent-driven edits and automated workflows in SingaRoar.

## Baseline Engineering Gates

The full gate is `make test && make lint && make build`; per-check commands are in [AGENTS.md](../../AGENTS.md#commands).

- `make test` — all backend pytest tests pass (synthetic fixtures + live integration on the committed dataset) without relaxed assertions.
- `make lint` — zero ESLint errors or warnings in `frontend/`.
- `make build` — the Vite production build succeeds without chunk size warnings.

## Workflow Eval Criteria

1. **Correctness / Schema**: `/api/*` responses keep their schemas unless `frontend/src/data/api.jsx`, consuming pages, and `docs/specs/system-spec.md` change in the same commit.
2. **Boundary safety**: committed data, models, and `.env` stay untouched unless the task is a pipeline rebuild; diffs stay within the requested area.
3. **Degradation & Reviewability**: bad input returns clean `4xx` JSON; dashboard pages render without console errors on desktop and mobile; results are summarized in `HANDOFF.md` / `REVIEW.md`.
