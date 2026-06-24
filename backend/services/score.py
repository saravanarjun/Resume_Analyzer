def calculate_overall_score(
    resume_data,
    jd_data,
    skill_match_result,
):
    """
    Calculate overall resume score based on:
    - Skill Match (50%)
    - Experience Match (25%)
    - Education Match (15%)
    - Preferred Skills Match (10%)
    """

    skill_score = skill_match_result["match_percentage"]

    weighted_skill = skill_score * 0.50

    required_exp = jd_data.minimum_experience_years
    candidate_exp = resume_data.total_experience_years

    if required_exp == 0:
        experience_score = 100

    elif candidate_exp >= required_exp:
        experience_score = 100

    else:
        experience_score = (
            candidate_exp / required_exp
        ) * 100

    weighted_experience = experience_score * 0.25

    education_score = 0

    resume_education = " ".join(
        resume_data.education
    ).lower()

    for edu in jd_data.education:

        if edu.lower() in resume_education:

            education_score = 100
            break

    weighted_education = education_score * 0.15

    preferred = {
        skill.lower()
        for skill in jd_data.preferred_skills
    }

    resume_skills = {
        skill.lower()
        for skill in resume_data.skills
    }

    if len(preferred) == 0:

        preferred_score = 100

    else:

        matched = len(
            preferred & resume_skills
        )

        preferred_score = (
            matched / len(preferred)
        ) * 100

    weighted_preferred = preferred_score * 0.10

    final_score = round(

        weighted_skill

        + weighted_experience

        + weighted_education

        + weighted_preferred,

        2,
    )

    return {

        "skill_score": round(skill_score, 2),

        "experience_score": round(
            experience_score,
            2,
        ),

        "education_score": round(
            education_score,
            2,
        ),

        "preferred_skill_score": round(
            preferred_score,
            2,
        ),

        "overall_score": final_score,
    }