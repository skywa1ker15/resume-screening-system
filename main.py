import pandas as pd
import nltk
import matplotlib.pyplot as plt

from preprocess import clean_text
from skill_extractor import create_matcher, extract_skills
from scorer import calculate_similarity, weighted_skill_score
from config import SKILLS_WEIGHTS

nltk.download("stopwords")
nltk.download("wordnet")

# Load dataset
df = pd.read_csv("data/Resume.csv")

# Load job description
with open("data/ml_intern.txt", "r", encoding="utf-8") as f:
    job_description = f.read()

# Build matcher
matcher = create_matcher(list(SKILLS_WEIGHTS.keys()))

job_skills = extract_skills(job_description, matcher)

results = []

for _, row in df.iterrows():

    resume_text = row["Resume_str"]
    category = row["Category"]

    cleaned = clean_text(resume_text)

    resume_skills = extract_skills(cleaned, matcher)

    similarity_score = calculate_similarity(job_description, cleaned)

    skill_score = weighted_skill_score(resume_skills, SKILLS_WEIGHTS)

    missing_skills = list(set(job_skills) - set(resume_skills))

    final_score = (similarity_score * 50) + (skill_score * 2)

    results.append({
        "Category": category,
        "Final Score": round(final_score, 2),
        "Similarity": round(similarity_score, 3),
        "Skill Score": skill_score,
        "Matched Skills": ", ".join(resume_skills),
        "Missing Skills": ", ".join(missing_skills)
    })

# Sort results
results_df = pd.DataFrame(results)
results_df = results_df.sort_values(by="Final Score", ascending=False)

# Top 10 output
print("\nTOP 10 CANDIDATES\n")
print(results_df.head(10)[["Category", "Final Score", "Similarity"]])

# Save outputs
results_df.to_csv("outputs/ranked_candidates.csv", index=False)

# Visualization
top10 = results_df.head(10)

plt.figure(figsize=(12,6))
plt.bar(range(len(top10)), top10["Final Score"])
plt.xticks(range(len(top10)), top10["Category"], rotation=45)
plt.title("Top 10 Ranked Candidates")
plt.tight_layout()

plt.savefig("outputs/ranking_chart.png")
plt.show()

print("\nSYSTEM COMPLETED SUCCESSFULLY")