# Career OS – Baseline Record: BL2

| Field | Value |
| --- | --- |
| **CI ID** | `COS-DOC-005` |
| **Title** | Baseline Record – BL2 |
| **Version** | `1.0` |
| **Status** | Approved |
| **Author** | Configuration Manager (Dagim Tadesse) |
| **Date** | 2026-12-27 |

---

## Baseline Summary

| Field | Entry |
| --- | --- |
| **Baseline ID and name** | `BL2` – Working prototype and CR fixes |
| **Git tag** | `BL2` (points to the same commit on `main` as `v1.1`) |
| **Commit hash** | `[fill in right after tagging BL2 on main]` |
| **Date established** | `2026-12-27` |
| **Established by / approved by** | Configuration Manager (Dagim Tadesse) / Project Manager (Natnael Bacha) & QA (Bitsuan Abate) |
| **CRs included** | `CR-001` (PR #14), `CR-002` (PR #18), `CR-003` (PR #16) |
| **Related release** | `v1.1` |
| **Known issues** | Non-core dashboard modules remain placeholders per prototype scope; historical `PR #4` commits in `main` ancestry retain tool `Co-Authored-By` trailers (noted in PCA). |
| **Audit status** | Verified (`7/7` unit tests, `5/5` HTTP checks; formal PCA/FCA in `COS-DOC-009`) |

## Key Configuration Items at BL2

All 27 pre-final CIs (plus `COS-DOC-011` Tool Identification Report) as listed in `docs/scm/CareerOS_CI-Register_v1.1.md`:
- Requirements & Design: `COS-REQ-001` (`0.1`), `COS-REQ-002` (`0.1`), `COS-DES-001` (`0.1`), `COS-DES-002` (`0.1`), `COS-DES-003` (`0.2`)
- Source, Database & Config: `COS-SRC-001`..`005` (`1.0`/`1.1`), `COS-DBS-001`..`002` (`schema 2`), `COS-CFG-001`..`004` (`1.0`/`1.1`)
- Tests: `COS-TST-001` (`0.1`), `COS-TST-002` (`1.1`), `COS-TST-003` (`1.1`)
- Documentation & Releases: `COS-DOC-001` (`2.0`), `COS-DOC-002` (`1.1`/`2.0`), `COS-DOC-003` (`1.0`), `COS-DOC-004` (`1.0`), `COS-DOC-005` (`1.0`), `COS-DOC-006` (`1.0`), `COS-DOC-007` (`1.1`), `COS-DOC-008` (`0.2`), `COS-DOC-011` (`1.0`)
