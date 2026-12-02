# Agent Workflows

Tool-agnostic workflow lifecycle (`Scope → Build → Eval → Schedule`) for designing, grading, and scheduling recurring agent tasks in SingaRoar.

## Scope → Build → Eval → Schedule

1. **Scope**: Define a minimal v0 boundary—target inputs, allowed write paths, read-only sources, and explicit non-goals.
2. **Build**: Reuse existing shared modules (`backend/services/`, `utilities/pp_class.py`, `scripts/`) rather than ad-hoc scripts.
3. **Eval**: Verify manually against [evals.md](evals.md) criteria before automating.
4. **Schedule**: Only after manual runs pass Eval consistently, attach a schedule or batch cadence and route summaries to a reviewable output folder.

## Candidate Workflows & Next Directions

- **CI gate**: on push/PR run `make test`, `make lint`, `make build`; Eval gate = all three green (tracked in [../../TODO.md](../../TODO.md)).
- **Incremental data refresh**: `scripts/scrape_incremental.py` → normalization → emotion inference → model rebuild; Eval gate = `make test` passes and dashboard counts change as expected; output reviewed before committing data.
- **Next Directions**: golden search-query fixtures (expected top results per method) once the retrieval models are stable.
