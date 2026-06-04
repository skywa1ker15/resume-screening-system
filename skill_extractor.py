import spacy
from spacy.matcher import PhraseMatcher

nlp = spacy.load("en_core_web_sm")

def create_matcher(skills_list):
    matcher = PhraseMatcher(nlp.vocab, attr="LOWER")
    patterns = [nlp.make_doc(skill) for skill in skills_list]
    matcher.add("SKILLS", patterns)
    return matcher

def extract_skills(text, matcher):
    doc = nlp(text)
    matches = matcher(doc)

    found = set()

    for _, start, end in matches:
        found.add(doc[start:end].text.lower())

    return list(found)