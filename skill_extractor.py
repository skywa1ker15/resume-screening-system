"""Find skills in raw text.

Matching runs on the original text, not on cleaned text. Cleaning used to break
the very terms being searched for: "pandas" became "panda", "C++" became "c",
"scikit-learn" lost its hyphen and "Power BI" lost "BI".
"""
import re

from config import SKILL_ALIASES


def _pattern(term):
    body = r"[\s\-]+".join(re.escape(part) for part in re.split(r"[\s\-]+", term))
    # Explicit edges, because \b does not work next to the plus signs in C++.
    return rf"(?<![A-Za-z0-9+#]){body}(?![A-Za-z0-9+#])"


def build_patterns(skills):
    return {
        skill: re.compile("|".join(_pattern(t) for t in [skill, *SKILL_ALIASES.get(skill, [])]), re.I)
        for skill in skills
    }


def extract_skills(text, patterns):
    return {skill for skill, pattern in patterns.items() if pattern.search(str(text))}
