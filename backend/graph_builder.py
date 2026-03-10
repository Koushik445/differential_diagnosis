import pandas as pd
from neo4j import GraphDatabase


URI = "neo4j://127.0.0.1:7687"
USERNAME = "neo4j"
PASSWORD = "Koushik@445"


driver = GraphDatabase.driver(URI, auth=(USERNAME, PASSWORD))


def build_graph():

    df = pd.read_csv("data/processed/symptom_disease_edges.csv")

    with driver.session() as session:

        for _, row in df.iterrows():

            symptom = row["symptom"]
            disease = row["disease"]

            query = """
            MERGE (s:Symptom {name:$symptom})
            MERGE (d:Disease {name:$disease})
            MERGE (s)-[:INDICATES]->(d)
            """

            session.run(query, symptom=symptom, disease=disease)

    print("Knowledge graph built successfully")


if __name__ == "__main__":
    build_graph()