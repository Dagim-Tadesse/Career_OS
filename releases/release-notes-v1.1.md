# Career OS – Release Notes v1.1

| Field | Value |
| --- | --- |
| **CI ID** | `COS-DOC-007` |
| **Title** | Release Notes v1.1 |
| **Version** | `1.1` |
| **Status** | Approved |
| **Author** | Configuration Manager & Release Team |
| **Date** | 2026-12-27 |

---

## Release Summary

**Release `v1.1`** updates Career OS from `v1.0` by implementing all three approved Change Requests (`CR-001`, `CR-002`, and `CR-003`), verified by automated unit tests (`7/7` passed) and HTTP endpoint checks (`5/5` passed).

## Change Requests Included

- **`CR-001` (Bitsuan Abate, PR #14):** Added `novalidate` and an explicit inline error message (`"Please enter both email and password."`) when empty fields are submitted on `src/frontend/login.html`, plus `tests/test_cr001_login.py`.
- **`CR-002` (Binyam Cheru Debebe, PR #18):** Added a **Copy Resume as Text** button (`#copy-btn`) on `src/frontend/resume.html`, added `copyTextToClipboard()` in `src/frontend/app.js`, updated `docs/user/CareerOS_UserGuide_v0.2.md`, and added `tests/test_cr002_copy.py`.
- **`CR-003` (Natnael Bacha, PR #16):** Added `status` (`Applied`, `Interview`, `Rejected`) to saved applications in `src/data/db.json` and `src/data/seed.json` (`schema_version: 2`), updated `src/core/application_service.py` and `src/core/server.py` (`/api/applications/status`), added inline status badges and selector on `src/frontend/resume.html`, updated `docs/design/CareerOS_DataSchema_v0.2.md`, and added `tests/test_cr003_status.py`.

## Known Issues / Rollback Plan

- Only the **Resume Generator** module is active; **Career Profile**, **Application Tracker**, and **Interview Prep** remain placeholders per project scope.
- **Rollback:** If an issue arises in `v1.1`, revert to Release `v1.0` (`tag: v1.0`), which remains published under GitHub Releases.

## Updated CIs in Release v1.1

- `COS-SRC-001` (`login.html` v1.1), `COS-SRC-003` (`resume.html` v1.1), `COS-SRC-004` (`application_service.py`, `server.py` v1.1), `COS-SRC-005` (`app.js` v1.1)
- `COS-DBS-001` (`db.json` schema 2), `COS-DBS-002` (`seed.json` schema 2), `COS-DES-003` (`CareerOS_DataSchema_v0.2.md`)
- `COS-CFG-003` (`config.json` v1.1), `COS-TST-002` (`test_cr001..003.py` v1.1), `COS-TST-003` (`CareerOS_TestReport_v1.1.md`)
- `COS-DOC-002` (`CareerOS_CI-Register_v1.1.md`), `COS-DOC-004` (`CR-Records`, `CR-Log`, `ChangeLog` v1.0), `COS-DOC-005` (`CareerOS_BL2-Record_v1.0.md`), `COS-DOC-007` (`release-notes-v1.1.md`), `COS-DOC-008` (`CareerOS_UserGuide_v0.2.md`)
