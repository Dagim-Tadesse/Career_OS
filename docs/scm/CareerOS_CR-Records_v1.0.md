# Career OS – Completed Change Request Forms (`CR-001` to `CR-003`)

| Field | Value |
| --- | --- |
| **CI ID** | `COS-DOC-004` |
| **Title** | Completed Change Request Records |
| **Version** | `1.0` |
| **Status** | Approved |
| **Author** | Configuration Manager (Dagim Tadesse) |
| **Date** | 2026-12-27 |

---

## CR-001

| Field | Entry |
| --- | --- |
| **CR ID** | `CR-001` |
| **Title** | Show clear error message and reject empty fields on login page |
| **Submitted by / Date** | Bitsuan Abate (`bit-suan`) / 2026-12-24 |
| **Type** | Improvement |
| **Description** | Reject empty email or password submissions on `login.html` with an explicit inline error banner (`"Please enter both email and password."`) using `novalidate` and add automated verification in `tests/test_cr001_login.py`. |
| **Reason** | Improves user feedback and removes reliance on browser-native validation tooltips. |
| **CIs affected** | `COS-SRC-001` (`src/frontend/login.html`), `COS-TST-002` (`tests/test_cr001_login.py`) |
| **Priority** | Medium |
| **Impact (effort, other CIs, risk)** | Low effort (~15 lines); no backend schema impact; low risk. |
| **CCB decision and date** | Approved (`@Dagim-Tadesse`) / 2026-12-24 |
| **Assigned to / Branch** | Bitsuan Abate / `cr/CR-001-login-errors` |
| **Pull request** | PR #14 (`b343bac`), commit `be5360c` |
| **Verification result** | Passed (`test_cr001_login.py`: 2/2 tests passed; HTTP `GET /login.html` 200 OK) |
| **Closed date** | 2026-12-24 |

---

## CR-002

| Field | Entry |
| --- | --- |
| **CR ID** | `CR-002` |
| **Title** | Add copy-resume-as-text button to resume page |
| **Submitted by / Date** | Binyam Cheru Debebe / 2026-12-27 |
| **Type** | New feature |
| **Description** | Add a "Copy Resume as Text" button (`#copy-btn`) next to "Save Application" on `resume.html`, add `copyTextToClipboard()` in `app.js`, update the User Guide, and add `tests/test_cr002_copy.py`. |
| **Reason** | Allows job seekers to copy the generated tailored resume in one click. |
| **CIs affected** | `COS-SRC-003` (`src/frontend/resume.html`), `COS-SRC-005` (`src/frontend/app.js`), `COS-DOC-008` (`docs/user/CareerOS_UserGuide_v0.2.md`), `COS-TST-002` (`tests/test_cr002_copy.py`) |
| **Priority** | Medium |
| **Impact (effort, other CIs, risk)** | Low effort (~25 lines); frontend-only plus User Guide update; low risk. |
| **CCB decision and date** | Approved (`@Dagim-Tadesse`) / 2026-12-27 |
| **Assigned to / Branch** | Binyam Cheru Debebe / `cr/CR-002-copy-resume` |
| **Pull request** | PR #18 (`5cb35a5`), commit `473b5a5` |
| **Verification result** | Passed (`test_cr002_copy.py`: 2/2 tests passed; `#copy-btn` verified in `GET /resume.html`) |
| **Closed date** | 2026-12-27 |

---

## CR-003

| Field | Entry |
| --- | --- |
| **CR ID** | `CR-003` |
| **Title** | Add status field (`Applied`, `Interview`, `Rejected`) to saved applications |
| **Submitted by / Date** | Natnael Bacha (`Natnael-Bacha`) / 2026-12-26 |
| **Type** | Change |
| **Description** | Add a `status` field (`Applied`, `Interview`, `Rejected`) to saved applications in `db.json` and `seed.json` (`schema_version: 2`), default new saved applications to `Applied` in `application_service.py`, expose `/api/applications/status` in `server.py`, display/update status in `resume.html`, update `CareerOS_DataSchema_v0.2.md`, and add `tests/test_cr003_status.py`. |
| **Reason** | Enables users to track application progress across saved resumes. |
| **CIs affected** | `COS-SRC-004` (`src/core/application_service.py`, `src/core/server.py`), `COS-SRC-003` (`src/frontend/resume.html`), `COS-DBS-001` (`src/data/db.json`), `COS-DBS-002` (`src/data/seed.json`), `COS-DES-003` (`docs/design/CareerOS_DataSchema_v0.2.md`), `COS-TST-002` (`tests/test_cr003_status.py`) |
| **Priority** | Medium |
| **Impact (effort, other CIs, risk)** | Moderate effort; JSON `schema_version` bumped from `1` to `2`; low risk with backward default. |
| **CCB decision and date** | Approved (`@Dagim-Tadesse`) / 2026-12-26 |
| **Assigned to / Branch** | Natnael Bacha / `cr/CR-003-application-status` |
| **Pull request** | PR #16 (`a2fbbe0`), commit `3879d0d` |
| **Verification result** | Passed (`test_cr003_status.py`: 2/2 tests passed; `GET /api/applications` returned `"status": "Applied"`) |
| **Closed date** | 2026-12-26 |
