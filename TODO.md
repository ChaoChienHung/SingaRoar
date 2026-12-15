# TODO

## Task rules

- Write one task per checkbox with a clear outcome and acceptance criteria.
- Record scope and dependencies only when they affect implementation.
- Keep long-term ideas here until they are accepted, rejected, or completed.
- A task may be a broad direction with optional sub-items nested two spaces under it (`  - [ ]`). Put acceptance on the parent when the sub-items are steps toward it, or on each sub-item when they ship separately.
- Check a parent only after every sub-item is checked or removed; `python3 tools/check_docs.py` flags a checked item with an unchecked sub-item.

## Task classification

- `P0..P4` describe importance and impact, not implementation cost.
- `Agent-friendly`: clear rules and acceptance; can be delegated with little confirmation.
- `Author-driven`: depends on the owner's judgment, taste, naming, direction, or writing intent.
- Quick test: if the core is "build it", it leans Agent-friendly; if the core is "decide what it should be or say", it leans Author-driven. High priority does not imply Author-driven.

## Agent-friendly

- [ ] P1 — Interactive browser QA of all dashboard routes
  - **Context:** Lint, build, and backend tests pass, but the UI has not been walked through visually since the reorganization and code splitting.
  - **Scope:** Run `make dev` and visit `/`, `/topics/:id`, `/timeline`, `/emotions`, `/search`, `/recommendations` on desktop and mobile viewports.
  - **Acceptance:** Every route renders data without console errors at both viewports; any defects filed as separate tasks.

- [ ] P3 — Add a GitHub Actions CI workflow (optional)
  - **Context:** Checks currently run only locally.
  - **Scope:** `.github/workflows/`; run `make test`, `make lint`, `make build` on push/PR.
  - **Acceptance:** Workflow runs green on `main`.

- [ ] P4 — Replace the Vite boilerplate in `frontend/README.md`
  - **Context:** It still holds the default "React + Vite" template text.
  - **Scope:** `frontend/README.md` only; keep the useful Vite/ESLint notes and link to `docs/specs/system-spec.md`.
  - **Acceptance:** The file describes the SingaRoar frontend and its commands.

## Author-driven

- [ ] P3 — Recommendations backend integration (optional)
  - **Decision needed:** Whether to wire `Recommendations.jsx` to a dedicated `/api/recommend` endpoint (e.g., cosine/topic similarity or Stage 9 heuristic ranking) instead of deriving recommendations in the browser from BM25 results.
  - **Acceptance:** Chosen approach documented in `docs/specs/system-spec.md`; if built, endpoint covered by `backend/tests/`.
