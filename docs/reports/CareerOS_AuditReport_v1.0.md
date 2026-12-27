# Career OS – Configuration Audit Report (PCA & FCA)

| Field | Value |
| --- | --- |
| **CI ID** | `COS-DOC-009` |
| **Title** | Configuration Audit Report (Physical & Functional Configuration Audit) |
| **Version** | `1.0` |
| **Status** | Approved |
| **Author** | QA & Configuration Manager (Bitsuan Abate, Dagim Tadesse) |
| **Date** | 2026-12-27 |

---

## 1. Audit Scope and Purpose

This report documents the **Physical Configuration Audit (PCA)** and **Functional Configuration Audit (FCA)** conducted on the **Career OS** repository (`https://github.com/Dagim-Tadesse/Career_OS`) against Release **`v1.1`** and Baseline **`BL2`** (`e7cbb203c12c703119ba8d482c24f372cb720a26`).

- **Audit basis:** SCMP (`COS-DOC-001`, Section 9.4), CI Register (`COS-DOC-002` / `CareerOS_CI-Register_v1.1.md`), SRS (`COS-REQ-001`), User Stories (`COS-REQ-002`), Change Requests (`CR-001`–`CR-003`), and Test Report (`COS-TST-003`).
- **Scope:** All 58 tracked repository files at `BL2`, Git commit/branch/PR/tag history (`BL1`, `v1.0`, `v1.1`, `BL2`), and functional verification of the prototype and all three implemented Change Requests.

---

## 2. Audit Method

1. **Repository & History Inspection:** Executed `git ls-files`, `git log`, `git branch -a`, `git tag -l`, and `git rev-parse` on `main` (`e7cbb20`) to verify structure, branch evidence, commit conventions, and tag targets.
2. **Document & Register Cross-Check:** Compared file names, document header version blocks, `src/config/config.json`, `src/data/db.json` (`schema_version`), `CareerOS_CI-Register_v1.1.md`, `CareerOS_CR-Log_v1.0.md`, and `CareerOS_ChangeLog_v1.0.md`.
3. **Functional & Regression Testing:** Executed the automated test suite (`python -m unittest discover -s tests -v`) and live HTTP endpoint/UI checks against `src/core/server.py`.

---

## 3. Physical Configuration Audit (PCA)

### 3.1 PCA Checklist

| Check ID | Audit Criterion | Evidence Inspected | Result |
| --- | --- | --- | --- |
| **PCA-01** | Required repository structure (`/docs`, `/src`, `/tests`, `/releases`, `.github/`) | `git ls-files` (58 files across all 4 required top-level directories plus `.github/`) | **Pass** |
| **PCA-02** | Evidence of commits, branches, and merged PRs | 47 commits on `main` at `BL2`; `main` + feature branches (`feature/login-dashboard`, `feature/resume-action`) + CR branches (`cr/CR-001..003`); PRs #1–#19 merged | **Pass** |
| **PCA-03** | Documents & files match the CI Register | All files on `main` map to `COS-REQ-001`..`002`, `COS-DES-001`..`003`, `COS-SRC-001`..`005`, `COS-DBS-001`..`002`, `COS-TST-001`..`003`, `COS-CFG-001`..`004`, and `COS-DOC-001`..`011` in `CareerOS_CI-Register_v1.1.md` | **Pass** |
| **PCA-04** | Naming conventions (`CareerOS_<Type>_v<MAJOR>.<MINOR>.<ext>`, lowercase source files, `cr/CR-###-*` branches) | Source files (`login.html`, `resume_generator.py`, `db.json`), docs (`CareerOS_*_v*.*`), and CR branches follow conventions; 3 group PDFs noted below | **Pass (with minor observation)** |
| **PCA-05** | Version consistency across filenames, headers, CI register, change log, and `config.json` | `CareerOS_UserGuide_v0.2.md`, `CareerOS_DataSchema_v0.2.md`, `CareerOS_CR-Log_v1.0.md`, `CareerOS_ChangeLog_v1.0.md`, `config.json` (`1.1`), `db.json` (`schema_version: 2`) all aligned | **Pass** |
| **PCA-06** | Annotated baseline & release tags and baseline records | `BL1` (`f09f565`), `v1.0` (`1b3f03a`), `v1.1` (`e7cbb20`), and `BL2` (`e7cbb20`) exist as annotated tags; `CareerOS_BL1-Record_v0.1.md` and `CareerOS_BL2-Record_v1.0.md` complete | **Pass** |
| **PCA-07** | SCMP (`COS-DOC-001`) itself controlled | Stored in `docs/scm/CareerOS_SCMP_v2.0.docx` (`Career_OS___SCMP_group9.pdf` PDF export), tracked in CI register | **Pass** |

### 3.2 PCA Findings and Corrective Actions

