# Career OS – Configuration Item Register (`v1.1` / `BL2`)

| Field | Value |
| --- | --- |
| **CI ID** | `COS-DOC-002` |
| **Title** | Configuration Item Register (Updated for `v1.1` / `BL2`) |
| **Version** | `1.1` |
| **Status** | Approved |
| **Author** | Configuration Manager (Dagim Tadesse) |
| **Date** | 2026-12-27 |

---

## 1. Active CI Register

This register updates the baseline inventory from `CareerOS_CID_v2.0.docx` to reflect all files present in `Career_OS` at Release `v1.1` / Baseline `BL2` (and final audit/report items added after `BL2`).

| ID | CI Name | Category | Path | Owner | Version | Introduced In | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `COS-REQ-001` | Software Requirements Specification (SRS) | Requirements | `docs/requirements/CareerOS_SRS_v0.1.md` | Project Manager (Nati) | `0.1` | `BL1` | Baselined |
| `COS-REQ-002` | User stories and use cases | Requirements | `docs/requirements/CareerOS_UserStories_v0.1.md` | Project Manager (Nati) | `0.1` | `BL1` | Baselined |
| `COS-DES-001` | UI mockups (login, dashboard, resume page) | Design | `docs/design/CareerOS_UIMockups_v0.1.md` | Developer 1 (Bini) | `0.1` | `BL1` | Baselined |
| `COS-DES-002` | Architecture and page-flow diagram | Design | `docs/design/CareerOS_Architecture_v0.1.md` | Developer 2 (Nati) | `0.1` | `v1.0` | Baselined |
| `COS-DES-003` | JSON data structure description | Design | `docs/design/CareerOS_DataSchema_v0.2.md` | Developer 2 (Nati) | `0.2` | `v1.0` | Baselined |
| `COS-SRC-001` | Login page | Source code | `src/frontend/login.html` | Developer 1 (Bini) / Bitsuan | `1.1` | `v1.0` | Baselined |
| `COS-SRC-002` | Dashboard (module list page) | Source code | `src/frontend/dashboard.html` | Developer 1 (Bini) | `1.0` | `v1.0` | Baselined |
| `COS-SRC-003` | Core action: tailored resume generation & UI | Source code | `src/core/resume_generator.py`, `src/frontend/resume.html` | Developer 2 / Bini | `1.1` | `v1.0` | Baselined |
| `COS-SRC-004` | Application saving, status tracking & server | Source code | `src/core/application_service.py`, `src/core/server.py` | Developer 2 (Nati) | `1.1` | `v1.0` | Baselined |
| `COS-SRC-005` | Shared stylesheet and scripts | Source code | `src/frontend/style.css`, `src/frontend/app.js` | Developer 1 (Bini) | `1.1` | `v1.0` | Baselined |
| `COS-DBS-001` | JSON database file (users, profile, applications) | Database | `src/data/db.json` | Developer 2 (Nati) | `schema 2` | `v1.0` | Baselined |
| `COS-DBS-002` | Sample seed data (synthetic) | Database | `src/data/seed.json` | Developer 2 (Nati) | `schema 2` | `v1.0` | Baselined |
| `COS-TST-001` | Test plan and test cases | Tests | `tests/CareerOS_TestPlan_v0.1.md` | QA (Bitsu) | `0.1` | `v1.0` | Baselined |
| `COS-TST-002` | Test scripts (`test_smoke.py`, `test_cr001..003`) | Tests | `tests/test_*.py` | QA / Team | `1.1` | `v1.0` | Baselined |
| `COS-TST-003` | Test reports (`v0.1`, `v1.1`) | Tests | `tests/reports/CareerOS_TestReport_v0.1.md`, `CareerOS_TestReport_v1.1.md` | QA (Bitsu) / CM | `1.1` | `v1.0` | Baselined |
| `COS-CFG-001` | `.gitignore` | Configuration | `.gitignore` | CM (Dagim) | `1.0` | `BL1` | Baselined |
| `COS-CFG-002` | PR template and CR issue template | Configuration | `.github/` | CM (Dagim) | `1.0` | `BL1` | Baselined |
| `COS-CFG-003` | Application settings file | Configuration | `src/config/config.json` | CM / Dev 2 | `1.1` | `v1.0` | Baselined |
| `COS-CFG-004` | Dependency list | Configuration | `src/requirements.txt` | Developer 2 | `1.0` | `v1.0` | Baselined |
| `COS-DOC-001` | SCM Plan (SCMP) | Documentation | `docs/scm/CareerOS_SCMP_v2.0.docx`, `Career_OS___SCMP_group9.pdf` | CM (Dagim) | `2.0` | `BL1` | Baselined |
| `COS-DOC-002` | Configuration Identification & CI Register | Documentation | `docs/scm/CareerOS_CID_v2.0.docx`, `Career_OS_CI&NC_group9.pdf`, `CareerOS_CI-Register_v1.1.md` | CM (Dagim) | `1.1` / `2.0` | `BL1` | Baselined |
| `COS-DOC-003` | README | Documentation | `README.md` | CM (Dagim) | `1.0` | `BL1` | Baselined |
| `COS-DOC-004` | CR form, CR records, CR log and change log | Documentation | `docs/scm/CareerOS_CR-*.md`, `CareerOS_ChangeLog_v1.0.md` | CM (Dagim) | `1.0` | `BL1` | Baselined |
| `COS-DOC-005` | Baseline records (`BL1`, `BL2`) | Documentation | `docs/scm/CareerOS_BL1-Record_v0.1.md`, `CareerOS_BL2-Record_v1.0.md` | CM (Dagim) | `1.0` | `BL1` | Baselined |
| `COS-DOC-006` | Release notes `v1.0` | Documentation | `releases/release-notes-v1.0.md` | Doc & Release Manager | `1.0` | `v1.0` | Baselined |
| `COS-DOC-007` | Release notes `v1.1` | Documentation | `releases/release-notes-v1.1.md` | Doc & Release Manager | `1.1` | `v1.1` | Approved |
| `COS-DOC-008` | User guide | Documentation | `docs/user/CareerOS_UserGuide_v0.2.md` | Doc & Release Manager | `0.2` | `v1.0` | Baselined |
| `COS-DOC-009` | Configuration audit report (PCA and FCA) | Documentation | `docs/reports/CareerOS_AuditReport_v1.0.md` | QA (Bitsu) / CM | `1.0` | `Final` | Approved |
| `COS-DOC-010` | Final project report | Documentation | `docs/reports/CareerOS_FinalReport_v1.0.md` | Project Manager (Nati) / CM | `1.0` | `Final` | Approved |
| `COS-DOC-011` | SCM Tool Identification and Demonstration Report | Documentation | `docs/scm/Career OS SCM Tool Identification and Demonstration Report.pdf` | Team (Group 9) | `1.0` | `v1.0` | Baselined |
