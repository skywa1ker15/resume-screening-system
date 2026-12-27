"""Rank CVs against a job description."""
import argparse
from pathlib import Path

import pandas as pd

from config import SKILLS_WEIGHTS
from scorer import final_score, similarities, skill_coverage
from skill_extractor import build_patterns, extract_skills

ROOT = Path(__file__).parent


def rank(resumes, job_text):
    if resumes.empty:
        raise ValueError("There are no CVs to rank.")
    patterns = build_patterns(SKILLS_WEIGHTS)
    required = extract_skills(job_text, patterns)
    if not required:
        raise ValueError("The job description names none of the skills in config.py.")
    texts = resumes["Resume_str"].fillna("").astype(str)
    rows = []
    for (index, text), similarity in zip(texts.items(), similarities(job_text, texts)):
        found = extract_skills(text, patterns)
        coverage = skill_coverage(found, required, SKILLS_WEIGHTS)
        rows.append({
            "ID": resumes.at[index, "ID"] if "ID" in resumes else index,
            "Category": resumes.at[index, "Category"] if "Category" in resumes else "",
            "Final Score": final_score(coverage, similarity),
            "Skill Coverage": round(coverage, 3),
            "Similarity": round(float(similarity), 3),
            "Matched Skills": ", ".join(sorted(found & required)),
            "Missing Skills": ", ".join(sorted(required - found)),
        })
    return pd.DataFrame(rows).sort_values("Final Score", ascending=False, ignore_index=True)


def save_chart(ranking, path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    top = ranking.head(10)[::-1]
    figure, axis = plt.subplots(figsize=(9, 5))
    axis.barh(top["ID"].astype(str), top["Final Score"], color="#2f6f8f")
    axis.set(xlabel="Score out of 100", title="Highest ranked CVs", xlim=(0, 100))
    figure.tight_layout()
    figure.savefig(path, dpi=140)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--resumes", default=ROOT / "data" / "sample_resumes.csv", type=Path,
                        help="CSV with a Resume_str column, and optionally ID and Category")
    parser.add_argument("--job", default=ROOT / "data" / "ml_intern.txt", type=Path)
    parser.add_argument("--out", default=ROOT / "outputs", type=Path)
    options = parser.parse_args()

    ranking = rank(pd.read_csv(options.resumes), options.job.read_text(encoding="utf-8"))
    options.out.mkdir(parents=True, exist_ok=True)
    ranking.to_csv(options.out / "ranked_candidates.csv", index=False)
    save_chart(ranking, options.out / "ranking_chart.png")
    print(ranking.head(10).to_string(index=False))


if __name__ == "__main__":
    main()
