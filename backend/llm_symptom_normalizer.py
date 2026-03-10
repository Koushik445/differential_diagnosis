import ollama
import pandas as pd


# load allowed symptoms from dataset
df = pd.read_csv("data/processed/symptom_disease_edges.csv")
DATASET_SYMPTOMS = list(df["symptom"].unique())


def normalize_with_llm(text):

    symptom_list = ", ".join(DATASET_SYMPTOMS)

    prompt = f"""
You are a clinical NLP system.

Extract symptoms from the patient description and map them ONLY to the following allowed symptom list.

Allowed symptoms:
{symptom_list}

Patient description:
{text}

Return ONLY a Python list of matched symptoms.
Example:
["itching", "skin_rash"]
"""

    response = ollama.chat(
        model="deepseek-r1:latest",
        messages=[{"role": "user", "content": prompt}]
    )

    output = response["message"]["content"]

    try:
        symptoms = eval(output)
    except:
        symptoms = []

    return symptoms