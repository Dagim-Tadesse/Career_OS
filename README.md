# Career OS – Personal Career System (SCM Mini Project)

**CI ID:** `COS-DOC-003` | **Version:** `0.1` | **Status:** Draft

Career OS is a lightweight prototype built for the **Software Configuration Management (SCM)** course mini project. It lets a job seeker log in with a demo account, view the Career OS modules on a dashboard, paste a job description to generate a keyword-matched tailored resume from a stored profile, and save the application to a JSON database.

> **Note:** The primary focus of this repository is demonstrating **SCM processes** (CI identification, naming/versioning conventions, Git branching & PR reviews, Change Requests, Baselines `BL1`/`BL2`, Releases `v1.0`/`v1.1`, and PCA/FCA audits), rather than production software complexity.

## Team Members & Roles

| Name | Role |
| --- | --- |
| Biniyam Cheru | Fullstack Developer |
| Bitsuan Abate | Fullstack Developer |
| Dagim Tadesse | Fullstack Developer |
| Natnael Bacha | Fullstack Developer |

## Repository Structure

```text
Career_OS/
├── docs/
│   ├── requirements/   # SRS and User Stories (COS-REQ-001, COS-REQ-002)
│   ├── design/         # UI Mockups and Architecture/Data docs (COS-DES-001..003)
│   ├── scm/            # SCMP, CI Register, CR & Change Logs, Baseline Records
│   ├── user/           # User Guide (COS-DOC-008)
│   └── reports/        # Audit Report & Final Report (COS-DOC-009, COS-DOC-010)
├── src/
│   ├── frontend/       # HTML, CSS, JS pages (login, dashboard, resume)
│   ├── core/           # Resume generation & application saving logic
│   ├── data/           # JSON database (db.json) & synthetic seed data
│   └── config/         # Application settings
├── tests/              # Test plan, scripts/checklists, and test reports
├── releases/           # Release notes (v1.0, v1.1)
├── .github/            # PR template and CR issue template
├── .gitignore
└── README.md
```

## SCM Workflow Summary

- **Branching model:** `main` (stable; tagged with `BL1`, `v1.0`, `v1.1`, `BL2`), `feature/<short-name>`, and `cr/CR-###-<short-name>`.
- **Pull requests:** Direct pushes to `main` are avoided once setup is complete; changes merge through reviewed PRs.
- **Change control:** Changes after `BL1` require a Change Request (`CR-###`) submitted via GitHub Issues and logged in `docs/scm/`.
- **Key SCM documents:**
  - [Software Configuration Management Plan (`COS-DOC-001`)](docs/scm/CareerOS_SCMP_v2.0.docx)
  - [Configuration Identification & CI Register (`COS-DOC-002`)](docs/scm/CareerOS_CID_v2.0.docx)
  - [CR Log](docs/scm/CareerOS_CR-Log_v0.1.md) & [Change Log](docs/scm/CareerOS_ChangeLog_v0.1.md)
  - [Baseline 1 Record](docs/scm/CareerOS_BL1-Record_v0.1.md)
