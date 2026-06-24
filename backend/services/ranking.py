from services.resume_parser import extract_text

from services.resume_extractor import (
    extract_resume_details_batch,
)

from services.skill_matcher import (
    hybrid_match,
)

from services.score import (
    calculate_overall_score,
)

from services.batch_feedback import (
    evaluate_candidates_batch,
)

import os
import shutil


def rank_candidates(results):

    sorted_results = sorted(

        results,

        key=lambda x: x["score"]["overall_score"],

        reverse=True,

    )

    for rank, candidate in enumerate(

        sorted_results,

        start=1,

    ):

        candidate["rank"] = rank

    return sorted_results


def process_multiple_resumes(

    resume_files,

    upload_folder,

    jd_data,

):

    resume_texts = []

    filenames = []

    # --------------------------
    # Save PDFs & Extract Text
    # --------------------------

    for resume in resume_files:

        resume_path = os.path.join(

            upload_folder,

            resume.filename,

        )

        with open(

            resume_path,

            "wb",

        ) as buffer:

            shutil.copyfileobj(

                resume.file,

                buffer,

            )

        resume_texts.append(

            extract_text(

                resume_path

            )

        )

        filenames.append(

            resume.filename

        )

    # --------------------------
    # Batch Resume Parsing
    # --------------------------

    parsed_resumes = (

        extract_resume_details_batch(

            resume_texts

        )

    )

    scores = []

    matchings = []

    # --------------------------
    # Local Matching & Scoring
    # --------------------------

    for resume_data in parsed_resumes:

        matching = hybrid_match(

            resume_data,

            jd_data,

        )

        score = calculate_overall_score(

            resume_data=resume_data,

            jd_data=jd_data,

            skill_match_result=matching,

        )

        matchings.append(

            matching

        )

        scores.append(

            score

        )

    # --------------------------
    # Batch Feedback
    # --------------------------

    feedbacks = (

        evaluate_candidates_batch(

            resumes=parsed_resumes,

            jd_data=jd_data,

            scores=scores,

        )

    )

    candidates = []

    # --------------------------
    # Merge Results
    # --------------------------

    for (

        filename,

        resume_data,

        matching,

        score,

        feedback,

    ) in zip(

        filenames,

        parsed_resumes,

        matchings,

        scores,

        feedbacks,

    ):

        candidates.append(

            {

                "filename": filename,

                "name": resume_data.name,

                "resume": resume_data.model_dump(),

                "matching": matching,

                "score": score,

                "feedback": feedback,

            }

        )

    return rank_candidates(

        candidates

    )