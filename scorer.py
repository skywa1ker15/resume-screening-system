from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def calculate_similarity(job_text, resume_text):
    docs = [job_text, resume_text]

    vectorizer = TfidfVectorizer()
    matrix = vectorizer.fit_transform(docs)

    score = cosine_similarity(matrix[0:1], matrix[1:2])[0][0]

    return score


def weighted_skill_score(candidate_skills, skill_weights):
    score = 0

    for skill in candidate_skills:
        score += skill_weights.get(skill.lower(), 1)

    return score