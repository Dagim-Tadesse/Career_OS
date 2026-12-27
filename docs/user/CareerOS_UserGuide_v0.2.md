# Career OS – User Guide

| Field | Value |
| --- | --- |
| **CI ID** | `COS-DOC-008` |
| **Title** | Career OS User Guide |
| **Version** | `0.2` |
| **Status** | Draft |
| **Author** | Documentation & Release Manager |
| **Date** | 2026-12-24 |

---

## 1. Prerequisites

- Python 3.10 or newer (no third-party packages required; see `src/requirements.txt`).
- Modern web browser.

## 2. Running the Prototype Locally

From the repository root (`Career_OS/`), start the built-in server:

```bash
python src/core/server.py
```

Open your browser to:

`http://127.0.0.1:8000/login.html`

## 3. Using Career OS (`v1.1`)

1. **Sign In:** Enter the synthetic demo credentials (`demo@careeros.local` / `demo123`) and click **Sign In**.
2. **Module Dashboard:** On `dashboard.html`, view the four Career OS modules. Click **Open Module** on **Resume Generator** (Career Profile, Application Tracker, and Interview Prep are placeholders in this prototype).
3. **Generate & Copy a Tailored Resume:** On `resume.html`, enter a **Job Title**, **Company**, and paste a **Job Description** (for example, mentioning Python, JavaScript, Git, REST API). Click **Generate Tailored Resume**, then click **Copy Resume as Text** to copy it to your clipboard.
4. **Save Application:** Click **Save Application** to store the tailored resume in `src/data/db.json` and view it under **Saved Applications**.
5. **Logout:** Return to the dashboard and click **Logout** to clear the browser session.
