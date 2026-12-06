# Career OS – User Stories and Use Cases

| Field | Value |
| --- | --- |
| **CI ID** | `COS-REQ-002` |
| **Title** | User Stories and Use Cases |
| **Version** | `0.1` |
| **Status** | Draft |
| **Author** | Project Manager |
| **Date** | 2026-12-06 |

---

## 1. User Stories

| ID | Role | User Story | Acceptance Criteria |
| --- | --- | --- | --- |
| **US-01** | Job Seeker | As a job seeker, I want to log in with a demo account so that I can access my Career OS dashboard. | Entering valid demo credentials redirects to `dashboard.html`; invalid credentials display an error notice. |
| **US-02** | Job Seeker | As a job seeker, I want to see the Career OS modules on a dashboard so that I can navigate to the Resume Generator. | Dashboard shows all 4 modules clearly marking Resume Generator as active and others as placeholders. |
| **US-03** | Job Seeker | As a job seeker, I want to paste a job description and generate a tailored resume from my stored profile so that I highlight relevant skills. | Output displays a formatted resume matching keywords from the pasted job description against `db.json` profile skills/projects. |
| **US-04** | Job Seeker | As a job seeker, I want to save the job and tailored resume so that I have a record of my application. | Clicking Save stores the application record in `db.json` and lists it in saved applications. |

## 2. Core Use Case: UC-01 – Generate and Save Tailored Resume

- **Actor:** Authenticated Demo User
- **Preconditions:** User is logged in and synthetic profile data exists in `src/data/db.json`.
- **Main Flow:**
  1. User opens **Resume Generator** from the dashboard.
  2. User enters job title, company name, and pastes the job description.
  3. User clicks **Generate Tailored Resume**.
  4. System extracts matching skills/keywords from the job description against the user's stored career history and renders the tailored resume preview.
  5. User clicks **Save Application**.
  6. System appends the application record (job title, company, date, tailored summary/resume) to `db.json` and displays confirmation.
- **Alternate Flow:**
  - If the job description input is empty, the system prompts the user to paste a job description before generating.
