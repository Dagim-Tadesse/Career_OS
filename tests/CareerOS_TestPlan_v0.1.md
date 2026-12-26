# Career OS – Test Plan and Test Cases

| Field | Value |
| --- | --- |
| **CI ID** | `COS-TST-001` |
| **Title** | Test Plan and Test Cases |
| **Version** | `0.1` |
| **Status** | Draft |
| **Author** | QA & Configuration Manager |
| **Date** | 2026-12-24 |

---

## 1. Test Scope

This test plan verifies the initial Career OS prototype (`v1.0` candidate) against the functional requirements in `COS-REQ-001` (`CareerOS_SRS_v0.1.md`):

- Demo login authentication (`login.html`, `/api/login`, `db.json`)
- Module dashboard (`dashboard.html`)
- Core action: tailored resume generation (`resume.html`, `resume_generator.py`, `/api/generate-resume`)
- Persistent application saving (`application_service.py`, `/api/applications`, `db.json`)

## 2. Test Cases

| Test ID | Feature | Steps | Expected Result | Related CI |
| --- | --- | --- | --- | --- |
| **TC-01** | Valid Login | Submit `demo@careeros.local` / `demo123` to `/api/login`. | HTTP `200`, returns demo user profile `usr-001`, redirects to `dashboard.html`. | `COS-SRC-001`, `COS-DBS-001` |
| **TC-02** | Invalid Login | Submit wrong password to `/api/login`. | HTTP `401`, returns `Invalid email or password`. | `COS-SRC-001`, `COS-SRC-004` |
| **TC-03** | Dashboard Modules | Open `dashboard.html` while authenticated. | Shows 4 modules: Resume Generator (active link) and 3 placeholder cards. | `COS-SRC-002` |
| **TC-04** | Resume Generation | Run `generate_tailored_resume` / `POST /api/generate-resume` with JD mentioning `Python` and `Git`. | HTTP `200`, matched skills include `Python` and `Git`, formatted resume returned. | `COS-SRC-003` |
| **TC-05** | Application Persistence | `POST /api/applications` with valid payload, then `GET /api/applications?user_id=usr-001`. | HTTP `201`, saved record returned and listed from `db.json`. | `COS-SRC-004`, `COS-DBS-001` |

## 3. Automated Smoke Test

Automated unit verification is implemented in `tests/test_smoke.py` (`COS-TST-002`) and executed via:

```bash
python -m unittest discover -s tests -v
```
