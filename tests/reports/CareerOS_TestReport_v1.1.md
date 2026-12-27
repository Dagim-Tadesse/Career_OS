# Career OS – Test Execution Report (`v1.1` Candidate)

| Field | Value |
| --- | --- |
| **CI ID** | `COS-TST-003` |
| **Title** | Test Report (`v1.1` Post-CR Verification) |
| **Version** | `1.1` |
| **Status** | Approved |
| **Author** | Configuration Manager & QA |
| **Date** | 2026-12-27 |

---

## 1. Execution Summary

- **Automated unit test suite (`python -m unittest discover -s tests -v`):** `7` ran, `7` passed (`OK` in `0.012s`).
- **Live HTTP endpoint & UI checks (`src/core/server.py`):** `5` executed, `5` passed.

## 2. Test Results

| Suite / Case | Scope Verified | Observed Result | Status |
| --- | --- | --- | --- |
| `test_smoke.SmokeTest` | Core resume keyword matching (`Python`) | `test_generate_tailored_resume` passed | Pass |
| `test_cr001_login.LoginValidationTest` (`CR-001`) | Empty credentials rejected + `novalidate` & inline error message in `login.html` | 2/2 passed | Pass |
| `test_cr002_copy.CopyResumeFeatureTest` (`CR-002`) | `#copy-btn` in `resume.html` + `copyTextToClipboard` in `app.js` | 2/2 passed | Pass |
| `test_cr003_status.ApplicationStatusTest` (`CR-003`) | `schema_version == 2`, default `"Applied"`, status update `"Interview"`, invalid status rejection | 2/2 passed | Pass |
| HTTP checks (`/login.html`, `/dashboard.html`, `/resume.html`, `/api/login`, `/api/applications`) | All frontend pages `200 OK`, `#copy-btn` & `updateStatus` rendered, API login `200 OK`, `"status": "Applied"` returned | 5/5 passed | Pass |

## 3. Conclusion

All `v1.0` core features and all three Change Requests (`CR-001`, `CR-002`, `CR-003`) pass verification. The repository is ready for Release `v1.1` and Baseline `BL2`.
