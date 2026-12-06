# Career OS – JSON Data Structure Description

| Field | Value |
| --- | --- |
| **CI ID** | `COS-DES-003` |
| **Title** | JSON Data Structure Description |
| **Version** | `0.1` |
| **Status** | Draft |
| **Author** | Developer 2 (Core & Data) |
| **Date** | 2026-12-06 |

---

## 1. Schema Overview (`schema_version: 1`)

`src/data/db.json` (`COS-DBS-001`) stores four top-level keys:

| Key | Type | Description |
| --- | --- | --- |
| `schema_version` | Integer | Starts at `1`; incremented whenever the JSON structure changes. |
| `users` | Array | Synthetic demo accounts (`id`, `name`, `email`, `password`). |
| `profiles` | Object | Keyed by `user_id`; holds `full_name`, `headline`, `summary`, `skills`, `experience`, `education`. |
| `applications` | Array | Saved applications (`id`, `user_id`, `job_title`, `company`, `saved_at`, `matched_skills`, `tailored_resume`). |
