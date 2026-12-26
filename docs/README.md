# Docs

This page maps `docs/` by purpose and routes each feature to its starting documents. Terminology, folder responsibilities, and what each root file owns live in the root [README.md](../README.md) (Terminology, Repository Map, Documentation ownership). This page is not a file-by-file index.

## Find by task

- Before editing project docs: read the root `README.md` Documentation ownership section and the surrounding context of affected docs; keep one home per fact and link elsewhere.
- After a change that affects endpoints, response schemas, routes, datasets, or setup commands: update [specs/system-spec.md](specs/system-spec.md) and the root `README.md` in the same change (see `AGENTS.md`).
- Before changing a feature or subsystem: read its starting documents via the feature navigation below.
- For repo procedures, check `workflows/`.

## Feature navigation

| Feature / scope | Main folders | Start reading |
| --- | --- | --- |
| Flask API, analytics, emotion aggregation, search | `backend/` | [specs/system-spec.md](specs/system-spec.md) (Backend), [tech/tech-stack.md](tech/tech-stack.md) |
| React dashboard pages, routing, data layer | `frontend/` | [specs/system-spec.md](specs/system-spec.md) (Frontend), [tech/tech-stack.md](tech/tech-stack.md) |
| Scraping, NLP pipeline, emotion inference, model rebuilds | `scripts/`, `notebooks/`, `data/`, `utilities/`, `outputs/`, `streamlit/` | [workflows/data-pipeline-workflow.md](workflows/data-pipeline-workflow.md), [../notebooks/README.md](../notebooks/README.md), [specs/system-spec.md](specs/system-spec.md) (Datasets) |
| Agent handoff, task tracking, automation guardrails | repo root, `agents/` | Root `README.md` Documentation ownership; [agents/guardrails.md](agents/guardrails.md), [agents/provenance.md](agents/provenance.md), [agents/evals.md](agents/evals.md), [agents/workflows.md](agents/workflows.md) |

## Classification & placement rules

`docs/` is classified by the question a document answers and whether readers must follow it, never by author or audience. Only folders with content exist; create a new one (with its suffix) when the first document of that kind appears.

| Folder | Answers | Binding | Examples |
| --- | --- | --- | --- |
| `specs/` | How the system works exactly: architecture, schema, data flow, behavior | Descriptive; authoritative | `system-spec.md` |
| `rules/` | What must not regress; what to verify before delivery | Must follow | (none yet; repo-wide rules live in `AGENTS.md`) |
| `workflows/` | How to do one repo task end to end, in order | Follow the steps | `data-pipeline-workflow.md` |
| `guide/` | Knowledge for judgment: principles, impact maps, maintenance and troubleshooting notes | Apply with judgment | (none yet) |
| `templates/` | Fill-in templates used inside this repo | Optional; results still follow contracts | (none yet) |
| `design/` | Why it was designed this way: principles, trade-offs, decisions, evolution | Explains; not binding | (none yet) |
| `tech/` | Which technologies are used and how they are implemented now | Descriptive | `tech-stack.md` |
| `agents/` | Portable agent guardrails, Evals, workflows, failure log | Per file | the one exception folder; see below |
| `miscellaneous/` | Reference material that fits no other category | Not binding | (none yet) |
| `local/` | Private or machine-only notes and drafts | Not binding; ignored by Git, and committed docs never link here | — |

Placement rules:

- **Procedure vs knowledge vs condition**: a fixed end-to-end sequence goes to `workflows/`; judgment principles and impact maps go to `guide/`; conditions the result must satisfy go to `specs/` or `rules/`. Workflows and guides link to specs instead of copying schemas.
- **Spec vs rules**: definitions live only in `specs/`. Each rule states what must not regress and links to the spec section for details.
- **Workflow vs skill**: decided by portability. This repo has no `skills/` folder; repo-only procedures go to `workflows/`. One procedure has one home.
- **Requirement vs origin**: the requirement lives in `rules/` or `guide/`; how it came about lives in `design/`, linked both ways.
- **Subsystem READMEs**: `notebooks/README.md` (notebook stage index) and `frontend/README.md` stay next to their code; link to them rather than copying.
- **`agents/` exception**: it mirrors the portable template pack, so it stays a separate folder; each file still maps to a purpose (guardrails = rules, workflows = workflow, evals = acceptance, provenance = record). Link to `AGENTS.md` instead of repeating it.

## Maintenance

- Update only documents actually affected; do not maintain a file-by-file index.
- Update this page when routing or classification changes; update the root `README.md` Repository Map only when a folder's responsibility changes.
- Use kebab-case. File names carry their category suffix (`README.md` excepted): `-spec.md`, `-rules.md`, `-workflow.md`, `-guide.md`, `-templates.md`, `-design.md`; cross-topic design docs may start with `design-` instead. `tech/` has no suffix; `agents/` names follow the template pack.
