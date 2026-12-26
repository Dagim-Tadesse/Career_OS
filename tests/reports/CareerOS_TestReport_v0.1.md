# Career OS – Test Execution Report (`v1.0` Candidate)

| Field | Value |
| --- | --- |
| **CI ID** | `COS-TST-003` |
| **Title** | Test Report (`v1.0` Candidate) |
| **Version** | `0.1` |
| **Status** | Approved |
| **Author** | QA & Configuration Manager |
| **Date** | 2026-12-24 |

---

## 1. Execution Summary

- **Automated unit test (`tests/test_smoke.py`):** `1` ran, `1` passed (`OK`).
- **Functional & HTTP endpoint verification (`TC-01` to `TC-05`):** `5` executed, `5` passed.

## 2. Test Results

| Test ID | Description | Observed Result | Status |
| --- | --- | --- | --- |
| **TC-01** | `POST /api/login` with valid demo credentials | Returned HTTP `200` and user `usr-001` | Pass |
| **TC-02** | `POST /api/login` with invalid password | Returned HTTP `401` (`Invalid email or password`) | Pass |
| **TC-03** | `GET /dashboard.html` | Returned HTTP `200` containing `Resume Generator` module | Pass |
| **TC-04** | `POST /api/generate-resume` (`Python and Git`) | Returned HTTP `200` with matched skills | Pass |
| **TC-05** | `save_application` & `list_applications` (isolated temp JSON copy) | Saved record `app-002` and read it back cleanly | Pass |
| **Unit** | `python -m unittest discover -s tests -v` | `test_generate_tailored_resume` passed (`Ran 1 test ... OK`) | Pass |

## 3. Conclusion

All `v1.0` test cases pass. The codebase is verified and ready to merge to `main` and tag as `v1.0`.
