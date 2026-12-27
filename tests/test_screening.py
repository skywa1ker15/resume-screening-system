import sys
from pathlib import Path

import pandas as pd
import pytest

ROOT = Path(__file__).parents[1]
sys.path.insert(0, str(ROOT))
from config import SKILLS_WEIGHTS
from main import rank
from scorer import skill_coverage
from skill_extractor import build_patterns, extract_skills

PATTERNS = build_patterns(SKILLS_WEIGHTS)
JOB = (ROOT / "data" / "ml_intern.txt").read_text(encoding="utf-8")


@pytest.mark.parametrize("skill", SKILLS_WEIGHTS)
def test_every_skill_can_be_found(skill):
    for text in (skill, skill.upper(), f"I know {skill}, and more.", f"({skill})"):
        assert skill in extract_skills(text, PATTERNS)


@pytest.mark.parametrize("text, wrong", [
    ("JavaScript developer", "java"), ("excellent digital work", "excel"),
    ("excellent digital work", "git"), ("MySQLite", "sql"), ("the laws of physics", "aws"),
])
def test_part_of_a_word_is_not_a_skill(text, wrong):
    assert wrong not in extract_skills(text, PATTERNS)


def test_aliases():
    assert extract_skills("sklearn and PowerBI", PATTERNS) == {"scikit-learn", "power bi"}


def test_skills_the_job_did_not_ask_for_add_nothing():
    assert skill_coverage({"html", "css"}, {"python"}, SKILLS_WEIGHTS) == 0


def test_sample_ranking():
    ranking = rank(pd.read_csv(ROOT / "data" / "sample_resumes.csv"), JOB)
    assert ranking["ID"].iloc[0] == "SAMPLE-1" and ranking["ID"].iloc[-1] == "SAMPLE-5"
    assert ranking["Missing Skills"].iloc[0] == ""
    assert ranking["Final Score"].between(0, 100).all()


def test_blank_cv_is_handled():
    frame = pd.DataFrame({"Resume_str": [None, "Python and SQL"]})
    assert rank(frame, JOB)["Final Score"].iloc[-1] == 0


def test_job_without_known_skills_is_refused():
    with pytest.raises(ValueError):
        rank(pd.DataFrame({"Resume_str": ["Python"]}), "Chef wanted")
