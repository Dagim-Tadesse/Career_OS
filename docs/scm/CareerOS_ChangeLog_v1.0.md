# Career OS – Change Log

| Field | Value |
| --- | --- |
| **CI ID** | `COS-DOC-004` |
| **Title** | Configuration Change Log |
| **Version** | `1.0` |
| **Status** | Approved |
| **Author** | Configuration Manager (Dagim Tadesse) |
| **Date** | 2026-12-27 |

---

## Merged Changes Record

| Date | CR / Task | CI Affected | Old Version | New Version | Description | Author |
| --- | --- | --- | --- | --- | --- | --- |
| 2026-12-06 | `BL1` | `COS-DOC-001`..`005`, `COS-REQ-001`..`002`, `COS-DES-001`, `COS-CFG-001`..`002` | `–` | `0.1` / `1.0` / `2.0` | Established Baseline 1 (`BL1` tag `f09f565`) via PR #1 and recorded hash (`8581495`) | Dagim Tadesse |
| 2026-12-24 | `v1.0` | `COS-SRC-001`..`005`, `COS-DBS-001`..`002`, `COS-CFG-003`..`004`, `COS-TST-001`..`003`, `COS-DOC-006`, `COS-DOC-008` | `–` | `0.1` / `1.0` | Completed prototype on feature branches (PRs #2–#10), added tests & user guide (PR #11), tagged `v1.0` (`1b3f03a`) | Dagim, Binyam, Bitsuan, Natnael |
| 2026-12-24 | `CR-001` | `COS-SRC-001` (`login.html`), `COS-TST-002` (`test_cr001_login.py`) | `1.0` | `1.1` | Added `novalidate` and explicit empty-field inline error message on login form plus unit tests (PR #14, `b343bac`) | Bitsuan Abate |
| 2026-12-26 | `CR-003` | `COS-SRC-004`, `COS-DBS-001`, `COS-DBS-002`, `COS-DES-003`, `COS-TST-002` | `1.0` / `schema 1` / `0.1` | `1.1` / `schema 2` / `0.2` | Added `status` (`Applied`, `Interview`, `Rejected`) to saved applications, `/api/applications/status`, UI selector, and tests (PR #16, `a2fbbe0`) | Natnael Bacha |
| 2026-12-27 | `CR-002` | `COS-SRC-003` (`resume.html`), `COS-SRC-005` (`app.js`), `COS-DOC-008`, `COS-TST-002` | `1.0` / `0.1` | `1.1` / `0.2` | Added "Copy Resume as Text" button, `copyTextToClipboard()`, updated User Guide, and added tests (PR #18, `5cb35a5`) | Binyam Cheru Debebe |
| 2026-12-27 | `v1.1` / `BL2` | `COS-CFG-003`, `COS-DOC-003`..`005`, `COS-DOC-007`, `COS-TST-003` | `0.1` / `1.0` | `1.0` / `1.1` | Updated config, CR/Change logs, CI Register (`v1.1`), Test Report (`v1.1`), Release Notes (`v1.1`), and tagged `v1.1` / `BL2` (`e7cbb20`) | Dagim Tadesse |
| 2026-12-27 | `Final` | `COS-DOC-005`, `COS-DOC-009`, `COS-DOC-010`, `COS-DOC-002` | `–` / `1.0` | `1.0` / `1.1` | Recorded `BL2` commit hash (`e7cbb20`) and added PCA/FCA Audit Report (`COS-DOC-009`) and Final Report (`COS-DOC-010`) | Dagim, Bitsuan, Natnael |
