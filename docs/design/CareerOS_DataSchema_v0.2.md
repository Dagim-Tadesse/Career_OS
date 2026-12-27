# Career OS – JSON Data Structure Description

| Field | Value |
| --- | --- |
| **CI ID** | `COS-DES-003` |
| **Title** | JSON Data Structure Description |
| **Version** | `0.2` |
| **Status** | Draft |
| **Author** | Developer 2 (Core & Data) |
| **Date** | 2026-12-24 |

---

## 1. Schema Overview (`schema_version: 2`)

`src/data/db.json` (`COS-DBS-001`) stores four top-level keys:

| Key | Type | Description |
| --- | --- | --- |
| `schema_version` | Integer | Incremented to `2` in `CR-003` when `status` was added to applications. |
| `users` | Array | Synthetic demo accounts (`id`, `name`, `email`, `password`). |
| `profiles` | Object | Keyed by `user_id`; holds `full_name`, `headline`, `summary`, `skills`, `experience`, `education`. |
| `applications` | Array | Saved applications (`id`, `user_id`, `job_title`, `company`, `status`, `saved_at`, `matched_skills`, `tailored_resume`). Valid `status` values: `Applied`, `Interview`, `Rejected`. |
