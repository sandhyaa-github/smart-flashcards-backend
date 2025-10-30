import nltk
from nltk.tokenize import word_tokenize

nltk.download('punkt')

def infer_subject(text: str):
    text = text.lower()
    tokens = word_tokenize(text)
    subject_keywords = {
        "Physics": {"force", "motion", "energy", "law", "gravity", "acceleration", "velocity"},
        "Chemistry": {"atom", "molecule", "reaction", "acid", "base", "compound", "chemical", 'element'},
        "Biology": {"cell", "photosynthesis", "plant", "animal", "organism", "enzyme", "dna"},
        "Mathematics": {"algebra", "geometry", "calculus", "number", "equation", "theorem", "integral", "sum"},
        "History": {"war", "king", "empire", "revolution", "ancient", "freedom", "pyramid"},
        "Geography": {"continent", "river", "mountain", "ocean", "climate", "earth"}
    }

    for subject, keywords in subject_keywords.items():
        if set(tokens) & keywords:
            return subject

    return "General"
