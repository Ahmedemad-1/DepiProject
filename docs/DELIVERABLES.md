# Deliverables map (DEPI -> file -> owner -> due)

Every deliverable DEPI asks for has a file in this repo. Open the file, read the comment at the top,
and fill it in. Owners are suggestions. Status: todo / starter (has a draft inside) / done.

All documents must be uploaded to GitHub.

Status below reflects files in this repository as of **7 Dec 2026**. It does not confirm
external uploads or instructor acceptance. The listed deadlines have passed; confirm any
late-submission requirements with the instructor.

## 16 Oct 2026 (passed - ask the instructor about late submission)
| Item | File | Owner | Status |
|---|---|---|---|
| Project proposal | `docs/planning/proposal.md` | Heba Talaat | starter |
| Project plan (Gantt, milestones) | `docs/planning/project-plan.md` | Heba Talaat | starter |
| Task assignment and roles | `docs/planning/roles.md` | Ahmed Emad | starter |
| Risk assessment | `docs/planning/risk-assessment.md` | Heba Talaat | starter |
| KPIs | `docs/planning/kpis.md` | Heba Talaat | starter |
| Literature review (feedback, improvements, grading) | `docs/planning/literature-review.md` | Ahmed Emad | todo |
| Stakeholder analysis | `docs/requirements/stakeholders.md` | Heba Talaat | starter |
| User stories and use cases | `docs/requirements/user-stories.md` | Shorouk | starter |
| Functional requirements | `docs/requirements/functional-requirements.md` | Heba Talaat | starter |
| Non-functional requirements | `docs/requirements/non-functional-requirements.md` | Heba Talaat | starter |

## 6 Nov 2026 - System analysis and design
See the full table in `docs/design/README.md` (minimum: wireframes, ERD, use case, sequence diagram).

## 30 Nov 2026 - Implementation
| Item | File / folder | Owner | Current status |
|---|---|---|---|
| Frontend source code | `client/` (every page and component: see `docs/pages.md`) | Ahmed Taher, Shorouk, Heba Talaat | Pages implemented. T1–T5, T9–T11, and T13 passed in browser checks; T6–T8 remain open. T10 passed at a 470 CSS px viewport. Local real-mode frontend integration returned HTTP 200 for FastAPI `/menu` and `/categories`; authenticated write paths remain unverified. The intermittent loading issue is recorded as BUG-001. |
| Backend + database | `server/` | Ahmed Emad | Implemented; API requires a non-placeholder signing key. Automated API suite passed 45 tests with one Starlette/httpx deprecation warning in `server/.venv`; schema/model table/column, foreign-key, check-constraint, and index parity is tested. |
| Dish photos (replace the placeholders), logo, brand and design system | `client/public/images/`, `client/public/logo.svg`, `client/src/config/brand.js`, `client/src/styles/` | Ahmed Taher | Incomplete: `docs/dish-photos-checklist.md` lists 69 missing dish images; confirm final brand/contact details. |
| README (install, requirements, configuration, run, API docs link, deployed link) | `README.md` | Ahmed Emad | Updated with declared client dependencies and API mode instructions; no deployment URL exists yet. |
| Git workflow | `CONTRIBUTING.md`, pull requests, commit history | everyone | Confirm team branches, reviews, commits, and external GitHub uploads. |
| Deployment | `docs/deployment.md` | Ahmed Emad | Readiness runbook is written; deployment remains incomplete because hosts, production settings, and live URLs are not selected or recorded. |

## 4 Dec 2026 - Final
| Item | File | Owner | Current status |
|---|---|---|---|
| Test cases and test plan | `docs/testing/test-plan.md` | Shorouk | 13 cases are listed; T1–T5, T9–T11, and T13 passed, and API case T12 passed. Remaining browser cases and environment blockers are recorded. |
| Automated tests (optional) | `server/tests/test_api.py` | Ahmed Emad | 45 tests passed with one Starlette/httpx deprecation warning in `server/.venv`; run command and result are recorded in the test plan. |
| Bug reports | `docs/testing/bug-report.md` | Shorouk | No verified application bug is recorded; blocked tests are documented in the test plan. |
| User manual | `docs/user-manual.md` | Shorouk | Written customer/admin steps; deployed-site screenshots and end-to-end verification remain pending. |
| Technical documentation | `docs/technical-documentation.md` | Ahmed Emad | Local architecture, database startup/seed behavior, auth, orders, and reservations are documented; add host, production configuration, and persistence details after deployment. |
| API documentation | `docs/api.md` | Ahmed Emad | Contract has been checked against the routes and schemas; verify it against a running backend and frontend integration. |
| Project documentation PDF | `docs/project-documentation.pdf` | all | Created from the repository's project description, objectives, features, and current status. |
| Presentation (PPT/PDF) + optional demo video | `docs/presentation/presentation.pptx` | all | Draft deck created with project idea, features, stack, API, business rules, implementation status, and team roles. Confirm speaker order and final testing outcomes with the team. |
| Infographic (one slide) | `docs/presentation/infographic.png`, `docs/presentation/infographic.pptx` | all | Created as one 16:9 slide at 2560 x 1440; DEPI track name supplied as React Frontend Track. |
