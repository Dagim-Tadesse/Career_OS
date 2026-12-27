# Career OS – Final Project Report

| Field | Value |
| --- | --- |
| **CI ID** | `COS-DOC-010` |
| **Title** | Career OS SCM Mini Project Final Report |
| **Version** | `1.0` |
| **Status** | Approved |
| **Author** | Project Manager & Configuration Manager (Natnael Bacha, Dagim Tadesse) |
| **Date** | 2026-12-27 |

---

## 1. Project Overview

**Career OS** is a Software Configuration Management (SCM) mini project demonstrating end-to-end configuration management practices on a lightweight prototype (`login.html`, `dashboard.html`, `resume.html`, Python standard-library server, and JSON database `src/data/db.json`).

- **Repository:** `https://github.com/Dagim-Tadesse/Career_OS`
- **Team Members:** Dagim Tadesse (CM), Bitsuan Abate (QA & Auditor), Binyam Cheru Debebe (Developer), Natnael Bacha (PM / CCB & Developer)

---

## 2. Deliverables Summary

| Deliverable | Output / Evidence | Status |
| --- | --- | --- |
| **1. SCM Plan (SCMP)** | `docs/scm/CareerOS_SCMP_v2.0.docx` (`Career_OS___SCMP_group9.pdf`) | Complete |
| **2. CI Identification** | `docs/scm/CareerOS_CID_v2.0.docx` (`Career_OS_CI&NC_group9.pdf`) + `CareerOS_CI-Register_v1.1.md` | Complete |
| **3. GitHub Repository Setup** | `/docs`, `/src`, `/tests`, `/releases`, `.github/`; 47+ commits, `main` + feature & CR branches, reviewed PRs | Complete |
| **4. Change Control** | CR Form template, completed CR Forms (`CR-001`–`CR-003`), `CareerOS_CR-Log_v1.0.md`, `CareerOS_ChangeLog_v1.0.md` | Complete |
| **5. Baselines (`BL1`, `BL2`)** | Annotated tags `BL1` (`f09f565`) and `BL2` (`e7cbb20`) with one-page Baseline Records | Complete |
| **6. Release Management (`v1.0`, `v1.1`)** | Annotated tags `v1.0` (`1b3f03a`) and `v1.1` (`e7cbb20`) with `release-notes-v1.0.md` and `release-notes-v1.1.md` under GitHub Releases | Complete |
| **7. Configuration Audit** | PCA & FCA Report in `docs/reports/CareerOS_AuditReport_v1.0.md` (`0` open findings) | Complete |

---

## 3. Team Collaboration & Metrics

- **Contributors (`main`):** Dagim Tadesse, Binyam Cheru Debebe, Bitsuan Abate, Natnael Bacha.
- **Change Requests:** 3 submitted (`CR-001` login validation, `CR-002` copy resume button, `CR-003` application status tracking), all CCB-approved, implemented on `cr/` branches, tested (`7/7` unit tests, `5/5` HTTP checks), merged via peer-reviewed PRs (#14, #16, #18), and closed.
- **Baselines & Releases:** `BL1` established before feature work; `v1.0` released prior to CRs; `v1.1` and `BL2` established after all CRs and documentation updates.

---

## 4. Lessons Learned

1. **Non-overlapping task boundaries prevent merge conflicts:** Assigning separate files/sections across `feature/` and `cr/` branches allowed all 3 CRs to merge cleanly with zero conflicts.
2. **History hygiene requires team sync:** When history is rewritten or rebased on `main`, collaborators must reset (`git fetch origin && git reset --hard origin/main`) rather than merging an older local `main`.
3. **Continuous PCA alignment saves rework:** Renaming `v0.2` docs and registering uploaded group PDFs in `CareerOS_CI-Register_v1.1.md` kept the physical repository 100% synchronized with the CI register.
