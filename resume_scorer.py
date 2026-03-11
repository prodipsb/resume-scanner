def score_resume(skills, experience):

    score = 0

    score += min(len(skills) * 5, 50)
    score += min(experience * 10, 100)

    return score