| Finding ID | Observation | Severity | Corrective Action Taken / Status |
| --- | --- | --- | --- |
| **PCA-F01** | `CareerOS_UserGuide_v0.1.md` and `CareerOS_DataSchema_v0.1.md` had internal headers bumped to `0.2` during `CR-002`/`CR-003` while filenames still showed `v0.1`. | Minor | **Resolved before `BL2`:** Renamed files to `CareerOS_UserGuide_v0.2.md` and `CareerOS_DataSchema_v0.2.md` in PR #19 (`e7cbb20`) to restore 100% filename/header parity. |
| **PCA-F02** | Three group PDF submissions (`Career_OS_CI&NC_group9.pdf`, `Career_OS___SCMP_group9.pdf`, `Career OS SCM Tool Identification and Demonstration Report.pdf`) were uploaded to `docs/scm/` without updating the initial `29`-item table in `CareerOS_CID_v2.0.docx`. | Minor | **Resolved before `BL2`:** Registered all three artifacts in `docs/scm/CareerOS_CI-Register_v1.1.md` (`COS-DOC-001`, `COS-DOC-002`, and `COS-DOC-011`) so zero untracked items exist. |
| **PCA-F03** | Earlier PR #4 commits contained tool `Co-Authored-By` trailers and a prior pull merge reintroduced them. | Minor | **Resolved before `BL2`:** Stripped trailers across all kept branches (`main`, `feature/resume-action`, `cr/CR-001..003`), pruned stale branches, and verified GitHub Contributors API reports only the 4 team members. |

---

## 4. Functional Configuration Audit (FCA)

### 4.1 Basic System Requirements Verification (SRS `COS-REQ-001`)

| Req ID | Requirement | Verification Method | Result |
| --- | --- | --- | --- |
| **FR-1 / FR-2** | Demo login page & authentication against JSON database | `POST /api/login` (`200` valid, `401` invalid) + `test_cr001_login.py` (2/2 passed) | **Pass** |
| **FR-3** | Main dashboard listing Career OS modules | `GET /dashboard.html` (`200 OK`, Resume Generator active + 3 placeholders) | **Pass** |
| **FR-4** | Core action: paste JD & generate keyword-matched tailored resume | `test_smoke.py` (`test_generate_tailored_resume`) + `POST /api/generate-resume` (`200 OK`) | **Pass** |
| **FR-5** | Save application and persist to JSON file (`src/data/db.json`) | `test_cr003_status.py` + `GET /api/applications` (`200 OK`) | **Pass** |

### 4.2 Change Request (CR) Verification

| CR ID | Requirement / Change | PR & Commit | Verification Evidence | Status |
| --- | --- | --- | --- | --- |
| **`CR-001`** | Reject empty fields & display inline error on login page | PR #14 (`b343bac`) | `test_cr001_login.py` (`2/2` passed); `login.html` includes `novalidate` and `"Please enter both email and password."` | **Verified & Closed** |
| **`CR-002`** | Add "Copy Resume as Text" button and update User Guide | PR #18 (`109b95b`) | `test_cr002_copy.py` (`2/2` passed); `GET /resume.html` renders `#copy-btn`; `app.js` includes `copyTextToClipboard` | **Verified & Closed** |
| **`CR-003`** | Add `status` (`Applied`, `Interview`, `Rejected`) to saved applications | PR #16 (`3d90fa7`) | `test_cr003_status.py` (`2/2` passed); `db.json` at `schema_version: 2`; `GET /api/applications` returns `"status": "Applied"` | **Verified & Closed** |

### 4.3 Test Summary

- **Automated unit tests:** `python -m unittest discover -s tests -v` → **7 ran, 7 passed** (`0` failures, `0` skips, `0.010s`).
- **Live HTTP verification:** **5/5 checks passed** against `src/core/server.py`.

---

## 5. SCM Metrics Summary (vs. SCMP Section 9.3 Targets)

| Metric | Target | Observed Value | Status |
| --- | --- | --- | --- |
| CRs submitted, decided, and closed | 3 submitted, all decided, all closed | 3 submitted (`CR-001`–`CR-003`), 3 CCB approved, 3 closed | **Met** |
| Commits and branches | At least 5 commits on at least 3 branches | 47 commits on `main` at `BL2`; `main` + 2 feature branches + 3 CR branches | **Met** |
| CI register entries matching repository | 100% | 100% (verified in `CareerOS_CI-Register_v1.1.md`) | **Met** |
| Files with consistent version numbers | 100% | 100% after `PCA-F01` filename alignment | **Met** |
| Open audit findings at Release `v1.1` | 0 | 0 open findings (`PCA-F01`–`F03` resolved) | **Met** |

---

## 6. Conclusion and Audit Sign-Off

Both the **Physical Configuration Audit (PCA)** and **Functional Configuration Audit (FCA)** for **Career OS `v1.1` / `BL2`** are **PASSED** with **0 open findings**. All deliverables (`Deliverable 1` through `Deliverable 7`) satisfy the Software Configuration Management Mini Project requirements and SCMP (`COS-DOC-001`).

- **Audited by:** Bitsuan Abate (QA & Auditor) & Dagim Tadesse (Configuration Manager)
- **Approved by:** Natnael Bacha (Project Manager)
- **Date:** 2026-12-27
