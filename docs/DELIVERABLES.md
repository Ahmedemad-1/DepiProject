# Deliverables map (DEPI -> file -> owner -> due)

Every deliverable DEPI asks for has a file in this repo. Open the file, read the comment at the top,
and fill it in. Owners are suggestions. Status: todo / starter (has a draft inside) / done.

All documents must be uploaded to GitHub.

Status below reflects verified files and checks in this repository as of **14 Dec 2026**. It does not confirm external uploads or instructor acceptance.

## 16 Oct 2026 (completed drafts)
| Item | File | Owner | Status |
|---|---|---|---|
| Project proposal | `docs/planning/proposal.md` | Heba Talaat | done |
| Project plan (Gantt, milestones) | `docs/planning/project-plan.md` | Heba Talaat | starter |
| Task assignment and roles | `docs/planning/roles.md` | Ahmed Emad | done |
| Risk assessment | `docs/planning/risk-assessment.md` | Heba Talaat | starter |
| KPIs | `docs/planning/kpis.md` | Heba Talaat | done |
| Literature review (feedback, improvements, grading) | `docs/planning/literature-review.md` | Ahmed Emad | todo |
| Stakeholder analysis | `docs/requirements/stakeholders.md` | Heba Talaat | starter |
| User stories and use cases | `docs/requirements/user-stories.md` | Shorouk | done |
| Functional requirements | `docs/requirements/functional-requirements.md` | Heba Talaat | starter |
| Non-functional requirements | `docs/requirements/non-functional-requirements.md` | Heba Talaat | starter |

## 6 Nov 2026 - System analysis and design
See the full table in `docs/design/README.md` (minimum: wireframes, ERD, use case, sequence diagram).

## 30 Nov 2026 - Implementation
| Item | File / folder | Owner | Current status |
|---|---|---|---|
| Frontend source code | `client/` (every page and component: see `docs/pages.md`) | Ahmed Taher, Shorouk, Heba Talaat | All pages implemented and verified on `http://localhost:5173` against FastAPI (`T1–T13` all passing, 0 console errors, 0 broken images). `vite build` passes (0 errors); `oxlint` passes (0 errors, 16 warnings). |
| Backend + database | `server/` | Ahmed Emad | Implemented with FastAPI + SQLAlchemy + SQLite (`7` tables) and `Africa/Cairo` timezone validation. Fixed `.test` demo email login (`AppEmail`). Automated suite passes **46/46 tests** (`pytest` in `server/.venv`). |
| Dish photos, logo, brand and design system | `client/public/images/`, `client/public/logo.svg`, `client/src/config/brand.js`, `client/src/styles/` | Ahmed Taher | Complete: `npm run check:images` reports **82 of 82 local dish photos found** and all render in `/menu`. |
| README (install, requirements, configuration, run, API docs link, deployed link) | `README.md` | Ahmed Emad | Updated with declared client dependencies and API mode instructions; no deployment URL exists yet. |
| Git workflow | `CONTRIBUTING.md`, pull requests, commit history | everyone | Confirm team branches, reviews, commits, and external GitHub uploads. |
| Deployment | `docs/deployment.md` | Ahmed Emad | Readiness runbook is written; deployment remains incomplete because hosts, production settings, and live URLs are not selected or recorded. |

## 4 Dec 2026 - Final
| Item | File | Owner | Current status |
|---|---|---|---|
| Test cases and test plan | `docs/testing/test-plan.md` | Shorouk | All **13/13** acceptance cases (`T1–T13`) verified and passing against FastAPI + Vite. |
| Automated tests (optional) | `server/tests/test_api.py` | Ahmed Emad | **46/46** tests passed (`pytest` in `server/.venv`, 1 Starlette/httpx deprecation warning). |
| Bug reports | `docs/testing/bug-report.md` | Shorouk | `BUG-001` mitigated/verified on `localhost:5173`; `BUG-002` (`.test` email validation) fixed and regression-tested. |
| User manual | `docs/user-manual.md` | Shorouk | Written customer/admin steps; 17 live UI screenshots captured in `docs/design/wireframes/`. |
| Technical documentation | `docs/technical-documentation.md` | Ahmed Emad | Local architecture, database startup/seed behavior, auth, orders, and reservations are documented. |
| API documentation | `docs/api.md` | Ahmed Emad | Contract checked and verified against running FastAPI `/docs` and live React client. |
| Project documentation PDF | `docs/project-documentation.pdf` (copy in `docs/presentation/`) | all | Updated PDF covering project idea, problem, objectives, 18-route features, UI screenshots, API integration, and verified test outcomes. |
| Presentation (PPT/PDF) + defense guide | `docs/presentation/presentation.pptx`, `docs/presentation/presentation.pdf`, `docs/presentation/defense-guide.md` | all | Complete 14-slide VELORA-themed deck with real UI screenshots, speaker notes, challenges, QA outcomes, live demo plan, and Arabic defense Q&A guide. |
| Infographic (one slide) | `docs/presentation/infographic.png`, `docs/presentation/infographic.pptx` | all | Executive 16:9 DEPI Infogram (`2560 × 1440`) matching the official DEPI specification with verified project outcomes. |
