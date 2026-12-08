def analyze_skill_gap(resume_skills, job_skills):
    resume_set = {
        skill.lower().strip()
        for skill in resume_skills
    }

    job_set = {
        skill.lower().strip()
        for skill in job_skills
    }

    matched_skills = sorted(resume_set & job_set)

    missing_skills = sorted(job_set - resume_set)

    if job_set:
        skill_match_percentage = round(
            (len(matched_skills) / len(job_set)) * 100,
            2
        )
    else:
        skill_match_percentage = 0.0

    return {
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "skill_match_percentage": skill_match_percentage
    }