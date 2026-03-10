from backend.llm_symptom_normalizer import normalize_with_llm
import pandas as pd

df = pd.read_csv("data/processed/symptom_disease_edges.csv")
VALID_SYMPTOMS = set(df["symptom"].unique())


def extract_symptoms(text):

    llm_symptoms = normalize_with_llm(text)

    filtered = []

    for s in llm_symptoms:
        if s in VALID_SYMPTOMS:
            filtered.append(s)

    return filtered