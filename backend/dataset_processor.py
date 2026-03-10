import pandas as pd
import os


def process_dataset():

    input_path = "data/raw/dataset.csv"
    output_path = "data/processed/symptom_disease_edges.csv"

    df = pd.read_csv(input_path)

    edges = []

    for _, row in df.iterrows():

        disease = str(row["Disease"]).strip()

        for col in df.columns[1:]:

            symptom = row[col]

            if pd.notna(symptom):

                symptom = str(symptom).strip()

                if symptom != "":

                    edges.append({
                        "symptom": symptom,
                        "disease": disease
                    })

    edges_df = pd.DataFrame(edges)

    edges_df = edges_df.drop_duplicates()

    os.makedirs("data/processed", exist_ok=True)

    edges_df.to_csv(output_path, index=False)

    print("Dataset processed successfully")
    print("Total edges:", len(edges_df))


if __name__ == "__main__":
    process_dataset()