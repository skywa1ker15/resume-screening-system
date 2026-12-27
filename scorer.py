from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from config import SIMILARITY_SHARE, SKILL_SHARE


def similarities(job_text, resumes):
    """Compare every CV with the job in one shared TF-IDF space.

    Fitting on all CVs together lets rare words count for more than common ones.
    Fitting on one CV at a time, as before, made scores impossible to compare.
    """
    matrix = TfidfVectorizer(stop_words="english", sublinear_tf=True).fit_transform([job_text, *resumes])
    return cosine_similarity(matrix[0:1], matrix[1:])[0]


def skill_coverage(found, required, weights):
    """Weighted share of the required skills that the CV has, from 0 to 1.

    Skills the job does not ask for add nothing.
    """
    total = sum(weights[s] for s in required)
    return sum(weights[s] for s in set(found) & set(required)) / total if total else 0.0


def final_score(coverage, similarity):
    return round(100 * (SKILL_SHARE * coverage + SIMILARITY_SHARE * float(similarity)), 2)
