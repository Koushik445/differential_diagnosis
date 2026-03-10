import pandas as pd

desc_df = pd.read_csv("data/raw/symptom_Description.csv")
prec_df = pd.read_csv("data/raw/symptom_precaution.csv")


def get_description(disease):

    row = desc_df[desc_df["Disease"] == disease]

    if len(row) > 0:
        return row.iloc[0]["Description"]

    return "No description available."


def get_precautions(disease):

    row = prec_df[prec_df["Disease"] == disease]

    if len(row) > 0:
        return list(row.iloc[0][1:].dropna())

    return []