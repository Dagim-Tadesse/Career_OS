"""Tailored resume generation using keyword matching (COS-SRC-003)."""

import re


def generate_tailored_resume(
    profile: dict,
    job_title: str,
    company: str,
    job_description: str,
) -> dict:
    """Match profile skills against a job description and format a tailored resume."""
    jd_lower = job_description.lower()
    skills = profile.get("skills", [])

    matched_skills = [
        skill for skill in skills
        if re.search(rf"\b{re.escape(skill.lower())}\b", jd_lower)
    ]
    if not matched_skills:
        matched_skills = skills[:3]

    other_skills = [skill for skill in skills if skill not in matched_skills]

    experience_lines = []
    for item in profile.get("experience", []):
        experience_lines.append(
            f"- {item['role']} | {item['org']} ({item['period']})"
        )
        for highlight in item.get("highlights", []):
            experience_lines.append(f"  * {highlight}")

    resume_lines = [
        f"{profile.get('full_name', 'Candidate').upper()} — {profile.get('headline', '')}",
        f"Target Role: {job_title} at {company}",
        "",
        "PROFESSIONAL SUMMARY",
        profile.get("summary", ""),
        "",
        "MATCHED SKILLS FOR THIS ROLE",
        ", ".join(matched_skills),
        "",
        "ADDITIONAL SKILLS",
        ", ".join(other_skills) if other_skills else "None",
        "",
        "EXPERIENCE",
        *experience_lines,
        "",
        "EDUCATION",
        profile.get("education", ""),
    ]

    return {
        "matched_skills": matched_skills,
        "tailored_resume": "\n".join(resume_lines),
    }
