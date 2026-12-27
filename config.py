# How much each skill counts when the job description asks for it.
SKILLS_WEIGHTS = {
    "python": 5,
    "machine learning": 5,
    "data analysis": 4,
    "sql": 4,
    "pandas": 3,
    "numpy": 3,
    "scikit-learn": 4,
    "tensorflow": 4,
    "keras": 3,
    "aws": 4,
    "docker": 4,
    "git": 2,
    "excel": 2,
    "power bi": 3,
    "tableau": 3,
    "java": 3,
    "c++": 3,
    "html": 2,
    "css": 2,
}

# Other ways people write the same skill.
SKILL_ALIASES = {
    "scikit-learn": ["sklearn"],
    "aws": ["amazon web services"],
    "power bi": ["powerbi"],
    "html": ["html5"],
    "css": ["css3"],
}

# The final score runs from 0 to 100.
SKILL_SHARE = 0.7
SIMILARITY_SHARE = 0.3
