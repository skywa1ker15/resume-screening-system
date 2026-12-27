# CV screening and ranking

Compares CVs with a job description, scores each one out of 100, and lists the required skills it has and is missing.

## Run it

```bash
pip install -r requirements.txt
python main.py
```

That ranks five invented CVs in `data/sample_resumes.csv` and saves a table and chart in `outputs/`. For your own files:

```bash
python main.py --resumes data/Resume.csv --job data/ml_intern.txt
```

The CSV needs a `Resume_str` column. The [Kaggle resume dataset](https://www.kaggle.com/datasets/snehaanbhawal/resume-dataset) works as it is.

## How the score works

- **70% required skills:** the weighted share of the job's skills found in the CV. Weights are in `config.py`.
- **30% wording:** how closely the CV's language matches the job description, using TF-IDF.

## What I fixed from the first version

- **Skills it could never find:** cleaning the text turned "pandas" into "panda" and "C++" into "c". Across 2,484 CVs it found Pandas, Scikit-learn, Power BI, Keras, C++ and CSS zero times. Matching now runs on the original text, and a test checks every skill.
- **Credit for the wrong skills:** a CV earned points for skills the job never asked for. Only required skills count now.
- **Scores that couldn't be compared:** each CV was scored in its own word space. They now share one, on a 0 to 100 scale.

## Limits

- It checks whether a skill is mentioned, not how good someone is at it.
- There are no labelled hiring outcomes behind it, so I can't claim an accuracy figure.
- It should help a person read CVs in a sensible order. It should not reject anyone by itself.

Run the tests with `pip install pytest && pytest`.
