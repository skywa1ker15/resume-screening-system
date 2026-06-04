# AI Resume Screening & Ranking System

## 📌 Overview
This project is an AI-based resume screening system that uses Natural Language Processing (NLP) and Machine Learning to automatically analyze, score, and rank candidates based on their relevance to a job description. It simulates a real-world Applicant Tracking System (ATS).

---

## 🚀 Features
- Resume text cleaning and preprocessing
- Skill extraction using NLP (spaCy + NLTK)
- Job description parsing
- Resume-to-role similarity scoring (TF-IDF + cosine similarity)
- Weighted skill-based scoring system
- Candidate ranking based on role fit
- Skill gap identification (missing skills detection)
- Visual ranking chart of top candidates

---

## 🛠️ Tech Stack
- Python
- Pandas
- NumPy
- spaCy
- NLTK
- Scikit-learn
- Matplotlib

---

## ⚙️ How It Works
1. Load resume dataset (Resume.csv)
2. Clean and preprocess text data
3. Extract skills using NLP techniques
4. Parse job description into key skills
5. Compute similarity using TF-IDF + cosine similarity
6. Apply weighted scoring for important skills
7. Rank candidates based on final score
8. Identify missing skills for each candidate
9. Generate ranked output + visualization

---

## 📁 Project Structure