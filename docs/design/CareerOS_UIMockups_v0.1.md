# Career OS – UI Mockups

| Field | Value |
| --- | --- |
| **CI ID** | `COS-DES-001` |
| **Title** | UI Mockups (Login, Dashboard, Resume Generator) |
| **Version** | `0.1` |
| **Status** | Draft |
| **Author** | Developer 1 (UI) |
| **Date** | 2026-12-06 |

---

## 1. Page Flow

```mermaid
flowchart LR
    Login["login.html (Login Page)"] -->|Valid Demo User| Dashboard["dashboard.html (Module List)"]
    Dashboard -->|Open Resume Generator| Resume["resume.html (Tailored Resume & Save)"]
    Dashboard -->|Placeholder Cards| Placeholders["Career Profile / Tracker / Interview Prep (Coming Soon)"]
```

## 2. Screen 1 – Login Page (`login.html`)

```text
+------------------------------------------------------+
|                     CAREER OS                        |
|            Personal Career System Prototype          |
+------------------------------------------------------+
|  Username: [ ________________________ ]              |
|  Password: [ ________________________ ]              |
|                                                      |
|  [ Sign In ]                                         |
|  Demo user: demo@careeros.local / demo123            |
+------------------------------------------------------+
```

## 3. Screen 2 – Module Dashboard (`dashboard.html`)

```text
+-------------------------------------------------------------------+
|  CAREER OS                         Logged in: Demo User  [Logout] |
+-------------------------------------------------------------------+
|  Select a Module                                                  |
|                                                                   |
|  +---------------------------+   +---------------------------+    |
|  | [Active] Resume Generator |   | [Placeholder] Career      |    |
|  | Paste a JD, tailor your   |   | Profile                   |    |
|  | resume & save application |   | Manage base career data   |    |
|  | [ Open Module -> ]        |   | (Planned)                 |    |
|  +---------------------------+   +---------------------------+    |
|                                                                   |
|  +---------------------------+   +---------------------------+    |
|  | [Placeholder] Application |   | [Placeholder] Interview   |    |
|  | Tracker                   |   | Prep                      |    |
|  | View past submissions     |   | Practice tailored Q&A     |    |
|  | (Planned)                 |   | (Planned)                 |    |
|  +---------------------------+   +---------------------------+    |
+-------------------------------------------------------------------+
```

## 4. Screen 3 – Resume Generator (`resume.html`)

```text
+-------------------------------------------------------------------+
|  CAREER OS  >  Resume Generator                 [<- Dashboard]    |
+-------------------------------------------------------------------+
|  Job Title:    [ Junior Software Engineer            ]            |
|  Company:      [ Example Tech                        ]            |
|  Job Description:                                                 |
|  +-------------------------------------------------------------+  |
|  | Looking for Python, JavaScript, Git, and REST API skills... |  |
|  +-------------------------------------------------------------+  |
|  [ Generate Tailored Resume ]                                     |
|                                                                   |
|  Tailored Resume Output:                                          |
|  +-------------------------------------------------------------+  |
|  | Name: Demo User                                             |  |
|  | Matched Skills: Python, JavaScript, Git                     |  |
|  | Summary & Experience: ...                                   |  |
|  +-------------------------------------------------------------+  |
|  [ Save Application ]                                             |
|                                                                   |
|  Saved Applications:                                              |
|  - Junior Software Engineer @ Example Tech (Saved)                |
+-------------------------------------------------------------------+
```
