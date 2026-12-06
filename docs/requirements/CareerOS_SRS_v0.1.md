# Career OS – Software Requirements Specification (SRS)

| Field | Value |
| --- | --- |
| **CI ID** | `COS-REQ-001` |
| **Title** | Software Requirements Specification (SRS) |
| **Version** | `0.1` |
| **Status** | Draft |
| **Author** | Project Manager |
| **Date** | 2026-12-06 |

---

## 1. Purpose and Scope

Career OS is a lightweight prototype of a personal career management system developed for the Software Configuration Management (SCM) mini project. It demonstrates core SCM workflows across a simple web prototype consisting of:

1. A login page backed by demo users stored in a JSON database.
2. A main module dashboard listing Career OS modules.
3. One working core functional action: pasting a job description, generating a tailored resume via keyword matching against a stored career profile, and saving the application.
4. A simple JSON file (`src/data/db.json`) as persistent storage using synthetic data only.

Only the **Resume Generator** module is functional in this prototype; the remaining modules (**Career Profile**, **Application Tracker**, **Interview Prep**) appear on the dashboard as placeholders.

## 2. Functional Requirements

| Req ID | Feature | Requirement Description | Related CIs |
| --- | --- | --- | --- |
| **FR-1** | Login | The system shall display a login page accepting a username and password and validate credentials against synthetic demo users in `db.json`. | `COS-SRC-001`, `COS-DBS-001` |
| **FR-2** | Login Feedback | On valid credentials, the user is redirected to the dashboard. On invalid credentials, the system shows a login failure message. *(Enhanced error handling for empty fields planned in `CR-001`.)* | `COS-SRC-001`, `COS-TST-002` |
| **FR-3** | Module Dashboard | The dashboard shall list the four Career OS modules: **Career Profile** (placeholder), **Resume Generator** (active), **Application Tracker** (placeholder/history), and **Interview Prep** (placeholder). | `COS-SRC-002`, `COS-SRC-005` |
| **FR-4** | Tailored Resume Generation | On the Resume Generator page, the user shall be able to enter a job title, company name, and job description, and generate a tailored resume highlighting matching skills and experience from the stored profile. | `COS-SRC-003`, `COS-DBS-001` |
| **FR-5** | Save Application | The user shall be able to save the generated resume and job entry into `db.json` and view previously saved applications. | `COS-SRC-004`, `COS-DBS-001` |

## 3. Non-Functional & Constraints

- **Technology stack:** HTML, CSS, JavaScript, lightweight Python server (where file persistence is needed), and JSON storage (`src/data/db.json`).
- **Security & privacy:** Prototype-only demo authentication; only synthetic sample data may be committed to the repository.
- **SCM compliance:** All changes after `BL1` must follow the SCMP (`COS-DOC-001`) branching, PR review, and Change Request process.
