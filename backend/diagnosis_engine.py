import pandas as pd
from neo4j import GraphDatabase

# -----------------------------
# Neo4j Connection
# -----------------------------
URI = "neo4j://127.0.0.1:7687"
USERNAME = "neo4j"
PASSWORD = "Koushik@445"

driver = GraphDatabase.driver(URI, auth=(USERNAME, PASSWORD))


# -----------------------------
# Load Symptom Severity
# -----------------------------
severity_df = pd.read_csv("data/raw/Symptom-severity.csv")

severity_df.columns = ["symptom", "weight"]

SEVERITY = {
    row["symptom"].strip().lower(): float(row["weight"])
    for _, row in severity_df.iterrows()
}


def get_symptom_weight(symptom):
    """
    Return severity weight of symptom.
    Default = 1 if not present.
    """
    return SEVERITY.get(symptom.lower(), 1.0)


# -----------------------------
# Differential Diagnosis Engine
# -----------------------------
def diagnose(symptoms):

    disease_scores = {}

    with driver.session() as session:

        # --------------------------------------
        # Step 1: Collect matched diseases
        # --------------------------------------
        for symptom in symptoms:

            weight = get_symptom_weight(symptom)

            query = """
            MATCH (s:Symptom {name:$symptom})-[:INDICATES]->(d:Disease)
            RETURN d.name AS disease
            """

            result = session.run(query, symptom=symptom)

            for record in result:

                disease = record["disease"]

                if disease not in disease_scores:
                    disease_scores[disease] = 0.0

                disease_scores[disease] += weight

        # --------------------------------------
        # Step 2: Compute normalized scores
        # --------------------------------------
        final_scores = []

        for disease, matched_weight in disease_scores.items():

            # get disease symptoms
            query = """
            MATCH (s:Symptom)-[:INDICATES]->(d:Disease {name:$disease})
            RETURN s.name AS symptom
            """

            result = session.run(query, disease=disease)

            disease_symptoms = []

            total_weight = 0.0

            for r in result:

                symptom_name = r["symptom"]

                disease_symptoms.append(symptom_name)

                total_weight += get_symptom_weight(symptom_name)

            # --------------------------------------
            # coverage score
            # --------------------------------------
            matched_symptom_count = 0

            for s in symptoms:
                if s in disease_symptoms:
                    matched_symptom_count += 1

            coverage = matched_symptom_count / len(symptoms)

            # --------------------------------------
            # final score
            # --------------------------------------
            if total_weight == 0:
                score = 0
            else:
                base_score = matched_weight / total_weight
                score = base_score * coverage

            final_scores.append((disease, round(score, 2)))

    # --------------------------------------
    # Step 3: Sort by score
    # --------------------------------------
    final_scores.sort(key=lambda x: x[1], reverse=True)

    return final_scores[:5]