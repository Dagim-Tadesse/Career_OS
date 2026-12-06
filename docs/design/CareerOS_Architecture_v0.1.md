# Career OS – Architecture and Page-Flow Diagram

| Field | Value |
| --- | --- |
| **CI ID** | `COS-DES-002` |
| **Title** | Architecture and Page-Flow Diagram |
| **Version** | `0.1` |
| **Status** | Draft |
| **Author** | Developer 2 (Core & Data) |
| **Date** | 2026-12-06 |

---

## 1. System Architecture

```mermaid
flowchart LR
    Browser["Browser UI (src/frontend/*.html, style.css, app.js)"] -->|"HTTP / JSON API"| Server["Python HTTP Server (src/core/server.py)"]
    Server --> ResumeGen["Resume Generator (src/core/resume_generator.py)"]
    Server --> AppService["Application Service (src/core/application_service.py)"]
    AppService --> DB["JSON Database (src/data/db.json)"]
```

## 2. API Endpoints (`v1.0`)

| Method & Path | Purpose | Source CI |
| --- | --- | --- |
| `POST /api/login` | Validate demo credentials against `db.json` | `COS-SRC-004` |
| `POST /api/generate-resume` | Match JD keywords to stored profile skills | `COS-SRC-003` |
| `GET /api/applications` | List saved applications for a user | `COS-SRC-004` |
| `POST /api/applications` | Append a tailored application to `db.json` | `COS-SRC-004` |
