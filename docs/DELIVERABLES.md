# Deliverables map (DEPI -> file -> owner -> due)

Every deliverable DEPI asks for has a file in this repo. Open the file, read the comment at the top,
and fill it in. Owners are suggestions. Status: todo / starter (has a draft inside) / done.

All documents must be uploaded to GitHub.

Status below reflects files in this repository as of **5 Dec 2026**. It does not confirm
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
| Frontend source code | `client/` (every page and component: see `docs/pages.md`) | Ahmed Taher, Shorouk, Heba Talaat | Partial: Cart, Reservation, Orders, and Profile are placeholders; implemented pages still need browser verification. |
| Backend + database | `server/` | Ahmed Emad | Implemented, but automated API tests could not run in the audit environment because FastAPI is not installed. See `server/README.md`. |
| Dish photos (replace the placeholders), logo, brand and design system | `client/public/images/`, `client/public/logo.svg`, `client/src/config/brand.js`, `client/src/styles/` | Ahmed Taher | Incomplete: `docs/dish-photos-checklist.md` lists 69 missing dish images; confirm final brand/contact details. |
| README (install, requirements, configuration, run, API docs link, deployed link) | `README.md` | Ahmed Emad | Partial: local setup is documented; live demo link is missing. |
| Git workflow | `CONTRIBUTING.md`, pull requests, commit history | everyone | Confirm team branches, reviews, commits, and external GitHub uploads. |
| Deployment | `docs/deployment.md` | Ahmed Emad | Incomplete: hosts, production settings, and live URLs are not recorded. |

## 4 Dec 2026 - Final
| Item | File | Owner | Current status |
|---|---|---|---|
| Test cases and test plan | `docs/testing/test-plan.md` | Shorouk | Cases are listed; browser acceptance cases remain unrun and are recorded as such. |
| Automated tests (optional) | `server/tests/test_api.py` | Ahmed Emad | 13 tests are present; collection is blocked in this environment by missing FastAPI. |
| Bug reports | `docs/testing/bug-report.md` | Shorouk | No app test results have been recorded; replace the starter row only if a verified issue is found. |
| User manual | `docs/user-manual.md` | Shorouk | Incomplete; requires verified user flows and screenshots from the deployed site. |
| Technical documentation | `docs/technical-documentation.md` | Ahmed Emad | Draft exists; add final host, production configuration, and persistence details after deployment. |
| API documentation | `docs/api.md` | Ahmed Emad | Contract is documented; verify it against the running backend and frontend integration. |
| Presentation (PPT/PDF) + optional demo video | `docs/presentation/README.md` | all | Incomplete: no presentation file or final testing/outcomes recorded. |
| Infographic (one slide) | `docs/presentation/infographic.md` | all | Incomplete: track name requires instructor input and the infographic asset is absent. |
