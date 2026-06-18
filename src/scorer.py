def score_candidate(
    retrieval_score,
    github_score,
    recruiter_score
):

    return (
        retrieval_score * 0.7 +
        github_score * 0.15 +
        recruiter_score * 0.15
    )