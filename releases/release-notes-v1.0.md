# Career OS – Release Notes v1.0

| Field | Value |
| --- | --- |
| **CI ID** | `COS-DOC-006` |
| **Title** | Release Notes v1.0 |
| **Version** | `1.0` |
| **Status** | Approved |
| **Author** | Documentation & Release Manager |
| **Date** | 2026-12-24 |

---

## Release Summary

**Release `v1.0`** is the initial working Career OS prototype built on top of Baseline `BL1`.

## Features Included

- **Login Page (`src/frontend/login.html`):** Demo user authentication backed by `src/data/db.json`, with required input fields and error feedback.
- **Module Dashboard (`src/frontend/dashboard.html`):** Displays the four Career OS modules (Resume Generator active; Career Profile, Application Tracker, and Interview Prep as placeholders).
- **Tailored Resume Generator (`src/frontend/resume.html`, `src/core/resume_generator.py`):** Matches job description keywords against the stored profile and generates a tailored resume.
- **Application Saving & JSON Database (`src/core/application_service.py`, `src/data/db.json`):** Persists saved applications in JSON (`schema_version: 1`).
- **Lightweight Local Server (`src/core/server.py`):** Serves frontend pages and JSON API endpoints using Python's standard library.

## Change Requests Included

- None (`v1.0` is the pre-CR initial working system; `CR-001` through `CR-003` are scheduled for `v1.1`).

## Known Issues / Planned Improvements

- Empty-field validation relies on browser HTML attributes rather than an explicit custom inline alert (`CR-001`).
- No one-click button to copy the generated resume text (`CR-002`).
- Saved applications do not yet include an application status field (`CR-003`).

## Key CIs in Release v1.0

- `COS-SRC-001` (`login.html`), `COS-SRC-002` (`dashboard.html`), `COS-SRC-003` (`resume_generator.py`), `COS-SRC-004` (`application_service.py`), `COS-SRC-005` (`style.css`, `app.js`)
- `COS-DBS-001` (`db.json`), `COS-DBS-002` (`seed.json`)
- `COS-CFG-003` (`config.json`), `COS-CFG-004` (`requirements.txt`)
- `COS-TST-001` (`CareerOS_TestPlan_v0.1.md`), `COS-TST-002` (`test_smoke.py`), `COS-TST-003` (`CareerOS_TestReport_v0.1.md`)
- `COS-DOC-006` (`release-notes-v1.0.md`), `COS-DOC-008` (`CareerOS_UserGuide_v0.1.md`)
